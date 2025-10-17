.PHONY: setup build-images bench summarize charts clean docker-clean datasets bench-fast
setup:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
build-images:
	docker compose build --pull
bench:
	bash scripts/run_all.sh
summarize:
	python scripts/collect_metrics.py --aggregate-only
charts:
	python scripts/plot_results.py --summary results/summaries/summary.csv --outdir results/charts
clean:
	rm -rf results/*
docker-clean:
	docker system prune -af --volumes
datasets:
	bash scripts/fetch_realworld.sh
bench-fast:
	python scripts/collect_metrics.py --config configs/benchmark_config.yaml --parsers configs/parsers.yaml --ci || true
