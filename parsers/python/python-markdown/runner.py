#!/usr/bin/env python3
import sys, resource
if '--version' in sys.argv:
	import markdown as md
	print(f"markdown {md.__version__}")
	sys.exit(0)
import markdown as md
input_md = sys.stdin.read()
html = md.markdown(input_md)
sys.stdout.write(html)
# Emit MEM_PEAK_MB via ru_maxrss
try:
    usage = resource.getrusage(resource.RUSAGE_SELF)
    kb = float(usage.ru_maxrss)
    if kb > 10_000_000:
        mb = kb / (1024*1024)
    else:
        mb = kb / 1024.0
    sys.stderr.write(f"MEM_PEAK_MB: {mb:.1f}\n")
except Exception:
    pass
