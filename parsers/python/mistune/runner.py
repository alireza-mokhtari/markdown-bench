#!/usr/bin/env python3
import sys
if '--version' in sys.argv:
	import mistune
	print(f"mistune {mistune.__version__}")
	sys.exit(0)
import mistune
input_md = sys.stdin.read()
html = mistune.create_markdown(renderer=mistune.HTMLRenderer())(input_md)
sys.stdout.write(html)
