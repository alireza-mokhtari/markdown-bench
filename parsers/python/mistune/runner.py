#!/usr/bin/env python3
import sys, resource
if '--version' in sys.argv:
	import mistune
	print(f"mistune {mistune.__version__}")
	sys.exit(0)
import mistune
input_md = sys.stdin.read()
html = mistune.create_markdown(renderer=mistune.HTMLRenderer())(input_md)
sys.stdout.write(html)
# Emit MEM_PEAK_MB from ru_maxrss (KB on Linux, bytes on macOS)
try:
    usage = resource.getrusage(resource.RUSAGE_SELF)
    kb = float(usage.ru_maxrss)
    # Some platforms report bytes; normalize best-effort
    if kb > 10_000_000:  # likely bytes
        mb = kb / (1024*1024)
    else:
        mb = kb / 1024.0
    sys.stderr.write(f"MEM_PEAK_MB: {mb:.1f}\n")
except Exception:
    pass
