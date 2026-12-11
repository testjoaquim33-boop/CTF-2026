// Convertit chaque bloc .fig d'un fichier HTML de schémas en image PNG (x2 pour l'impression A4)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const [html, prefix] = process.argv.slice(2); const b = await chromium.launch(); const pg = await b.newPage({ deviceScaleFactor: 2, viewport: { width: 1140, height: 900 } });
  await pg.goto('file://' + path.resolve(html)); const ids = await pg.$$eval('.fig', e => e.map(x => x.id));
  for (const id of ids) await (await pg.$('#' + id)).screenshot({ path: path.join(__dirname, '..', 'images', `${prefix}_${id}.png`) });
  console.log(ids.join(' ')); await b.close(); })();
