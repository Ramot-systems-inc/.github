# Ramot Systems Inc. — shared CI

Composite actions shared by the org's CI, plus the pip index (`pypi/`), docs site and Claude Code plugin marketplace
served over GitHub Pages at <https://ramot-systems-inc.github.io/.github/>.

## Actions

Reference them as `Ramot-systems-inc/.github/actions/<name>@main`, except the Hive actions, which are used at a tag
naming the Hive they run (see [Hive versions](#hive-versions)).

| Action | What it does |
| --- | --- |
| `shared-hive-acquire` / `shared-hive-release` | Lock and reset the runner host's persistent Hive for one job. Release with `if: always()`. |
| `setup-hive` / `teardown-hive` | Boot a throwaway Hive stack on the current runner (not on `shared-hive` hosts), then tear it down. Key inputs: `hive-token`, `image-source` (`build` \| `registry`), `extra-hosts`. |
| `mock-hive` / `mock-hive-stop` | A job's own throwaway Hive 8 in mock mode (see [Mock Hive](#mock-hive)). Stop with `if: always()`. |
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
      - uses: Ramot-systems-inc/.github/actions/shared-hive-acquire@v8
      # ... run tests against https://hive.org ...
      - if: always()
        uses: Ramot-systems-inc/.github/actions/shared-hive-release@v8
```

## Hive versions

- `@v8`: Hive 8.0.6 and later, from `Ramot-systems-inc/Hive`. `main` behaves the same. Move the tag when the actions
  change.
- `@v7`: Hive 7.2.0-7.5.0. Frozen. The tag differs from `v8` only in the `hive-version` default.

Use the same tag for acquire and release. The stacks are `stacks/v7` and `stacks/v8` in `Ramot-systems-inc/hive-specs`.
The shared Hive keeps one instance per major and runs one at a time; a job asking for the other swaps them first.

## Mock Hive

`mock-hive` gives a job its own Hive in mock mode: real API and SSO, in-memory database, `admin`/`api` with password
`Password1`, and `/api/core/__mock/` endpoints to reset, seed (`fixtures: school`), inject faults and register SSO
apps. It serves `https://127.0.0.9` by default (concurrent mocks need different `address` inputs) and takes no lock,
so it runs beside the shared Hive. Mock mode is newer than the v8.0.6 tag; Hive 7 has none.

## Hive images

hive-specs' **Publish Hive Images** workflow builds Hive once and pushes `ghcr.io/ramot-systems-inc/hive/<service>:<sha>`
(plus a branch tag). Use them with `setup-hive`'s `image-source: registry`. The packages are private: grant each
consumer repo read access under the package settings → Manage Actions access.

## Versioning

Consumers reference `@main`, except the Hive actions (`@v7` / `@v8`, above).
