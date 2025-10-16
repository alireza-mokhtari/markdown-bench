#!/usr/bin/env bash
set -euo pipefail
if [[ "${1:-}" == "--version" ]]; then
	md2html --version || echo "md4c"
	exit 0
fi
# some md4c builds use md2html reading file; support stdin via process substitution if available
if command -v md2html >/dev/null 2>&1; then
	# md2html needs a file input; write to temp
	tmp=$(mktemp)
	trap 'rm -f "$tmp"' EXIT
	cat > "$tmp"
	exec md2html "$tmp"
else
	echo "md2html not available" >&2
	exit 127
fi
