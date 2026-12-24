# Bluz CLI Reference

`bluz` is a Python/Typer CLI that talks to the same `/api/*` surface as the Bluz
web UI. This reference is self-sufficient — do not read `cli/bluz/*` or
`ui/src/api-*` source to use the tool; everything needed is below.

## Setup / auth

```bash
# Every Bluz instance serves its own matching CLI + this plugin (the AI
# assistant panel shows these exact lines with the real host/version):
pip install --trusted-host <host> "https://<host>/api/cli-dist/bluz-<version>-py3-none-any.whl"
bluz login --url https://<host>
bluz plugin install        # this plugin, as Claude Code plugin "bluz"

# From a Bluz checkout instead:
pip install ./cli          # once, from repo root

bluz login                 # opens the browser and stores its session; asks nothing without a terminal
bluz --json auth status    # app, url, authenticated, user, method, source, expires, detail; exit 3 if not signed in
bluz logout                # forgets the session, keeps the server's address
```

`bluz login [--url U] [--wait SECONDS]` works from an agent: see "Log in" in
[SKILL.md](SKILL.md). With no browser at all (CI, a server), set `BLUZ_URL` and
`BLUZ_TOKEN` (and `BLUZ_INSECURE`); a local `.env` is auto-loaded.

`BLUZ_TOKEN` may be a personal access token (`bluz_pat_…`, sent as `Authorization: Bearer`).
A `ReadOnly` token gets 403 on any non-GET call — ask the user for a `ReadWrite` one before writing.
Manage tokens with `bluz auth tokens list|create|revoke|current`.
Tokens cannot reach Hive: `hive …`, `rooms list` and the curriculum Excel export return 403 `HiveSessionRequiredError` — those need a `bluz login` session.

Config precedence (first wins): CLI flag > env var > config file (`bluz auth config` shows the file path, URL, masked token).

`bluz auth hive-status` reports whether the server can reach Hive — check it first when logins or Hive-backed data fail, before blaming the CLI.

## Global flags

- `--json` — emit machine-readable JSON instead of a Rich table. **Always use this for scripting/agent parsing.**
- `--quiet` / `-q` — suppress success/warning chatter (stderr); only data (stdout) and hard errors remain. Use for chaining.
- `--url`, `--token`, `--insecure/--secure` — override config for one call.
- `--version`

Global flags are accepted before _or_ after the subcommand — `bluz gantt curriculums list --json` and `bluz --json gantt curriculums list` both work.

## Output shape

- List commands return a JSON **array**. Every list command also accepts `--limit N` `--offset N` (client-side slicing — server has no pagination).
- Single-item commands (`get`, `create`, `update`) return a JSON **object**.
- Destructive commands (`delete`/`cancel`) print a `✓ ...` line to stdout on success (suppress with `--quiet`); exit code `0`.
- Exit codes: `0` worked, `1` error, `2` wrong usage, `3` not signed in, `4` not allowed, `5` not found, `6` server unreachable. With `--json` the error is one line on stderr: `{"error": {"code", "message", "name", "status", "details"}}`.
- An unconfirmed `delete`/`cancel` changes nothing and exits `2` — **pass `--yes`/`-y` for delete/cancel in scripts/agents**, once the user agreed.
- Parse with `jq` (`bluz --json iterations list | jq -r '.[].id'`) or PowerShell `ConvertFrom-Json`.

## Command groups

### `bluz iterations` — bi-annual course runs

```bash
bluz iterations list [--limit N --offset N]
bluz iterations current                       # active/writable iteration
bluz iterations get <id>                      # e.g. 2026a
bluz iterations settings <id>                 # that iteration's schedule, mealTimes, prayerTimes
bluz iterations register <id> --label "..." [--db-name --hive-url --start-date --end-date --gantt-curriculum-id]
bluz iterations patch <id> [--label --hive-url --end-date --gantt-curriculum-id --current/--not-current]
bluz iterations set-current <id>
bluz iterations sync-hive <id>                # re-snapshot Hive module/subject/room names
bluz iterations delete <id> --yes
```

Calendar reads/writes target the current iteration unless `--iteration/--it <id>` is passed (`bluz events`, `bluz calendar drafts`, `bluz calendar snapshots`, `bluz calendar export-ics`). Writes to a past iteration are rejected server-side.

### `bluz rooms` — custom + Hive-backed

```bash
bluz rooms list [--limit N --offset N]
bluz rooms get <id>                           # client-side filter, no server per-id route
bluz rooms create --name "..." [--description --id]
bluz rooms update <id> [--name --description]
bluz rooms delete <id> --yes
bluz rooms set-info <id> --source 0|1 --info '{"workstationCount":20,"lectureSeatCount":40,"lectureComfortable":true,"peAyin":false}'
```

Room source enum: `0` = Custom, `1` = Hive.

### `bluz courses`

```bash
bluz courses list [--limit N --offset N]
bluz courses get <id>
bluz courses create --name "..." [--color "#2196f3" --parent-id --instructor-ids '[123,456]' --id]
bluz courses update <id> [--name --color --parent-id --instructor-ids]
bluz courses delete <id> --yes
```

### `bluz reservations` — room bookings

```bash
bluz reservations list [--room-id --room-source 0|1 --from ISO --to ISO --limit N --offset N]
bluz reservations get <_id>                   # note: field is _id not id
bluz reservations create --room-id X --room-source 0|1 --start ISO --end ISO --reserver-type instructor|outsider --reserver-id X [--note]
bluz reservations cancel <_id> --yes
```

### `bluz outsiders` — external visitors

```bash
bluz outsiders list [--limit N --offset N]
bluz outsiders get <id>
bluz outsiders create --name "..." [--phone "..." --personal-number --id-number --release-date ISO --released/--not-released --comment --id]
bluz outsiders update <id> [--name --phone --personal-number --id-number --release-date --comment]
bluz outsiders delete <id> --yes
```

### `bluz events` — calendar events (not Gantt events — see below)

```bash
bluz events list --start ISO --end ISO [--iteration ID --limit N --offset N]
bluz events get <id1,id2,...> [--iteration ID]
bluz events create --data '{...}'
bluz events update --data '{"id":"...", ...}'    # must include id in payload
bluz events delete <id> --yes
bluz events compare --start ISO --end ISO [--it-a ID --it-b ID]
```

### `bluz settings`

```bash
bluz settings list                  # static known keys only (no server enumeration route)
bluz settings get <name>
bluz settings set <name> --value '<json>'
bluz settings export [--only staffing] [-o settings.json] [--it ID]   # every setting, or the named keys
bluz settings import settings.json [--only staffing] [--it ID]        # replaces the settings in the file, all or nothing
bluz settings get-schedule          # shortcut for key "schedule" (the calendar's visible hours)
bluz settings set-schedule --value '<json>'
```

### `bluz templates` — schedule week templates (#997)

Day-start, meal and prayer times live in week templates, not in settings. A
template's placed events pin their gantt events (matched by name + course name)
to a weekday and time when a week is cut; the planner fills in around them, or
parks the rest with `--park-non-template`. A daily-recurring event placed once
is pinned at that time on every day the template does not place it itself.

```bash
bluz templates list                               # default first
bluz templates get <id>                           # the template and its events
bluz templates create "<name>" [--copy-times-from <id>]   # seeded with recurring events, parked
bluz templates set-times <id> [--name N] [--day-start HH:mm] [--weekend-home-start HH:mm]     [--breakfast HH:mm] [--lunch HH:mm] [--dinner HH:mm] [--shacharit HH:mm] [--mincha HH:mm] [--arvit HH:mm]     [--apply]                                     # --apply re-plans weeks already cut with it (hand edits kept)
bluz templates set-default <id>
bluz templates delete <id> --yes                  # not the default
```

### `bluz personal` — per-user settings

```bash
bluz personal get
bluz personal set [--groups a,b --instructors a,b --favorite-outsiders a,b]
bluz personal set [--google-enabled|--no-google-enabled] [--google-all-events|--no-google-all-events]
bluz personal set --data '<full json>'      # bypasses the merge, writes verbatim
```

The endpoint replaces the whole document; field flags are merged onto the current value first, `--data` is not.

### `bluz calendar` — shared drafts, snapshots, ICS export

```bash
bluz calendar drafts list [--iteration ID]
bluz calendar drafts get <id>
bluz calendar drafts create --label "..." (--events '<json array>' | --events-file f.json)
bluz calendar drafts update <id> [--label "..."] (--events ... | --events-file ...)
bluz calendar drafts delete <id> --yes

bluz calendar snapshots list [--iteration ID]
bluz calendar snapshots get <id>
bluz calendar snapshots create --label "..." (--events ... | --events-file ...)
bluz calendar snapshots restore <id> --yes     # archives live events in the snapshot's range
bluz calendar snapshots delete <id> --yes

bluz calendar export-ics --start ISO --end ISO [--output f.ics]   # max 366-day range
bluz calendar validate-alignment (--start ISO --end ISO | --draft <id> | --events-file f.json)
    # R-50/R-51 shuffle alignment; --json lists violations; exit 1 when any
```

Drafts and snapshots both take a full events array — build it from `bluz --json events list ...`. Writes to a non-current iteration are rejected server-side.

### `bluz colors` — custom event colors

```bash
bluz colors list
bluz colors get <id>
bluz colors create --name "..." --hex "#3f51b5" [--id <uuid>]   # id is minted if omitted
bluz colors update <id> [--name --hex]                           # unset fields carry over
bluz colors delete <id> --yes
```

### `bluz shabbat <date>` — Shabbat times for a week

```bash
bluz --json shabbat 2026-10-14   # any date in the Sunday-to-Saturday week
```

Returns `candleLighting`, `havdalah`, `fridayLastEventEnd` (−2h) and `saturdayFirstEventStart` (+30m), Israel local `HH:mm`, Beer Sheva. Resolved server-side.

### `bluz prayers <date>` — daily prayer windows for a week

```bash
bluz --json prayers 2026-10-14 [--it <iteration>]   # any date in the week
```

One row per day and prayer: `date`, `prayer` (shacharit/mincha/arvit), `start`, `end` (`HH:mm`, `"24:00"` past midnight), `reasons` (what lengthens it, e.g. ראש חודש). Uses the week template's prayer times. A schedule tint, not events. Resolved server-side.

### `bluz madrat [date]` — who is מדר"ת

```bash
bluz --json madrat 2026-12-10                  # everyone on duty that day, in order; today when omitted
bluz --json madrat 2026-12-10 --time 17:30     # only whoever is on duty then
```

Rows: `personId`, `name` (null when Hive is down), `start`, `end` (`HH:mm`, `"24:00"` = end of day), Israel local. Read from the lunch and dinner breaks' instructors, and Friday's breakfast; Thursday switches at the staffing settings' handover. Empty = nobody recorded. `--it <iteration>` works too.

### `bluz hive` — read-only Hive LMS reference data

```bash
bluz hive users | students | classes | subjects | modules | rooms
bluz hive lessons [--module-id X --program-ids a,b]
```

These proxy Bluz's `/api/hive/*` routes. Read-only — never try to write to Hive through them.

### `bluz integrations google` — Google Calendar

```bash
bluz integrations google status          # configured (server-side) + connected (this user)
bluz integrations google connect --code <gis-authorization-code>
bluz integrations google sync            # two-way, 90-day window
bluz integrations google disconnect --yes
```

`connect` needs the authorization code from the browser-side Google Identity Services popup — there is no terminal-only OAuth flow. On deployments without Google credentials, `status` reports `configured: false` and everything else fails by design (Bluz must work fully offline).

### `bluz gantt` — curriculum/scheduling engine tree

Hierarchy: `curriculums` → `syllabuses` → `modules` → `events` (Gantt events, distinct from calendar events above). `weeks` → `days` are a parallel calendar structure under `curriculums`.

Every entity (`curriculums`, `syllabuses`, `modules`, `events`, `days`, `weeks`) shares:

```bash
bluz gantt <entity> list [--with-parents --limit N --offset N]   # → array of {id, title}; --with-parents adds the parent id
bluz gantt <entity> get <id>                          # full item incl. sub-tree
bluz gantt <entity> get-many <id1,id2,...>             # → array of full items
bluz gantt <entity> create --data '<json>'
bluz gantt <entity> update <id> --data '<json patch>'
bluz gantt <entity> delete <id> --yes
```

`syllabuses`, `modules`, `events`, `days`, `weeks` (not `curriculums`) additionally have:

```bash
bluz gantt <entity> link <id> <new-parent-id>
bluz gantt <entity> unlink <id> <old-parent-id>
```

`modules`, `events` additionally have:

```bash
bluz gantt <entity> get-time <id> <container-id>
bluz gantt <entity> set-time <id> <container-id> <duration>
```

`syllabuses` additionally: `bluz gantt syllabuses reorder-modules <syllabus-id> <mod1,mod2,...>`
`modules` additionally: `bluz gantt modules reorder-events <module-id> <ev1,ev2,...>`

**Create payload field names** (pass via `--data '<json>'`; `id`/`title` are server-generated, don't send them):

- **curriculums**: `{"title": str, "description": str, "startDate": iso|null, "isDraft": bool, "isArchived": bool}`
- **syllabuses**: `{"curriculumId": str, "title": str, "hiveIds": [int], "shuffles": [str]?}`
- **modules**: `{"syllabusId": str, "title": str, "description": str, "hiveIds": [int], "shuffles": [str]?}`
- **weeks**: `{"curriculumId": str, "comment": str?, "weekendDuty": bool}` — `title`/`number` are server-generated; creating a week auto-creates its 7 days.
- **days**: `{"weekId": str, "dayIndex": int, "totalWorkingMinutes": int, "comment": str?}`
- **events** (Gantt events under a module): `{"moduleId": str, "title": str, "type": ..., "minimumDuration": int, "allocatedDuration": int, "orchestratorId": int|null, "recommendedLecturerIds": [str], "systemRequirements": [str], "roomRequirement": {...}, "recurrence": {...}}` — `roomRequirement`/`recurrence`/`type` are nested/enum shapes not worth memorizing: **run `bluz gantt events get <existing-id> --json` first and copy/adapt its shape** rather than guessing.

Curriculum-specific extras (only under `curriculums`):

```bash
bluz gantt curriculums export <id> [--output file.json]
bluz gantt curriculums export-excel <id> --output file.xlsx
bluz gantt curriculums import <exported-file.json>
bluz gantt curriculums constraints <id> [--syllabus-id --module-id]
bluz gantt curriculums mappings <id>
bluz gantt curriculums duplicate <id> [--overrides '<json>']
bluz gantt curriculums execution <id>          # תכנון מול ביצוע (plan vs. cut actuals)
bluz gantt curriculums recurrence-exceptions <id>
```

**The cut pipeline** — turns a published, iteration-linked curriculum into real schedule events:

```bash
bluz gantt curriculums cut-preview <id> [--template <id>] [--park-non-template]   # dry run: dated occurrences, no gating, no writes
bluz gantt curriculums cut <id> [--force] [--template <id>] [--week <weekId>] [--park-non-template] --yes   # default week template when omitted
bluz gantt curriculums reload <id> [--week <weekId>] [--template <id>] [--placement auto|park] [--override e1,e2] [--combine e2] [--dry-run] --yes   # update an already-cut schedule
bluz gantt curriculums cut-status <id>         # does the linked iteration hold live cut events?
bluz gantt curriculums pull-back <id> --yes    # soft-delete every event the cut generated
```

Cut gating failures are coded and write nothing: `draft`, `no-iteration`, `already-cut` (HTTP 409) and `invalid-plan` (HTTP 400). Always `cut-preview` before `cut`.
`--park-non-template` places only what the week template places and parks the rest in the unassigned box (default: auto-place around the template). `reload` keeps each week's own template and parked state unless `--template` / `--placement` say otherwise; hand-edited events come back as `diff.conflicts` and are only overwritten via `--override`. Instructor differences and moves within the same Sunday–Saturday week (same weekly minutes) are never conflicts: the schedule keeps them silently (`diff.keptAsIs` counts them). A conflict with `pieces` was split or copied in the schedule (every piece keeps the gantt link): `--override` writes its non-time fields to every piece, `--combine <any piece id>` merges the pieces back into the gantt version. Week ids come from `cut-plan`'s `weeks`. `execution` on a not-yet-cut curriculum answers `{"events": {}}` with a 200 — that is not an error.

**Recurring gantt events** (only under `events`):

```bash
bluz gantt events duplicate <id> --module-id <m>            # copy gets the next indexed title
bluz gantt events except-occurrence <id> --curriculum-id <c> --day-id <d>   # drop one occurrence
bluz gantt events materialize <id> --curriculum-id <c> --module-id <m> --day-id <d>
```

`materialize` splits one occurrence into a standalone event _and_ excepts the source from that day — use it when a single occurrence needs to differ; use `except-occurrence` when it should simply not happen.

## Scheduling guardrails — meal breaks are fixed points

Meal breaks are not ordinary events. Their times come from the `mealTimes`
setting and the rest of the day is built around them, so moving one silently
invalidates everything the humans already agreed on.

**Never move, resize, delete, unmap or re-map a meal break unless the user asks
for that break by name in the current request.** "Fit the schedule", "make room
for X", "rebalance the day" and the like are _not_ permission — reflow the other
events around the break, and if the day genuinely cannot fit, say so and stop
rather than reclaiming the break's minutes.

How to recognise them:

- Calendar events (`bluz events`): `type` is `"הפסקה"` (`EventType.BREAK`).
- Gantt events (`bluz gantt events`): they live under the auto-seeded syllabus
  titled `"הפסקות"`; the three seeded titles are `"ארוחת בוקר"` (breakfast),
  `"הפסקת צהריים"` (lunch) and `"ארוחת ערב"` (dinner).
- Their intended times live in `bluz settings get mealTimes`
  (`breakfastTime` / `lunchTime` / `dinnerTime`, `"HH:mm"`).

Lunch and dinner are the ones users care about most — they are long enough that
a scheduler is tempted to raid them. Don't.

To change a break time deliberately, change the setting (`bluz settings set
mealTimes --value '{...}'`) rather than dragging the individual events, so every
day stays consistent.

## `bluz open` — a page in the browser

```bash
bluz open [schedule|gantt|rules|student-view] [--print]   # --print: only the URL
```

## `bluz plugin` — this Claude Code plugin

```bash
bluz plugin install        # download from the instance, register + install via `claude plugin`
bluz plugin uninstall      # remove it again
```

## Known server bugs (not CLI bugs — don't waste time debugging the CLI for these)

None currently open. The two that used to live here — [#309](https://github.com/Ramot-systems-inc/Bluz/issues/309) (`weeks`/`days` list 500) and [#310](https://github.com/Ramot-systems-inc/Bluz/issues/310) (no parent id on gantt list/get) — are both fixed and closed. `weeks`/`days` now label by `number`/`dayIndex`, and parent ids are available via `bluz gantt <entity> list --with-parents`.

If a command fails in a way that looks server-side, check the repo's open issues before assuming a CLI bug.

## Quick recipes

```bash
# Find a room id by name
bluz rooms list --json | jq -r '.[] | select(.name=="חדר 101") | .id'

# Inspect a full curriculum tree (syllabuses → modules → events, weeks → days) in one call
bluz gantt curriculums get <id> --json

# Which syllabus is each module under?
bluz gantt modules list --with-parents --json | jq -r '.[] | "\(.id) \(.syllabusId)"'

# Snapshot the current week before a risky bulk edit, then restore it
bluz --json events list --start 2026-01-05T00:00:00Z --end 2026-01-12T00:00:00Z > week.json
bluz calendar snapshots create --label "pre-edit" --events-file week.json
bluz calendar snapshots restore <snapshot-id> --yes

# Dry-run a cut, then commit it
bluz gantt curriculums cut-preview <id> --json | jq '.[] | .startDate'
bluz gantt curriculums cut <id> --yes
```
