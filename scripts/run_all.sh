#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=$(cd "$(dirname "$0")/.." && pwd)
export PYTHONPATH="$ROOT_DIR"

# Dependency checks: python, docker, docker compose, and PyYAML
if command -v python3 >/dev/null 2>&1; then
    PYTHON="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON="python"
else
    echo "[run_all] ERROR: Python 3 is required but not found. Install Python 3 and retry." >&2
    exit 127
fi

if ! command -v docker >/dev/null 2>&1; then
    echo "[run_all] ERROR: docker is required but not found." >&2
    exit 127
fi
if ! docker compose version >/dev/null 2>&1; then
    echo "[run_all] ERROR: docker compose is required but not available." >&2
    exit 127
fi

# Prefer local venv if present
VENV_DIR="$ROOT_DIR/.venv"
if [ -x "$VENV_DIR/bin/python" ]; then
    PYTHON="$VENV_DIR/bin/python"
fi

# Ensure PyYAML is available; install if missing
if ! "$PYTHON" - <<'PY'
import sys
try:
    import yaml  # type: ignore
except Exception:
    sys.exit(1)
PY
then
    echo "[run_all] PyYAML not found, attempting installation..."
    if [ -x "$VENV_DIR/bin/pip" ]; then
        PIP_CMD="$VENV_DIR/bin/pip"
    else
        PIP_CMD="$PYTHON -m pip"
    fi
    # Try to upgrade pip quietly and install pyyaml
    eval "$PIP_CMD install -U pip >/dev/null 2>&1" || true
    if ! eval "$PIP_CMD install pyyaml"; then
        echo "[run_all] ERROR: Failed to install PyYAML. Please install it manually and retry." >&2
        echo "           Example: python3 -m venv $VENV_DIR && $VENV_DIR/bin/pip install -U pip pyyaml" >&2
        exit 1
    fi
    # Re-check import
    if ! "$PYTHON" - <<'PY'
import sys
try:
    import yaml  # type: ignore
except Exception:
    sys.exit(1)
PY
    then
        echo "[run_all] ERROR: PyYAML still not importable after install." >&2
        exit 1
    fi
fi

echo "[run_all] Using Python: $($PYTHON -V)"

# Clean previous raw results to keep only latest run
echo "[run_all] Cleaning previous raw results..."
rm -rf "$ROOT_DIR/results/raw" || true
mkdir -p "$ROOT_DIR/results/raw"

# Ensure plotting dependencies (pandas, matplotlib, seaborn) are available; install if missing
if ! "$PYTHON" - <<'PY'
import sys
try:
    import pandas as pd  # type: ignore
    import matplotlib.pyplot as plt  # type: ignore
    import seaborn as sns  # type: ignore
except Exception:
    sys.exit(1)
PY
then
    echo "[run_all] Plotting deps missing, attempting installation (pandas matplotlib seaborn)..."
    if [ -x "$VENV_DIR/bin/pip" ]; then
        PIP_CMD="$VENV_DIR/bin/pip"
    else
        PIP_CMD="$PYTHON -m pip"
    fi
    # Try to install plotting stack
    if ! eval "$PIP_CMD install pandas matplotlib seaborn"; then
        echo "[run_all] WARN: Failed to install plotting deps. Charts may be skipped." >&2
    fi
fi

# Build all parser images (defined in docker-compose.yml)
echo "[run_all] Building images..."
docker compose build --pull --no-cache

echo "[run_all] Running orchestrator..."
$PYTHON "$ROOT_DIR/scripts/collect_metrics.py" \
	--config "$ROOT_DIR/configs/benchmark_config.yaml" \
	--parsers "$ROOT_DIR/configs/parsers.yaml" ${CI:+--ci}

echo "[run_all] Generating charts..."
$PYTHON "$ROOT_DIR/scripts/plot_results.py" \
	--summary "$ROOT_DIR/results/summaries/summary.csv" \
	--outdir "$ROOT_DIR/results/charts"

echo "[run_all] Done. Results in $ROOT_DIR/results"
