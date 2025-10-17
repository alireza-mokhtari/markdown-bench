#!/usr/bin/env bash
set -euo pipefail

# Vendors curated real-world README.md files into datasets/realworld/fetched/
# Requirements: curl, sha256sum (or shasum)
# Optional: iconv

ROOT_DIR=$(cd "$(dirname "$0")/.." && pwd)
OUT_DIR="$ROOT_DIR/datasets/realworld/fetched"
MANIFEST="$ROOT_DIR/datasets/realworld/manifest.json"
mkdir -p "$OUT_DIR"

# Max size in bytes (default 2 MiB); override via MAX_BYTES=...
MAX_BYTES=${MAX_BYTES:-2097152}

# name|license|base_raw_url (ending at repo ref root)
SOURCES=(
  "kubernetes|Apache-2.0|https://raw.githubusercontent.com/kubernetes/kubernetes/master"
  "react|MIT|https://raw.githubusercontent.com/facebook/react/main"
  "numpy|BSD-3-Clause|https://raw.githubusercontent.com/numpy/numpy/main"
  "tensorflow|Apache-2.0|https://raw.githubusercontent.com/tensorflow/tensorflow/master"
  "rust|Apache-2.0 OR MIT|https://raw.githubusercontent.com/rust-lang/rust/master"
  "nextjs|MIT|https://raw.githubusercontent.com/vercel/next.js/canary"
  "pytorch|BSD-3-Clause|https://raw.githubusercontent.com/pytorch/pytorch/master"
  "gatsby|MIT|https://raw.githubusercontent.com/gatsbyjs/gatsby/master"
  "angular|MIT|https://raw.githubusercontent.com/angular/angular/main"
  "vue|MIT|https://raw.githubusercontent.com/vuejs/core/main"
)

sha256_of() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | awk '{print $1}'
  else
    python3 - "$1" <<'PY'
import sys, hashlib
p=sys.argv[1]
h=hashlib.sha256(open(p,'rb').read()).hexdigest()
print(h)
PY
  fi
}

normalize_utf8() {
  local f="$1"
  if command -v iconv >/dev/null 2>&1; then
    # strip invalid bytes and CRs
    iconv -f utf-8 -t utf-8 -c "$f" | tr -d '\r' >"$f.tmp" && mv "$f.tmp" "$f"
  else
    # basic CR removal
    tr -d '\r' <"$f" >"$f.tmp" && mv "$f.tmp" "$f"
  fi
}

# Start manifest
printf '[\n' > "$MANIFEST"
first=1

# Track hashes to deduplicate
seen_hashes=""

for entry in "${SOURCES[@]}"; do
  IFS='|' read -r name license base <<<"$entry"
  url="$base/README.md"
  out="$OUT_DIR/${name}_README.md"
  echo "Fetching $name from $url" >&2
  if ! curl -fsSL "$url" -o "$out"; then
    echo "WARN: failed to fetch $url" >&2
    rm -f "$out"
    continue
  fi
  # size cap
  size=$(wc -c <"$out" | tr -d ' ')
  if [ "$size" -eq 0 ]; then
    echo "WARN: empty README for $name, skipping" >&2
    rm -f "$out"
    continue
  fi
  if [ "$size" -gt "$MAX_BYTES" ]; then
    echo "WARN: $name README exceeds cap ($size > $MAX_BYTES), skipping" >&2
    rm -f "$out"
    continue
  fi
  normalize_utf8 "$out"
  hash=$(sha256_of "$out")
  if echo "$seen_hashes" | grep -q "$hash"; then
    echo "INFO: duplicate content detected for $name, skipping duplicate" >&2
    rm -f "$out"
    continue
  fi
  seen_hashes+="$hash\n"
  # manifest entry
  [ $first -eq 1 ] && first=0 || printf ',\n' >> "$MANIFEST"
  printf '  {"name":"%s","file":"%s","license":"%s","url":"%s","size":%s,"sha256":"%s"}' \
    "$name" "datasets/realworld/fetched/${name}_README.md" "$license" "$url" "$size" "$hash" >> "$MANIFEST"

done

printf '\n]\n' >> "$MANIFEST"

echo "Wrote manifest: $MANIFEST" >&2
