#!/bin/bash
# Mac / Linux wrapper. Load the secret env file, then run the watcher.
# Do not put the token in this script or in the launchd plist.
set -euo pipefail

ENV_FILE="${X_WATCH_ENV:-$HOME/.x-watch/env}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WATCH_SCRIPT="${X_WATCH_SCRIPT:-$SCRIPT_DIR/../scripts/x-mention-watch.mjs}"

if [ ! -f "$ENV_FILE" ]; then
  echo "Missing $ENV_FILE — copy schedule/env.example there and add X_BEARER_TOKEN." >&2
  exit 2
fi

# shellcheck disable=SC1090
set -a
# The env file is user-private. It must not be printed.
source "$ENV_FILE"
set +a

if [ -z "${X_BEARER_TOKEN:-}" ] || [ "$X_BEARER_TOKEN" = "replace_me" ]; then
  echo "X_BEARER_TOKEN is not set in the env file." >&2
  exit 2
fi

mkdir -p "$HOME/.x-watch"
# Prefer node on PATH; Homebrew often uses /usr/local/bin or /opt/homebrew/bin.
exec node "$WATCH_SCRIPT" --notify --window "$@"
