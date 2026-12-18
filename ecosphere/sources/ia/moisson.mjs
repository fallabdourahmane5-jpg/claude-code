import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import { writeFileSync } from 'node:fs';
const b = await chromium.launch({args:['--no-sandbox']});
const p = await b.newPage();
await p.goto('file:///home/user/claude-code/ecosphere/versions/app_v234.html', {waitUntil:'load', timeout:180000});
await p.waitForTimeout(14000);
for (const [nom, fich] of [['FC_DATA','fiches.json'], ['SUBJECTS_BANK_PREMIUM','sujets.json'], ['AUTHORS','auteurs.json']]) {
  const v = await p.evaluate((n) => eval(n), nom);
  writeFileSync(fich, JSON.stringify(v));
  console.log(`${nom} → ${fich} : ${v.length} entrées`);
  console.log('   ', JSON.stringify(v[0]).slice(0, 420));
}
await b.close();
