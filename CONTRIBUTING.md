# Contributing

## Workflow

- Use feature branches per task (`feature/<task-name>`)
- Keep edits focused and incremental; open PRs early
- Ensure CI passes before merging to `main`

## Adding a parser

- Create a runner reading Markdown from stdin and writing HTML to stdout under `parsers/<lang>/<parser>/`
- Add a Dockerfile pinning a stable toolchain
- Add a service in `docker-compose.yml` and an entry in `configs/parsers.yaml`

## Adding datasets

- Place `.md` under `datasets/spec|gfm|realworld|stress`
- For spec tests, include expected HTML or a generator and note licensing
- For real-world, prefer MIT/Apache/BSD; document source in `datasets/realworld/sources.csv`

## Local run

```
make build-images && make bench
```

Artifacts in `results/`.
