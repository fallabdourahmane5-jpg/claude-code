// Extrait un littéral de données d'une couche de l'application et l'écrit en JSON.
import { readFileSync, writeFileSync } from 'node:fs';
import vm from 'node:vm';

const [app, idd, nom, sortie] = process.argv.slice(2);
const S = readFileSync(app, 'utf8');
const i = S.indexOf(`<script id="${idd}"`);
if (i < 0) { console.error('script introuvable : ' + idd); process.exit(1); }
const e = S.indexOf('</script>', i);
const src = S.slice(i, e);

const m = new RegExp(`(?:var|const|let)\\s+${nom}\\s*=\\s*([\\[{])`).exec(src);
if (!m) { console.error('variable introuvable : ' + nom); process.exit(1); }
const d = m.index + m[0].length - 1;
const ouvre = src[d], ferme = ouvre === '[' ? ']' : '}';
let prof = 0, j = d, chaine = null, ech = false;
for (; j < src.length; j++) {
  const c = src[j];
  if (chaine) {
    if (ech) ech = false;
    else if (c === '\\') ech = true;
    else if (c === chaine) chaine = null;
  } else if (c === '"' || c === "'" || c === '`') chaine = c;
  else if (c === ouvre) prof++;
  else if (c === ferme) { prof--; if (prof === 0) break; }
}
const litteral = src.slice(d, j + 1);
const val = vm.runInNewContext('(' + litteral + ')', Object.create(null), {timeout: 20000});
writeFileSync(sortie, JSON.stringify(val));
const n = Array.isArray(val) ? val.length : Object.keys(val).length;
console.log(`${idd}.${nom} → ${sortie} (${Array.isArray(val) ? 'array' : 'objet'}, ${n} entrées, ${litteral.length} octets)`);
