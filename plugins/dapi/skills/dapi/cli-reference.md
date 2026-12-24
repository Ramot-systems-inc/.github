# dapi

Drive Dapi from the terminal: reports, בקש"צים, students, mentors and the course
staff's settings, scriptable.

```bash
pip install dapi --extra-index-url https://ramot-systems-inc.github.io/.github/pypi/
dapi login          # opens the browser: Hive login + DB password, then hands the session back
dapi reports list --open-only
dapi plugin install # the /dapi skill for Claude Code (plugin dapi@dapi)
```

`dapi login` stores only the session (in the user config dir). The database
password is entered in the browser during login and never reaches the CLI. When
the server restarts it is locked until someone enters the password: `dapi db
unlock` prompts for it (or reads one line from stdin with `--password-stdin`)
and sends it once; it is never stored. Sessions last as long as a browser one
(12 hours at most, or until the Hive token expires): then `dapi login` again.

`dapi plugin install` installs the Claude Code plugin that ships with this CLI:
the `/dapi` skill (this README is its command reference) and a SessionStart hook
that installs this same CLI version when it is missing. `dapi plugin uninstall`
removes it.

## Signing in

The same commands work in every Ramot CLI (`bluz`, `madash`, `peekaboo`, `dapi`, `pyhive`):

| Command                                 | What it does                                                                                                                          |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `dapi login [--url U] [--wait SECONDS]` | Opens the browser and stores its session. With a live Hive login there it finishes by itself. Exit 1 and nothing saved if it doesn't. |
| `dapi status`                           | Asks the server whether the login works. Exit 0 if it does, 3 if not.                                                                 |
| `dapi whoami`                           | Who the login belongs to.                                                                                                             |
| `dapi logout`                           | Forgets the login, keeps the server's address.                                                                                        |

`dapi login` asks for the server only in a terminal. From a script, a coding agent
or with `--json` it never prompts: it uses `--url`, else `DAPI_URL`, else the saved
server. `dapi --json auth status` prints `app`, `url`, `authenticated`, `user`,
`method` (`session`, `access-token`), `source` (`flag`, `env`, `saved`), `expires`
and `detail` (why not, when it isn't signed in). Every one of these commands is also
under `auth`, with `auth config` (the server and login in use, and where they are kept).

With no browser (CI, a server), put a Dapi service token (`dapi_…`, from
`dapi settings tokens create`) in `DAPI_TOKEN` and the address in `DAPI_URL`. It reaches
`dapi summary` only; everything else needs `dapi login`, because it needs the database
password. Hive's personal access tokens don't work here, for the same reason.

## For scripts

The same in every CLI:

- `--json` prints one JSON document. An error is one line on stderr,
  `{"error": {"code", "message", "name", "status", "details"}}`.
- A command that deletes, cancels, resets or revokes asks first. `--yes` (`-y`) skips the
  question. With `--json`, or no terminal to answer in, it changes nothing and exits 2
  without `--yes`.
- Lists take `--limit N` and `--offset N`.

| Exit | `error.code`        | Meaning                                                 |
| ---- | ------------------- | ------------------------------------------------------- |
| 0    |                     | It worked                                               |
| 1    | `error`             | Anything not listed here                                |
| 2    | `usage`             | Wrong command line, or it needs `--yes`                 |
| 3    | `not_authenticated` | Nobody is signed in, or the login expired: `dapi login` |
| 4    | `forbidden`         | Signed in, but not allowed                              |
| 5    | `not_found`         | No such thing                                           |
| 6    | `unreachable`       | The server could not be reached                         |
| 7    | `locked`            | The database password is needed: `dapi db unlock`       |
| 130  |                     | Interrupted with Ctrl-C                                 |

## Commands

Times are local: `YYYY-MM-DD`, `YYYY-MM-DDTHH:MM`, `now`, or epoch ms. Long text
options take `@file` or `-` (stdin). Ids for violation/discipline types come
from `dapi lists`.

| Command                                                                                                           | UI equivalent                                             |
| ----------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| `dapi login` / `logout` / `whoami` / `auth status` / `auth config` / `auth ws-ticket`                             | Hive login + DB password (browser hand-off)               |
| `dapi dashboard`                                                                                                  | Home page (what needs you now)                            |
| `dapi reports list [--student ID] [--serial S] [--status S] [--from T] [--to T] [--open-only] [--archived] ...`   | Reports table with its filters, sort and paging           |
| `dapi reports get ID` / `history ID`                                                                              | A report page; its history                                |
| `dapi reports create --student ID --at T --violation-type ID [--description ...] [--co-violator ID]...`           | New report form                                           |
| `dapi reports update ID [--cmdr-reviewed] [--cc-reviewed] [--hearing --hearing-at T] [--acquitted] [--close] ...` | Editing a report: reviews, שימוע, discipline, closing     |
| `dapi reports archive ID [--reason R]` / `restore ID`                                                             | Archive / restore (nothing is ever deleted)               |
| `dapi reports link ID --event E \| --with-report ID` / `unlink ID` / `hearing-ack ID`                             | Event links; acknowledging a שימוע call                   |
| `dapi reports repeat ...` / `event-suggestion ...`                                                                | The form's "פעם #N" badge and event suggestion            |
| `dapi reports attachments list ID` / `add ID FILE` / `get ID ATTACHMENT [-o FILE]`                                | Attachments                                               |
| `dapi reports export [filters] [-o FILE]`                                                                         | Excel export (course staff)                               |
| `dapi absences list [--all]` / `get ID` / `history ID`                                                            | בקש"ץ board and a request page                            |
| `dapi absences create ...` / `update ID ...`                                                                      | New / edit בקש"ץ                                          |
| `dapi absences recommend ID approve\|deny\|none [--note]` / `decide ID approved\|denied [--note]`                 | Direct commander's recommendation; staff decision         |
| `dapi absences informed ID [--undo]` / `export [-o FILE]`                                                         | "החניך עודכן"; Excel export                               |
| `dapi students list [-q TEXT] [--participants]` / `overview` / `get ID` / `summary ID`                            | Students table and a student's page                       |
| `dapi students picture ID [--thumb] [-o FILE]` / `refresh`                                                        | Student picture; refreshing from Hive/HAPI                |
| `dapi mentors list` / `get ID`                                                                                    | Mentors page                                              |
| `dapi co-violators` / `events dismiss EVENT --student ID --reason R`                                              | ⚠ co-violators without a report; waiving one              |
| `dapi lists [--archived]`                                                                                         | Violation and discipline types                            |
| `dapi prefs show` / `set [--mute\|--unmute] [--hearing-reminders\|--no-hearing-reminders]`                        | Your Mattermost preferences                               |
| `dapi settings staff list` / `add USER --role R` / `set-role USER R` / `remove USER`                              | Settings: course staff                                    |
| `dapi settings lists add KIND NAME` / `update KIND ID [--name] [--active\|--inactive]` / `reorder KIND ID...`     | Settings: lists                                           |
| `dapi settings tokens list` / `create NAME [--scope read\|read_write]` / `revoke ID`                              | Settings: service tokens                                  |
| `dapi settings mattermost show` / `test` / `reconfigure [--admin-username U]`                                     | Settings: Mattermost                                      |
| `dapi settings audit [--actor] [--action] [--entity] [--entity-id] [--page]` / `data-health`                      | Settings: audit log, data health                          |
| `dapi db status` / `unlock` / `change-password`                                                                   | The DB password: state, giving it, changing it (prompted) |
| `dapi summary` / `hapi`                                                                                           | `GET /api/v1/summary`; HAPI connection state              |
| `dapi open [home\|reports\|absences\|students\|mentors\|settings] [ID]`                                           | Open a page in the browser                                |
| `dapi health`                                                                                                     | Health probe (`ok` / `locked` / `not_initialized`)        |
| `dapi interactive`                                                                                                | Menu over every command above                             |

Permissions are the server's (PLAN.md §4): the CLI can do exactly what your role
can do in the web app.

Global flags work in any position: `--json`, `-q/--quiet`, `--url`, `--insecure`,
`--timeout`. Configuration resolves flags > `DAPI_URL` / `DAPI_TOKEN` /
`DAPI_INSECURE` (env or a cwd `.env`) > the config file `dapi login` writes.

## Development

```bash
pip install -e ./cli
pytest cli/tests -q
```

The version lives in `dapi/__init__.py` and is bumped together with the app by
`python -m sb90_deploy publish` (see `deploy/app.json` `release.manifests`).
