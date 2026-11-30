/* Quiz IA : les quatre raccourcis et le nombre personnalisé. */
const {chromium} = require('playwright');
const path = require('path');
const URL = 'file://' + path.resolve('app_v229.html');
let KO = 0;
const ok = (c, t, d) => { console.log((c?'  ✓ ':'  ✗ ')+t+(d?'  — '+d:'')); if(!c) KO++; };

async function quizPage(page){
  await page.evaluate(()=>{ if(typeof window.showPg==='function') window.showPg('quiz');
    window.__ECO_QUIZ.accueil(); });
  await page.waitForTimeout(800);
}
const chips = page => page.evaluate(()=>
  [].slice.call(document.querySelectorAll('#qz-n [data-n]')).map(b => ({
    v:b.getAttribute('data-n'), t:b.innerText.replace(/\s+/g,' ').trim(),
    on:b.classList.contains('on')})));
/* joue une série jusqu'au bilan et renvoie le nombre de questions vues */
async function jouer(page, max){
  const vues = new Set();
  for(let i = 0; i < max + 5; i++){
    const q = await page.evaluate(()=>{
      const z = document.querySelector('#pg-quiz .qz-q, #pg-quiz .qz-enonce');
      const m = document.querySelector('#pg-quiz .qz-meta');
      return z ? {q:z.innerText.trim().slice(0,90),
                  m:m ? m.innerText.replace(/\s+/g,' ') : ''} : null; });
    if(!q) break;
    vues.add(q.q);
    /* on répond au hasard puis on passe à la suite */
    const rep = await page.$('#pg-quiz .qz-opt, #pg-quiz [data-opt]');
    if(rep) await rep.click();
    else {
      const champ = await page.$('#pg-quiz textarea, #pg-quiz input[type=text]');
      if(champ) await champ.fill('réponse');
    }
    await page.waitForTimeout(80);
    const val = await page.$('#pg-quiz #qz-val, #pg-quiz [data-a=valider]');
    if(val) await val.click();
    await page.waitForTimeout(140);
    const suiv = await page.$('#pg-quiz #qz-next, #pg-quiz [data-a=suite]');
    if(suiv) await suiv.click();
    await page.waitForTimeout(140);
  }
  return vues;
}

(async () => {
  const nav = await chromium.launch({args:['--no-sandbox']});
  const ctx = await nav.newContext({viewport:{width:1440,height:900}});
  const page = await ctx.newPage();
  const errs = []; page.on('pageerror', m => errs.push(m.message));
  page.on('console', m => { if(m.type()==='error') errs.push(m.text()); });
  await page.goto(URL, {timeout:180000, waitUntil:'domcontentloaded'});
  await page.waitForTimeout(4500);
  await quizPage(page);

  /* --- les quatre raccourcis sont intacts */
  console.log('\n1. Le sélecteur');
  const L = await chips(page);
  console.log('    ' + L.map(c => `${c.t}${c.on?' [actif]':''}`).join(' · '));
  ok(L.length === 5, `${L.length} boutons`, 'attendu 4 raccourcis + 1 personnalisé');
  ok(['10','15','20','30'].every((v,i) => L[i] && L[i].v === v),
     'les raccourcis 10, 15, 20 et 30 sont là, dans cet ordre');
  ok(L[4] && L[4].v === 'perso' && /personnalis/i.test(L[4].t),
     'l’option « Nombre personnalisé » est ajoutée à côté');
  ok(L[1].on && !L[4].on, 'la sélection par défaut reste 15');
  const champAvant = await page.$('#qz-nperso');
  ok(!champAvant, 'aucun champ de saisie tant que l’option n’est pas choisie');

  /* --- chaque raccourci continue de fonctionner */
  for(const v of ['10','20','30','15']){
    await page.click(`#qz-n [data-n="${v}"]`);
    await page.waitForTimeout(250);
    const c = await chips(page);
    const n = await page.evaluate(()=>window.__ECO_QUIZ.F.n);
    ok(c.find(x => x.v === v).on && !c.find(x => x.v === 'perso').on,
       `le raccourci ${v} reste sélectionnable` + (n !== null ? ` (n=${n})` : ''));
  }

  /* --- le nombre personnalisé */
  console.log('\n2. Le nombre personnalisé');
  await page.click('#qz-n [data-n="perso"]');
  await page.waitForTimeout(300);
  const champ = await page.$('#qz-nperso');
  ok(!!champ, 'le champ de saisie apparaît');
  const attrs = await page.evaluate(()=>{
    const c = document.getElementById('qz-nperso');
    return c ? {type:c.type, min:c.min, max:c.max,
                focus:document.activeElement === c, v:c.value} : null; });
  console.log('    ' + JSON.stringify(attrs));
  ok(attrs && attrs.type === 'number' && attrs.min === '1',
     'champ numérique borné à partir de 1');
  ok(attrs && attrs.focus, 'le curseur est placé dans le champ');

  for(const n of ['7', '25', '40', '1', '3']){
    await page.fill('#qz-nperso', n);
    await page.waitForTimeout(220);
    const etat = await page.evaluate(()=>{
      const s = document.querySelector('#qz-n [data-n="perso"] small');
      const f = window.__ECO_QUIZ.F;
      return {n:f.n, perso:f.perso, etiq:s ? s.textContent : null}; });
    ok(etat.n === Number(n) && etat.perso === true && etat.etiq === n,
       `saisie de ${n} : retenue (n=${etat.n}, étiquette « ${etat.etiq} »)`);
  }
  /* bornes */
  await page.fill('#qz-nperso', '0');
  await page.evaluate(()=>document.getElementById('qz-nperso').blur());
  await page.waitForTimeout(250);
  let b = await page.evaluate(()=>({v:document.getElementById('qz-nperso').value,
    n:window.__ECO_QUIZ.F.n}));
  ok(b.n === 1 && b.v === '1', `0 est ramené à 1 (champ « ${b.v} »)`);
  await page.fill('#qz-nperso', '99999');
  await page.evaluate(()=>document.getElementById('qz-nperso').blur());
  await page.waitForTimeout(250);
  const max = await page.evaluate(()=>Number(document.getElementById('qz-nperso').max));
  b = await page.evaluate(()=>({v:document.getElementById('qz-nperso').value,
    n:window.__ECO_QUIZ.F.n}));
  ok(b.n === max && Number(b.v) === max,
     `un nombre trop grand est ramené à la taille de la banque (${max})`);

  /* --- la saisie survit à un changement de filtre, puis retour aux raccourcis */
  await page.fill('#qz-nperso', '7');
  await page.evaluate(()=>document.getElementById('qz-nperso').blur());
  await page.waitForTimeout(200);
  const unCh = await page.$('#qz-ch [data-ch]');
  if(unCh){ await unCh.click(); await page.waitForTimeout(400); }
  const apresFiltre = await page.evaluate(()=>{
    const c = document.getElementById('qz-nperso');
    const f = window.__ECO_QUIZ.F;
    return {champ:c ? c.value : null, n:f.n, perso:f.perso}; });
  ok(apresFiltre.perso && apresFiltre.n === 7 && apresFiltre.champ === '7',
     'le nombre personnalisé survit à un changement de filtre',
     JSON.stringify(apresFiltre));
  if(unCh){ await page.click('#qz-ch [data-ch].on'); await page.waitForTimeout(400); }
  await page.click('#qz-n [data-n="20"]');
  await page.waitForTimeout(250);
  const retour = await page.evaluate(()=>({
    champ:!!document.getElementById('qz-nperso'),
    f:window.__ECO_QUIZ.F}));
  ok(!retour.champ && retour.f.n === 20 && retour.f.perso === false,
     'revenir à un raccourci referme le champ et reprend sa valeur');

  /* --- une série de 7 questions se déroule vraiment */
  console.log('\n3. Une série au nombre demandé');
  for(const n of [7, 25]){
    await page.evaluate(()=>{ window.__ECO_QUIZ.oublier(); });
    await quizPage(page);
    await page.click('#qz-n [data-n="perso"]');
    await page.waitForTimeout(250);
    await page.fill('#qz-nperso', String(n));
    await page.evaluate(()=>document.getElementById('qz-nperso').blur());
    await page.waitForTimeout(200);
    await page.click('#qz-start');
    await page.waitForTimeout(500);
    const taille = await page.evaluate(()=>{
      const p = window.__ECO_QUIZ.rejouer(); return p ? p.l.length : null; });
    ok(taille === n, `série lancée avec ${taille} questions`, 'demandé ' + n);
    const meta = await page.evaluate(()=>{
      const m = document.querySelector('#pg-quiz .qz-top');
      return m ? m.innerText.replace(/\s+/g,' ') : ''; });
    console.log('    ' + meta);
    ok(meta.indexOf('1 / ' + n) >= 0, `l’écran annonce « 1 / ${n} »`, meta);
    await page.evaluate(()=>window.__ECO_QUIZ.accueil());
    await page.waitForTimeout(400);
  }

  /* --- la touche Entrée démarre */
  console.log('\n4. Raccourci clavier');
  await page.evaluate(()=>{ window.__ECO_QUIZ.oublier(); });
  await quizPage(page);
  await page.click('#qz-n [data-n="perso"]');
  await page.waitForTimeout(250);
  await page.fill('#qz-nperso', '12');
  await page.press('#qz-nperso', 'Enter');
  await page.waitForTimeout(600);
  const parEntree = await page.evaluate(()=>{
    const p = window.__ECO_QUIZ.rejouer(); return p ? p.l.length : null; });
  ok(parEntree === 12, `Entrée démarre une série de ${parEntree} questions`);

  console.log('\nerreurs console : ' + (errs.length ? errs.slice(0,5).join(' | ') : 'aucune'));
  console.log(KO ? `\n${KO} contrôle(s) en échec` : '\nTous les contrôles passent.');
  await ctx.close(); await nav.close();
  process.exit(KO ? 1 : 0);
})();
