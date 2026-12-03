// Kompiluje każdy wzór i zgłasza błędy.
//  - mathjax: tylko pakiety base+ams (ostrzej niż Anki) — tak renderuje Anki
//  - katex: throwOnError + strict 'error' — tak renderuje strona
// stdin: [{key, tex, display, engines?: ['mathjax','katex']}]  stdout: [{key, tex, engine, msg}]
const fs = require('fs');
const katex = require('katex');
const {mathjax} = require('mathjax-full/js/mathjax.js');
const {TeX} = require('mathjax-full/js/input/tex.js');
const {SVG} = require('mathjax-full/js/output/svg.js');
const {liteAdaptor} = require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = require('mathjax-full/js/handlers/html.js');
require('mathjax-full/js/input/tex/base/BaseConfiguration.js');
require('mathjax-full/js/input/tex/ams/AmsConfiguration.js');

const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex = new TeX({packages: ['base', 'ams'], formatError: (jax, err) => { throw err; }});
const svg = new SVG({fontCache: 'none'});
const doc = mathjax.document('', {InputJax: tex, OutputJax: svg});

const items = JSON.parse(fs.readFileSync(0, 'utf8'));
const errors = [];
for (const it of items) {
  const engines = it.engines || ['mathjax', 'katex'];
  if (engines.includes('mathjax')) {
    try { doc.convert(it.tex, {display: !!it.display}); }
    catch (e) { errors.push({key: it.key, tex: it.tex, engine: 'MathJax', msg: String(e.message || e)}); }
  }
  if (engines.includes('katex')) {
    try { katex.renderToString(it.tex, {displayMode: !!it.display, throwOnError: true, strict: 'error'}); }
    catch (e) { errors.push({key: it.key, tex: it.tex, engine: 'KaTeX', msg: String(e.message || e)}); }
  }
}
process.stdout.write(JSON.stringify(errors));
