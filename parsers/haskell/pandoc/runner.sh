#!/usr/bin/env bash
set -euo pipefail
if [[ "${1:-}" == "--version" ]]; then
	pandoc --version | head -n1
	exit 0
fi
exec pandoc -f markdown -t html
