#!/usr/bin/env sh
set -eu
if [ "${1:-}" = "--version" ]; then
	md2html --version || echo "md4c"
	exit 0
fi
# md2html needs a file input; write stdin to temp
tmpin="$(mktemp)"
trap 'rm -f "$tmpin"' EXIT
cat > "$tmpin"
if command -v md2html >/dev/null 2>&1; then
    md2html "$tmpin" &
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
else
    echo "md2html not available" >&2
    exit 127
fi
