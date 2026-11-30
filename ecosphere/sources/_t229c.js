/* Une série jouée jusqu'au bilan, aux quatre raccourcis puis à 7. */
const {chromium}=require('playwright');const path=require('path');
let KO=0;const ok=(c,t,d)=>{console.log((c?'  ✓ ':'  ✗ ')+t+(d?'  — '+d:''));if(!c)KO++;};

async function serie(page, lancer){
  await page.evaluate(()=>{window.__ECO_QUIZ.oublier();window.__ECO_QUIZ.accueil();});
  await page.waitForTimeout(400);
  await lancer();
  await page.waitForTimeout(500);
  const vues=[];
  for(let i=0;i<120;i++){
    const etat=await page.evaluate(()=>{
      const q=document.querySelector('#pg-quiz .qz-q');
      if(!q) return null;
      const t=document.querySelector('#pg-quiz .qz-top');
      return {q:q.innerText.trim().slice(0,70),
              c:t?t.innerText.replace(/\s+/g,' ').match(/(\d+) \/ (\d+)/):null};});
    if(!etat) break;
    vues.push(etat.q);
    /* répondre : un choix, ou du texte, ou rien (assoc) */
    const o=await page.$('#pg-quiz #qz-opts .qz-opt');
    if(o) await o.click();
    const ta=await page.$('#pg-quiz #qz-txt');
    if(ta) await ta.fill('réponse rédigée pour le test');
    await page.evaluate(()=>{            /* associations : un choix par ligne */
      const z=document.getElementById('qz-assoc'); if(!z) return;
      z.querySelectorAll('select').forEach(function(s){
        if(s.options.length>1){ s.value=s.options[1].value;
          s.dispatchEvent(new Event('change',{bubbles:true})); } });});
    await page.waitForTimeout(50);
    await page.click('#pg-quiz #qz-val');
    await page.waitForTimeout(130);
    const s=await page.$('#pg-quiz #qz-suite');
    if(!s) break;
    await s.click();
    await page.waitForTimeout(130);
  }
  const fin=await page.evaluate(()=>{
    const z=document.querySelector('#pg-quiz .qz');
    return z?z.innerText.replace(/\s+/g,' ').slice(0,150):'';});
  return {vues:vues, fin:fin};
}

(async()=>{
const nav=await chromium.launch({args:['--no-sandbox']});
const ctx=await nav.newContext({viewport:{width:1440,height:900}});
const page=await ctx.newPage();const errs=[];
page.on('dialog',d=>d.accept());
page.on('pageerror',m=>errs.push(m.message));
page.on('console',m=>{if(m.type()==='error')errs.push(m.text());});
await page.goto('file://'+path.resolve('app_v229.html'),{timeout:180000,waitUntil:'domcontentloaded'});
await page.waitForTimeout(4500);
await page.evaluate(()=>{window.showPg('quiz');});
await page.waitForTimeout(700);

for(const n of [10,15,20,30]){
  const r=await serie(page, async()=>{
    await page.click(`#qz-n [data-n="${n}"]`);await page.waitForTimeout(200);
    await page.click('#qz-start');});
  ok(r.vues.length===n, `raccourci ${n} : ${r.vues.length} questions jouées jusqu’au bout`);
  ok(/[Bb]ilan|série|score|résultat/i.test(r.fin), `   bilan affiché`, r.fin.slice(0,80));
}
for(const n of [7,25,40]){
  const r=await serie(page, async()=>{
    await page.click('#qz-n [data-n="perso"]');await page.waitForTimeout(200);
    await page.fill('#qz-nperso', String(n));
    await page.evaluate(()=>document.getElementById('qz-nperso').blur());
    await page.waitForTimeout(150);
    await page.click('#qz-start');});
  ok(r.vues.length===n, `nombre personnalisé ${n} : ${r.vues.length} questions jouées jusqu’au bout`);
  ok(new Set(r.vues).size===r.vues.length, `   aucune question répétée dans la série`);
  ok(/[Bb]ilan|série|score|résultat/i.test(r.fin), `   bilan affiché`, r.fin.slice(0,80));
}
console.log('\nerreurs : '+(errs.length?errs.slice(0,3).join(' | '):'aucune'));
console.log(KO?`\n${KO} contrôle(s) en échec`:'\nTous les contrôles passent.');
await nav.close();process.exit(KO?1:0);})();
