# -*- coding: utf-8 -*-
"""Section « Cartes » : correctif d'affichage pour les chapitres de deuxième
année.

Constat : `renderMaps(ch)` lit `data.schemas` sans vérification. Les chapitres
24, 25, 26 — et désormais 27 et 28 — n'ont pas de tableau `schemas` et ont un
tableau `branches` vide : la fonction lève une exception avant d'appeler
`renderVisualMap(ch)`, de sorte que la carte mentale n'est jamais affichée pour
ces chapitres.

Correctif, strictement additif :
  1. chaque entrée de MAP_DATA reçoit les tableaux manquants ;
  2. quand `branches` est vide, les branches sont dérivées de la carte mentale
     du chapitre (VISUAL_MAPS_V83), ce qui donne à la fiche le même contenu que
     pour les autres chapitres ;
  3. le bloc « Schémas clés » est masqué quand le chapitre n'en a pas ;
  4. `renderMaps` est enveloppée pour que la carte mentale visuelle soit posée
     même si le rendu de la fiche échoue ;
  5. les compteurs du bandeau annoncent le nombre réel de chapitres.
"""

import io
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else 'app_v231_rech2.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v231_cartes.html'

SCRIPT = r"""
<style id="eco-cartes-correctif-v231-style">
/* La légende de la fiche s'affichait sur trois colonnes étroites : illisible
   dès que les rubriques « Auteurs », « Pièges » et « Chiffres » sont longues. */
#pg-maps .map-legend{grid-template-columns:1fr}
#pg-maps .legend-item .v{font-size:.84rem;line-height:1.6}
#pg-maps .branch-grid{grid-template-columns:repeat(auto-fit,minmax(240px,1fr));align-items:start}
</style>
<script id="eco-cartes-correctif-v231">
(function(){
'use strict';
if(window.__ECO_CARTES_FIX) return;
window.__ECO_CARTES_FIX = true;

function plat(enfants, dans){
  (enfants || []).forEach(function(e){
    if(e == null) return;
    if(typeof e === 'string'){ dans.push(e); return; }
    if(e.title) dans.push(e.title);
    plat(e.children, dans);
  });
  return dans;
}

function brancheDepuisCarte(ch){
  var V;
  try{ V = (typeof VISUAL_MAPS_V83 !== 'undefined') ? VISUAL_MAPS_V83[ch] : null; }catch(e){ return []; }
  if(!V || !Array.isArray(V.branches)) return [];
  return V.branches.map(function(b){
    var items = plat(b.children, []);
    return {title: String(b.title || ''), items: items.slice(0, 14)};
  }).filter(function(b){ return b.title && b.items.length; });
}

function normaliser(){
  if(typeof MAP_DATA === 'undefined') return 0;
  var n = 0;
  Object.keys(MAP_DATA).forEach(function(k){
    var d = MAP_DATA[k];
    if(!d || typeof d !== 'object') return;
    if(!Array.isArray(d.schemas)){ d.schemas = []; n++; }
    if(!Array.isArray(d.legend)) d.legend = [];
    if(!Array.isArray(d.branches)) d.branches = [];
    d.branches = d.branches.filter(function(b){ return b && b.title; }).map(function(b){
      if(!Array.isArray(b.items)) b.items = Array.isArray(b.children) ? plat(b.children, []) : [];
      return b;
    });
    if(!d.branches.length){
      var der = brancheDepuisCarte(k);
      if(der.length){ d.branches = der; n++; }
    }
    d.schemas = d.schemas.filter(function(s){ return s && s.title; }).map(function(s){
      if(!Array.isArray(s.flow)) s.flow = [];
      if(s.tag == null) s.tag = '';
      if(s.note == null) s.note = '';
      return s;
    });
    d.legend = d.legend.filter(function(l){ return l && (l.k || l.v); });
  });
  return n;
}

function schemaVisible(ch){
  try{
    var carte = document.querySelector('#pg-maps .schema-card');
    if(!carte) return;
    var d = (typeof MAP_DATA !== 'undefined') ? MAP_DATA[ch] : null;
    var combien = d && Array.isArray(d.schemas) ? d.schemas.length : 0;
    carte.style.display = combien ? '' : 'none';
    var grille = document.querySelector('#pg-maps .map-grid');
    if(grille) grille.style.gridTemplateColumns = combien ? '' : '1fr';
  }catch(e){}
}

function compteurs(){
  try{
    var n = (typeof MAP_DATA !== 'undefined') ? Object.keys(MAP_DATA).length : 0;
    if(!n) return;
    var sub = document.querySelector('#pg-maps .maps-sub');
    if(sub) sub.textContent = sub.textContent.replace(/des\s+\d+\s+chapitres/, 'des ' + n + ' chapitres');
    var badge = document.querySelector('#pg-maps .ai-badge');
    if(badge) badge.textContent = badge.textContent.replace(/\d+\s+chapitres/, n + ' chapitres');
  }catch(e){}
}

normaliser();

if(typeof window.renderMaps === 'function'){
  var old = window.renderMaps;
  window.renderMaps = function(ch){
    normaliser();
    var r;
    try{ r = old.apply(this, arguments); }
    catch(e){
      try{ console.warn('[cartes v231] rendu partiel du chapitre ' + ch, e); }catch(_){}
      try{ if(typeof renderVisualMap === 'function') renderVisualMap(ch); }catch(_){}
    }
    schemaVisible(ch);
    compteurs();
    return r;
  };
}

function tout(){ normaliser(); compteurs(); }
if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tout);
else tout();
[400, 1200, 2600, 4200, 7000].forEach(function(t){ setTimeout(tout, t); });

if(typeof window.showPg === 'function'){
  var oldP = window.showPg;
  window.showPg = function(pg){
    if(pg === 'maps') normaliser();
    var r = oldP.apply(this, arguments);
    if(pg === 'maps'){ setTimeout(compteurs, 60); setTimeout(compteurs, 300); }
    return r;
  };
}
})();
</script>
"""

s = io.open(SRC, encoding='utf-8').read()
assert 'eco-cartes-correctif-v231"' not in s, 'le correctif est déjà posé'
assert 'id="map-branches"' in s and 'renderVisualMap' in s, 'section Cartes introuvable'

# -------------------------------------------------- carte mentale visuelle
# Le moteur v83 donne à chaque nœud une hauteur fixe alors que le libellé est
# replié sur quatre lignes au plus : un intitulé long déborde de sa boîte et
# chevauche le nœud suivant. La hauteur suit désormais le nombre de lignes.
HAUTEUR = """  /* la hauteur d'un noeud suit le nombre de lignes de son libelle : sans cela,
     un intitule long deborde de sa boite et chevauche le noeud suivant. */
  function hauteurNoeud(txt,depth,mini){
    var kind = depth===0?'root':depth===1?'main':depth===2?'sub':'leaf';
    var max = kind==='root'?26:kind==='main'?24:kind==='sub'?25:27;
    var fs = kind==='root'?15:kind==='main'?13:kind==='sub'?12:11;
    var n = wrapText(txt,max).length;
    return Math.max(mini, n*(fs+4) + 14);
  }

  function buildLayout(data){"""

REMP = [
    ("  function buildLayout(data){", HAUTEUR),
    ("      const h=hs[Math.min(depth,hs.length-1)];",
     "      const h=hauteurNoeud(n.title,depth,hs[Math.min(depth,hs.length-1)]);"),
    ("        const top=y; y+=unit+gapLeaf;",
     "        const top=y; y+=Math.max(unit,h)+gapLeaf;"),
]
i = s.find('<script id="v83-visual-maps-fix-js">')
assert i > 0, 'couche v83 des cartes visuelles introuvable'
j = s.find('</script>', i)
bloc = s[i:j]
for a, b in REMP:
    assert bloc.count(a) == 1, (bloc.count(a), a[:50])
    bloc = bloc.replace(a, b)
s = s[:i] + bloc + s[j:]
print('moteur de la carte visuelle : hauteur des nœuds ajustée')

s = s.rstrip() + '\n' + SCRIPT.strip() + '\n'
io.open(DST, 'w', encoding='utf-8').write(s)
print('correctif des Cartes posé')
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
