# markdown-bench

Cross-language Markdown parser benchmark (C, JS, .NET, Java, Go, Python, Haskell). Reproducible, containerized, CI-ready.

## Quickstart

- Prerequisites: Docker, Python 3.11+
- Build images and run benchmarks:

```
make build-images && make bench
```

- Results: see `results/` (raw JSON, summaries, charts)

## Structure

- `datasets/`: CommonMark/GFM/realworld/stress samples
- `parsers/`: per-language runners + Dockerfiles
- `scripts/`: orchestration, aggregation, plotting
- `configs/`: benchmark and parser configs
- `results/`: raw logs, summaries, charts

## Reproducibility

- Inputs hashed (sha256)
- Environment captured (OS/CPU/RAM, Docker, git commit)
- Config-driven, no hard-coded paths

## CI

- GitHub Actions builds images and runs a reduced benchmark; artifacts uploaded from `results/`.

## Extending

- Add a parser: create a runner reading stdin→stdout, add a Dockerfile, register in `configs/parsers.yaml`, add service to `docker-compose.yml`.
