# cli-kit

The code that `bluz`, `madash`, `peekaboo` and `dapi` share: login, configuration,
errors and exit codes, JSON and table output, `--yes`, `--limit`/`--offset`, the
interactive menu and the Claude Code plugin commands. `pyhive` follows the same
conventions with its own code, because it has more ways to sign in.

`kit/` is the only copy to edit. Each CLI carries it as its `_kit` package, and says
what is its own (name, plugin, environment prefix) in `_app.py` beside it.

## Changing it

1. Edit `kit/`, and `tests/` when the behaviour changes.
2. `python scripts/sync_cli_kit.py` copies both into the checkouts beside this one
   (`--repos DIR` for another folder). `--check` only reports.
3. Run `pytest cli/tests` in each app, and open a pull request in each.

A CLI's `test_kit_conventions.py` fails when its `_kit` was edited in place
(`_kit/SHA256SUMS`).

## Why it is copied, not installed

- `bluz` installs one wheel straight from a server, on networks with no package index.
  A dependency would have to be served beside it.
- The CLIs install with `--extra-index-url`. A private package name there can be
  claimed on PyPI by anyone.
- An app's release then holds exactly the code its CI tested.

This repository is public: no internal hostnames or secrets here.
