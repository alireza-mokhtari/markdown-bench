#!/usr/bin/env node
const fs = require('fs');
const { unified } = require('unified');
const remarkParse = require('remark-parse');
const remarkHtml = require('remark-html');
async function main(){
	if (process.argv.includes('--version')) {
		const pkg = require('remark/package.json');
		console.log('remark ' + pkg.version);
		return;
	}
	const input = fs.readFileSync(0, 'utf8');
	const file = await unified().use(remarkParse).use(remarkHtml).process(input);
	process.stdout.write(String(file));
}
main().catch(err => { console.error(err.stack||String(err)); process.exit(1); });
