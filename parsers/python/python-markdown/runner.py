#!/usr/bin/env python3
import sys
if '--version' in sys.argv:
	import markdown as md
	print(f"markdown {md.__version__}")
	sys.exit(0)
import markdown as md
input_md = sys.stdin.read()
html = md.markdown(input_md)
sys.stdout.write(html)
