# markdown-bench

Cross-language Markdown parser benchmark (C, JS, .NET, Java, Go, Python, Haskell). Reproducible, containerized, CI-ready.

## Quickstart
- Prerequisites: Docker, Python 3.11+
- Build images and run benchmarks:
```
make build-images && make bench
```
- Results: see `results/` (raw JSON, summaries, charts)

## How it works
- Orchestrator: `scripts/collect_metrics.py` discovers `datasets/**/*.md`, runs parsers via `docker compose run --rm <service>`, times with high-resolution timers, and writes per-run JSON.
- Aggregation: merges JSON → `results/summaries/summary.csv` + `summary.md`.
- Charts: `scripts/plot_results.py` writes PNGs to `results/charts/`.

## Datasets
- `datasets/spec/`: CommonMark/GFM spec cases (fetch or add expected HTML when licensing allows)
- `datasets/gfm/`: GFM-specific (tables, task lists, etc.) — includes a larger table file
- `datasets/realworld/`: real projects; run `scripts/fetch_realworld.sh` (placeholder here) guided by `datasets/realworld/sources.csv`
- `datasets/stress/`: mixed, markdown-heavy large doc for throughput and robustness tests

## Parsers and runners
- Runners live under `parsers/<lang>/<parser>/` and read Markdown on stdin, write HTML to stdout.
- Per-language Dockerfiles pin toolchains for reproducibility.
- Add a new parser by adding a runner + Dockerfile and adding a service in `docker-compose.yml`, and an entry in `configs/parsers.yaml`.

## Configuration
- `configs/benchmark_config.yaml`: iterations, timeouts, datasets enabled, output directories, CI overrides
- `configs/parsers.yaml`: parser ids, images, services, commands, and features

## CI (GitHub Actions)
- Workflow: `.github/workflows/benchmark.yml` builds images and runs `scripts/run_all.sh` on push/PR/schedule. Artifacts are uploaded from `results/`.

## Reproducibility
- Dataset files hashed (sha256) and environment captured (OS/CPU/RAM, Docker, git commit) per run.
- No hard-coded paths: scripts use repo-root discovery and config-driven behavior.

## Extending
- Add datasets: drop `.md` files under the relevant folder. For spec tests, include reference HTML or a generator.
- Add parsers: create runner that adheres to stdin→stdout contract, add Dockerfile, update compose and `parsers.yaml`.
- Improve correctness: implement HTML normalization and expected comparisons for spec datasets.

## License
MIT
