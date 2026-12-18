import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const b = await chromium.launch({args:['--no-sandbox']});
const p = await b.newPage();
await p.goto('file:///home/user/claude-code/ecosphere/versions/app_v234.html', {waitUntil:'load', timeout:180000});
await p.waitForTimeout(14000);
const r = await p.evaluate(() => {
  const out = {};
  for (const n of ['FC_DATA','CH_CONTENT','SUBJECTS_BANK_PREMIUM','AUTHORS','DEFS','RESUMES']) {
    try { const v = eval(n); out[n] = Array.isArray(v) ? ['array', v.length, JSON.stringify(v[0]||null).slice(0,300)]
                                                       : (v && typeof v === 'object') ? ['objet', Object.keys(v).length, Object.keys(v).slice(0,8)]
                                                       : [typeof v]; }
    catch (e) { out[n] = ['absent']; }
  }
  return out;
});
console.log(JSON.stringify(r, null, 1));
await b.close();
