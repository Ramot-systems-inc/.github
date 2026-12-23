# peekaboo

Drive Peek-a-boo from the terminal: everything the web UI does, scriptable.

```bash
pip install peekaboo --extra-index-url https://ramot-systems-inc.github.io/.github/pypi/
peekaboo login                 # opens the browser, hands the session back to the CLI
peekaboo students list --mine  # your mentees
peekaboo plugin install        # the /peekaboo skill for Claude Code (plugin peekaboo@peekaboo)
```

`peekaboo plugin install` installs the Claude Code plugin that ships with this CLI: the
`/peekaboo` skill (this README is its command reference) and a SessionStart hook that
installs this same CLI version when it is missing. `peekaboo plugin uninstall` removes it.

## Signing in

The same commands work in every Ramot CLI (`bluz`, `madash`, `peekaboo`, `dapi`, `pyhive`):

| Command                                   | What it does                                                                                                                           |
| ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `peekaboo login [--url U] [--wait SECONDS]` | Opens the browser and stores its session. With a live Hive login there it finishes by itself. Exit 1 and nothing saved if it doesn't. |
| `peekaboo auth status`                      | Asks the server whether the login works. Exit 0 if it does, 1 if not.                                                                  |
| `peekaboo whoami`                           | Who the login belongs to.                                                                                                              |
| `peekaboo logout`                           | Forgets the login, keeps the server's address.                                                                                         |

`peekaboo login` asks for the server only in a terminal. From a script, a coding agent
or with `--json` it never prompts: it uses `--url`, else `PEEKABOO_URL`, else the saved
server. `peekaboo --json auth status` prints `app`, `url`, `authenticated`, `user`,
`method` (`session`, `access-token`), `source` (`flag`, `env`, `saved`), `expires`
and `detail` (why not, when it isn't signed in).

## Commands

| Command                                                                                                     | UI equivalent                                                                             |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `peekaboo login` / `logout` / `whoami` / `auth status` / `auth config`                                                 | Log in with Hive (browser hand-off)                                                       |
| `peekaboo students list [--mine\|--mentor U] [--program P] [--status S] [--wide]`                           | Dashboard / mentees page                                                                  |
| `peekaboo students get <username>`                                                                          | Student tile details                                                                      |
| `peekaboo students avatar <hiveId> -o file`                                                                 | Student avatar                                                                            |
| `peekaboo classes list`                                                                                     | Class filter                                                                              |
| `peekaboo vnc open <username> [--fullscreen] [--print]`                                                     | VNC page / full-screen view                                                               |
| `peekaboo vnc info <username> [--reveal]`                                                                   | Host, port and password for a native VNC viewer                                           |
| `peekaboo vnc install-command [--computer C \| --search-scope S]`                                           | Settings → VNC admin pane                                                                 |
| `peekaboo screens list` / `status` / `frames <screen>`                                                      | (API only) recorded screens, a screen's last 15 seconds                                   |
| `peekaboo screens frame <screen> -o f.jpg\|f.png [--id ID]` / `recording <screen> -o f.mp4 [--max-bytes N]` | (API only) save a frame / the recording; `--student`: `<screen>` is a Hive username or id |
| `peekaboo tweet "message" [--attach f] [--student S] [--reply-to postId]`                                   | Tweet bot (screenshot / recording); prints the post id                                    |
| `peekaboo settings show [--defaults] [--reveal]` / `set K=V ...` / `reset` / `reconfigure-bot`              | Settings page                                                                             |
| `peekaboo env`                                                                                              | Client environment the UI boots from                                                      |
| `peekaboo open [dashboard\|mentees\|fullscreen\|settings]`                                                  | Open a page in the browser                                                                |
| `peekaboo health`                                                                                           | Container liveness probe                                                                  |
| `peekaboo interactive`                                                                                      | Menu over every command above                                                             |

Global flags work in any position: `--json`, `-q/--quiet`, `--url`, `--insecure`,
`--timeout`. Configuration resolves flags > `PEEKABOO_URL` / `PEEKABOO_TOKEN` /
`PEEKABOO_INSECURE` (env or a cwd `.env`) > the config file `peekaboo login` writes.

## Development

```bash
pip install -e ./cli
pytest cli/tests -q
```

The version lives in `peekaboo/__init__.py` and is bumped together with the app by
`python -m sb90_deploy publish` (see `deploy/app.json` `release.manifests`).
