/* Les écrans nouveaux ou modifiés, sur les trois formats. */
const {chromium} = require('playwright');
const path = require('path');
const URL = 'file://' + path.resolve('app_v228.html');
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
    await page.evaluate(()=>{ if(typeof window.showPg==='function') window.showPg('fc');
      window.__ECO_FC.effacer(); window.__ECO_FC.poser(); });
    await page.waitForTimeout(600);

    /* quelques cartes marquées pour peupler les compteurs */
    await page.evaluate(()=>{
      const f = window.__ECO_FC, L = f.cartesCh('4');
      L.slice(0, 9).forEach(function(k, j){
        f.vus[k.i] = Date.now();
        f.etats[k.i] = {n:0, v:1, d:j < 5 ? 1 : 3,
          du:Date.now() + (j < 5 ? 48e4 : 6048e5), t:Date.now()}; });
      try{ localStorage.setItem('eco-fc-v227', JSON.stringify(f.etats));
           localStorage.setItem('eco-fc-vus-v227', JSON.stringify(f.vus)); }catch(x){}
      f.vue('accueil');
    });
    await page.waitForTimeout(400);
    await page.screenshot({path:`_s228_${e.nom}_1accueil.png`});

    /* la liste « À revoir » depuis le compteur */
    await page.evaluate(()=>{
      const b = document.querySelector('#pg-fc .fx-cc[data-st=revoir]'); if(b) b.click(); });
    await page.waitForTimeout(600);
    const nb = await page.evaluate(()=>document.querySelectorAll('#pg-fc .fx-it').length);
    const deb = await page.evaluate(()=>{
      const z = document.querySelector('#pg-fc .fx-nb'); return z ? z.innerText : ''; });
    await page.screenshot({path:`_s228_${e.nom}_2liste.png`, fullPage:false});

    /* l'écran de choix quand la réserve est courte */
    await page.evaluate(()=>{
      const f = window.__ECO_FC, L = f.cartesCh('4');
      L.slice(0, L.length - 12).forEach(function(k){ f.vus[k.i] = Date.now(); });
      try{ localStorage.setItem('eco-fc-vus-v227', JSON.stringify(f.vus)); }catch(x){}
      f.vue('accueil');
      f.demarrer('new', {an:0, ch:'4', ty:[]});
    });
    await page.waitForTimeout(600);
    await page.screenshot({path:`_s228_${e.nom}_3offre.png`});
    const off = await page.evaluate(()=>{
      const z = document.querySelector('#pg-fc .fx-offre');
      return z ? {h:Math.round(z.getBoundingClientRect().height),
                  w:Math.round(z.getBoundingClientRect().width)} : null; });

    /* révision : recto puis verso */
    await page.click('#pg-fc [data-o=court]');
    await page.waitForTimeout(500);
    await page.screenshot({path:`_s228_${e.nom}_4recto.png`});
    await page.click('#pg-fc [data-a=voir]');
    await page.waitForTimeout(400);
    await page.screenshot({path:`_s228_${e.nom}_5verso.png`});

    const deborde = await page.evaluate(()=>document.documentElement.scrollWidth >
      document.documentElement.clientWidth + 1);
    console.log(`[${e.nom}] liste à revoir=${nb} (${deb.trim()}) · offre=${JSON.stringify(off)}` +
      ` · débordement horizontal=${deborde} · erreurs=${errs.length ? errs.slice(0,2).join(' | ') : 'aucune'}`);
    await ctx.close();
  }
  await nav.close();
})();
