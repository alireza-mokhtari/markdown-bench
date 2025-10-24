#!/usr/bin/env sh
set -eu
if [ "${1:-}" = "--version" ]; then
	if command -v cmark-gfm >/dev/null 2>&1; then
		cmark-gfm --version
	else
		cmark --version
	fi
	exit 0
fi

# Read stdin into a temp file so we can background the child and monitor it
tmpin="$(mktemp)"; trap 'rm -f "$tmpin"' EXIT
cat > "$tmpin"

exe="cmark"
if command -v cmark-gfm >/dev/null 2>&1; then exe="cmark-gfm"; fi

"$exe" --unsafe < "$tmpin" &
pid=$!
peak_kb=""
while kill -0 "$pid" 2>/dev/null; do
    if [ -r "/proc/$pid/status" ]; then
        val=$(grep -m1 '^VmHWM:' "/proc/$pid/status" 2>/dev/null | awk '{print $2}')
        if [ -n "${val:-}" ]; then peak_kb="$val"; fi
    fi
    sleep 0.05
done
wait "$pid" || true
if [ -n "${peak_kb:-}" ]; then
    awk -v kb="$peak_kb" 'BEGIN{printf "MEM_PEAK_MB: %.1f\n", kb/1024}' >&2
fi
