/* QCM à réponse unique : place de la bonne réponse, et fidélité du corrigé. */
const {chromium} = require('playwright');
const path = require('path');
const fs = require('fs');
const URL = 'file://' + path.resolve('app_v230.html');
const BQ = JSON.parse(fs.readFileSync('banque_quiz.json', 'utf8'));
const ORIG = {}; BQ.q.forEach(q => ORIG[q.id] = q);

let KO = 0;
const ok = (c, t, d) => { console.log((c?'  ✓ ':'  ✗ ')+t+(d?'  — '+d:'')); if(!c) KO++; };
const L = 'ABCD';

(async () => {
  const nav = await chromium.launch({args:['--no-sandbox']});
  const ctx = await nav.newContext({viewport:{width:1440,height:900}});
  const page = await ctx.newPage();
  const errs = []; page.on('dialog', d => d.accept());
  page.on('pageerror', m => errs.push(m.message));
  page.on('console', m => { if(m.type()==='error') errs.push(m.text()); });
  await page.goto(URL, {timeout:180000, waitUntil:'domcontentloaded'});
  await page.waitForTimeout(4500);
  await page.evaluate(()=>{ window.showPg('quiz'); window.__ECO_QUIZ.oublier(); });
  await page.waitForTimeout(600);

  /* ============== 1. répartition de la bonne réponse sur beaucoup de séries */
  console.log('\n1. Où tombe la bonne réponse');
  const avant = {};
  BQ.q.filter(q => q.type === 'qcm').forEach(q => {
    avant[L[q.ans]] = (avant[L[q.ans]] || 0) + 1; });
  const totA = Object.values(avant).reduce((a,b)=>a+b,0);
  console.log('    banque telle quelle : ' +
    L.split('').map(k => `${k} ${((avant[k]||0)/totA*100).toFixed(1)} %`).join(' · '));

  const tir = await page.evaluate(()=>{
    const q = window.__ECO_QUIZ;
    const qcm = q.banque.filter(x => x.type === 'qcm');
    const out = [], series = [];
    for(let s = 0; s < 80; s++){
      const lot = [];
      for(let i = 0; i < 20; i++) lot.push(qcm[Math.floor(Math.random()*qcm.length)]);
      q.lancer(lot);
      const p = q.rejouer();
      const lettres = p.l.map(x => x.ans);
      series.push(lettres);
      lettres.forEach(a => out.push(a));
    }
    return {out:out, series:series};
  });
  const c = {}; tir.out.forEach(a => c[L[a]] = (c[L[a]]||0) + 1);
  const n = tir.out.length;
  console.log('    après mélange (' + n + ' tirages) : ' +
    L.split('').map(k => `${k} ${c[k]||0} (${((c[k]||0)/n*100).toFixed(1)} %)`).join(' · '));
  const ecart = Math.max(...L.split('').map(k => Math.abs((c[k]||0)/n - .25)));
  ok(ecart < .02, `chaque lettre entre 23 et 27 % (écart max ${(ecart*100).toFixed(1)} pt)`);
  ok((c.B||0)/n < .30, `B ne domine plus (${((c.B||0)/n*100).toFixed(1)} % contre 80,9 % avant)`);

  /* par série de 20 : aucune lettre ne doit écraser les autres */
  const pires = tir.series.map(s => {
    const d = {}; s.forEach(a => d[a] = (d[a]||0)+1);
    return Math.max(...[0,1,2,3].map(i => d[i]||0)); });
  const pire = Math.max(...pires);
  const moy = pires.reduce((a,b)=>a+b,0)/pires.length;
  ok(moy <= 7.2 && pire <= 12,
     `dans une série de 20, la lettre la plus fréquente sort ${moy.toFixed(1)} fois en moyenne ` +
     `(au pire ${pire}) — un tirage sans mémoire donnerait 7,5`);

  /* pas d'ordre prévisible : la lettre suivante ne doit pas être déductible */
  const paires = {};
  for(let i = 1; i < tir.out.length; i++){
    const k = tir.out[i-1] + '>' + tir.out[i];
    paires[k] = (paires[k]||0) + 1;
  }
  const att = tir.out.length / 16;
  const dev = Math.max(...Object.values(paires).map(v => Math.abs(v - att) / att));
  ok(dev < .45, `aucun enchaînement de deux lettres ne se détache (écart max ${(dev*100).toFixed(0)} %)`);
  const suiteId = tir.series.filter(s => s.every((v,i) => i === 0 || v === (s[i-1]+1)%4)).length;
  ok(suiteId === 0, 'aucune série ne suit un cycle A→B→C→D');

  /* ============ 2. le contenu suit la lettre : vérification sur toute la banque */
  console.log('\n2. Le contenu des propositions suit le mélange');
  const audit = await page.evaluate(()=>{
    const q = window.__ECO_QUIZ;
    const qcm = q.banque.filter(x => x.type === 'qcm');
    const out = [];
    for(let i = 0; i < qcm.length; i += 40){
      q.lancer(qcm.slice(i, i + 40));
      q.rejouer().l.forEach(x => out.push({id:x.id, opts:x.opts, ans:x.ans, why:x.why}));
    }
    return out;
  });
  ok(audit.length === BQ.q.filter(x=>x.type==='qcm').length,
     `${audit.length} QCM passés au mélange`);
  let memeLot = 0, memeBonne = 0, memeWhy = 0, bouge = 0;
  audit.forEach(a => {
    const o = ORIG[a.id];
    if([...a.opts].sort().join('§') === [...o.opts].sort().join('§')) memeLot++;
    if(a.opts[a.ans] === o.opts[o.ans]) memeBonne++;
    if(a.ans !== o.ans) bouge++;
    /* chaque explication doit rester collée à sa proposition */
    let bon = true;
    if(o.why && o.why.length){
      for(let p = 0, k = 0; p < a.opts.length; p++){
        if(p === a.ans) continue;
        const vieil = o.opts.indexOf(a.opts[p]);
        const k0 = vieil < o.ans ? vieil : vieil - 1;
        if(a.why[k] !== o.why[k0]) bon = false;
        k++;
      }
    }
    if(bon) memeWhy++;
  });
  ok(memeLot === audit.length, 'les propositions sont les mêmes, seulement remises dans un autre ordre');
  ok(memeBonne === audit.length, 'la bonne réponse reste la même proposition, quelle que soit sa lettre');
  ok(memeWhy === audit.length, 'chaque « pourquoi c’est faux » reste attaché à sa proposition');
  console.log(`    ${bouge} QCM sur ${audit.length} changent de lettre (${(bouge/audit.length*100).toFixed(0)} %)`);

  /* ======================= 3. dans l'interface : validation et corrigé */
  console.log('\n3. Dans l’interface : on répond, on valide, on lit le corrigé');
  await page.evaluate(()=>{ window.__ECO_QUIZ.oublier(); window.__ECO_QUIZ.accueil(); });
  await page.waitForTimeout(400);
  await page.evaluate(()=>{
    const q = window.__ECO_QUIZ;
    q.F.type = ['qcm']; q.F.n = 30; q.F.perso = true; q.accueil(); });
  await page.waitForTimeout(400);
  await page.click('#qz-start');
  await page.waitForTimeout(500);

  let justes = 0, faux = 0, soucis = [];
  for(let i = 0; i < 30; i++){
    const q = await page.evaluate(()=>{
      const p = window.__ECO_QUIZ.rejouer();
      if(!p || p.i >= p.l.length) return null;
      const x = p.l[p.i];
      return {id:x.id, ans:x.ans, opts:x.opts, enonce:x.q};
    });
    if(!q) break;
    const o = ORIG[q.id];
    /* une question sur trois : on clique exprès une mauvaise proposition */
    const expres = (i % 3 === 2);
    const cible = expres ? (q.ans + 1) % q.opts.length : q.ans;
    /* on clique la proposition par son TEXTE, pas par sa lettre */
    const texte = q.opts[cible];
    const clique = await page.evaluate(t => {
      const b = [].slice.call(document.querySelectorAll('#qz-opts .qz-opt'))
        .filter(x => x.innerText.replace(/^\s*[A-F]\s*/,'').trim() === t.trim())[0];
      if(!b) return -1;
      b.click();
      return Number(b.getAttribute('data-i'));
    }, texte);
    if(clique < 0){ soucis.push('proposition introuvable : ' + q.enonce.slice(0,40)); break; }
    await page.waitForTimeout(60);
    await page.click('#qz-val');
    await page.waitForTimeout(160);
    const r = await page.evaluate(()=>{
      const p = window.__ECO_QUIZ.rejouer();
      const d = p.rep[p.rep.length - 1];
      const corr = document.querySelector('#qz-corr .qz-corr');
      const oks = [].slice.call(document.querySelectorAll('#qz-opts .qz-opt.ok'))
        .map(b => Number(b.getAttribute('data-i')));
      return {bon:d.bon, txt:corr ? corr.innerText.replace(/\s+/g,' ') : '',
              oks:oks};
    });
    const lettre = L[q.ans];
    const attendu = !expres;
    if(r.bon !== attendu) soucis.push(
      `${expres?'mauvaise':'bonne'} réponse jugée ${r.bon?'juste':'fausse'} — ${q.enonce.slice(0,50)}`);
    if(!new RegExp('Réponse\\s*:\\s*' + lettre + '\\.').test(r.txt)) soucis.push(
      `le corrigé n’annonce pas « Réponse : ${lettre}. » — ${r.txt.slice(0,70)}`);
    if(r.oks.length !== 1 || r.oks[0] !== q.ans) soucis.push(
      `la proposition surlignée n’est pas ${lettre} — ${JSON.stringify(r.oks)}`);
    if(q.opts[q.ans] !== o.opts[o.ans]) soucis.push(
      `la bonne proposition a changé de texte — ${q.enonce.slice(0,50)}`);
    if(expres) faux++; else justes++;
    const s = await page.$('#qz-suite');
    if(!s) break;
    await s.click();
    await page.waitForTimeout(130);
  }
  ok(justes === 20 && faux === 10, `${justes} bonnes réponses et ${faux} erreurs volontaires jouées`);
  ok(soucis.length === 0, 'validation, surlignage et corrigé suivent la bonne proposition',
     soucis.slice(0,3).join(' | '));

  const bilan = await page.evaluate(()=>{
    const z = document.querySelector('#pg-quiz .qz');
    return z ? z.innerText.replace(/\s+/g,' ').slice(0, 130) : ''; });
  console.log('    ' + bilan);
  ok(/20\s*\/\s*30|20 sur 30|66|67/.test(bilan), 'le bilan compte 20 réussites sur 30', bilan.slice(0,90));

  /* ============ 4. trois séries répondues juste à chaque fois : 100 % attendu */
  console.log('\n4. Trois séries répondues correctement de bout en bout');
  for(const mode of ['entrainement', 'examen', 'entrainement']){
    await page.evaluate(m => {
      const q = window.__ECO_QUIZ;
      q.oublier(); q.F.mode = m; q.F.type = ['qcm']; q.F.n = 20; q.F.perso = true;
      q.accueil(); }, mode);
    await page.waitForTimeout(400);
    await page.click('#qz-start');
    await page.waitForTimeout(450);
    const lettres = [];
    for(let i = 0; i < 20; i++){
      const q = await page.evaluate(()=>{
        const p = window.__ECO_QUIZ.rejouer();
        if(!p || p.i >= p.l.length) return null;
        return {ans:p.l[p.i].ans, t:p.l[p.i].opts[p.l[p.i].ans]}; });
      if(!q) break;
      lettres.push(L[q.ans]);
      await page.evaluate(t => {
        const b = [].slice.call(document.querySelectorAll('#qz-opts .qz-opt'))
          .filter(x => x.innerText.replace(/^\s*[A-F]\s*/,'').trim() === t.trim())[0];
        if(b) b.click(); }, q.t);
      await page.waitForTimeout(50);
      await page.click('#qz-val');
      await page.waitForTimeout(140);
      const s = await page.$('#qz-suite');
      if(!s) break;
      await s.click();
      await page.waitForTimeout(120);
    }
    const score = await page.evaluate(()=>{
      const p = window.__ECO_QUIZ.rejouer();
      return {n:p.rep.length, bons:p.rep.filter(r => r.bon).length}; });
    const d = {}; lettres.forEach(k => d[k] = (d[k]||0) + 1);
    ok(score.bons === score.n && score.n === 20,
       `mode ${mode} : ${score.bons} / ${score.n} — aucune réponse juste comptée fausse`);
    console.log('    lettres de cette série : ' + lettres.join(' ') +
      '  (' + L.split('').map(k => k + '×' + (d[k]||0)).join(' ') + ')');
  }

  console.log('\nerreurs console : ' + (errs.length ? errs.slice(0,5).join(' | ') : 'aucune'));
  console.log(KO ? `\n${KO} contrôle(s) en échec` : '\nTous les contrôles passent.');
  await ctx.close(); await nav.close();
  process.exit(KO ? 1 : 0);
})();
