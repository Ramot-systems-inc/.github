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

| Command                                     | What it does                                                                                                                          |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `peekaboo login [--url U] [--wait SECONDS]` | Opens the browser and stores its session. With a live Hive login there it finishes by itself. Exit 1 and nothing saved if it doesn't. |
| `peekaboo status`                           | Asks the server whether the login works. Exit 0 if it does, 3 if not.                                                                 |
| `peekaboo whoami`                           | Who the login belongs to.                                                                                                             |
| `peekaboo logout`                           | Forgets the login, keeps the server's address.                                                                                        |

`peekaboo login` asks for the server only in a terminal. From a script, a coding agent
or with `--json` it never prompts: it uses `--url`, else `PEEKABOO_URL`, else the saved
server. `peekaboo --json auth status` prints `app`, `url`, `authenticated`, `user`,
`method` (`session`, `access-token`), `source` (`flag`, `env`, `saved`), `expires`
and `detail` (why not, when it isn't signed in). Every one of these commands is also
under `auth`, with `auth config` (the server and login in use, and where they are kept).

With no browser (CI, a server), put a Hive personal access token in `PEEKABOO_TOKEN` and
the address in `PEEKABOO_URL`. The token is made in Hive (account menu, Access Tokens) by
a Segel or admin user; a read-only one can only read. It reaches everything but the
`settings` commands and `vnc info`, which need `peekaboo login`. After it is revoked in Hive, a token can
work for up to 30 more seconds.

## For scripts

The same in every CLI:

- `--json` prints one JSON document. An error is one line on stderr,
  `{"error": {"code", "message", "name", "status", "details"}}`.
- A command that deletes, cancels, resets or revokes asks first. `--yes` (`-y`) skips the
  question. With `--json`, or no terminal to answer in, it changes nothing and exits 2
  without `--yes`.
- Lists take `--limit N` and `--offset N`.

| Exit | `error.code`        | Meaning                                                     |
| ---- | ------------------- | ----------------------------------------------------------- |
| 0    |                     | It worked                                                   |
| 1    | `error`             | Anything not listed here                                    |
| 2    | `usage`             | Wrong command line, or it needs `--yes`                     |
| 3    | `not_authenticated` | Nobody is signed in, or the login expired: `peekaboo login` |
| 4    | `forbidden`         | Signed in, but not allowed                                  |
| 5    | `not_found`         | No such thing                                               |
| 6    | `unreachable`       | The server could not be reached                             |
| 130  |                     | Interrupted with Ctrl-C                                     |

## Commands

| Command                                                                                                     | UI equivalent                                                                             |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `peekaboo login` / `logout` / `whoami` / `auth status` / `auth config`                                      | Log in with Hive (browser hand-off)                                                       |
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
