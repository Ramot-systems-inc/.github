# Self-hosted runner host — `10.48.0.111`

What is installed on the CI host (`ssh ramot-runner`, VPN only) that is not
managed by any workflow. The three runner instances (`/home/runner/actions-runner`,
`-02`, `-03`) run as the `runner` user, which has passwordless sudo.

The disk-reclaim history below comes from the previous host (`mks-srvu`). The
mechanism is the same here; on this 61 GB disk the floor is 15 GB (systemd
drop-in `ci-disk-reclaim.service.d/floor.conf`).

## `ci-disk-reclaim`

Keeps `/` above a free-space floor by reclaiming regenerable Docker state.

Installed after the third manual reclaim ([#19]) — `/` reached **0 GB free**
and every Hive-booting job in the org failed in `Set up Hive`, before any repo
code ran, with a message that correctly blamed the host.

### Why it fills up

Docker on this host uses the **containerd snapshotter**, so image layers live
in `/var/lib/containerd`, not under `/var/lib/docker` — which totals ~200 MB
and misleads anyone who checks there first. Every e2e run re-pulls the Hive
images from the registry (there is no warm cache to rely on), so layers
accumulate and nothing removed them. At the point of diagnosis there were 456
containerd snapshots, 8.8 GB of content blobs, and **36.8 GB of buildkit cache**.

### What it does

| | |
| --- | --- |
| Runs | hourly (`OnUnitActiveSec=1h`, 5 min jitter, `Persistent=true`) |
| Floor | 30 GB free — well above Hive's 10 GB minimum, because one e2e run pulls tens of GB and reclaiming at 10 GB is already too late. Not higher: with an e2e in flight the box settles around 46–52 GB free, and a 60 GB floor alerted hourly about a healthy machine |
| Reclaims | build cache (keeping a 10 GB reserve), images older than 6 h, journals over 200 MB |
| Never touches | volumes, containers, `/home` |

Images are filtered by age so an image a queued job has just pulled but not yet
started using is never yanked out from under it. Build cache carries no such
hazard beyond a slower next build.

If it is still below the floor after reclaiming, it logs `ALERT: … needs a
human` and exits non-zero — the growth is no longer regenerable Docker state
and someone has to look.

### Install / update

```bash
sudo install -m 0755 -o root -g root ci-disk-reclaim.sh /usr/local/sbin/
sudo cp ci-disk-reclaim.service ci-disk-reclaim.timer /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now ci-disk-reclaim.timer
```

### Check on it

```bash
systemctl list-timers ci-disk-reclaim.timer
journalctl -t ci-disk-reclaim -n 20
sudo systemctl start ci-disk-reclaim.service   # run once, now
```

Override the floor without editing the script:

```bash
sudo systemctl edit ci-disk-reclaim.service    # [Service] Environment=FLOOR_GB=40
```

## `ci-workspace-reclaim`

A runner job-started hook (`ACTIONS_RUNNER_HOOK_JOB_STARTED`). Containers that
bind-mount the checkout, such as peek-a-boo's `acme/` state, leave root-owned
files in the workspace. The next job's `actions/checkout` then fails with
`EACCES: permission denied, rmdir …`. Before each job, the hook gives
`$GITHUB_WORKSPACE` back to `runner` (only when something there isn't owned by it).

### Install / update

```bash
sudo install -m 0755 -o root -g root ci-workspace-reclaim.sh /usr/local/sbin/
for d in /home/runner/actions-runner /home/runner/actions-runner-02 /home/runner/actions-runner-03; do
    grep -q HOOK_JOB_STARTED "$d/.env" ||
        echo ACTIONS_RUNNER_HOOK_JOB_STARTED=/usr/local/sbin/ci-workspace-reclaim.sh | sudo tee -a "$d/.env"
done
# Restart each instance while it is idle (a restart aborts its running job):
sudo systemctl restart actions.runner.Ramot-systems-inc.bluz-github-actions-runner.service
```

## Caches on `/mnt` (`ci-mnt-dirs`)

The OS disk is 64 GB, and Docker's image store fills most of it. The regenerable
per-user caches live on the VM's 32 GB Azure temporary disk instead:

| Cache | Variable in each runner's `.env` | Path |
| --- | --- | --- |
| setup-python / setup-node toolcache | `RUNNER_TOOL_CACHE` | `/mnt/ci/toolcache/<runner dir>` |
| npm | `npm_config_cache` | `/mnt/ci/npm` |
| pip, Playwright browsers, … | `XDG_CACHE_HOME` | `/mnt/ci/cache` |

Each runner has its own toolcache, because concurrent `setup-*` installs of the
same version would race. Azure wipes `/mnt` on deallocation, so the runner units
run `ci-mnt-dirs.sh` as root before they start (drop-in `ci-mnt-dirs.conf`, with
`RequiresMountsFor=/mnt`). After a wipe, the caches download again. Docker and
the shared Hive stay on the OS disk.

### Install / update

```bash
sudo install -m 0755 -o root -g root ci-mnt-dirs.sh /usr/local/sbin/
for svc in $(systemctl list-units --type=service --no-legend 'actions.runner.*' | awk '{print $1}'); do
    sudo install -D -m 0644 ci-mnt-dirs.conf "/etc/systemd/system/$svc.d/ci-mnt-dirs.conf"
done
sudo systemctl daemon-reload
for d in /home/runner/actions-runner /home/runner/actions-runner-02 /home/runner/actions-runner-03; do
    sudo grep -q '^RUNNER_TOOL_CACHE=' "$d/.env" || printf '%s\n' \
        "RUNNER_TOOL_CACHE=/mnt/ci/toolcache/$(basename "$d")" \
        npm_config_cache=/mnt/ci/npm XDG_CACHE_HOME=/mnt/ci/cache | sudo tee -a "$d/.env"
done
# Restart each instance while it is idle, then delete its old $d/_work/_tool.
# Delete ~runner/.npm and ~runner/.cache once all three are restarted.
```

[#19]: https://github.com/Ramot-systems-inc/.github/issues/19
