# madash

Drive madash from the terminal: everything the dashboard and the duty board do, scriptable — including a
live view of the madrat message.

```bash
pip install madash --extra-index-url https://ramot-systems-inc.github.io/.github/pypi/
madash login          # opens the browser, hands the session back to the CLI
madash madrat watch   # the madrat message, updating live
madash plugin install # the /madash skill for Claude Code (plugin madash@madash)
```

`madash plugin install` installs the Claude Code plugin that ships with this CLI: the
`/madash` skill (this README is its command reference) and a SessionStart hook that
installs this same CLI version when it is missing. `madash plugin uninstall` removes it.

## Signing in

The same commands work in every Ramot CLI (`bluz`, `madash`, `peekaboo`, `dapi`, `pyhive`):

| Command                                   | What it does                                                                                                                          |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `madash login [--url U] [--wait SECONDS]` | Opens the browser and stores its session. With a live Hive login there it finishes by itself. Exit 1 and nothing saved if it doesn't. |
| `madash status`                           | Asks the server whether the login works. Exit 0 if it does, 3 if not.                                                                 |
| `madash whoami`                           | Who the login belongs to.                                                                                                             |
| `madash logout`                           | Forgets the login, keeps the server's address.                                                                                        |

`madash login` asks for the server only in a terminal. From a script, a coding agent
or with `--json` it never prompts: it uses `--url`, else `MADASH_URL`, else the saved
server. `madash --json auth status` prints `app`, `url`, `authenticated`, `user`,
`method` (`session`, `access-token`), `source` (`flag`, `env`, `saved`), `expires`
and `detail` (why not, when it isn't signed in). Every one of these commands is also
under `auth`, with `auth config` (the server and login in use, and where they are kept).

With no browser (CI, a server), put a Hive personal access token in `MADASH_TOKEN` and
the address in `MADASH_URL`. The token is made in Hive (account menu, Access Tokens) by
a Segel or admin user; a read-only one can only read. It reaches the madrat message,
call-to-Hadas, the timer, the status board and the Hive lists. The duty board, the
event-end alerts and `madrat watch` need `madash login`, because they need the database
password or a browser session. After it is revoked in Hive, a token can work for up to 30
more seconds.

## For scripts

The same in every CLI:

- `--json` prints one JSON document. An error is one line on stderr,
  `{"error": {"code", "message", "name", "status", "details"}}`.
- A command that deletes, cancels, resets or revokes asks first. `--yes` (`-y`) skips the
  question. With `--json`, or no terminal to answer in, it changes nothing and exits 2
  without `--yes`.
- Lists take `--limit N` and `--offset N`.

| Exit | `error.code`        | Meaning                                                   |
| ---- | ------------------- | --------------------------------------------------------- |
| 0    |                     | It worked                                                 |
| 1    | `error`             | Anything not listed here                                  |
| 2    | `usage`             | Wrong command line, or it needs `--yes`                   |
| 3    | `not_authenticated` | Nobody is signed in, or the login expired: `madash login` |
| 4    | `forbidden`         | Signed in, but not allowed                                |
| 5    | `not_found`         | No such thing                                             |
| 6    | `unreachable`       | The server could not be reached                           |
| 7    | `locked`            | The database password is needed: `madash db unlock`       |
| 130  |                     | Interrupted with Ctrl-C                                   |

## Commands

| Command                                                                                                                                                                                | UI equivalent                                                                                                                                                                                                        |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `madash login` / `logout` / `whoami` / `auth status` / `auth config` / `auth ws-ticket`                                                                                                | Log in with Hive (browser hand-off)                                                                                                                                                                                  |
| `madash madrat get [--plain]`                                                                                                                                                          | Madrat message box                                                                                                                                                                                                   |
| `madash madrat watch [-n SECONDS] [--plain]`                                                                                                                                           | The message box, live — redraws in place on every change (`--json`: one line per change)                                                                                                                             |
| `madash madrat set "text"` / `set --file msg.md` (`-` = stdin) / `clear`                                                                                                               | Editing the madrat message                                                                                                                                                                                           |
| `madash hadas list [--state requested\|told]`                                                                                                                                          | Call-to-Hadas board                                                                                                                                                                                                  |
| `madash hadas call <student>... --reason R [--expires +2h\|HH:MM\|ISO] [--group]`                                                                                                      | Call students (Hive id, number or username)                                                                                                                                                                          |
| `madash hadas told <callId>` / `state <callId> <state>` / `remove <callId>`                                                                                                            | Board actions                                                                                                                                                                                                        |
| `madash duty day` / `tasks [--role madrat\|deputy]`                                                                                                                                    | The duty day board (/day) at a glance; today's tasks and whose they are                                                                                                                                              |
| `madash duty done KEY` / `undone KEY` / `skip KEY [--restore]` / `adhoc TITLE [--at HH:MM] [--role R]`                                                                                 | Ticking, skipping and adding a one-time task (מתפרצת)                                                                                                                                                                |
| `madash duty templates list` / `add TITLE (--at\|--anchor A [--offset N]\|--untimed) [--role R]` / `edit ID ...` / `delete ID` / `list --weekday N` / `group ID... (--name G\|--none)` | Recurring tasks dialog                                                                                                                                                                                               |
| `madash duty lessons list` / `ack EVENT [--absent who[:reason]]...` / `fin EVENT` / `undo EVENT` / `duty resolve ABSENCE TEXT`                                                         | Classes-now card: ACK with absences, FIN, undo; closing an unknown-absence case                                                                                                                                      |
| `madash duty appointments list` / `add WHO WHEN חובש\|רופא\|מרפאה\|אישי [--note]` / `left\|returned\|reset\|cancel ID`                                                                 | Appointments card                                                                                                                                                                                                    |
| `madash duty summary list` / `add TEXT [--staff NAME]` / `edit ID [--text] [--staff]` / `remove ID` / `move ID POSITION`                                                               | נקודות לסיכום יום (staff defaults to you; new points go last)                                                                                                                                                        |
| `madash duty away list` / `add WHO bet\|gimelim\|bakashatz\|TEXT [--returns WHEN] [--mark]` / `remove ID [--present]` / `hints` / `dismiss STUDENT_ID`                                 | לא בלו"ז: students not on the schedule, why, and מתי חוזר (a weekday, HH:mm or text). `--mark` sets Hive Home / Room to fit, `--present` sets Present back; `hints`: students Hive set Home / Room who aren't listed |
| `madash duty whereabouts list` / `add WHO personal\|work [--staff NAME] [--place WHERE] [--mark]` / `switch ID KIND` / `keep ID` / `remove ID [--present]`                             | איפה הסגל והחניכים (`--mark`: set the Hive talk status if Present; `--present`: back to Present after the last talk)                                                                                                 |
| `madash duty releases list [--all]` / `ack ID`                                                                                                                                         | Releases card: the recent "שחררו" posts (`--all`: all of today's) and who answered them with an emoji; a manual ACK                                                                                                  |
| `madash duty roster show` / `set madrat\|deputy NAME` / `clear ROLE`                                                                                                                   | Roster chips in the board header (מדר"ת, בסטי/קדר"ת)                                                                                                                                                                 |
| `madash duty settings show` / `set [--deputy none\|bestie\|kadrat] [--ack-tracking\|--no-ack-tracking] [--grace N]`                                                                    | Day settings dialog                                                                                                                                                                                                  |
| `madash duty assign KEY [NAME...] [--always\|--reset]` / `duty staff`                                                                                                                  | Who does a task (today, or for good); today's tasks by staff member, like the PiP                                                                                                                                    |
| `madash duty bizur list` / `add TEXT [--event NAME] [--at HH:MM]` / `edit ID TEXT ...` / `cancel ID`                                                                                   | הודעות סוף ביזור card: messages sent with an event end's Mattermost posts                                                                                                                                            |
| `madash duty handover get` / `set TEXT` / `duty log [-d DATE]`                                                                                                                         | Handover card; the day log drawer                                                                                                                                                                                    |
| `madash board services\|toilet-queue\|open-helps\|all`                                                                                                                                 | System status board                                                                                                                                                                                                  |
| `madash db status` / `unlock` / `change-password`                                                                                                                                      | The DB password step of the login (prompted, never stored)                                                                                                                                                           |
| `madash hive students [--room R] [--status S] [--raw]` / `classes` / `avatar ID -o FILE`                                                                                               | Hive data behind the board                                                                                                                                                                                           |
| `madash hive status WHO [--set personal\|work\|present]`                                                                                                                               | A student's Hive status now, or set it to Personal/Work Talk                                                                                                                                                         |
| `madash event-alerts show` / `set [--channel URL] [--mattermost-token T] [--bluz-token T] [--enable\|--disable]` / `clear` / `reconfigure-bot [-u ADMIN]`                              | Event-end alerts dialog (the bell in the sidebar). Tokens also read `MADASH_MATTERMOST_TOKEN` / `MADASH_BLUZ_TOKEN`                                                                                                  |
| `madash timer now` / `watch [--pick N \| --at HH:MM \| --minutes N]`                                                                                                                   | Live timer (/timer): the Bluz events running now with the time left; a live countdown in the terminal to one of them, a time of day or N minutes                                                                     |
| `madash timer start --at HH:MM \| --minutes N [--print]`                                                                                                                               | Open /timer on a countdown to a time of day or of N minutes (the page's start buttons)                                                                                                                               |
| `madash open [dashboard\|day\|timer]`                                                                                                                                                  | Open a page in the browser                                                                                                                                                                                           |
| `madash health`                                                                                                                                                                        | Container liveness probe                                                                                                                                                                                             |
| `madash interactive`                                                                                                                                                                   | Menu over every command above                                                                                                                                                                                        |

Global flags work in any position: `--json`, `-q/--quiet`, `--url`, `--insecure`,
`--timeout`. Configuration resolves flags > `MADASH_URL` / `MADASH_TOKEN` /
`MADASH_INSECURE` (env or a cwd `.env`) > the config file `madash login` writes.

## Development

```bash
pip install -e ./cli
pytest cli/tests -q
```

The version lives in `madash/__init__.py` and is bumped together with the app by
`python -m sb90_deploy publish` (see `deploy/app.json` `release.manifests`).
