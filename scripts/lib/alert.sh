# Shared alerting for Payema Tech scripts: log + Discord on failure, healthchecks heartbeat on success.
# Usage: set PROJECT, JOB, LOG_FILE, then `source scripts/lib/alert.sh`; call `hc_ok` at the end of a good run.
# Reads DISCORD_WEBHOOK_URL / HC_PING_URL from the env (load .env first or after; both are read at call time).
# DEBUG_MODE=1 logs only. See projects/alerting.md.

log() { echo "$(date '+%F %T') $*" | tee -a "$LOG_FILE" >&2; }

alert() {
  log "FAILED: $1"
  [ "${DEBUG_MODE:-0}" = 1 ] && return 0
  if [ -n "${DISCORD_WEBHOOK_URL:-}" ]; then
    local text
    text="$(printf '🔴 **[%s] %s failed** on `%s`\n%s\n```\n%s\n```' \
      "$PROJECT" "$JOB" "$(hostname)" "$1" "$(tail -n 10 "$LOG_FILE" 2>/dev/null)")"
    curl -s -m 10 --form-string "content=${text:0:1900}" "$DISCORD_WEBHOOK_URL" >/dev/null || true
  fi
  [ -z "${HC_PING_URL:-}" ] || curl -fsS -m 10 --retry 3 "$HC_PING_URL/fail" >/dev/null || true
}

die() { alert "$1"; exit 1; }

hc_ok() {
  [ "${DEBUG_MODE:-0}" = 1 ] || [ -z "${HC_PING_URL:-}" ] || curl -fsS -m 10 --retry 3 "$HC_PING_URL" >/dev/null || true
}

# Exit 1 on any unexpected error, so exit 2 keeps meaning "backup kept locally, Drive failed".
trap 'rc=$?; alert "unexpected error at line $LINENO (exit $rc)"; exit 1' ERR
