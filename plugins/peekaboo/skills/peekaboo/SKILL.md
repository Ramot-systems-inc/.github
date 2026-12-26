---
name: peekaboo
description: Drive Peek-a-boo, the student-monitoring app, via the `peekaboo` CLI. Use for any request to read or change Peek-a-boo — the student roster and mentees, classes, a student's VNC screen or native-viewer details, TightVNC install commands, recorded screens (a frame, the last 15 seconds as a video), tweeting to the staff channel with a screenshot or recording, server settings.
argument-hint: <any peekaboo request>
---

# /peekaboo

Everything the Peek-a-boo web app does, the `peekaboo` CLI does too. The full
command table is in [cli-reference.md](cli-reference.md); `peekaboo <group> --help`
gives a command's exact arguments.

## Log in

Do this yourself. The user's browser is usually already signed in to Hive, and
then the login finishes without them.

1. `peekaboo --json auth status` asks the server. Exit 0 with
   `"authenticated": true`: you're in. Exit 3: nobody is
   signed in; `detail` says why. Exit 6: the server can't be reached.
2. Not signed in, or a command fails with "run `peekaboo login`"? Run
   `peekaboo login`. It opens the user's browser, stores the session and returns
   within 100 seconds. It uses the saved server; the first time, add
   `--url https://…` (ask the user for the address, don't guess it).
3. Login exits 1? Nothing was changed. The browser is probably waiting for the
   user to sign in to Hive: ask them to finish there, then run it once more.

Never ask for, print or pass a session token or password, and use `--insecure`
only if the user says the server has a self-signed certificate.

## Always

- Use `peekaboo --json …` for anything you parse. An error is then one JSON line on
  stderr: `{"error": {"code", "message", "name", "status", "details"}}`.
- Exit codes: `0` worked, `1` error, `2` wrong usage, `3` not signed in (log in,
  then retry), `4` not allowed, `5` not found, `6` server unreachable. Tables show a few columns only.
- Screens are named by hostname; `--student` takes a Hive username or id instead.
- Add `--print` to `open` and `vnc open` to get the URL instead of a browser tab.
- Screens, recordings and VNC passwords are sensitive: save or show one only when
  the user asked for it, and never copy it anywhere else. Secrets are masked
  unless you pass `--reveal`.
- Ask before tweeting, or changing or resetting settings. `settings reset`
  changes nothing and exits 2 unless you then pass `--yes`.
- `settings reconfigure-bot` asks for a Mattermost admin's credentials: the user
  runs it themselves, with `! peekaboo settings reconfigure-bot`.
- The tweet channel is set by its URL as copied from the browser
  (`peekaboo settings set TWEET_CHANNEL_URL=…`), never by channel id.
- `students list --mine` fails under login bypass; use `--mentor USERNAME` there.
- `peekaboo` missing, or older than this skill ("No such command")? Run
  `pip install --upgrade peekaboo --extra-index-url https://ramot-systems-inc.github.io/.github/pypi/`.

## Recipes

```bash
peekaboo --json students list --status Toilet | jq -r '.[].hostname'
peekaboo --json students list --mine | jq -r '.[] | "\(.studentUsername)\t\(.currentExerciseName)"'
peekaboo screens recording alice --student -o alice.mp4
```
