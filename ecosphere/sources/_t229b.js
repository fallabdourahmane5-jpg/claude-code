/* Le sélecteur sur les trois formats, et la réserve insuffisante. */
const {chromium} = require('playwright');
const path = require('path');
const URL = 'file://' + path.resolve('app_v229.html');
const ECRANS = [
  {nom:'tel',  v:{width:390,height:844}},
  {nom:'ipad', v:{width:834,height:1112}},
  {nom:'ordi', v:{width:1440,height:900}},
];
(async () => {
  const nav = await chromium.launch({args:['--no-sandbox']});
  for(const e of ECRANS){
    const ctx = await nav.newContext({viewport:e.v, deviceScaleFactor:2});
    const page = await ctx.newPage();
    const errs = []; page.on('pageerror', m => errs.push(m.message));
    page.on('console', m => { if(m.type()==='error') errs.push(m.text()); });
    await page.goto(URL, {timeout:180000, waitUntil:'domcontentloaded'});
    await page.waitForTimeout(4500);
    await page.evaluate(()=>{ window.showPg('quiz'); window.__ECO_QUIZ.oublier();
      window.__ECO_QUIZ.accueil(); });
    await page.waitForTimeout(700);
    await page.click('#qz-n [data-n="perso"]');
    await page.waitForTimeout(300);
    await page.fill('#qz-nperso', '7');
    await page.evaluate(()=>document.getElementById('qz-nperso').blur());
    await page.waitForTimeout(250);
    const c = await page.$('#qz-n');
    const carte = await page.evaluateHandle(()=>document.getElementById('qz-n')
      .closest('.qz-card'));
    await carte.asElement().screenshot({path:`_s229_${e.nom}_selecteur.png`});
    const deborde = await page.evaluate(()=>document.documentElement.scrollWidth >
      document.documentElement.clientWidth + 1);
    const bo = await page.evaluate(()=>{
      const i = document.getElementById('qz-nperso').getBoundingClientRect();
      const z = document.getElementById('qz-n').getBoundingClientRect();
      return {champ:Math.round(i.width)+'×'+Math.round(i.height),
              chips:Math.round(z.height)}; });

    /* réserve insuffisante : un chapitre entier, 400 questions demandées */
    await page.evaluate(()=>{
      const q = window.__ECO_QUIZ;
      q.F.ch = ['4']; q.F.n = 400; q.F.perso = true; q.accueil(); });
    await page.waitForTimeout(400);
    await page.click('#qz-start');
    await page.waitForTimeout(500);
    const dlg = await page.evaluate(()=>{
      const d = document.getElementById('qz-dlg');
      return d ? d.innerText.replace(/\s+/g,' ').slice(0, 220) : null; });
    if(e.nom === 'ordi' && dlg) await page.screenshot({path:'_s229_reserve.png'});
    console.log(`[${e.nom}] champ=${bo.champ} chips=${bo.chips}px · débordement=${deborde}` +
      ` · erreurs=${errs.length ? errs.slice(0,2).join(' | ') : 'aucune'}`);
    console.log(`   réserve : ${dlg || 'AUCUN DIALOGUE'}`);
    await ctx.close();
  }
  await nav.close();
})();
