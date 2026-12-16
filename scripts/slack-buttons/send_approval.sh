#!/usr/bin/env bash
# Usage: send_approval.sh --channel C... --thread-ts TS --request-id ID --text "..."
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
exec "$DIR/.venv/bin/python" "$DIR/send_approval.py" "$@"
