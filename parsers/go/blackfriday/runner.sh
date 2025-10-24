#!/usr/bin/env sh
set -eu
if [ "${1:-}" = "--version" ]; then
    echo "blackfriday"
    exit 0
fi
tmp="$(mktemp)"; trap 'rm -f "$tmp"' EXIT
/usr/bin/time -o "$tmp" -f "%M" /runner
kb="$(cat "$tmp" 2>/dev/null || true)"
[ -n "${kb:-}" ] && awk -v kb="$kb" 'BEGIN{printf "MEM_PEAK_MB: %.1f\n", kb/1024}' >&2

