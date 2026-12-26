# peekaboo plugin

Claude Code plugin: teaches an agent to drive the `peekaboo` CLI and auto-installs
it if missing — **no source checkout required**. The app repo may be private;
this plugin lives in the public `Ramot-systems-inc/.github` repo and
installs the CLI from the org's public pip index instead.

## Quick Start

```
/plugin marketplace add Ramot-systems-inc/.github
/plugin install peekaboo@ramot-systems-marketplace
```

(`ramot-systems-marketplace` is the marketplace name from the repo-root
`.claude-plugin/marketplace.json` — not the plugin name.)

On the next session start, the plugin checks whether `peekaboo` is on PATH and
installs it from `https://ramot-systems-inc.github.io/.github/pypi/` (as an extra
index — the CLI's dependencies come from PyPI)
if it isn't — no auth, no clone.

## What it does

- Ships the `peekaboo` skill (`skills/peekaboo/SKILL.md` and
  `cli-reference.md`): how to sign in by itself, the rules, every command.
- Runs a `SessionStart` hook (`hooks/ensure-peekaboo.js`) that silently
  `pip install`s `peekaboo` from the org pip index if `peekaboo --version` fails.
  Never blocks session start on error.

## Source of truth

Everything except this README is a copy of peek-a-boo's `cli/peekaboo/claude_plugin/`
(plus the CLI's README, as `cli-reference.md`). Edit it there, then run
`python scripts/sync_plugins.py` with the app repos cloned next to this one;
don't edit the copy. `peekaboo plugin install` installs the same plugin from the CLI
itself, as `peekaboo@peekaboo`.

## How the CLI gets published here

peek-a-boo's `.github/workflows/release.yml` `publish-cli-index` job runs
on every `v*` tag: builds `cli/dist/*`, copies it into this repo's
`pypi/peekaboo/`, regenerates the PEP 503 index via `pypi/generate_index.py`,
and pushes. Same mechanism pyhive uses for `pyhivelms`. The package appears in the index from
the app's first release tag after the CLI landed.

## Uninstall

```
/plugin uninstall peekaboo@ramot-systems-marketplace
```
