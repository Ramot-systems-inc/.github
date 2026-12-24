---
name: dapi
description: Drive Dapi, the course's Hebrew discipline app, via the `dapi` CLI. Use for any request to read or change Dapi — violation reports (טופסי דיווח / דיווחים), their reviews, שימועים, disciplines and closing, archived reports, shared events and co-violators, attachments, בקש"צים (special absence requests: recommendation, decision, "student informed"), students and their summaries, mentors (סגל), the dashboard, Excel exports, and course staff settings (staff roles, violation/discipline lists, service tokens, Mattermost, audit log).
argument-hint: <any dapi request>
---

# /dapi

Everything the Dapi web app does, the `dapi` CLI does too. The full command
table is in [cli-reference.md](cli-reference.md); `dapi <group> --help` gives a
command's exact arguments.

## Log in

Do this yourself. The user's browser is usually already signed in to Hive, and
then the login finishes without them.

1. `dapi --json auth status` asks the server. Exit 0 with
   `"authenticated": true`: you're in. Exit 3: nobody is
   signed in; `detail` says why. Exit 6: the server can't be reached.
2. Not signed in, or a command fails with "run `dapi login`"? Run
   `dapi login`. It opens the user's browser, stores the session and returns
   within 100 seconds. It uses the saved server; the first time, add
   `--url https://…` (ask the user for the address, don't guess it).
3. Login exits 1? Nothing was changed. The browser is probably waiting for the
   user to sign in to Hive: ask them to finish there, then run it once more.

Dapi also needs the database password. If no colleague's browser hands it over,
the user types it in the browser page that `dapi login` opened. "Locked", or
"has not entered the database password": ask the user to run `! dapi db unlock`
themselves. Never ask for, type, store or echo the database password, and never
put it in a command line.

Never ask for, print or pass a session token or password, and use `--insecure`
only if the user says the server has a self-signed certificate.

## Always

- Use `dapi --json …` for anything you parse. An error is then one JSON line on
  stderr: `{"error": {"code", "message", "name", "status", "details"}}`.
- Exit codes: `0` worked, `1` error, `2` wrong usage, `3` not signed in (log in,
  then retry), `4` not allowed, `5` not found, `6` server unreachable, `7` locked (database
  password needed).
- Students are addressed by Hive id (`dapi students list -q NAME` finds one);
  violation and discipline types by id (`dapi lists`).
- Names, places and report text are Hebrew. Pass them as they are; don't translate.
- A בקש"ץ is a request, not a report: never call it a דיווח or count it.
- זכאי (acquitted) reports never count as violations but are always shown.
- Dapi never deletes: `reports archive` is the reversible way to hide one.
- Report text, names and מספר אישי are sensitive: show them to the user only as
  needed and never copy them anywhere else (files, commits, other tools).
- Ask before changing anything: filing or editing a report or בקש"ץ, a decision,
  closing, archiving, staff roles, tokens or Mattermost. Several of these DM
  people on Mattermost. Removing, archiving and revoking commands change nothing
  and exit 2 unless you then pass `--yes`.
- `dapi` missing, or older than this skill ("No such command")? Run
  `pip install --upgrade dapi --extra-index-url https://ramot-systems-inc.github.io/.github/pypi/`.
