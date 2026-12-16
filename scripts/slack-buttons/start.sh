#!/usr/bin/env bash
set -euo pipefail
export PYTHONUNBUFFERED=1
DIR="$(cd "$(dirname "$0")" && pwd)"
PID_FILE="$DIR/listener.pid"
LOG_FILE="$DIR/listener.log"
PY="$DIR/.venv/bin/python"
LISTEN="$DIR/listener.py"

if [[ -z "${SLACK_TIEUMY_BOT_TOKEN:-}" ]]; then
  echo "SLACK_TIEUMY_BOT_TOKEN is not set" >&2
  exit 1
fi
if [[ -z "${SLACK_TIEUMY_APP_TOKEN:-}" ]]; then
  echo "SLACK_TIEUMY_APP_TOKEN is not set" >&2
  exit 1
fi

if [[ -f "$PID_FILE" ]]; then
  old="$(cat "$PID_FILE" 2>/dev/null || true)"
  if [[ -n "$old" ]] && kill -0 "$old" 2>/dev/null; then
    echo "already running pid=$old"
    exit 0
  fi
  rm -f "$PID_FILE"
fi

# Do not put tokens in the log or the command line.
nohup "$PY" "$LISTEN" >>"$LOG_FILE" 2>&1 &
echo $! > "$PID_FILE"
echo "started pid=$(cat "$PID_FILE") log=$LOG_FILE"
