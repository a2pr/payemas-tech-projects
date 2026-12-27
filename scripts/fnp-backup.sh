#!/usr/bin/env bash
# Monthly DB backup for focandonopositivo.com.br: dump -> verify -> gzip -> Google Drive (rclone) -> prune.
# Config comes from .env in the project root (see .env.example).
# DEBUG_MODE=1: save into the project root, skip upload/prune/alerts/heartbeat.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="${ENV_FILE:-$ROOT/.env}"
LOG_FILE="${LOG_FILE:-$ROOT/fnp-backup.log}"

# log / alert (Discord + healthchecks /fail) / die / ERR trap / hc_ok. See projects/alerting.md.
PROJECT=focandonopositivo; JOB=fnp-backup
source "$ROOT/scripts/lib/alert.sh"

# Guard: no .env or missing credentials => log, notify and stop before touching anything.
[ -f "$ENV_FILE" ] || die ".env not found at $ENV_FILE (copy .env.example)"
# A DEBUG_MODE given on the command line wins over the one in .env.
CLI_DEBUG="${DEBUG_MODE:-}"
set -a; source "$ENV_FILE"; set +a
DEBUG_MODE="${CLI_DEBUG:-${DEBUG_MODE:-0}}"
missing=""
for v in DB_HOST DB_NAME DB_USER DB_PASS; do [ -n "${!v:-}" ] || missing="$missing $v"; done
[ "${DEBUG_MODE:-0}" = 1 ] || for v in RCLONE_REMOTE; do [ -n "${!v:-}" ] || missing="$missing $v"; done
[ -z "$missing" ] || die "missing in .env:$missing"
command -v mysqldump >/dev/null || die "mysqldump not installed"
# rclone is not checked here: a missing/failed Drive falls back to the local folder (see upload below).

DB_PORT="${DB_PORT:-3306}"
RETENTION="${RETENTION:-6}"
DEBUG_MODE="${DEBUG_MODE:-0}"

STAMP="$(date +%Y_%m_%d_%H_%M_%S)"
NAME="fnp-${STAMP}.sql.gz"
OUT_DIR="$ROOT"
[ "$DEBUG_MODE" = 1 ] || OUT_DIR="${BACKUP_DIR:-$HOME/fnp-backups}"
mkdir -p "$OUT_DIR"

START=$SECONDS
TOTAL=7; STEP=0
step() { STEP=$((STEP+1)); log "[$STEP/$TOTAL] $* (+$((SECONDS-START))s)"; }
log "start: db=$DB_NAME host=$DB_HOST debug=$DEBUG_MODE out=$OUT_DIR"
step "config ok"

# Work in temp/.partial files; the final name only appears once the file is verified,
# so a crash never leaves something that looks like a good backup.
TMP="$(mktemp)"; PART="$OUT_DIR/$NAME.partial"
trap 'rm -f "$TMP" "$PART"' EXIT

step "dumping database (read-only, single transaction)"
# MYSQL_PWD keeps the password out of the process list.
# --column-statistics=0: needed when a mysql 8 client dumps a 5.7 server.
MYSQL_PWD="$DB_PASS" mysqldump -h "$DB_HOST" -P "$DB_PORT" -u "$DB_USER" \
  --single-transaction --no-tablespaces --column-statistics=0 "$DB_NAME" > "$TMP"

step "verifying dump ($(du -h "$TMP" | cut -f1))"
# A truncated dump has no footer (the 20_03_19 dump did not).
tail -c 300 "$TMP" | grep -q "Dump completed" || die "dump incomplete (no footer)"
TABLES="$(grep -a -c '^CREATE TABLE' "$TMP")"
[ "$TABLES" -gt 0 ] || die "dump has no tables"
log "      $TABLES tables"

step "compressing + checksum"
gzip -9 < "$TMP" > "$PART"
gzip -t "$PART" || die "gzip integrity check failed"
mv "$PART" "$OUT_DIR/$NAME"
( cd "$OUT_DIR" && sha256sum "$NAME" > "$NAME.sha256" )
log "      saved $OUT_DIR/$NAME ($(du -h "$OUT_DIR/$NAME" | cut -f1))"

if [ "$DEBUG_MODE" = 1 ]; then log "done in $((SECONDS-START))s (debug: upload/prune skipped)"; exit 0; fi

# Copies the whole local folder, so a later successful run also uploads any backlog from
# earlier Drive outages. Explicit && chain: set -e is off inside an `if upload` condition.
upload() {
  command -v rclone >/dev/null &&
    rclone copy --checksum --include 'fnp-*.sql.gz*' "$OUT_DIR" "$RCLONE_REMOTE" &&
    rclone lsf "$RCLONE_REMOTE" | grep -qx "$NAME"
}

step "uploading to $RCLONE_REMOTE"
if upload; then
  # Remote prune only runs after a verified upload. Keep newest $RETENTION (names sort by timestamp).
  step "pruning remote (keep $RETENTION)"
  rclone lsf --files-only --include '*.sql.gz' "$RCLONE_REMOTE" | sort | head -n -"$RETENTION" |
    while read -r f; do log "      delete $f"; rclone deletefile "$RCLONE_REMOTE/$f"; rclone deletefile "$RCLONE_REMOTE/$f.sha256" || true; done
  DRIVE_OK=1
else
  # Fallback: the verified backup stays in $OUT_DIR; alert, skip remote prune, exit 2 below.
  alert "Drive upload failed; backup kept locally in $OUT_DIR (retried on next run)"
  DRIVE_OK=0
fi

# Keeps the newest $RETENTION locally, i.e. the not-yet-uploaded ones if Drive was down.
step "pruning local (keep $RETENTION)"
ls -1 "$OUT_DIR"/fnp-*.sql.gz | sort | head -n -"$RETENTION" | while read -r f; do rm -f "$f" "$f.sha256"; done
log "done in $((SECONDS-START))s (drive=$([ "$DRIVE_OK" = 1 ] && echo ok || echo "FAILED, local only"))"
[ "$DRIVE_OK" = 1 ] || exit 2
hc_ok  # heartbeat: a missing ping means the run failed or never started
