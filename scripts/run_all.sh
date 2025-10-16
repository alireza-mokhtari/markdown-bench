#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=$(cd "$(dirname "$0")/.." && pwd)
export PYTHONPATH="$ROOT_DIR"

# Build all parser images (defined in docker-compose.yml)
echo "[run_all] Building images..."
docker compose build --pull

echo "[run_all] Running orchestrator..."
python "$ROOT_DIR/scripts/collect_metrics.py" \
	--config "$ROOT_DIR/configs/benchmark_config.yaml" \
	--parsers "$ROOT_DIR/configs/parsers.yaml" ${CI:+--ci}

echo "[run_all] Generating charts..."
python "$ROOT_DIR/scripts/plot_results.py" \
	--summary "$ROOT_DIR/results/summaries/summary.csv" \
	--outdir "$ROOT_DIR/results/charts"

echo "[run_all] Done. Results in $ROOT_DIR/results"
