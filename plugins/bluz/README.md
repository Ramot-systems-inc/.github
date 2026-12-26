# bluz plugin

Claude Code plugin: teaches an agent to drive the `bluz` CLI and auto-installs
it if missing — **no Bluz source checkout required**. `bluz` (Bluz's app repo)
is private; this plugin lives in the public `Ramot-systems-inc/.github` repo and
installs the CLI from the org's public pip index instead.

## Quick Start

```
/plugin marketplace add Ramot-systems-inc/.github
/plugin install bluz@ramot-systems-marketplace
```

(`ramot-systems-marketplace` is the marketplace name from the repo-root
`.claude-plugin/marketplace.json` — not the plugin name.)

On the next session start, the plugin checks whether `bluz` is on PATH and
installs it from `https://ramot-systems-inc.github.io/.github/pypi/`
if it isn't — no auth, no Bluz clone.

## What it does

- Ships the `/bluz` skill (`skills/bluz/`): `SKILL.md` routes between
  week building (`week-builder.md` + `RULES.md`, the formal week-building
  rules) and CLI use (`cli-reference.md` — every command, payload shapes,
  known server bugs).
- Runs a `SessionStart` hook (`hooks/ensure-bluz.js`) that silently
  `pip install`s `bluz` if `bluz --version` fails — from the Bluz instance in
  `instance.json` or `$BLUZ_URL` when set, else the org pip index. Never
  blocks session start on error.

## Source of truth

Everything except this README is a copy of Bluz's `plugin/bluz/` (Bluz#978).
Edit it there, then run `python scripts/sync_plugins.py` with Bluz cloned next to
this repo; don't edit the copy. Every Bluz instance
also serves the same plugin at `/api/cli-dist` (`bluz plugin install`
installs it as `bluz@bluz`).

## Migrating from `bluz-cli`

The old `bluz-cli` plugin is gone from this marketplace. If you still have
it, remove it, then install `bluz` as above:

```
/plugin uninstall bluz-cli@ramot-systems-marketplace
```

## How the CLI gets published here

Bluz's `.github/workflows/release-pipeline.yml` `publish-cli-index` job runs
on every `v*` tag: builds `cli/dist/*`, copies it into this repo's
`pypi/bluz/`, regenerates the PEP 503 index via `pypi/generate_index.py`,
and pushes. Same mechanism pyhive uses for `pyhivelms`.

## Uninstall

```
/plugin uninstall bluz@ramot-systems-marketplace
```
