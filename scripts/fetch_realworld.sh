#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR=$(cd "$(dirname "$0")/.." && pwd)
CSV="$ROOT_DIR/datasets/realworld/sources.csv"
OUT_DIR="$ROOT_DIR/datasets/realworld/fetched"
mkdir -p "$OUT_DIR"
echo "Note: Placeholder. In CI/local, this script would fetch README.md files listed in sources.csv and save them under datasets/realworld/fetched/. Network calls are disabled in this environment." >&2
exit 0
