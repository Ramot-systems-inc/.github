#!/usr/bin/env bash
# Host-side manager for the persistent, shared Hive instance on the
# mks90-laptop-wsl runners. Called by actions/shared-hive-acquire and
# actions/shared-hive-release; also usable by hand on the host.
#
#   hive-shared.sh bootstrap <stack-dir>        (re)create the instance + baseline
#   hive-shared.sh check                        exit 0 if the instance is usable, 1 if it
#                                               needs a bootstrap (no state, pins or baseline)
#   hive-shared.sh ensure                       start it if stopped, fail if absent
#                                               (GHCR_TOKEN: re-fetch lost image pins)
#   hive-shared.sh reset                        restore the baseline (clean state)
#   hive-shared.sh wait [attempts]              wait for https://hive.org to answer
#   hive-shared.sh status
#
# "Clean" means: the Hive database is a byte-for-byte copy of the baseline taken
# right after bootstrap, and Redis is empty. The baseline is a Postgres template
# database (CREATE DATABASE ... TEMPLATE), so a reset is a file copy inside the
# cluster and takes seconds, not a dump/restore.
#
# There is one instance per Hive major, picked by SHARED_HIVE_VERSION (v8 by
# default, or v7), and only one of them runs at a time.
#
# Media and course-dir bind mounts are NOT reset — consumers must only run
# non-destructive tests against this instance.
set -euo pipefail

HIVE_SHARED_HOME="${HIVE_SHARED_HOME:-$HOME/hive-shared}"
# v8 keeps the paths the single instance always had.
case "${SHARED_HIVE_VERSION:-v8}" in
  v8) INSTANCE="$HIVE_SHARED_HOME" ;;
  v7) INSTANCE="$HIVE_SHARED_HOME/v7" ;;
  *) echo "SHARED_HIVE_VERSION must be v7 or v8, not '$SHARED_HIVE_VERSION'" >&2; exit 2 ;;
esac
STACK="$INSTANCE/stack"
STATE="$INSTANCE/state"
# Project name "hive" keeps the network at hive_hive-net, which is what
# consumers (e.g. peek-a-boo's ui container) join to reach hive.org.
PROJECT=hive
BASELINE_DB=hive_ci_baseline

# Private image tags the instance runs from (see pin_images). The stack's own
# hive/*:$HIVE_VERSION tags are shared with setup-hive on the same Docker daemon,
# which re-points them whenever the published stack moves to a newer Hive.
PIN_FILE=docker-compose.pin.yaml

compose() {
  local -a files=(-f "$STACK/docker-compose.yaml")
  [ -f "$STACK/$PIN_FILE" ] && files+=(-f "$STACK/$PIN_FILE")
  docker compose -p "$PROJECT" --project-directory "$STACK" "${files[@]}" "$@"
}
psql_admin() { compose exec -T database psql -v ON_ERROR_STOP=1 -U root -d postgres -Atc "$1"; }
# Root inside a throwaway container, for files owned by container uids (the
# runner user has no passwordless sudo). Uses a Hive image so nothing extra is
# pulled — pulls from an SSH session can trip Docker Desktop's cred helper.
# Whichever redis tag is on the host: the stack's tag follows its HIVE_VERSION
# (8.0.5, not latest), and the pins are hive-shared/*:<sha>. awk reads all of
# docker's output so pipefail never sees a SIGPIPE.
helper_image() {
  docker image ls --format '{{.Repository}}:{{.Tag}}' |
    awk '/^(hive|hive-shared)\/redis:/ && !/:<none>$/ && !found { print; found = 1 }
         END { if (!found) print "hive/redis:latest" }'
}
as_root() { docker run --rm -v "$1" --entrypoint sh "$(helper_image)" -c "$2"; }
log() { echo "[hive-shared] $*"; }

# Both instances are compose project "hive" (consumers join hive_hive-net) with
# the same container names, so the other one has to go before this one starts.
# Its database is a bind mount and survives; the named volumes are shared by
# project name, so they are dropped and this instance's static files redone.
evict_other() {
  local dir
  dir=$(docker ps -a --filter "label=com.docker.compose.project=$PROJECT" \
    --format '{{.Label "com.docker.compose.project.working_dir"}}' | awk 'NR == 1')
  case "$dir" in
    "$STACK" | "") return 0 ;;
    "$HIVE_SHARED_HOME/stack" | "$HIVE_SHARED_HOME/v7/stack") ;;
    *) return 0 ;;
  esac
  log "Stopping the other instance ($dir)"
  docker compose -p "$PROJECT" down -v --remove-orphans
  mkdir -p "$STATE"
  touch "$STATE/needs_static"
}

wait_db() {
  local cid
  cid=$(compose ps -q database)
  for _ in $(seq 1 120); do
    if [ "$(docker inspect --format '{{.State.Health.Status}}' "$cid" 2>/dev/null)" = healthy ] &&
      docker exec "$cid" pg_isready -h 127.0.0.1 -p 5432 >/dev/null 2>&1; then
      return 0
    fi
    sleep 5
  done
  log "Postgres did not become healthy"; docker logs --tail 100 "$cid" || true
  return 1
}

cmd_wait() {
  local attempts="${1:-90}" code
  for _ in $(seq 1 "$attempts"); do
    code=$(curl -ks -o /dev/null -w '%{http_code}' https://hive.org/api/core/ || true)
    if [ "$code" -ge 200 ] 2>/dev/null && [ "$code" -lt 500 ]; then
      log "Hive is answering (HTTP $code)"; return 0
    fi
    sleep 5
  done
  log "Hive did not answer at https://hive.org"; return 1
}

# Copy every hive/* image the stack uses to hive-shared/<name>:<sha> and point
# the services at those copies, so a later `docker tag ... hive/core` by
# setup-hive (or a bootstrap for another Hive) can't swap images under a
# baseline taken with a different schema and config.
pin_images() {
  local sha svc img pinned
  sha=$(cat "$STACK/HIVE_SHA" 2>/dev/null || echo baseline)
  rm -f "$STACK/$PIN_FILE"
  echo "services:" >"$STACK/$PIN_FILE.tmp"
  while read -r svc img; do
    case "$img" in hive/*) ;; *) continue ;; esac
    pinned="hive-shared/${img#hive/}"; pinned="${pinned%%:*}:$sha"
    docker tag "$img" "$pinned"
    printf '  %s:\n    image: %s\n' "$svc" "$pinned" >>"$STACK/$PIN_FILE.tmp"
  done < <(compose config --format json | python3 -c \
    'import json,sys; [print(k, v["image"]) for k, v in json.load(sys.stdin)["services"].items() if v.get("image")]')
  mv "$STACK/$PIN_FILE.tmp" "$STACK/$PIN_FILE"
  log "Pinned images to hive-shared/*:$sha"
}

# A pinned tag can vanish from under the instance. Nothing references it while
# the hive-* containers are stopped or were recreated from another stack, so any
# `docker image prune -a` on this daemon reaps it (Ramot-systems-inc/.github#45).
# Compose then tries hive-shared/* on Docker Hub and falls back to building
# images/<svc>, which the published hive-stack doesn't ship. The pins are copies
# of <the stack's REGISTRY>/<name>:<sha>, so fetch that exact image back.
# GHCR_TOKEN (read:packages) logs in through a throwaway docker config.
restore_pins() {
  local pinned name tag src registry cfg="" rc=0
  # Instances bootstrapped before stacks named their registry have no file.
  registry=$(cat "$STACK/REGISTRY" 2>/dev/null || echo ghcr.io/ramot-systems-inc/hive)
  local -a missing=()
  while read -r pinned; do
    docker image inspect "$pinned" >/dev/null 2>&1 || missing+=("$pinned")
  done < <(awk '$1 == "image:" { print $2 }' "$STACK/$PIN_FILE")
  [ ${#missing[@]} -eq 0 ] && return 0

  log "Pinned images missing: ${missing[*]}"
  local -a docker_cfg=()
  if [ -n "${GHCR_TOKEN:-}" ]; then
    cfg=$(mktemp -d)
    docker_cfg=(--config "$cfg")
    printf '%s\n' "$GHCR_TOKEN" |
      docker "${docker_cfg[@]}" login ghcr.io -u "${GITHUB_ACTOR:-hive-shared}" --password-stdin >/dev/null || rc=$?
  fi
  if [ "$rc" -eq 0 ]; then
    for pinned in "${missing[@]}"; do
      name="${pinned#hive-shared/}"; tag="${name##*:}"; name="${name%%:*}"
      src="${registry}/${name}:${tag}"
      if docker "${docker_cfg[@]}" pull -q "$src" >/dev/null && docker tag "$src" "$pinned"; then
        log "Restored $pinned from $src"
      else
        rc=1
      fi
    done
  fi
  if [ -n "$cfg" ]; then rm -rf "$cfg"; fi
  if [ "$rc" -ne 0 ]; then
    log "Could not restore the pinned images from GHCR. Pass stack-token (read:packages), or rebuild the instance (rebuild: true)."
    exit 3
  fi
}

app_services() {
  # Everything except the datastores. These hold DB connections, so they are
  # stopped while the database is swapped.
  compose config --services | grep -vxE 'database|redis'
}

cmd_bootstrap() {
  local src="${1:?usage: bootstrap <stack-dir>}"
  [ -f "$src/docker-compose.yaml" ] || { log "$src has no docker-compose.yaml"; exit 1; }
  evict_other

  log "Tearing down any previous instance"
  if [ -f "$STACK/docker-compose.yaml" ]; then compose down -v --remove-orphans || true; fi
  # Bind-mounted data (db/, media/) is owned by container uids; remove it as root
  # through Docker since the runner user has no passwordless sudo.
  if [ -d "$INSTANCE" ]; then
    as_root "$INSTANCE:/w" 'rm -rf /w/stack /w/state'
  fi
  mkdir -p "$STACK" "$STATE"
  cp -a "$src/." "$STACK/"

  cat >"$STACK/.env.override" <<'EOF'
HIVE_CORE_WORKERS=2
HIVE_CORE_THREADS=2
HIVE_NGINX_WORKERS=1
EOF
  # Hive's .env leaves the OIDC signing key empty on purpose (a shared default
  # would let anyone forge tokens); manage_hive.py init generates one per
  # deployment. Without it /api/core/sso/token/ 500s and every consumer's SSO
  # login fails at the callback with OAuthCallback.
  printf 'HIVE_OIDC_RSA_PRIVATE_KEY="%s"\n' \
    "$(openssl genrsa 2048 2>/dev/null | awk '{printf "%s\\n", $0}')" >>"$STACK/.env.override"
  mkdir -p "$STACK/db" "$STACK/media"
  pin_images
  as_root "$STACK/db:/d" "chown 999:999 /d"

  log "Starting datastores"
  compose up -d database redis
  wait_db
  log "Starting the stack"
  compose up -d || compose up -d

  compose exec -T core python manage.py migrate
  compose exec -T core python manage.py collectstatic --noinput
  compose exec -T database sh /update.sh
  compose exec -T core python manage.py service_accounts
  compose exec -T core python manage.py load_tags
  compose exec -T -e DJANGO_SUPERUSER_USERNAME=admin -e DJANGO_SUPERUSER_PASSWORD=Password1 \
    -e DJANGO_SUPERUSER_EMAIL=admin@hive.org core python manage.py createsuperuser --noinput
  compose exec -T core python manage.py load_programs
  # Peek-a-boo authenticates through the 'api' service account; pin its
  # password in the baseline so no consumer has to mutate it per run.
  compose exec -T core python manage.py shell -c \
    "from django.contrib.auth import get_user_model as g; u=g().objects.get(username='api'); u.set_password('Password1'); u.save()"

  local db; local -a svcs
  db=$(compose exec -T core python manage.py shell -c \
    "from django.conf import settings; print(settings.DATABASES['default']['NAME'])" | tr -d '\r' | tail -1)
  [ -n "$db" ] || { log "Could not determine Hive's database name"; exit 1; }
  echo "$db" >"$STATE/dbname"
  cp "$src/HIVE_SHA" "$STATE/hive_sha" 2>/dev/null || true

  log "Taking baseline of database '$db'"
  mapfile -t svcs < <(app_services)
  compose stop "${svcs[@]}"
  psql_admin "DROP DATABASE IF EXISTS $BASELINE_DB WITH (FORCE)"
  # A template must have no other sessions; the app services are stopped, but
  # powersync/grafana-style clients may linger.
  psql_admin "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname='$db' AND pid<>pg_backend_pid()" >/dev/null
  psql_admin "CREATE DATABASE $BASELINE_DB TEMPLATE \"$db\""
  compose up -d
  date -u +%FT%TZ >"$STATE/baseline_at"
  cmd_wait
  log "Bootstrap complete"
}

cmd_ensure() {
  if [ ! -f "$STATE/dbname" ] || [ ! -f "$STACK/docker-compose.yaml" ]; then
    log "No bootstrapped instance under $HIVE_SHARED_HOME"; exit 3
  fi
  if [ ! -f "$STACK/$PIN_FILE" ]; then
    # Bootstrapped before pinning existed: its hive/* tags may already point at
    # another Hive. Rebuild rather than guess.
    log "Instance has no pinned images; it needs a rebuild"; exit 3
  fi
  restore_pins
  evict_other
  compose up -d database redis
  wait_db
  if [ -z "$(psql_admin "SELECT 1 FROM pg_database WHERE datname='$BASELINE_DB'")" ]; then
    log "Baseline database '$BASELINE_DB' is missing"; exit 3
  fi
  compose up -d
  if [ -f "$STATE/needs_static" ]; then
    compose exec -T core python manage.py collectstatic --noinput
    rm -f "$STATE/needs_static"
  fi
}

# Whether ensure can bring the instance up, or it has to be bootstrapped again.
# The baseline database can be lost while state/ survives (Postgres' data dir
# emptied under a live state/ dir); ensure then fails on every run, so the
# acquire action treats that as "needs bootstrap" too. Missing pinned images
# are not a reason: ensure re-fetches them.
cmd_check() {
  [ -s "$STATE/dbname" ] && [ -f "$STACK/docker-compose.yaml" ] && [ -f "$STACK/$PIN_FILE" ] || return 1
  restore_pins
  evict_other
  compose up -d database redis
  wait_db || return 1
  [ -n "$(psql_admin "SELECT 1 FROM pg_database WHERE datname='$BASELINE_DB'")" ] || {
    log "Baseline database '$BASELINE_DB' is missing"; return 1
  }
}

cmd_reset() {
  local db owner; local -a svcs
  db=$(cat "$STATE/dbname")
  log "Restoring '$db' from baseline"
  mapfile -t svcs < <(app_services)
  compose stop -t 5 "${svcs[@]}"
  owner=$(psql_admin "SELECT pg_get_userbyid(datdba) FROM pg_database WHERE datname='$db'")
  psql_admin "DROP DATABASE IF EXISTS \"$db\" WITH (FORCE)"
  psql_admin "CREATE DATABASE \"$db\" TEMPLATE $BASELINE_DB OWNER \"${owner:-root}\""
  compose exec -T redis redis-cli FLUSHALL >/dev/null
  compose up -d
  cmd_wait
}

cmd_status() {
  compose ps --format '{{.Name}}\t{{.Status}}' || true
  for f in dbname hive_sha baseline_at; do
    [ -f "$STATE/$f" ] && echo "$f: $(cat "$STATE/$f")"
  done
}

sub="${1:-status}"; shift || true
case "$sub" in
  bootstrap) cmd_bootstrap "$@" ;;
  check) cmd_check ;;
  ensure) cmd_ensure ;;
  reset) cmd_reset ;;
  wait) cmd_wait "$@" ;;
  status) cmd_status ;;
  *) echo "unknown command: $sub" >&2; exit 2 ;;
esac
