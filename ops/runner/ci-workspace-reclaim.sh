#!/bin/sh
# Runner job-started hook (ACTIONS_RUNNER_HOOK_JOB_STARTED): gives the job's
# workspace back to the runner user before actions/checkout cleans it.
# Containers that bind-mount the checkout (e.g. peek-a-boo's acme/ state)
# leave root-owned files behind; checkout then fails with EACCES on rmdir.
set -eu

ws="${GITHUB_WORKSPACE:-}"
[ -n "$ws" ] && [ -d "$ws" ] || exit 0

if find "$ws" -xdev ! -user "$(id -un)" -print -quit 2>/dev/null | grep -q .; then
    sudo -n chown -R "$(id -un):$(id -gn)" "$ws"
    echo "ci-workspace-reclaim: re-owned $ws"
fi
