#!/usr/bin/env node
const fs = require('fs');
const MarkdownIt = require('markdown-it');
if (process.argv.includes('--version')) {
	console.log('markdown-it ' + require('markdown-it/package.json').version);
	process.exit(0);
}
const md = new MarkdownIt({ html: true, linkify: true, typographer: false });
const input = fs.readFileSync(0, 'utf8');
process.stdout.write(md.render(input));
