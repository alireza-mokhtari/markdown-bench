#!/usr/bin/env python3

import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Optional dependencies
try:
	import yaml  # type: ignore
except Exception as e:  # pragma: no cover
	yaml = None  # type: ignore

try:
	import psutil  # type: ignore
except Exception:  # pragma: no cover
	psutil = None  # type: ignore

try:
	import pandas as pd  # type: ignore
except Exception:  # pragma: no cover
	pd = None  # type: ignore

try:
	from bs4 import BeautifulSoup  # type: ignore
except Exception:  # pragma: no cover
	BeautifulSoup = None  # type: ignore


def read_yaml(path: Path) -> Dict[str, Any]:
	if yaml is None:
		raise RuntimeError("PyYAML is required. Install with: pip install pyyaml")
	with path.open("r", encoding="utf-8") as f:
		return yaml.safe_load(f)


def sha256_bytes(data: bytes) -> str:
	h = hashlib.sha256()
	h.update(data)
	return h.hexdigest()


def normalize_html(html: str) -> str:
	if not html:
		return html
	if BeautifulSoup is None:
		return html.strip()
	try:
		soup = BeautifulSoup(html, "lxml")
		return soup.decode()
	except Exception:
		return html.strip()


def detect_environment() -> Dict[str, Any]:
	info: Dict[str, Any] = {
		"os": platform.platform(),
		"python": sys.version.split()[0],
		"cpu_count": os.cpu_count(),
		"total_ram_mb": None,
		"docker": None,
		"git_commit": None,
	}
	if psutil is not None:
		try:
			info["total_ram_mb"] = int(psutil.virtual_memory().total / 1_000_000)
		except Exception:
			pass
	try:
		info["docker"] = subprocess.run(["docker", "--version"], capture_output=True, text=True).stdout.strip()
	except Exception:
		pass
	try:
		info["git_commit"] = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
	except Exception:
		pass
	return info


def discover_datasets(root: Path, glob_pattern: str, enabled: List[str]) -> List[Dict[str, Any]]:
	files: List[Path] = [p for p in root.glob(glob_pattern) if p.is_file() and p.suffix.lower() == ".md"]
	out: List[Dict[str, Any]] = []
	for p in files:
		category = "realworld"
		parts = set(p.parts)
		if "spec" in parts:
			category = "spec"
		elif "gfm" in parts:
			category = "gfm"
		elif "stress" in parts:
			category = "stress"
		if category not in enabled:
			continue
		data = p.read_bytes()
		out.append({
			"path": str(p),
			"category": category,
			"size_bytes": len(data),
			"lines": data.count(b"\n") + 1,
			"sha256": sha256_bytes(data),
		})
	return out


def run_in_container(service: str, input_bytes: bytes, timeout_s: int) -> Tuple[int, bytes, bytes, float]:
	cmd = ["docker", "compose", "run", "--rm", service]
	proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
	t_start = time.perf_counter()
	try:
		stdout, stderr = proc.communicate(input=input_bytes, timeout=timeout_s)
	finally:
		t_end = time.perf_counter()
	dur_s = max(1e-9, t_end - t_start)
	return proc.returncode, stdout or b"", stderr or b"", dur_s


def aggregate_results(raw_dir: Path, summary_csv: Path, summary_md: Path) -> None:
	rows: List[Dict[str, Any]] = []
	for parser_dir in sorted(raw_dir.glob("*")):
		if not parser_dir.is_dir():
			continue
		for jf in sorted(parser_dir.glob("*.json")):
			try:
				rows.append(json.loads(jf.read_text(encoding="utf-8")))
			except Exception:
				pass
	if not rows:
		summary_csv.parent.mkdir(parents=True, exist_ok=True)
		summary_csv.write_text("", encoding="utf-8")
		summary_md.write_text("# No results\n", encoding="utf-8")
		return

	# Prefer pandas, fallback to simple CSV
	if pd is not None:
		df = pd.DataFrame(rows)
		grouped = df.groupby("parser", dropna=False)
		summary = grouped.agg(
			duration_ms_mean=("duration_ms", "mean"),
			duration_ms_std=("duration_ms", "std"),
			throughput_mb_s_mean=("throughput_mb_s", "mean"),
			memory_mb_mean=("memory_mb", "mean"),
			memory_mb_max=("memory_mb", "max"),
			runs=("parser", "count"),
		).reset_index()
		summary.sort_values(["throughput_mb_s_mean"], ascending=False, inplace=True)
		summary_csv.parent.mkdir(parents=True, exist_ok=True)
		summary.to_csv(summary_csv, index=False)
		best = summary.iloc[0] if not summary.empty else None
	else:
		# Simple aggregation
		by_parser: Dict[str, List[Dict[str, Any]]] = {}
		for r in rows:
			by_parser.setdefault(r.get("parser", "unknown"), []).append(r)
		lines = ["parser,duration_ms_mean,throughput_mb_s_mean,memory_mb_mean,memory_mb_max,runs\n"]
		best_key = None
		best_throughput = -1.0
		for parser_id, recs in by_parser.items():
			runs = len(recs)
			dur_mean = sum((x.get("duration_ms") or 0.0) for x in recs) / max(1, runs)
			thr_mean = sum((x.get("throughput_mb_s") or 0.0) for x in recs) / max(1, runs)
			mem_vals = [x.get("memory_mb") for x in recs if isinstance(x.get("memory_mb"), (int, float))]
			mem_mean = (sum(mem_vals) / len(mem_vals)) if mem_vals else 0.0
			mem_max = max(mem_vals) if mem_vals else 0.0
			lines.append(f"{parser_id},{dur_mean:.6f},{thr_mean:.6f},{mem_mean:.6f},{mem_max:.6f},{runs}\n")
			if thr_mean > best_throughput:
				best_throughput = thr_mean
				best_key = parser_id
		summary_csv.parent.mkdir(parents=True, exist_ok=True)
		summary_csv.write_text("".join(lines), encoding="utf-8")
		best = {"parser": best_key, "throughput_mb_s_mean": best_throughput} if best_key else None

	# Summary markdown
	md_lines = ["# Markdown Bench Results\n"]
	md_lines.append(f"- Date: {datetime.now(timezone.utc).strftime('%Y-%m-%d')}\n")
	md_lines.append(f"- Host: {platform.platform()}\n")
	md_lines.append(f"- Parsers tested: {len({r.get('parser') for r in rows})}\n")
	if best is not None:
		if isinstance(best, dict):
			md_lines.append(f"- Fastest parser: {best['parser']} ({best['throughput_mb_s_mean']:.2f} MB/s)\n")
		else:
			md_lines.append(f"- Fastest parser: {best['parser']} ({best['throughput_mb_s_mean']:.2f} MB/s)\n")
	summary_md.write_text("".join(md_lines), encoding="utf-8")


def main() -> None:
	parser = argparse.ArgumentParser()
	parser.add_argument("--config", default="configs/benchmark_config.yaml")
	parser.add_argument("--parsers", default="configs/parsers.yaml")
	parser.add_argument("--ci", action="store_true")
	parser.add_argument("--parallel", default="auto")
	parser.add_argument("--aggregate-only", action="store_true")
	args = parser.parse_args()

	root = Path(__file__).resolve().parents[1]
	cfg = read_yaml(root / args.config)
	parsers_cfg = read_yaml(root / args.parsers)

	# CI overrides
	if args.ci and isinstance(cfg.get("ci"), dict):
		for k, v in cfg["ci"].items():
			cfg[k] = v

	raw_dir = root / str(cfg.get("output_dir", "results/raw"))
	summary_csv = root / str(cfg.get("summary_dir", "results/summaries")) / "summary.csv"
	summary_md = root / str(cfg.get("summary_dir", "results/summaries")) / "summary.md"

	if args.aggregate_only:
		aggregate_results(raw_dir, summary_csv, summary_md)
		return

	env_info = detect_environment()

	enabled_datasets = list(cfg.get("enabled_datasets", ["spec", "gfm", "realworld", "stress"]))
	datasets = discover_datasets(root, str(cfg.get("input_glob", "datasets/**/*.md")), enabled_datasets)

	# Prepare parsers (warmup)
	warmup_input = b"Hello world\n\n**bold** _italic_\n"
	for p in parsers_cfg.get("parsers", []):
		service = p.get("service")
		if not service:
			continue
		workdir = raw_dir / p.get("id", service)
		workdir.mkdir(parents=True, exist_ok=True)
		try:
			_ = run_in_container(service, warmup_input, int(cfg.get("timeout_seconds", 15)))
		except Exception:
			# Ignore warmup failures but continue
			pass

	iterations = int(cfg.get("iterations", 1))
	for file_meta in datasets:
		data = Path(file_meta["path"]).read_bytes()
		for p in parsers_cfg.get("parsers", []):
			service = p.get("service")
			parser_id = p.get("id", service or "unknown")
			out_dir = raw_dir / parser_id
			out_dir.mkdir(parents=True, exist_ok=True)
			for i in range(iterations):
				try:
					rc, out, err, dur_s = run_in_container(service, data, int(cfg.get("timeout_seconds", 15)))
				except Exception as e:
					rc, out, err, dur_s = (1, b"", str(e).encode("utf-8"), 0.0)

				record: Dict[str, Any] = {
					"parser": parser_id,
					"file": file_meta["path"],
					"duration_ms": (dur_s * 1000.0),
					"throughput_mb_s": (len(data) / max(1e-9, dur_s)) / 1_000_000.0,
					"memory_mb": None,  # optional, set by runner stderr tagging if implemented
					"passed_tests": None,
					"total_tests": None,
					"timestamp": datetime.now(timezone.utc).isoformat(),
					"file_sha256": file_meta["sha256"],
					"env": env_info,
					"rc": rc,
				}

				# Extract memory if runner printed a tagged line, e.g., "MEM_PEAK_MB: 22.4"
				try:
					stderr_text = (err or b"").decode("utf-8", errors="ignore")
					for line in stderr_text.splitlines():
						if line.strip().startswith("MEM_PEAK_MB:"):
							val = line.split(":", 1)[1].strip()
							record["memory_mb"] = float(val)
							break
				except Exception:
					pass

				# Correctness placeholder: only when spec expected available (future enhancement)
				# record["passed_tests"], record["total_tests"] can be populated here.

				out_path = out_dir / f"{file_meta['sha256']}_{i}.json"
				out_path.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")

	# Aggregate
	aggregate_results(raw_dir, summary_csv, summary_md)


if __name__ == "__main__":
	main()
