---
name: bluz
description: Drive the Bluz scheduling/curriculum app via the `bluz` CLI, and build a week's schedule ("/bluz Build the schedule for week 5"). Use for any request to read/write Bluz data — rooms, courses, outsiders, reservations, iterations, calendar events, drafts/snapshots, gantt curriculum tree, the cut pipeline, settings, colors, Hive reference data, Google Calendar — or to organize a week (shuffle alignment, rooms, splits, Sunday arrival, Friday exit, weekendDuty/Shabbat, משוב יומי). Replaces the deprecated `bluz-cli` skill.
argument-hint: Build the schedule for week <N> | <any Bluz request>
---

# /bluz

One entry point for everything Bluz. Pick the task, read only its files.

| Request                                                          | Read                                                                      |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Build / organize / fix a week ("Build the schedule for week 5")  | [week-builder.md](week-builder.md) then [RULES.md](RULES.md) — both fully |
| Anything else: read or write Bluz data, the cut, settings, Gantt | [cli-reference.md](cli-reference.md)                                      |

Week building also uses `cli-reference.md` for exact command syntax.

## Log in

Do this yourself. The user's browser is usually already signed in to Hive, and
then the login finishes without them.

1. `bluz --json auth status` asks the server. Exit 0 with
   `"authenticated": true`: you're in. Exit 3: nobody is
   signed in; `detail` says why. Exit 6: the server can't be reached.
2. Not signed in, or a command fails with "run `bluz login`"? Run
   `bluz login`. It opens the user's browser, stores the session and returns
   within 100 seconds. It uses the saved server; the first time, add
   `--url https://…` (ask the user for the address, don't guess it).
3. Login exits 1? Nothing was changed. The browser is probably waiting for the
   user to sign in to Hive: ask them to finish there, then run it once more.

Never ask for, print or pass a session token or password, and use `--insecure`
only if the user says the server has a self-signed certificate.

## Always

- Use `bluz --json …` for anything you parse. An error is then one JSON line on
  stderr: `{"error": {"code", "message", "name", "status", "details"}}`.
- Exit codes: `0` worked, `1` error, `2` wrong usage, `3` not signed in (log in,
  then retry), `4` not allowed, `5` not found, `6` server unreachable.
- Deleting, cancelling, resetting or revoking asks first. With `--json` or no
  terminal it changes nothing and exits 2 unless you pass `--yes`. Pass it only
  once the user agreed.
- Meal breaks are fixed. Never move them unless the user names the break.
- Snapshot before bulk writes (see `cli-reference.md` → Quick recipes).
- `bluz` missing, or older than this skill ("No such command")? Run
  the install lines in `cli-reference.md` → Setup.
