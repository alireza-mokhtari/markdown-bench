#!/usr/bin/env python3

import argparse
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

	outdir = Path(args.outdir)
	outdir.mkdir(parents=True, exist_ok=True)

	if pd is None or plt is None:
		(outdir / 'README.txt').write_text('pandas/matplotlib not available; charts skipped.\n')
		return

	df = pd.read_csv(args.summary)
	if df.empty:
		(outdir / 'README.txt').write_text('No summary data to plot.\n')
		return

	sns.set_theme(style='whitegrid')

	# Throughput by parser (bar)
	plt.figure(figsize=(10, 5))
	df_sorted = df.sort_values('throughput_mb_s_mean', ascending=False)
	sns.barplot(x='parser', y='throughput_mb_s_mean', data=df_sorted, color='#4C78A8')
	plt.ylabel('Throughput (MB/s)')
	plt.xlabel('Parser')
	plt.title('Throughput by Parser')
	plt.xticks(rotation=45, ha='right')
	plt.tight_layout()
	plt.savefig(outdir / 'throughput_by_parser.png')
	plt.close()

	# Duration distribution (if available)
	if 'duration_ms_mean' in df.columns:
		plt.figure(figsize=(10, 5))
		sns.barplot(x='parser', y='duration_ms_mean', data=df_sorted, color='#F58518')
		plt.ylabel('Mean Duration (ms)')
		plt.xlabel('Parser')
		plt.title('Mean Duration by Parser')
		plt.xticks(rotation=45, ha='right')
		plt.tight_layout()
		plt.savefig(outdir / 'duration_by_parser.png')
		plt.close()

	# Memory bars if present
	if 'memory_mb_mean' in df.columns:
		plt.figure(figsize=(10, 5))
		sns.barplot(x='parser', y='memory_mb_mean', data=df_sorted, color='#54A24B')
		plt.ylabel('Mean Memory (MB)')
		plt.xlabel('Parser')
		plt.title('Mean Memory by Parser')
		plt.xticks(rotation=45, ha='right')
		plt.tight_layout()
		plt.savefig(outdir / 'memory_by_parser.png')
		plt.close()

if __name__ == '__main__':
	main()
