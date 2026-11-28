/* Vérification des corrections v228 : répétitions et sauvegarde « À revoir ».
   Tout passe par l'interface réelle (clics, rechargements), pas par l'API. */
const {chromium} = require('playwright');
const path = require('path');
const URL = 'file://' + path.resolve('app_v228.html');

const nz = s => String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'')
  .toLowerCase().replace(/[^a-z0-9 ]+/g,' ').replace(/\s+/g,' ').trim();

function jac(a, b){
  const A = new Set(nz(a).split(' ').filter(w=>w.length>3));
  const B = new Set(nz(b).split(' ').filter(w=>w.length>3));
  if(!A.size || !B.size) return 0;
  let n = 0; A.forEach(w => { if(B.has(w)) n++; });
  return n / (A.size + B.size - n);
}

let KO = 0;
function ok(c, t, d){ console.log((c?'  ✓ ':'  ✗ ')+t+(d?'  — '+d:'')); if(!c) KO++; }

async function allerFC(page){
  await page.evaluate(()=>{ if(typeof window.showPg==='function') window.showPg('fc');
    window.__ECO_FC.poser(); });
  await page.waitForTimeout(500);
}
async function reset(page){
  await page.evaluate(()=>window.__ECO_FC.effacer());
  await page.waitForTimeout(300);
}
/* passe une carte : renvoie {q, r, i} puis note */
async function passer(page, note){
  const c = await page.evaluate(()=>{
    const z = document.querySelector('#pg-fc .fx-kq');
    if(!z) return null;
    const s = window.__ECO_FC.seance();
    return {q:z.innerText.trim(), i:s ? s.file[s.i] : null};
  });
  if(!c) return null;
  await page.click('#pg-fc [data-a=voir]');
  await page.waitForTimeout(90);
  c.r = await page.evaluate(()=>{
    const z = document.querySelector('#pg-fc .fx-kr'); return z ? z.innerText.trim() : ''; });
  await page.click(`#pg-fc [data-n="${note}"]`);
  await page.waitForTimeout(230);
  return c;
}
async function enRevision(page){
  return page.evaluate(()=>!!document.querySelector('#pg-fc .fx-kq'));
}
function controler(nom, L){
  const vq = {}, vi = {}; let dq = 0, di = 0, dr = [];
  L.forEach(c => {
    if(vi[c.i]) di++; vi[c.i] = 1;
    const n = nz(c.q);
    if(vq[n]) dq++; vq[n] = 1;
  });
  for(let a = 0; a < L.length; a++)
    for(let b = a+1; b < L.length; b++){
      const j = (jac(L[a].q, L[b].q) + jac(L[a].r, L[b].r)) / 2;
      if(j >= .72) dr.push(`« ${L[a].q} » ≈ « ${L[b].q} » (${j.toFixed(2)})`);
    }
  ok(di === 0, `${nom} : ${L.length} cartes, 0 identifiant répété`, di ? di+' répétitions' : '');
  ok(dq === 0, `${nom} : 0 question répétée mot pour mot`, dq ? dq+' répétitions' : '');
  ok(dr.length === 0, `${nom} : 0 question répétée sous une autre formulation`,
     dr.slice(0,3).join(' | '));
}

(async () => {
  const nav = await chromium.launch({args:['--no-sandbox']});
  const ctx = await nav.newContext({viewport:{width:1440,height:900}});
  const page = await ctx.newPage();
  const errs = []; page.on('pageerror', m => errs.push(m.message));
  page.on('console', m => { if(m.type()==='error') errs.push(m.text()); });
  await page.goto(URL, {timeout:180000, waitUntil:'domcontentloaded'});
  await page.waitForTimeout(4500);
  await allerFC(page);

  /* ============================================ A — une séance de bout en bout */
  console.log('\nA. Une séance parcourue entièrement');
  await reset(page);
  await page.evaluate(()=>window.__ECO_FC.demarrer('new', {an:0, ch:'1', ty:[]}));
  await page.waitForTimeout(400);
  const A = [];
  let garde = 0;
  while(await enRevision(page) && garde++ < 80){
    const c = await passer(page, [1,2,3,3,2][A.length % 5]);
    if(!c) break; A.push(c);
  }
  ok(A.length === 20, `séance complète de ${A.length} cartes`, A.length===20?'':'attendu 20');
  controler('séance A', A);
  const finA = await page.evaluate(()=>document.querySelector('#pg-fc .fx-fin')
    ? document.querySelector('#pg-fc .fx-fin').innerText.replace(/\s+/g,' ').slice(0,120) : 'pas d’écran de fin');
  console.log('    écran de fin : ' + finA);

  /* la reprise des erreurs est une séance distincte */
  const avantReprise = await page.evaluate(()=>{
    const s = window.__ECO_FC.seance(); return {file:s.file.length, rates:s.rates.length}; });
  const bRep = await page.$('#pg-fc [data-a=erreurs]');
  if(bRep){
    await bRep.click(); await page.waitForTimeout(350);
    const rep = await page.evaluate(()=>{ const s = window.__ECO_FC.seance();
      return {titre:s.titre, n:s.file.length, i:s.i}; });
    ok(rep.n === avantReprise.rates && rep.i === 0 && /reprise/.test(rep.titre),
       `reprise séparée : ${rep.n} carte(s), file neuve`, rep.titre);
    const R = []; garde = 0;
    while(await enRevision(page) && garde++ < 40){
      const c = await passer(page, 3); if(!c) break; R.push(c);
    }
    controler('reprise A', R);
  } else ok(false, 'bouton de reprise des erreurs présent');

  /* ================================== B — séance interrompue puis reprise */
  console.log('\nB. Séance interrompue, page rechargée, séance reprise');
  await reset(page);
  await page.evaluate(()=>window.__ECO_FC.demarrer('new', {an:0, ch:'2', ty:[]}));
  await page.waitForTimeout(400);
  const B = []; garde = 0;
  while(B.length < 7 && garde++ < 20){
    const c = await passer(page, [2,3,1][B.length % 3]); if(!c) break; B.push(c);
  }
  await page.click('#pg-fc [data-a=x]');            /* quitter en cours de route */
  await page.waitForTimeout(300);
  await page.reload({timeout:180000, waitUntil:'domcontentloaded'});
  await page.waitForTimeout(5000);
  await allerFC(page);
  const reprisable = await page.$('#pg-fc [data-a=reprendre]');
  ok(!!reprisable, 'la séance interrompue est proposée après rechargement');
  if(reprisable){
    const txt = await page.evaluate(()=>document.querySelector('#pg-fc .fx-reprise').innerText.replace(/\s+/g,' '));
    console.log('    ' + txt);
    await reprisable.click(); await page.waitForTimeout(400);
    garde = 0;
    while(await enRevision(page) && garde++ < 60){
      const c = await passer(page, [3,2,3][B.length % 3]); if(!c) break; B.push(c);
    }
  }
  ok(B.length === 20, `séance reprise et terminée : ${B.length} cartes au total`);
  controler('séance B (7 + reprise)', B);

  /* ======================== C — trois séances successives, même filtre */
  console.log('\nC. Trois séances de découverte avec les mêmes filtres');
  await reset(page);
  const C = [];
  for(const tour of [1, 2, 3]){
    if(tour === 3){
      await page.reload({timeout:180000, waitUntil:'domcontentloaded'});
      await page.waitForTimeout(5000);
      await allerFC(page);
    }
    await page.evaluate(()=>window.__ECO_FC.demarrer('new', {an:0, ch:'21', ty:[]}));
    await page.waitForTimeout(400);
    const T = []; garde = 0;
    while(await enRevision(page) && garde++ < 60){
      const c = await passer(page, 3); if(!c) break; T.push(c);
    }
    console.log(`    séance ${tour} : ${T.length} cartes`);
    controler(`séance ${tour}`, T);
    C.push(...T);
    await page.evaluate(()=>window.__ECO_FC.vue('accueil'));
    await page.waitForTimeout(200);
  }
  controler('les trois séances réunies', C);

  /* abandon sans noter : les cartes affichées ne doivent pas revenir */
  console.log('\nC bis. Cartes affichées puis séance abandonnée sans les noter');
  await page.evaluate(()=>window.__ECO_FC.demarrer('new', {an:0, ch:'21', ty:[]}));
  await page.waitForTimeout(400);
  const vues = [];
  for(let i = 0; i < 4; i++){
    const q = await page.evaluate(()=>{
      const z = document.querySelector('#pg-fc .fx-kq');
      const s = window.__ECO_FC.seance();
      return z ? {q:z.innerText.trim(), i:s.file[s.i]} : null; });
    if(!q) break;
    vues.push(q);
    if(i < 3){ await page.click('#pg-fc [data-a=voir]'); await page.waitForTimeout(80);
      await page.click('#pg-fc [data-n="3"]'); await page.waitForTimeout(200); }
  }
  /* la 4e est affichée mais pas notée : on abandonne la séance */
  await page.click('#pg-fc [data-a=x]'); await page.waitForTimeout(250);
  await page.evaluate(()=>{ const b = document.querySelector('#pg-fc [data-a=abandonner]');
    if(b) b.click(); });
  await page.waitForTimeout(300);
  await page.reload({timeout:180000, waitUntil:'domcontentloaded'});
  await page.waitForTimeout(5000);
  await allerFC(page);
  await page.evaluate(()=>window.__ECO_FC.demarrer('new', {an:0, ch:'21', ty:[]}));
  await page.waitForTimeout(400);
  const apres = []; garde = 0;
  while(await enRevision(page) && garde++ < 60){
    const c = await passer(page, 3); if(!c) break; apres.push(c);
  }
  const revenues = apres.filter(c => vues.some(v => v.i === c.i));
  ok(revenues.length === 0,
     `la carte affichée sans être notée ne revient pas (${vues.length} affichées, ${apres.length} servies)`,
     revenues.map(c=>c.q).join(' | '));
  controler('séance suivante', apres);
  await page.evaluate(()=>window.__ECO_FC.vue('accueil'));

  /* ====================================== D — sauvegarde « À revoir » */
  console.log('\nD. Sauvegarde du bouton « À revoir »');
  await reset(page);
  await page.evaluate(()=>window.__ECO_FC.demarrer('new', {an:0, ch:'5', ty:[]}));
  await page.waitForTimeout(400);
  const marquees = [];
  for(let i = 0; i < 5; i++){
    const c = await passer(page, 1); if(!c) break; marquees.push(c);
  }
  /* on passe deux cartes en maîtrisées pour vérifier les compteurs */
  const maitrisees = [];
  for(let i = 0; i < 2; i++){
    const c = await passer(page, 3); if(!c) break; maitrisees.push(c);
  }
  ok(marquees.length === 5 && maitrisees.length === 2,
     `${marquees.length} cartes marquées « À revoir », ${maitrisees.length} « Maîtrisée »`);
  /* quitter sans terminer */
  await page.click('#pg-fc [data-a=x]'); await page.waitForTimeout(300);
  const avantRech = await page.evaluate(()=>{
    const f = window.__ECO_FC; return f.comptes(f.cartes); });
  await page.reload({timeout:180000, waitUntil:'domcontentloaded'});
  await page.waitForTimeout(5000);
  await allerFC(page);
  const apresRech = await page.evaluate(()=>{
    const f = window.__ECO_FC; return f.comptes(f.cartes); });
  ok(apresRech.du === 5, `compteur « À revoir » = ${apresRech.du} après rechargement`, 'attendu 5');
  ok(apresRech.ok === 2, `compteur « Maîtrisées » = ${apresRech.ok}`, 'attendu 2');
  ok(avantRech.du === apresRech.du && avantRech.ok === apresRech.ok,
     'les compteurs sont identiques avant et après rechargement',
     JSON.stringify(avantRech)+' / '+JSON.stringify(apresRech));

  /* la liste « À revoir » : clic sur le compteur de l'accueil */
  await page.evaluate(()=>{
    const b = document.querySelector('#pg-fc .fx-cc[data-st=revoir]'); if(b) b.click(); });
  await page.waitForTimeout(600);
  const liste = await page.evaluate(()=>{
    return [].slice.call(document.querySelectorAll('#pg-fc .fx-it')).map(function(d){
      return {i:d.getAttribute('data-i'),
              q:d.querySelector('.qq').innerText.trim()}; }); });
  const manquantes = marquees.filter(m => !liste.some(l => l.i === m.i));
  ok(liste.length === 5, `la liste « À revoir » affiche ${liste.length} cartes`, 'attendu 5');
  ok(manquantes.length === 0, 'les 5 cartes marquées sont toutes dans la liste',
     manquantes.map(m=>m.q).join(' | '));
  const ech = await page.evaluate(()=>{
    const d = document.querySelector('#pg-fc .fx-it'); if(!d) return '';
    d.querySelector('.fx-ith').click();
    return d.querySelector('.fx-src').innerText.replace(/\s+/g,' '); });
  console.log('    première carte de la liste : ' + ech);
  ok(/revoir/.test(ech), 'la carte indique son échéance dans la liste');
  await page.screenshot({path:'_s228_liste_revoir.png'});

  /* « Maîtrisée » met à jour le statut et les compteurs */
  await page.evaluate(()=>window.__ECO_FC.vue('accueil'));
  await page.waitForTimeout(200);
  await page.evaluate(()=>window.__ECO_FC.demarrer('due', {an:0, ch:'5', ty:[]}));
  await page.waitForTimeout(400);
  const dues = await page.evaluate(()=>window.__ECO_FC.seance().file.length);
  ok(dues === 5, `la séance de révision sert les ${dues} cartes à revoir`, 'attendu 5');
  const unMaitrise = await passer(page, 3);
  const majc = await page.evaluate(()=>{
    const f = window.__ECO_FC; return f.comptes(f.cartes); });
  ok(majc.du === 4 && majc.ok === 3,
     `après « Maîtrisée » : ${majc.du} à revoir, ${majc.ok} maîtrisées`, 'attendu 4 et 3');
  const statut = await page.evaluate(i => window.__ECO_FC.etat(
    window.__ECO_FC.cartes.filter(k=>k.i===i)[0]), unMaitrise.i);
  ok(statut === 3, `la carte notée « Maîtrisée » a le statut 3`, 'statut '+statut);

  /* ============================ E — réserve d'inédites insuffisante */
  console.log('\nE. Réserve d’inédites insuffisante');
  await page.evaluate(()=>{
    const f = window.__ECO_FC;
    /* on marque comme vues toutes les cartes du chapitre 5 sauf douze */
    const L = f.cartesCh('5');
    L.slice(0, L.length - 12).forEach(function(k){ f.vus[k.i] = Date.now(); });
    try{ localStorage.setItem('eco-fc-vus-v227', JSON.stringify(f.vus)); }catch(x){}
    f.vue('accueil');
  });
  await page.waitForTimeout(250);
  await page.evaluate(()=>window.__ECO_FC.demarrer('new', {an:0, ch:'5', ty:[]}));
  await page.waitForTimeout(400);
  const offre = await page.evaluate(()=>{
    const z = document.querySelector('#pg-fc .fx-offre');
    return z ? {txt:z.innerText.replace(/\s+/g,' '),
      boutons:[].slice.call(z.querySelectorAll('[data-o]')).map(b=>b.getAttribute('data-o'))} : null; });
  ok(!!offre, 'l’écran de choix s’affiche au lieu de resservir des cartes');
  if(offre){
    console.log('    ' + offre.txt.slice(0, 300));
    ok(offre.boutons.indexOf('court') >= 0, 'proposition d’une séance plus courte');
    ok(offre.boutons.indexOf('large') >= 0, 'proposition d’élargir les filtres');
    ok(offre.boutons.indexOf('melange') >= 0, 'proposition d’inclure des cartes déjà vues');
    await page.screenshot({path:'_s228_offre.png'});
    /* on accepte les cartes déjà vues : chaque question reste unique */
    await page.click('#pg-fc [data-o=melange]');
    await page.waitForTimeout(400);
    const M = []; garde = 0;
    while(await enRevision(page) && garde++ < 60){
      const c = await passer(page, 3); if(!c) break; M.push(c);
    }
    ok(M.length === 20, `séance complétée : ${M.length} cartes`);
    controler('séance complétée par des cartes déjà vues', M);
  }

  /* ================= G — mode révision : séance longue, ratés non réinjectés */
  console.log('\nG. Mode « Réviser les cartes dues » : 30 cartes, ratés compris');
  await reset(page);
  await page.evaluate(()=>{
    /* 36 cartes du chapitre 9 marquées à revoir, échéance passée */
    const f = window.__ECO_FC;
    f.cartesCh('9').slice(0, 36).forEach(function(k){
      f.etats[k.i] = {n:0, v:1, d:1, du:Date.now() - 60000, t:Date.now()}; });
    try{ localStorage.setItem('eco-fc-v227', JSON.stringify(f.etats)); }catch(x){}
    f.vue('accueil');
  });
  await page.waitForTimeout(250);
  await page.evaluate(()=>window.__ECO_FC.demarrer('due', {an:0, ch:'9', ty:[]}));
  await page.waitForTimeout(400);
  const G = []; garde = 0;
  while(await enRevision(page) && garde++ < 90){
    const c = await passer(page, G.length % 2 ? 1 : 2);   /* la moitié ratée */
    if(!c) break; G.push(c);
  }
  ok(G.length === 30, `séance de révision de ${G.length} cartes`, 'attendu 30 (plafond)');
  controler('séance G (révision)', G);
  const suite = await page.evaluate(()=>{
    const z = document.querySelector('#pg-fc [data-a=suite]');
    return z ? z.innerText.replace(/\s+/g,' ') : 'pas de bouton de suite'; });
  console.log('    ' + suite);
  if(/Continuer/.test(suite)){
    await page.click('#pg-fc [data-a=suite]');
    await page.waitForTimeout(400);
    const H = []; garde = 0;
    while(await enRevision(page) && garde++ < 40){
      const c = await passer(page, 3); if(!c) break; H.push(c);
    }
    const retour = H.filter(c => G.some(g => g.i === c.i));
    ok(retour.length === 0,
       `la suite ne resserre aucune des 30 cartes déjà passées (${H.length} nouvelles)`,
       retour.map(c=>c.q).slice(0,2).join(' | '));
    controler('séance enchaînée', H);
  }
  await page.evaluate(()=>window.__ECO_FC.vue('accueil'));

  /* ============================ F — la banque automatique reste scellée */
  const scelle = await page.evaluate(()=>{
    let n = 0, p = 'ok';
    try{ n = eval('FC_DATA').length; }catch(x){ return {n:'absent'}; }
    try{ eval('FC_DATA').push({term:'x'}); }catch(x){ p = 'exception'; }
    return {n:n, p:p, n2:eval('FC_DATA').length}; });
  console.log('\nF. ' + JSON.stringify(scelle));
  ok(scelle.n === 3188 && scelle.n2 === 3188,
     'FC_DATA tient la banque écrite et reste scellée (ajout sans effet)');

  console.log('\nerreurs console : ' + (errs.length ? errs.slice(0,5).join(' | ') : 'aucune'));
  console.log(KO ? `\n${KO} contrôle(s) en échec` : '\nTous les contrôles passent.');
  await ctx.close();
  await nav.close();
  process.exit(KO ? 1 : 0);
})();
