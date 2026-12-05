// Usage: node tools/precompute_groups.js 3c4e 4c4e ...  (rewrites data/<name>.grp.txt; rerun after changing data/ or the grouping in logic.js)
// precompute grouping of every table cell at length 7; output: lines "i:item,item,..." in group order,
// item = base36 index into solsFree(D,i,7), plus ".h" (base36 position of its host) for a variant
const fs = require('fs'), R = require(__dirname + '/../logic.js');
for (const name of process.argv.slice(2)) {
  const t0 = Date.now();
  const D = R.buildDrm(name, fs.readFileSync(`${__dirname}/../data/${name.split('_')[0]}.txt`, 'utf8'));
  const rows = R.buildTable(D), done = new Set(), out = [];
  for (const r of rows) for (const c of r.cols) {
    if (c.same || c.opt > 7 || done.has(c.i)) continue; done.add(c.i);
    const list = R.solsFree(D, c.i, 7); list.forEach((s, o) => s.o = o);
    const g = R.group(list), pos = new Map(g.map((s, p) => [s, p]));
    out.push(c.i.toString(36) + ':' + g.map(s => s.o.toString(36) + (s.main ? '' : '.' + pos.get(s.of).toString(36))).join(','));
  }
  fs.writeFileSync(`${__dirname}/../data/${name}.grp.txt`, out.join('\n') + '\n');
  console.log(name, rows.length, 'rows', out.length, 'cells', ((Date.now() - t0) / 1000).toFixed(1) + 's');
}
