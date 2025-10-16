#!/usr/bin/env bash
set -euo pipefail
if [[ "${1:-}" == "--version" ]]; then
	cmark --version
	exit 0
fi
exec cmark --unsafe
