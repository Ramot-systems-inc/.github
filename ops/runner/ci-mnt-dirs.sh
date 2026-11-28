#!/bin/sh
# Runner units' ExecStartPre (as root, `+`): recreates the regenerable caches
# on the Azure temporary disk /mnt, which Azure wipes on deallocation.
# Each runner's .env points at them:
#   RUNNER_TOOL_CACHE=/mnt/ci/toolcache/<runner dir>   (setup-python/node)
#   npm_config_cache=/mnt/ci/npm
#   XDG_CACHE_HOME=/mnt/ci/cache                       (pip, Playwright, ...)
# Per-runner toolcaches: concurrent setup-* installs of one version would race.
set -eu
base=/mnt/ci
owner=runner
if ! mountpoint -q /mnt; then
    echo "ci-mnt-dirs: /mnt is not mounted" >&2
    exit 1
fi
install -d -o "$owner" -g "$owner" -m 0755 "$base" "$base/npm" "$base/cache" "$base/toolcache"
for runner in /home/"$owner"/actions-runner*; do
    [ -d "$runner" ] || continue
    install -d -o "$owner" -g "$owner" -m 0755 "$base/toolcache/$(basename "$runner")"
done
