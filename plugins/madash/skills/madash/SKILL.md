---
name: madash
description: Drive madash, the school's Hebrew duty dashboard, via the `madash` CLI. Use for any request to read or change madash — the duty day board (מחברת מדר"ת — tasks and who does them, the מדר"ת/deputy roster, lessons ACK/FIN, absences, appointments, handover, day log, ביזור messages), call-to-Hadas (קריאה לחד"ס), the madrat message, the live timer, event-end alerts, system status, Hive students and staff.
argument-hint: <any madash request>
---

# /madash

Everything the madash web app does, the `madash` CLI does too. The full command
table is in [cli-reference.md](cli-reference.md); `madash <group> --help` gives a
command's exact arguments.

## Log in

Do this yourself. The user's browser is usually already signed in to Hive, and
then the login finishes without them.

1. `madash --json auth status` asks the server. Exit 0 with
   `"authenticated": true`: you're in. Exit 3: nobody is
   signed in; `detail` says why. Exit 6: the server can't be reached.
2. Not signed in, or a command fails with "run `madash login`"? Run
   `madash login`. It opens the user's browser, stores the session and returns
   within 100 seconds. It uses the saved server; the first time, add
   `--url https://…` (ask the user for the address, don't guess it).
3. Login exits 1? Nothing was changed. The browser is probably waiting for the
   user to sign in to Hive: ask them to finish there, then run it once more.

Never ask for, print or pass a session token or password, and use `--insecure`
only if the user says the server has a self-signed certificate.

## Always

- Use `madash --json …` for anything you parse. An error is then one JSON line on
  stderr: `{"error": {"code", "message", "name", "status", "details"}}`.
- Exit codes: `0` worked, `1` error, `2` wrong usage, `3` not signed in (log in,
  then retry), `4` not allowed, `5` not found, `6` server unreachable, `7` locked (database
  password needed).
- The duty board's data is in an encrypted store. "Locked" means no staff member
  has given the database password since the server restarted: ask the user to run
  `! madash db unlock` themselves, or to log in to the web app, then retry. Never
  ask for, type or store that password.
- Task keys look like `12@10:00` (`madash duty tasks` lists them); `done`, `skip`
  and `assign` take them.
- Names, rooms and messages are Hebrew. Pass them as they are; don't translate.
- Ask before deleting or cancelling anything, or before a change that posts to
  Mattermost (call-to-Hadas tweets, ביזור messages). Deleting commands change
  nothing and exit 2 unless you then pass `--yes`.
- `madash` missing, or older than this skill ("No such command")? Run
  `pip install --upgrade madash --extra-index-url https://ramot-systems-inc.github.io/.github/pypi/`.
