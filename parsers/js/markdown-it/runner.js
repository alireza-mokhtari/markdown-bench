#!/usr/bin/env node
const fs = require('fs');
const MarkdownIt = require('markdown-it');
if (process.argv.includes('--version')) {
	console.log('markdown-it ' + require('markdown-it/package.json').version);
	process.exit(0);
}
const md = new MarkdownIt({ html: true, linkify: true, typographer: false });
const input = fs.readFileSync(0, 'utf8');
const html = md.render(input);
process.stdout.write(html);
// Report RSS in MB using Node's process.memoryUsage()
try {
  const rss = process.memoryUsage().rss; // bytes
  const mb = (rss / (1024 * 1024)).toFixed(1);
  process.stderr.write(`MEM_PEAK_MB: ${mb}\n`);
} catch {}
