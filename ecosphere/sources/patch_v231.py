# -*- coding: utf-8 -*-
"""Integration des chapitres 7 et 8 de deuxieme annee (cles 27 et 28).

Couches ajoutees, strictement additives :
  1. eco-chapitre-27 / eco-chapitre-28 : cours, notions et fiches, cartes,
     auteurs, sujets, complements aux sujets des autres chapitres.
  2. eco-ch27-correctifs / eco-ch28-correctifs : onglet et carte dans la
     section Sujets.
  3. eco-cours-cartes-a2c : cartes des chapitres 7 et 8 dans la grille Cours.

La banque du quiz (v223) et celle des flashcards (v227) sont des charges
posees par leurs propres couches : elles sont remplacees par maj_quiz2728.py
et maj_fc2728.py, pas par ce script.

Retouches de source : libelles des chapitres 27 et 28 partout ou les
chapitres de deuxieme annee sont nommes, et items de la frise.
"""

import io
import json
import re
import sys

import don27_auteurs
import don27_frise
import don27_maps
import don27_notions
import don27_suj1
import don27_suj2
import don27_suj3
import don28_auteurs
import don28_frise
import don28_maps
import don28_notions
import don28_suj1
import don28_suj2
import don28_suj3
import don2728_enrich

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v230.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v231.html'

s = io.open(SRC, encoding='utf-8').read()
assert s.rstrip().endswith('</script>')
assert 'eco-chapitre-27' not in s
assert 'eco-chapitre-28' not in s

# ----------------------------------------------------------------- données
S27 = don27_suj1.S1 + don27_suj2.S2 + don27_suj3.S3
for i, su in enumerate(S27, 1):
    su['id'], su['num'], su['chapter'] = 'ch27-%d' % i, i, 27
S28 = don28_suj1.S1 + don28_suj2.S2 + don28_suj3.S3
for i, su in enumerate(S28, 1):
    su['id'], su['num'], su['chapter'] = 'ch28-%d' % i, i, 28

COURS27 = io.open('cours_ch27.html', encoding='utf-8').read()
COURS28 = io.open('cours_ch28.html', encoding='utf-8').read()

TITRE27 = 'L’évolution du système monétaire international depuis le XIXe siècle'
TITRE28 = 'Constitution et fonctionnement du marché mondial des capitaux'

SUB27 = ('Fonctions du système monétaire international et monnaie '
         'internationale · étalon-or de 1879 à 1914 et ajustement automatique · '
         'désordres de l’entre-deux-guerres · Bretton Woods, plan Keynes contre '
         'plan White et dilemme de Triffin · flottement depuis les accords de '
         'la Jamaïque · hégémonie du dollar, privilège exorbitant, monnaies '
         'numériques et coopération monétaire.')
SUB28 = ('Financement direct et intermédié, décloisonnement · marchés '
         'financiers, efficience et paradoxe de Lucas · intermédiation '
         'financière non bancaire et risque systémique · solde courant, '
         'position extérieure nette et sudden stop · crises de change et de '
         'dette souveraine · filet de sécurité et outils préventifs.')

# L'enrichissement des sujets existants est unique : il est porte par la
# couche du chapitre 27, qui le pose une seule fois.
D27 = {
    'title': TITRE27,
    'sub': SUB27,
    'cours': COURS27,
    'notions': [{'term': t, 'def': d, 'type': 'definition'}
                for (t, d) in don27_notions.NOTIONS],
    'methode': don27_maps.METHODE,
    'subjects': S27,
    'auteurs': don27_auteurs.AUTEURS,
    'map': don27_maps.MAP,
    'vmap': don27_maps.VMAP,
    'enrich': don2728_enrich.ENRICH,
    'args': don2728_enrich.ARGS,
    'ajout': list(don27_auteurs.AJOUT),
    'maj': [[k, v] for (k, v) in don27_auteurs.MAJ.items()],
}

D28 = {
    'title': TITRE28,
    'sub': SUB28,
    'cours': COURS28,
    'notions': [{'term': t, 'def': d, 'type': 'definition'}
                for (t, d) in don28_notions.NOTIONS],
    'methode': don28_maps.METHODE,
    'subjects': S28,
    'auteurs': don28_auteurs.AUTEURS,
    'map': don28_maps.MAP,
    'vmap': don28_maps.VMAP,
    'enrich': {},
    'args': [],
    'ajout': list(don28_auteurs.AJOUT),
    'maj': [[k, v] for (k, v) in don28_auteurs.MAJ.items()],
}

# ------------------------------------------------------- contrôles de forme
for D, n, mini in ((D27, 27, 300000), (D28, 28, 150000)):
    assert len(D['cours']) > mini, (n, len(D['cours']))
    assert len(D['notions']) > 70, (n, len(D['notions']))
    assert len(D['subjects']) == 14, (n, len(D['subjects']))
    assert len(D['auteurs']) >= 7, (n, len(D['auteurs']))
    assert len(D['ajout']) >= 15, (n, len(D['ajout']))
    assert len(D['maj']) >= 10, (n, len(D['maj']))
    for nom, txt in D['maj']:
        assert nom and len(txt) > 150, (nom, len(txt))
    for su in D['subjects']:
        assert len(su['plan']) >= 30, (su['id'], len(su['plan']))
        assert su['title'] and su['problematique'] and su['mobiliser']
    assert D['map'] and D['vmap'] and D['methode']

for terme in ['étalon-or', 'Triffin', 'Bretton Woods', 'Jamaïque', 'Plaza',
              'bancor', 'privilège exorbitant', 'Gourinchas', 'Eichengreen',
              'Kindleberger']:
    assert terme in D27['cours'], 'absent du cours 27 : ' + terme
for terme in ['Lucas', 'Fama', 'Bourguinat', 'sudden stop', 'Nurkse',
              'Gopinath', 'Obstfeld', 'souverain', 'levier', 'verte']:
    assert terme in D28['cours'], 'absent du cours 28 : ' + terme

# ================================================================ couche 1
SCRIPT1 = r"""
<script id="eco-chapitre-__N__">
/* =====================================================================
   ÉcoSphère Pro — Deuxième année, chapitre __NUM__ (v231)
   Couche purement additive : cours, notions et fiches, cartes, auteurs,
   sujets et compléments aux sujets des autres chapitres.
   ===================================================================== */
(function(){
'use strict';
if(window.__ECO_CH__N__) return;
window.__ECO_CH__N__ = true;

var D = __PAYLOAD__;
var N = __N__;
var LIB = 'Deuxième année — Chapitre __NUM__';
var bilan = {fiches:0, sujets:0, args:0, auteurs:0, mobiliser:0, majAuteurs:0};

function norm(s){ return String(s == null ? '' : s).toLowerCase()
  .normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9]+/g,' ').trim(); }

/* ------------------------------------------------------------ 1. cours */
function poserCours(){
  if(typeof CH_CONTENT === 'undefined' || CH_CONTENT[N]) return;
  CH_CONTENT[N] = {title:D.title, sub:D.sub, cours:D.cours, notions:D.notions,
                   methode:D.methode, annee:2, numAnnee:__NUM__};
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
    FC_DATA.push({term:String(term), def:String(def), type:type, ch:N, eco2728:1});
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
  /* mise à jour des fiches : l'apport du chapitre est ajouté au détail de
     l'auteur, une seule fois, sans jamais remplacer le texte existant. */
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
var argsFaits = {};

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
    if(base.indexOf('2ᵉ année ch. 7 (') >= 0 || base.indexOf('2ᵉ année ch. 8 (') >= 0) return;
    x.mobiliser = base ? (base + ' · ' + add) : add;
    bilan.mobiliser++;
  });
  var parId = {};
  S.forEach(function(x){ if(x && x.id) parId[x.id] = x; });
  (D.args || []).forEach(function(ins, idx){
    if(argsFaits[idx]) return;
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
    argsFaits[idx] = 1;
    if(!ajouts.length) return;
    suj.plan = suj.plan.slice(0, fin).concat(ajouts, suj.plan.slice(fin));
    bilan.args += ajouts.length;
  });
  return true;
}

/* ----------------------------------- 6. « Chapitre __N__ » -> libellé lisible */
var occupe = false;
function relibeller(racine){
  if(occupe || !racine) return;
  occupe = true;
  try{
    var it = document.createTreeWalker(racine, NodeFilter.SHOW_TEXT, null), n, cibles = [];
    while((n = it.nextNode())){
      if(/chapitre\s*__N__(?![0-9])/i.test(n.nodeValue) || /\bCH\.?\s*__N__(?![0-9])/i.test(n.nodeValue)) cibles.push(n);
    }
    cibles.forEach(function(t){
      t.nodeValue = t.nodeValue
        .replace(/CHAPITRE\s*__N__(?![0-9])/g, 'DEUXIÈME ANNÉE — CHAPITRE __NUM__')
        .replace(/Chapitre\s*__N__(?![0-9])/g, LIB)
        .replace(/chapitre\s*__N__(?![0-9])/g, 'deuxième année — chapitre __NUM__')
        .replace(/\bCH\.?\s*__N__(?![0-9])/g, '2ᵉ ANNÉE · CH.__NUM__')
        .replace(/\bCh\.?\s*__N__(?![0-9])/g, '2ᵉ année ch.__NUM__')
        .replace(/\bch\.?\s*__N__(?![0-9])/g, '2ᵉ année ch.__NUM__');
    });
  }catch(e){}
  occupe = false;
}

function tout(){
  try{
    poserCours(); poserFiches(); poserCartes(); poserAuteurs(); poserSujets();
    if(typeof rebuildSearchIndex === 'function') rebuildSearchIndex();
  }catch(e){ try{ console.warn('[ch__N__]', e); }catch(_){} }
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
    new MutationObserver(window.__ecoGroupe ? window.__ecoGroupe(id + '-__N__', cb) : cb).observe(el, {childList:true, subtree:true});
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

window.__ECO_CH__N___BILAN = bilan;
setTimeout(function(){
  console.log('[ÉcoSphère v231] 2e année ch.__NUM__ — ' + bilan.fiches + ' fiches, '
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
<script id="eco-ch__N__-correctifs">
(function(){
'use strict';
if(window.__ECO_CH__N___FIX) return;
window.__ECO_CH__N___FIX = true;

var N = __N__;

function nbSujets(){
  try{
    return (SUBJECTS_BANK_PREMIUM || []).filter(function(s){ return Number(s.chapter) === N; }).length;
  }catch(e){ return 0; }
}
function poserSujets(){
  var n = nbSujets();
  if(!n) return;
  var tabs = document.getElementById('subjTabsPremium');
  if(tabs && !tabs.querySelector('[data-ch__N__]')){
    tabs.insertAdjacentHTML('beforeend',
      '<button class="subj-tab" data-ch__N__="1" onclick="setSubjectChapterPremium(' + N + ')">' +
      '2ᵉ année — Ch. __NUM__</button>');
  }
  var grid = document.getElementById('subjChaptersPremium');
  if(grid && grid.children.length && !grid.querySelector('[data-ch__N__]')){
    grid.insertAdjacentHTML('beforeend',
      '<div class="subj-ch-card" data-ch__N__="1" onclick="setSubjectChapterPremium(' + N + ')">' +
      '<div class="subj-ch-num">2ᵉ année — Chapitre __NUM__</div>' +
      '<div class="subj-ch-title">Sujets corrigés</div>' +
      '<div class="subj-ch-count">' + n + ' dissertations corrigées</div></div>');
  }
  try{
    var b = tabs && tabs.querySelector('[data-ch__N__]');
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
<script id="eco-cours-cartes-a2c">
/* La grille de la section « Cours » recevait les cartes des chapitres 2 à 6
   de deuxième année. On ajoute celles des chapitres 7 et 8, en reprenant le
   titre et le descriptif de CH_CONTENT afin de ne jamais réécrire le contenu
   du chapitre, et on regroupe les huit cartes de deuxième année à la fin. */
(function(){
'use strict';
if(window.__ECO_CG_A2C) return;
window.__ECO_CG_A2C = true;

var CFG = [
  {k:27, num:'07', tags:['Système monétaire international', 'Étalon-or', 'Bretton Woods']},
  {k:28, num:'08', tags:['Marché des capitaux', 'Crises financières', 'Dette souveraine']}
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
    [21, 22, 23, 24, 25, 26, 27, 28].forEach(function(k){
      var el = grid.querySelector('[data-c="' + k + '"]');
      if(el) grid.appendChild(el);
    });
  }catch(e){}
}

/* Le bandeau du quiz annonce les numéros internes : le relibellage existant ne
   couvrait que 21 à 26. On ajoute 27 et 28. */
function libellesQuiz(){
  var zone = document.getElementById('pg-quiz');
  if(!zone) return;
  try{
    var it = document.createTreeWalker(zone, NodeFilter.SHOW_TEXT, null), n, cibles = [];
    while((n = it.nextNode())){
      if(/Chapitres\s/.test(n.nodeValue) && /\b(27|28)\b/.test(n.nodeValue)) cibles.push(n);
    }
    cibles.forEach(function(t){
      t.nodeValue = t.nodeValue.replace(/\b(27|28)\b/g, function(m){
        return '2ᵉ année ch.' + (Number(m) - 20);
      });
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
  if(zq) new MutationObserver(window.__ecoGroupe ? window.__ecoGroupe('pg-quiz-a2c', libellesQuiz) : libellesQuiz)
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
    "(v === '26' ? '2\\u1D49 ann\\u00e9e ch.6' : v)))));",
    "(v === '26' ? '2\\u1D49 ann\\u00e9e ch.6' : "
    "(v === '27' ? '2\\u1D49 ann\\u00e9e ch.7' : "
    "(v === '28' ? '2\\u1D49 ann\\u00e9e ch.8' : v)))))));")

# (b) « Qui suis-je ? » : libelleCh
remplacer(
    "  if(String(n) === '26') return 'Deuxième année — Chapitre 6';\n  return 'Chapitre ' + n;",
    "  if(String(n) === '26') return 'Deuxième année — Chapitre 6';\n"
    "  if(String(n) === '27') return 'Deuxième année — Chapitre 7';\n"
    "  if(String(n) === '28') return 'Deuxième année — Chapitre 8';\n  return 'Chapitre ' + n;")

# (c) frise : chLabel
remplacer(
    "  if(String(n) === '26') return '2ᵉ année — ch.6';\n  return 'Ch. ' + n;",
    "  if(String(n) === '26') return '2ᵉ année — ch.6';\n"
    "  if(String(n) === '27') return '2ᵉ année — ch.7';\n"
    "  if(String(n) === '28') return '2ᵉ année — ch.8';\n  return 'Ch. ' + n;")

# (d) frise : optionsCh
remplacer(
    "String(c) === '26' ? 'Deuxième année — Chapitre 6' : 'Chapitre ' + c",
    "String(c) === '26' ? 'Deuxième année — Chapitre 6' : "
    "String(c) === '27' ? 'Deuxième année — Chapitre 7' : "
    "String(c) === '28' ? 'Deuxième année — Chapitre 8' : 'Chapitre ' + c")

# (e) page Quiz : liste de sélection des chapitres
remplacer(
    "lab:'Taux de change et syst\\u00e8mes de change'}\n];",
    "lab:'Taux de change et syst\\u00e8mes de change'},\n"
    "  {n:27, court:'2\\u1D49 ann\\u00e9e \\u2014 Ch.7', "
    "lab:'L\\u2019\\u00e9volution du syst\\u00e8me mon\\u00e9taire international'},\n"
    "  {n:28, court:'2\\u1D49 ann\\u00e9e \\u2014 Ch.8', "
    "lab:'Le march\\u00e9 mondial des capitaux'}\n];")

# (f) page Quiz : libellé des cases à cocher
remplacer(
    "c.n === 26 ? '2ᵉ année — Ch.6' : 'Ch.' + c.n;",
    "c.n === 26 ? '2ᵉ année — Ch.6' : c.n === 27 ? '2ᵉ année — Ch.7' "
    ": c.n === 28 ? '2ᵉ année — Ch.8' : 'Ch.' + c.n;")

# (g) page Fiches : puces de filtre des chapitres
remplacer(
    "[25,'2ᵉ année — Ch.5'],[26,'2ᵉ année — Ch.6']];",
    "[25,'2ᵉ année — Ch.5'],[26,'2ᵉ année — Ch.6'],"
    "[27,'2ᵉ année — Ch.7'],[28,'2ᵉ année — Ch.8']];")

# (h) Sujets : recalcul du compteur des cartes de chapitre
remplacer(
    "    [[26, '[data-ch26]'], [25, '[data-ch25]'], [24, '[data-ch24]'], "
    "[23, '[data-ch23]'], [22, '[data-ch22]']].forEach(function(p){",
    "    [[28, '[data-ch28]'], [27, '[data-ch27]'], [26, '[data-ch26]'], "
    "[25, '[data-ch25]'], [24, '[data-ch24]'], "
    "[23, '[data-ch23]'], [22, '[data-ch22]']].forEach(function(p){")

# (i) décomptes de chapitres affichés (quiz et flashcards)
remplacer("les seize chapitres", "les dix-huit chapitres", 2)

# ------------------------------------------------- frise : items 27 et 28
m = re.search(r'var ITEMS = (\[.*?\]);', s, re.S)
assert m, 'tableau ITEMS de la frise introuvable'
ITEMS = json.loads(m.group(1))
par_id = {x['id']: x for x in ITEMS}
FAMILLES = {x['fam'] for x in ITEMS}
TYPES = {x['type'] for x in ITEMS}
avant = len(ITEMS)
maj = 0
for N, mod in ((27, don27_frise), (28, don28_frise)):
    for idn, titre in mod.MAJ.items():
        x = par_id.get(idn)
        assert x is not None, 'item de frise absent : ' + idn
        assert x['titre'] == titre, (idn, x['titre'], titre)
        ch = [int(c) for c in (x.get('ch') or [])]
        if N not in ch:
            ch.append(N)
            x['ch'] = sorted(ch)
            maj += 1
    for x in mod.NOUVEAUX:
        assert x['id'] not in par_id, x['id']
        assert x['fam'] in FAMILLES, (x['id'], x['fam'])
        assert x['type'] in TYPES, (x['id'], x['type'])
        assert x['ch'] == [N], (x['id'], x['ch'])
        ITEMS.append(x)
        par_id[x['id']] = x
ITEMS.sort(key=lambda x: (x['an'], x['type'], x['titre']))
s = s[:m.start(1)] + json.dumps(ITEMS, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]
print('  frise : %d items -> %d (%d mis à jour)' % (avant, len(ITEMS), maj))

# ----------------------------------------------- assemblage des couches
couches = []
for N, NUM, D in ((27, 7, D27), (28, 8, D28)):
    charge = json.dumps(D, ensure_ascii=False, separators=(',', ':'))
    for interdit in ('</script>', '<script'):
        assert interdit not in charge, 'la charge contient une balise de script'
    c1 = (SCRIPT1.replace('__PAYLOAD__', charge)
          .replace('__NUM__', str(NUM)).replace('__N__', str(N)))
    c2 = SCRIPT2.replace('__NUM__', str(NUM)).replace('__N__', str(N))
    couches += [c1.strip(), c2.strip()]
couches.append(SCRIPT3.strip())

s = s.rstrip() + '\n' + '\n\n'.join(couches) + '\n'
io.open(DST, 'w', encoding='utf-8').write(s)
print('  retouches de libellés : %d' % remp)
for N, D in ((27, D27), (28, D28)):
    print('  ch.%d : cours %d car., %d notions, %d sujets, %d auteurs nouveaux'
          % (N, len(D['cours']), len(D['notions']),
             len(D['subjects']), len(D['auteurs'])))
    print('          auteurs rattachés : %d · fiches d’auteur complétées : %d'
          % (len(D['ajout']), len(D['maj'])))
print('  sujets enrichis : %d · arguments ajoutés : %d'
      % (len(don2728_enrich.ENRICH), len(don2728_enrich.ARGS)))
print('OK %s -> %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
