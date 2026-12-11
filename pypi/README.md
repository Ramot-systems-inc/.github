# Org package index

A PEP 503 "simple" index for the org's Python packages, including `pyhivelms`, `sb90-deploy`, `sb90-devops`,
`bluz`, `madash` and `peekaboo`.

## Quick Start

Consume it from a `requirements.txt`:

```
--extra-index-url https://ramot-systems-inc.github.io/.github/pypi/

pyhivelms
```

Or for a one-off install:

```bash
pip install --extra-index-url https://ramot-systems-inc.github.io/.github/pypi/ pyhivelms
```

## Publishing a new version

Release workflows do this. By hand:

```bash
cp dist/<package>-<version>-py3-none-any.whl pypi/<name>/
python pypi/generate_index.py <name>   # omit the arg to regenerate everything
```

Then commit `pypi/` on a branch and open a PR. Pages redeploys on push to `main`; the new version is installable
once that build finishes (usually a few minutes).

## Serve it over Pages, not raw.githubusercontent.com

The index **must** be consumed at the `ramot-systems-inc.github.io` URL. A `raw.githubusercontent.com` URL cannot
back a pip index at all:

- pip requests `<index>/<package>/` for a package. `raw` does not resolve a directory to its `index.html`: it
  returns 404. pip treats that as "package absent from this index" and silently falls back to PyPI, which may only
  have an older version or none.
- `--find-links` pointed straight at the `index.html` does not work either: `raw` serves it as `text/plain` with
  `X-Content-Type-Options: nosniff`, so pip refuses to parse links out of it.

Pages serves both the directory listings and `text/html`, which is what pip needs.
