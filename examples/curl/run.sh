#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 1 || $# -gt 2 || ( $# -eq 2 && "$2" != "--send" ) ]]; then
  echo "Usage: bash examples/curl/run.sh SLUG [--send]" >&2
  exit 1
fi
runner="$(dirname "$0")/../python/run.py"
preview=$(python3 "$runner" "$1")
if [[ $# == 1 ]]; then
  printf '%s\n' "$preview"
  exit 0
fi
: "${NEXSCOPE_API_KEY:?Set NEXSCOPE_API_KEY before sending.}"
url=$(python3 -c 'import json,sys; print(json.load(sys.stdin)["url"])' <<<"$preview")
body=$(python3 -c 'import json,sys; print(json.dumps(json.load(sys.stdin)["body"]))' <<<"$preview")
printf 'Authorization: Bearer %s\n' "$NEXSCOPE_API_KEY" |
  curl --fail --silent --show-error --max-time 60 --request POST "$url" \
    --header @- --header 'Content-Type: application/json' --data-binary "$body"
