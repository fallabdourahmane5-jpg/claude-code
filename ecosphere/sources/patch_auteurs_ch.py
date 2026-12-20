# -*- coding: utf-8 -*-
"""Section « Auteurs » : rétablit l'étiquette de chapitre des fiches.

Constat : la carte d'un auteur affiche « Chapitre ${a.ch} ». Les auteurs
ajoutés par les couches de chapitres portent la liste `chapters` et non le
champ `ch` : leur carte annonçait donc « Chapitre undefined » — 66 cartes sur
341 dans la version précédente.

Correctif, strictement additif : après chaque rendu de la grille, l'étiquette
est réécrite à partir de `chapters` (ou de `ch`), avec le libellé lisible de
chaque chapitre et non son numéro interne. Aucune donnée n'est modifiée.
"""

import io
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v238.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238_aut.html'

SCRIPT = r"""
<script id="eco-auteurs-chapitres">
(function(){
'use strict';
if(window.__ECO_AUT_CH) return;
window.__ECO_AUT_CH = true;

function libelle(n){
  var k = parseInt(n, 10);
  if(!(k > 0)) return '';
  if(k <= 10) return '1re année — ch. ' + k;
  if(k >= 21 && k <= 29) return '2ᵉ année — ch. ' + (k - 20);
  return 'Chapitre ' + k;
}

function chapitres(a){
  var l = [];
  if(a && Array.isArray(a.chapters)) l = a.chapters.slice();
  else if(a && a.chapters != null) l = [a.chapters];
  if(a && a.ch != null && l.map(String).indexOf(String(a.ch)) < 0) l.unshift(a.ch);
  var vus = {}, out = [];
  l.forEach(function(x){
    var t = libelle(x);
    if(t && !vus[t]){ vus[t] = 1; out.push(t); }
  });
  out.sort(function(x, y){
    var a1 = x.indexOf('2') === 0 ? 2 : 1, b1 = y.indexOf('2') === 0 ? 2 : 1;
    if(a1 !== b1) return a1 - b1;
    return (parseInt(x.replace(/\D+/g, ''), 10) || 0) - (parseInt(y.replace(/\D+/g, ''), 10) || 0);
  });
  return out;
}

var occupe = false;
function reecrire(){
  if(occupe) return;
  occupe = true;
  try{
    var A = null;
    try{ A = AUTHORS; }catch(e){ A = window.AUTHORS; }
    if(!A) return;
    var cartes = document.querySelectorAll('#ag .ac');
    for(var i = 0; i < cartes.length; i++){
      var el = cartes[i], z = el.querySelector('.ac-ch');
      if(!z) continue;
      var oc = el.getAttribute('onclick') || '';
      var m = oc.match(/openAuthor\((\d+)\)/);
      if(!m) continue;
      var a = A[Number(m[1])];
      if(!a) continue;
      var l = chapitres(a);
      var txt = l.length ? l.join(' · ') : '';
      if(z.textContent !== txt) z.textContent = txt;
    }
  }catch(e){ try{ console.warn('[auteurs-ch]', e); }catch(_){} }
  occupe = false;
}

if(typeof window.renderAuthors === 'function'){
  var old = window.renderAuthors;
  window.renderAuthors = function(){
    var r = old.apply(this, arguments);
    reecrire();
    return r;
  };
}
if(typeof window.showPg === 'function'){
  var oldP = window.showPg;
  window.showPg = function(pg){
    var r = oldP.apply(this, arguments);
    if(pg === 'authors'){ setTimeout(reecrire, 60); setTimeout(reecrire, 400); }
    return r;
  };
}
try{
  var g = document.getElementById('ag');
  if(g) new MutationObserver(function(){ reecrire(); }).observe(g, {childList:true});
}catch(e){}
[600, 1600, 3200, 5200, 8000].forEach(function(t){ setTimeout(reecrire, t); });
})();
</script>
"""

s = io.open(SRC, encoding='utf-8').read()
assert 'id="eco-auteurs-chapitres"' not in s, 'la couche est déjà posée'
assert '<div class="ac-ch">Chapitre ${a.ch}</div>' in s, 'rendu des cartes introuvable'

i = s.rfind('</body>')
bloc = '\n' + SCRIPT.strip() + '\n'
if i > 0:
    s = s[:i] + bloc + s[i:]
else:
    s = s.rstrip() + bloc

io.open(DST, 'w', encoding='utf-8').write(s)
print('couche posée : étiquette de chapitre des fiches d’auteur')
print('%s -> %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
