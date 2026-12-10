// Print inline SVG markup for the Lucide icons named on stdin (JSON array) as a JSON map.
const lucide = require('lucide');
const pascal = n => n.split('-').map(p => p[0].toUpperCase() + p.slice(1)).join('');
const attrs = o => Object.entries(o).map(([k, v]) => `${k}="${v}"`).join(' ');
const names = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = {};
for (const n of names) {
  const node = lucide[pascal(n)];
  if (!node) { console.error('missing icon: ' + n); process.exit(1); }
  out[n] = node[2].map(([tag, a]) => `<${tag} ${attrs(a)}/>`).join('');
}
process.stdout.write(JSON.stringify(out));
