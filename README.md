# Ramot Systems Inc. — shared CI

Composite actions shared by the org's CI, plus the pip index (`pypi/`), docs site and Claude Code plugin marketplace
served over GitHub Pages at <https://ramot-systems-inc.github.io/.github/>. Org conventions are in [CLAUDE.md](CLAUDE.md).

## Actions

Reference them as `Ramot-systems-inc/.github/actions/<name>@main`.

| Action | What it does |
| --- | --- |
| `shared-hive-acquire` / `shared-hive-release` | Lock and reset the runner host's persistent Hive for one job. Release with `if: always()`. |
| `setup-hive` / `teardown-hive` | Boot a throwaway Hive stack on the current runner (not on `shared-hive` hosts), then tear it down. Key inputs: `hive-token`, `image-source` (`build` \| `registry`), `extra-hosts`. |
| `teardown-test-stack` | Remove every compose project whose containers start with `prefix`. Never fails the job. |
| `setup-playwright` | Node setup + `npm ci` + Playwright browsers. |
| `craft-release` | Build an app's online/offline release bundles (and delta packages) with `sb90-deploy`. |
| `ci-lock` / `ci-unlock` | Cross-repo mutex on a `ci-locks` branch. Needs a `CI_LOCK_TOKEN` secret, otherwise a no-op. |

### Shared-Hive e2e job

```yaml
jobs:
  e2e:
    runs-on: [self-hosted, ramot-runner, shared-hive]
    timeout-minutes: 40
    permissions:
      contents: read
      actions: write
    steps:
      - uses: actions/checkout@v7
      # Build and install first; the lock's budget starts at acquire.
      - uses: Ramot-systems-inc/.github/actions/shared-hive-acquire@main
      # ... run tests against https://hive.org ...
      - if: always()
        uses: Ramot-systems-inc/.github/actions/shared-hive-release@main
```

## Hive images

pyhive's **Publish Hive Images** workflow builds Hive once and pushes `ghcr.io/ramot-systems-inc/hive/<service>:<sha>`
(plus a branch tag). Use them with `setup-hive`'s `image-source: registry`. The packages are private: grant each
consumer repo read access under the package settings → Manage Actions access.

## Versioning

Consumers reference `@main`. Tag `v1`, `v2`, … if a breaking change is ever needed.
