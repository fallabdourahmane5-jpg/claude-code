# -*- coding: utf-8 -*-
"""Intégration du chapitre 9 de deuxième année (clé 29).

Couches ajoutées, strictement additives :
  1. eco-chapitre-29 : cours, notions et fiches, cartes, auteurs, sujets,
     compléments aux sujets des autres chapitres.
  2. eco-ch29-correctifs : onglet et carte dans la section Sujets.
  3. eco-cours-carte-a2d : carte du chapitre 9 dans la grille Cours.

Retouches de source : libellés du chapitre 29 partout où les chapitres de
deuxième année sont nommés.
"""

import io
import json
import re
import sys

import don29_auteurs
import don29_enrich
import don29_maps
import don29_notions
import don29_suj1
import don29_suj2
import don29_suj3

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v237.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238.html'

s = io.open(SRC, encoding='utf-8').read()
assert s.rstrip().endswith('</script>')
assert 'eco-chapitre-29' not in s

# ----------------------------------------------------------------- données
S29 = don29_suj1.S1 + don29_suj2.S2 + don29_suj3.S3
for i, su in enumerate(S29, 1):
    su['id'], su['num'], su['chapter'] = 'ch29-%d' % i, i, 29

COURS29 = io.open('cours_ch29.html', encoding='utf-8').read()

TITRE29 = 'L’intégration européenne'

D29 = {
    'title': TITRE29,
    'sub': don29_maps.SUB,
    'cours': COURS29,
    'notions': [{'term': t, 'def': d, 'type': 'definition'}
                for (t, d) in don29_notions.NOTIONS],
    'methode': don29_maps.METHODE,
    'subjects': S29,
    'auteurs': don29_auteurs.AUTEURS,
    'map': don29_maps.MAP,
    'vmap': don29_maps.VMAP,
    'enrich': don29_enrich.ENRICH,
    'args': don29_enrich.ARGS,
    'ajout': list(don29_auteurs.AJOUT),
    'maj': [[k, v] for (k, v) in don29_auteurs.MAJ.items()],
}

# ------------------------------------------------------- contrôles de forme
assert len(D29['cours']) > 350000, len(D29['cours'])
assert len(D29['notions']) > 100, len(D29['notions'])
assert len(D29['subjects']) == 14, len(D29['subjects'])
assert len(D29['auteurs']) >= 15, len(D29['auteurs'])
assert len(D29['ajout']) >= 25, len(D29['ajout'])
assert len(D29['maj']) >= 20, len(D29['maj'])
for nom, txt in D29['maj']:
    assert nom and len(txt) > 150, (nom, len(txt))
for su in D29['subjects']:
    assert len(su['plan']) >= 30, (su['id'], len(su['plan']))
    assert su['title'] and su['problematique'] and su['mobiliser']
assert D29['map'] and D29['vmap'] and D29['methode']

for terme in ['Balassa', 'Monnet', 'Schuman', 'Delors', 'Maastricht',
              'NextGenerationEU', 'Draghi', 'McKinnon', 'Kenen', 'PIIEC',
              'Esping-Andersen', 'Schuldenbremse', 'licorne', 'Letta',
              'Bergeaud', 'Kammer']:
    assert terme in D29['cours'], 'absent du cours 29 : ' + terme

# ================================================================ couche 1
SCRIPT1 = r"""
<script id="eco-chapitre-29">
/* =====================================================================
   ÉcoSphère Pro — Deuxième année, chapitre 9 (v238)
   Couche purement additive : cours, notions et fiches, cartes, auteurs,
   sujets et compléments aux sujets des autres chapitres.
   ===================================================================== */
(function(){
'use strict';
if(window.__ECO_CH29) return;
window.__ECO_CH29 = true;

var D = __PAYLOAD__;
var N = 29;
var LIB = 'Deuxième année — Chapitre 9';
var bilan = {fiches:0, sujets:0, args:0, auteurs:0, mobiliser:0, majAuteurs:0};

function norm(s){ return String(s == null ? '' : s).toLowerCase()
  .normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim(); }

/* ------------------------------------------------------------ 1. cours */
function poserCours(){
  if(typeof CH_CONTENT === 'undefined' || CH_CONTENT[N]) return;
  CH_CONTENT[N] = {title:D.title, sub:D.sub, cours:D.cours, notions:D.notions,
                   methode:D.methode, annee:2, numAnnee:9};
}

/* ----------------------------------------------------------- 2. fiches */
function poserFiches(){
  if(typeof FC_DATA === 'undefined') return;
  var vus = {};
  FC_DATA.forEach(function(c){ vus[norm(c.term)+'|'+c.ch+'|'+c.type] = 1; });
  function add(type, term, def){
    if(!term || !def) return;
    var k = norm(term)+'|'+N+'|'+type;
    if(vus[k]) return;
    vus[k] = 1;
    FC_DATA.push({term:String(term), def:String(def), type:type, ch:N, eco29:1});
    bilan.fiches++;
  }
  D.notions.forEach(function(n){
    add('definition', n.term, n.def);
    add('definition-révision', 'Que faut-il retenir de ' + n.term + ' ?', n.def);
    add('identification', 'Quel concept correspond à cette définition : ' + n.def.slice(0,110), n.term);
    add('notion-clé', n.term, n.def);
    add('définition', 'Définis : ' + n.term, n.def);
  });
  D.auteurs.forEach(function(a){
    var oe = [].concat(a.oeuvres || []).filter(Boolean);
    var ref = oe.length ? ' — ' + oe[0] : (a.dates ? ' (' + a.dates + ')' : '');
    add('auteur', a.name, a.detail || a.idea);
    add('auteur-révision', 'Que faut-il retenir de ' + a.name + ' ?', a.detail);
    if(a.idea) add('auteur-idée', 'Quel auteur associer à l’idée suivante : ' + a.idea,
      a.name + (a.dates ? ' (' + a.dates + ')' : '') + (a.courant ? ' — ' + a.courant : ''));
    if(a.courant) add('courant', a.name + ' — courant de pensée',
      a.name + ' appartient au courant ' + a.courant + '.' + (a.idea ? ' ' + a.idea : ''));
    if(a.phrase) add('mobilisation-auteur', 'Comment mobiliser ' + a.name + ' dans une copie ?', a.phrase);
    if(oe.length) add('ouvrage', a.name + ' — ouvrage(s) à retenir', oe.join(' · '));
    if(a.detail){
      add('auteur-repère', 'Quel auteur ou quelle référence associer à cette idée : ' + a.detail.slice(0,110), a.name + ref);
      add('mobilisation', 'Quelle idée de cours mobiliser à partir de ' + a.name + ref + ' ?', a.detail);
    }
  });
}

/* ----------------------------------------------------------- 3. cartes */
function poserCartes(){
  try{ if(typeof MAP_DATA !== 'undefined' && !MAP_DATA[N]) MAP_DATA[N] = D.map; }catch(e){}
  try{ if(typeof VISUAL_MAPS_V83 !== 'undefined' && !VISUAL_MAPS_V83[N]) VISUAL_MAPS_V83[N] = D.vmap; }catch(e){}
}

/* ---------------------------------------------------------- 4. auteurs */
function poserAuteurs(){
  if(typeof AUTHORS === 'undefined') return;
  var vus = {}; AUTHORS.forEach(function(a){ vus[norm(a.name)] = a; });
  D.auteurs.forEach(function(a){
    var ex = vus[norm(a.name)];
    if(ex){
      ex.chapters = [].concat(ex.chapters || (ex.ch != null ? [ex.ch] : []));
      if(ex.chapters.map(String).indexOf(String(N)) < 0){ ex.chapters.push(N); bilan.auteurs++; }
      var oe = [].concat(a.oeuvres || []).filter(Boolean);
      if(oe.length){
        ex.oeuvres = [].concat(ex.oeuvres || []);
        oe.forEach(function(o){
          if(ex.oeuvres.map(norm).indexOf(norm(o)) < 0) ex.oeuvres.push(o);
        });
      }
      return;
    }
    var neuf = Object.assign({}, a);
    AUTHORS.push(neuf);
    vus[norm(a.name)] = neuf;
    bilan.auteurs++;
  });
  (D.ajout || []).forEach(function(nom){
    AUTHORS.forEach(function(a){
      if(norm(a.name) !== norm(nom)) return;
      a.chapters = [].concat(a.chapters || (a.ch != null ? [a.ch] : []));
      if(a.chapters.map(String).indexOf(String(N)) < 0){ a.chapters.push(N); bilan.auteurs++; }
    });
  });
  (D.maj || []).forEach(function(p){
    var nom = p[0], txt = p[1];
    AUTHORS.forEach(function(a){
      if(norm(a.name) !== norm(nom)) return;
      var det = String(a.detail || '');
      var temoin = norm(txt).slice(0, 60);
      if(temoin && norm(det).indexOf(temoin) >= 0) return;
      a.detail = det ? (det.replace(/\s+$/, '') + ' ' + txt) : txt;
      a.chapters = [].concat(a.chapters || (a.ch != null ? [a.ch] : []));
      if(a.chapters.map(String).indexOf(String(N)) < 0) a.chapters.push(N);
      bilan.majAuteurs++;
    });
  });
}

/* ----------------------------------------------------------- 5. sujets */
var estPartie = function(t){ return /^\s*[IVX]+\.\s/.test(t); };
var estSousPartie = function(t){ return /^\s*[A-Z]\.\s/.test(t); };
var estArg = function(t){ return /^\s*\d+\)/.test(t); };

function poserSujets(){
  if(typeof SUBJECTS_BANK_PREMIUM === 'undefined') return false;
  var S = SUBJECTS_BANK_PREMIUM;
  if(!S.some(function(x){ return String(x.chapter) === String(N); })){
    D.subjects.forEach(function(x){ S.push(Object.assign({}, x)); bilan.sujets++; });
  }
  S.forEach(function(x){
    var add = D.enrich[x.id];
    if(!add) return;
    var base = String(x.mobiliser || '').trim();
    if(base.indexOf('2ᵉ année ch. 9 (') >= 0) return;
    x.mobiliser = base ? (base + ' · ' + add) : add;
    bilan.mobiliser++;
  });
  var parId = {};
  S.forEach(function(x){ if(x && x.id) parId[x.id] = x; });
  (D.args || []).forEach(function(ins){
    var suj = parId[ins.id];
    if(!suj || !Array.isArray(suj.plan) || !suj.plan.length) return;
    var vu = 0, debut = -1, fin = suj.plan.length, i;
    for(i = 0; i < suj.plan.length; i++){
      if(estPartie(String(suj.plan[i]))){
        vu++;
        if(vu === ins.part) debut = i;
        else if(vu === ins.part + 1){ fin = i; break; }
      }
    }
    if(debut < 0){
      for(var k = suj.plan.length - 1; k >= 0; k--){
        if(estPartie(String(suj.plan[k]))){ debut = k; fin = suj.plan.length; break; }
      }
    }
    if(debut < 0){ debut = 0; fin = suj.plan.length; }
    var num = 0;
    for(var j = fin - 1; j > debut; j--){
      if(estSousPartie(String(suj.plan[j]))) break;
      if(estArg(String(suj.plan[j]))) num++;
    }
    var ajouts = ins.args.map(function(txt, q){ return (num + q + 1) + ') ' + txt; });
    ajouts = ajouts.filter(function(a){
      var corps = norm(a.replace(/^\s*\d+\)\s*/, '')).slice(0, 70);
      return corps && !suj.plan.some(function(pl){ return norm(pl).indexOf(corps) >= 0; });
    });
    if(!ajouts.length) return;
    suj.plan = suj.plan.slice(0, fin).concat(ajouts, suj.plan.slice(fin));
    bilan.args += ajouts.length;
  });
  return true;
}

/* ----------------------------------- 6. « Chapitre 29 » -> libellé lisible */
var occupe = false;
function relibeller(racine){
  if(occupe || !racine) return;
  occupe = true;
  try{
    var it = document.createTreeWalker(racine, NodeFilter.SHOW_TEXT, null), n, cibles = [];
    while((n = it.nextNode())){
      if(/chapitre\s*29(?![0-9])/i.test(n.nodeValue) || /\bCH\.?\s*29(?![0-9])/i.test(n.nodeValue)) cibles.push(n);
    }
    cibles.forEach(function(t){
      t.nodeValue = t.nodeValue
        .replace(/CHAPITRE\s*29(?![0-9])/g, 'DEUXIÈME ANNÉE — CHAPITRE 9')
        .replace(/Chapitre\s*29(?![0-9])/g, LIB)
        .replace(/chapitre\s*29(?![0-9])/g, 'deuxième année — chapitre 9')
        .replace(/\bCH\.?\s*29(?![0-9])/g, '2ᵉ ANNÉE · CH.9')
        .replace(/\bCh\.?\s*29(?![0-9])/g, '2ᵉ année ch.9')
        .replace(/\bch\.?\s*29(?![0-9])/g, '2ᵉ année ch.9');
    });
  }catch(e){}
  occupe = false;
}

function tout(){
  try{
    poserCours(); poserFiches(); poserCartes(); poserAuteurs(); poserSujets();
    if(typeof rebuildSearchIndex === 'function') rebuildSearchIndex();
  }catch(e){ try{ console.warn('[ch29]', e); }catch(_){} }
}
function fait(){ try{ return typeof CH_CONTENT !== 'undefined' && !!CH_CONTENT[N]; }catch(e){ return false; } }
function assurer(){ if(!fait()) tout(); else { try{ poserCartes(); poserSujets(); }catch(e){} } }

if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tout);
else tout();
[400, 1200, 2600, 4200, 6500, 9000].forEach(function(t){ setTimeout(assurer, t); });

try{
  ['pg-chapter','pg-quiz','pg-search','pg-subjects','pg-maps','pg-fc','pg-authors','pg-frise','pg-home','pg-atlas']
   .forEach(function(id){
    var el = document.getElementById(id);
    if(!el) return;
    var cb = function(){ relibeller(el); };
    new MutationObserver(window.__ecoGroupe ? window.__ecoGroupe(id + '-29', cb) : cb).observe(el, {childList:true, subtree:true});
  });
}catch(e){}

if(typeof window.showPg === 'function'){
  var old = window.showPg;
  window.showPg = function(pg){
    assurer();
    var r = old.apply(this, arguments);
    if(pg === 'subjects'){
      try{ poserSujets(); }catch(e){}
      setTimeout(function(){ try{ poserSujets(); if(typeof renderSubjectsPremium === 'function') renderSubjectsPremium(); }catch(e){} }, 70);
    }
    setTimeout(function(){ relibeller(document.getElementById('pg-' + pg)); }, 40);
    setTimeout(function(){ relibeller(document.getElementById('pg-' + pg)); }, 280);
    return r;
  };
}
if(typeof window.openCh === 'function'){
  var oldC = window.openCh;
  window.openCh = function(n){
    assurer();
    var r = oldC.apply(this, arguments);
    setTimeout(function(){ relibeller(document.getElementById('pg-chapter')); }, 60);
    return r;
  };
}
setTimeout(function(){ relibeller(document.body); }, 3000);

window.__ECO_CH29_BILAN = bilan;
setTimeout(function(){
  console.log('[ÉcoSphère v238] 2e année ch.9 — ' + bilan.fiches + ' fiches, '
    + bilan.auteurs + ' auteurs, ' + bilan.majAuteurs + ' fiches d’auteur complétées, '
    + bilan.sujets + ' sujets, '
    + bilan.mobiliser + ' rubriques « mobiliser », '
    + bilan.args + ' arguments ajoutés aux corrigés');
}, 7000);
})();
</script>
"""

# ================================================================ couche 2
SCRIPT2 = r"""
<script id="eco-ch29-correctifs">
(function(){
'use strict';
if(window.__ECO_CH29_FIX) return;
window.__ECO_CH29_FIX = true;

var N = 29;

function nbSujets(){
  try{
    return (SUBJECTS_BANK_PREMIUM || []).filter(function(s){ return Number(s.chapter) === N; }).length;
  }catch(e){ return 0; }
}
function poserSujets(){
  var n = nbSujets();
  if(!n) return;
  var tabs = document.getElementById('subjTabsPremium');
  if(tabs && !tabs.querySelector('[data-ch29]')){
    tabs.insertAdjacentHTML('beforeend',
      '<button class="subj-tab" data-ch29="1" onclick="setSubjectChapterPremium(29)">' +
      '2ᵉ année — Ch. 9</button>');
  }
  var grid = document.getElementById('subjChaptersPremium');
  if(grid && grid.children.length && !grid.querySelector('[data-ch29]')){
    grid.insertAdjacentHTML('beforeend',
      '<div class="subj-ch-card" data-ch29="1" onclick="setSubjectChapterPremium(29)">' +
      '<div class="subj-ch-num">2ᵉ année — Chapitre 9</div>' +
      '<div class="subj-ch-title">Sujets corrigés</div>' +
      '<div class="subj-ch-count">' + n + ' dissertations corrigées</div></div>');
  }
  try{
    var b = tabs && tabs.querySelector('[data-ch29]');
    if(b) b.classList.toggle('on', window.currentSubjChapter === N);
  }catch(e){}
}

function tout(){ try{ poserSujets(); }catch(e){} }

if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tout);
else tout();
[300, 900, 2000, 3500, 6000, 9500].forEach(function(t){ setTimeout(tout, t); });

if(typeof window.showPg === 'function'){
  var old = window.showPg;
  window.showPg = function(pg){
    var r = old.apply(this, arguments);
    if(pg === 'subjects'){ setTimeout(tout, 50); setTimeout(tout, 300); }
    return r;
  };
}
if(typeof window.setSubjectChapterPremium === 'function'){
  var oldS = window.setSubjectChapterPremium;
  window.setSubjectChapterPremium = function(){
    var r = oldS.apply(this, arguments);
    setTimeout(tout, 40);
    return r;
  };
}
try{
  var z = document.getElementById('pg-subjects');
  if(z) new MutationObserver(function(){ poserSujets(); }).observe(z, {childList:true, subtree:true});
}catch(e){}
})();
</script>
"""

# ================================================================ couche 3
SCRIPT3 = r"""
<script id="eco-cours-carte-a2d">
/* Ajoute la carte du chapitre 9 de deuxième année à la grille de la section
   « Cours », en reprenant le titre et le descriptif de CH_CONTENT, puis
   regroupe les neuf cartes de deuxième année à la fin. */
(function(){
'use strict';
if(window.__ECO_CG_A2D) return;
window.__ECO_CG_A2D = true;

var CFG = [
  {k:29, num:'09', tags:['Intégration européenne', 'Zone euro', 'Décrochage']}
];

function esc(s){
  return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;')
    .replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}

function poser(){
  var grid = document.querySelector('.cg');
  if(!grid || typeof CH_CONTENT === 'undefined') return;
  CFG.forEach(function(c){
    var v = CH_CONTENT[c.k];
    if(!v || grid.querySelector('[data-c="' + c.k + '"]')) return;
    var tags = '<span class="tag tag-a2">2ᵉ année</span>' +
      c.tags.map(function(t){ return '<span class="tag">' + esc(t) + '</span>'; }).join('');
    grid.insertAdjacentHTML('beforeend',
      '<div class="cc cc-annee2" data-c="' + c.k + '" onclick="openCh(' + c.k + ')">' +
      '<div class="cc-num">// DEUXIÈME ANNÉE · CHAPITRE ' + c.num + '</div>' +
      '<div class="cc-title">' + esc(v.title) + '</div>' +
      '<div class="cc-desc">' + esc(v.sub) + '</div>' +
      '<div class="cc-tags">' + tags + '</div>' +
      '<div class="cc-btns">' +
        '<button class="btn btn-p" onclick="event.stopPropagation();openCh(' + c.k + ')">📖 Cours</button>' +
        '<button class="btn btn-g" onclick="event.stopPropagation();startQuiz(' + c.k + ')">🎯 Quiz IA</button>' +
      '</div></div>');
  });
  try{
    [21, 22, 23, 24, 25, 26, 27, 28, 29].forEach(function(k){
      var el = grid.querySelector('[data-c="' + k + '"]');
      if(el) grid.appendChild(el);
    });
  }catch(e){}
}

function libellesQuiz(){
  var zone = document.getElementById('pg-quiz');
  if(!zone) return;
  try{
    var it = document.createTreeWalker(zone, NodeFilter.SHOW_TEXT, null), n, cibles = [];
    while((n = it.nextNode())){
      if(/Chapitres\s/.test(n.nodeValue) && /\b29\b/.test(n.nodeValue)) cibles.push(n);
    }
    cibles.forEach(function(t){
      t.nodeValue = t.nodeValue.replace(/\b29\b/g, '2ᵉ année ch.9');
    });
  }catch(e){}
}

function tout(){ poser(); libellesQuiz(); }

if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tout);
else tout();
[500, 1400, 2800, 4500, 7000, 9800].forEach(function(t){ setTimeout(tout, t); });

if(typeof window.showPg === 'function'){
  var old = window.showPg;
  window.showPg = function(pg){
    var r = old.apply(this, arguments);
    setTimeout(tout, 60);
    return r;
  };
}
try{
  var zq = document.getElementById('pg-quiz');
  if(zq) new MutationObserver(window.__ecoGroupe ? window.__ecoGroupe('pg-quiz-a2d', libellesQuiz) : libellesQuiz)
    .observe(zq, {childList:true, subtree:true});
}catch(e){}
})();
</script>
"""

# ===================================================== retouches de source
remp = 0


def remplacer(old, new, combien=1):
    global s, remp
    assert s.count(old) == combien, (s.count(old), old[:80])
    s = s.replace(old, new)
    remp += combien


# (a) relibellerResume : libellé court
remplacer(
    "(v === '28' ? '2\\u1D49 ann\\u00e9e ch.8' : v)))))));",
    "(v === '28' ? '2\\u1D49 ann\\u00e9e ch.8' : "
    "(v === '29' ? '2\\u1D49 ann\\u00e9e ch.9' : v))))))));")

# (b) « Qui suis-je ? » : libelleCh
remplacer(
    "  if(String(n) === '28') return 'Deuxième année — Chapitre 8';\n  return 'Chapitre ' + n;",
    "  if(String(n) === '28') return 'Deuxième année — Chapitre 8';\n"
    "  if(String(n) === '29') return 'Deuxième année — Chapitre 9';\n  return 'Chapitre ' + n;")

# (c) frise : chLabel
remplacer(
    "  if(String(n) === '28') return '2ᵉ année — ch.8';\n  return 'Ch. ' + n;",
    "  if(String(n) === '28') return '2ᵉ année — ch.8';\n"
    "  if(String(n) === '29') return '2ᵉ année — ch.9';\n  return 'Ch. ' + n;")

# (d) frise : optionsCh
remplacer(
    "String(c) === '28' ? 'Deuxième année — Chapitre 8' : 'Chapitre ' + c",
    "String(c) === '28' ? 'Deuxième année — Chapitre 8' : "
    "String(c) === '29' ? 'Deuxième année — Chapitre 9' : 'Chapitre ' + c")

# (e) page Quiz : liste de sélection des chapitres
remplacer(
    "lab:'Le march\\u00e9 mondial des capitaux'}\n];",
    "lab:'Le march\\u00e9 mondial des capitaux'},\n"
    "  {n:29, court:'2\\u1D49 ann\\u00e9e \\u2014 Ch.9', "
    "lab:'L\\u2019int\\u00e9gration europ\\u00e9enne'}\n];")

# (f) page Quiz : libellé des cases à cocher
remplacer(
    "c.n === 28 ? '2ᵉ année — Ch.8' : 'Ch.' + c.n;",
    "c.n === 28 ? '2ᵉ année — Ch.8' : c.n === 29 ? '2ᵉ année — Ch.9' : 'Ch.' + c.n;")

# (g) page Fiches : puces de filtre des chapitres
remplacer(
    "[27,'2ᵉ année — Ch.7'],[28,'2ᵉ année — Ch.8']];",
    "[27,'2ᵉ année — Ch.7'],[28,'2ᵉ année — Ch.8'],[29,'2ᵉ année — Ch.9']];")

# (h) Sujets : recalcul du compteur des cartes de chapitre
remplacer(
    "    [[28, '[data-ch28]'], [27, '[data-ch27]'], [26, '[data-ch26]'], ",
    "    [[29, '[data-ch29]'], [28, '[data-ch28]'], [27, '[data-ch27]'], "
    "[26, '[data-ch26]'], ")

# (i) décomptes de chapitres affichés (quiz et flashcards)
remplacer("les dix-huit chapitres", "les dix-neuf chapitres", 2)

# ----------------------------------------------- assemblage des couches
charge = json.dumps(D29, ensure_ascii=False, separators=(',', ':'))
for interdit in ('</script>', '<script'):
    assert interdit not in charge, 'la charge contient une balise de script'

couches = [SCRIPT1.replace('__PAYLOAD__', charge).strip(),
           SCRIPT2.strip(), SCRIPT3.strip()]

s = s.rstrip() + '\n' + '\n\n'.join(couches) + '\n'
io.open(DST, 'w', encoding='utf-8').write(s)
print('  retouches de libellés : %d' % remp)
print('  ch.29 : cours %d car., %d notions, %d sujets, %d auteurs nouveaux'
      % (len(D29['cours']), len(D29['notions']),
         len(D29['subjects']), len(D29['auteurs'])))
print('          auteurs rattachés : %d · fiches d’auteur complétées : %d'
      % (len(D29['ajout']), len(D29['maj'])))
print('  sujets enrichis : %d · insertions d’arguments : %d'
      % (len(don29_enrich.ENRICH), len(don29_enrich.ARGS)))
print('OK %s -> %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
