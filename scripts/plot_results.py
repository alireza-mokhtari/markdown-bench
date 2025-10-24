#!/usr/bin/env python3

import argparse
import sys
from pathlib import Path

try:
	import pandas as pd  # type: ignore
	import matplotlib.pyplot as plt  # type: ignore
	import seaborn as sns  # type: ignore
except Exception:
	pd = None  # type: ignore
	plt = None  # type: ignore

def main() -> None:
	ap = argparse.ArgumentParser()
	ap.add_argument('--summary', required=True)
	ap.add_argument('--outdir', required=True)
	args = ap.parse_args()

	print(f"[plot_results] start", flush=True)
	print(f"[plot_results] summary={args.summary}", flush=True)
	print(f"[plot_results] outdir={args.outdir}", flush=True)

	outdir = Path(args.outdir)
	outdir.mkdir(parents=True, exist_ok=True)

	if pd is None or plt is None:
		print("[plot_results] pandas/matplotlib not available; skipping charts", flush=True)
		(outdir / 'README.txt').write_text('pandas/matplotlib not available; charts skipped.\n')
		return

	df = pd.read_csv(args.summary)
	print(f"[plot_results] loaded summary: rows={len(df)} cols={list(df.columns)}", flush=True)
	if df.empty:
		print("[plot_results] summary is empty; nothing to plot", flush=True)
		(outdir / 'README.txt').write_text('No summary data to plot.\n')
		return

	sns.set_theme(style='whitegrid')

	# Throughput by parser (bar)
	plt.figure(figsize=(10, 5))
	df_thr = df.copy()
	try:
		df_thr['throughput_mb_s_mean'] = pd.to_numeric(df_thr['throughput_mb_s_mean'], errors='coerce')
	except Exception:
		pass
	df_thr = df_thr[df_thr['throughput_mb_s_mean'].notna()]
	print(f"[plot_results] throughput rows: {len(df_thr)}", flush=True)
	try:
		print(f"[plot_results] throughput parsers: {list(df_thr['parser'])}", flush=True)
	except Exception:
		pass
	df_sorted = df_thr.sort_values('throughput_mb_s_mean', ascending=False)
	sns.barplot(x='parser', y='throughput_mb_s_mean', data=df_sorted, color='#4C78A8', ci=None)
	plt.ylabel('Throughput (MB/s)')
	plt.xlabel('Parser')
	plt.title('Throughput by Parser')
	plt.xticks(rotation=45, ha='right')
	plt.tight_layout()
	plt.savefig(outdir / 'throughput_by_parser.png')
	plt.close()
	print("[plot_results] wrote throughput_by_parser.png", flush=True)

	# Duration distribution (if available)
	if 'duration_ms_mean' in df.columns:
		plt.figure(figsize=(10, 5))
		df_dur = df.copy()
		try:
			df_dur['duration_ms_mean'] = pd.to_numeric(df_dur['duration_ms_mean'], errors='coerce')
		except Exception:
			pass
		df_dur = df_dur[df_dur['duration_ms_mean'].notna()]
		df_dur_sorted = df_dur.sort_values('duration_ms_mean', ascending=False)
		sns.barplot(x='parser', y='duration_ms_mean', data=df_dur_sorted, color='#F58518', ci=None)
		plt.ylabel('Mean Duration (ms)')
		plt.xlabel('Parser')
		plt.title('Mean Duration by Parser')
		plt.xticks(rotation=45, ha='right')
		plt.tight_layout()
		plt.savefig(outdir / 'duration_by_parser.png')
		plt.close()
		print("[plot_results] wrote duration_by_parser.png", flush=True)

	# Memory bars if present
	if 'memory_mb_mean' in df.columns:
		# Coerce to numeric and drop rows without memory
		df_mem = df.copy()
		try:
			df_mem['memory_mb_mean'] = pd.to_numeric(df_mem['memory_mb_mean'], errors='coerce')
		except Exception:
			pass
		df_mem = df_mem[df_mem['memory_mb_mean'].notna()]
		print(f"[plot_results] memory rows after filter: {len(df_mem)}", flush=True)
		if not df_mem.empty:
			try:
				print(f"[plot_results] memory parsers: {list(df_mem['parser'])}", flush=True)
			except Exception:
				pass

			plt.figure(figsize=(10, 5))
			df_mem_sorted = df_mem.sort_values('memory_mb_mean', ascending=False).copy()
			# Avoid zeros for log scale by clipping to a tiny epsilon
			df_mem_sorted['memory_mb_mean'] = df_mem_sorted['memory_mb_mean'].clip(lower=1e-3)
			ax = sns.barplot(x='parser', y='memory_mb_mean', data=df_mem_sorted, color='#54A24B', ci=None)
			# If dynamic range is large, use log scale so small bars are visible
			try:
				maxv = float(df_mem_sorted['memory_mb_mean'].max())
				minv = float(df_mem_sorted['memory_mb_mean'].replace(0.0, float('nan')).min())
				if not (minv > 0.0):
					minv = 1e-3
				ratio = maxv / max(minv, 1e-3)
				if ratio > 50.0:
					print(f"[plot_results] memory dynamic range {ratio:.1f} -> using log scale", flush=True)
					ax.set_yscale('log')
					try:
						from matplotlib.ticker import ScalarFormatter
						ax.yaxis.set_major_formatter(ScalarFormatter())
					except Exception:
						pass
			except Exception:
				pass
			plt.ylabel('Mean Memory (MB)')
			plt.xlabel('Parser')
			plt.title('Mean Memory by Parser')
			plt.xticks(rotation=45, ha='right')
			# Annotate bars with values for readability
			try:
				for p, v in zip(ax.patches, df_mem_sorted['memory_mb_mean'].values):
					height = p.get_height()
					ax.annotate(f"{v:.1f}", (p.get_x() + p.get_width() / 2.0, height),
							textcoords="offset points", xytext=(0, 3), ha='center', fontsize=8)
			except Exception:
				pass
			plt.tight_layout()
			plt.savefig(outdir / 'memory_by_parser.png')
			plt.close()
			print(f"[plot_results] wrote memory_by_parser.png (rows={len(df_mem_sorted)})", flush=True)
		else:
			print("[plot_results] no memory data to plot", flush=True)
			(outdir / 'README.txt').write_text('No memory data available to plot.\n')

	print("[plot_results] done", flush=True)

if __name__ == '__main__':
	main()
