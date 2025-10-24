#!/usr/bin/env sh
set -eu
if [ "${1:-}" = "--version" ]; then
	pandoc --version | head -n1
	exit 0
fi
# Use GNU time if available to capture peak memory (KB -> MB)
if command -v /usr/bin/time >/dev/null 2>&1; then
	tmp="$(mktemp)"
	/usr/bin/time -o "$tmp" -f "%M" pandoc -f markdown -t html
	kb="$(cat "$tmp" 2>/dev/null || true)"; rm -f "$tmp"
	[ -n "${kb:-}" ] && awk -v kb="$kb" 'BEGIN{printf "MEM_PEAK_MB: %.1f\n", kb/1024}' >&2
else
	exec pandoc -f markdown -t html
fi
