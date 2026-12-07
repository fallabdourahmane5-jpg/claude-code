# -*- coding: utf-8 -*-
"""Pose la nouvelle section « Cartes » (v232).

La section est entièrement reconstruite par sa couche : carte d'ensemble,
branches qui s'ouvrent sur une explication typée, sous-branches explorables,
schémas reliés aux branches. L'ancien moteur (renderMaps / renderVisualMap)
est neutralisé par la couche elle-même.

Deux retouches de source accompagnent la pose :
  — le renvoi vers un passage du cours de la section Recherche est exposé,
    afin que les cartes ouvrent le cours exactement au même endroit ;
  — le correctif d'affichage v231, qui ne visait que l'ancien balisage, est
    retiré puisque ce balisage disparaît.
"""

import io
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v231.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v232.html'
DATA = sys.argv[3] if len(sys.argv) > 3 else 'cm_data.json'

s = io.open(os.path.join(ICI, SRC), encoding='utf-8').read()
assert 'id="eco-cartes-v232"' not in s, 'la couche est déjà posée'
assert 'id="pg-maps"' in s, 'section Cartes introuvable'

# ------------------------------------------------- 1. renvoi vers le cours
AV = 'function viserBloc(c, b){'
AP = ('/* la section Cartes ouvre les passages du cours par le même chemin */\n'
      'try{ window.__ecoOuvrirRenvoi = ouvrir; }catch(_){}\n'
      'function viserBloc(c, b){')
assert s.count(AV) == 1, 'point d’exposition du renvoi introuvable (%d)' % s.count(AV)
s = s.replace(AV, AP)
print('renvoi vers le cours exposé')

# l'index des blocs du chapitre n'est construit qu'à la demande : tant
# qu'aucune recherche n'a été lancée, le marquage des blocs est absent et le
# texte cible est vide, si bien que le renvoi n'allait nulle part. On prépare
# donc l'index avant d'afficher le chapitre.
AV2 = ('      var ch = k[1], b = k[2];\n'
       '      if(typeof openCh === \'function\') openCh(Number(ch) || ch);')
AP2 = ('      var ch = k[1], b = k[2];\n'
       '      /* l\'index des blocs est construit à la demande : on le prépare\n'
       '         avant l\'affichage, pour que le bloc visé porte son marquage */\n'
       '      if(b != null && b >= 0){ try{ blocsChapitre(String(ch)); }catch(_){} }\n'
       '      if(typeof openCh === \'function\') openCh(Number(ch) || ch);')
assert s.count(AV2) == 1, 'ouverture de chapitre introuvable (%d)' % s.count(AV2)
s = s.replace(AV2, AP2)
print('index des blocs préparé avant l’ouverture du chapitre')

# Le repérage du bloc visé est repris pour trois raisons :
#   — l'affichage du chapitre ne repart pas du balisage réinjecté, si bien
#     que le repérage passe par le texte ;
#   — cette comparaison échouait sur les blocs de définition, car le « : »
#     qui sépare le terme de sa définition dans l'index n'existe pas dans la
#     page ; on vise donc d'abord le même rang (l'index est construit sur le
#     même découpage) puis on compare des textes sans ponctuation ;
#   — des couches antérieures rejouent l'affichage du chapitre peu après
#     l'ouverture : le bloc repéré était détaché et le repère perdu. On le
#     repose donc tant que le chapitre se réaffiche.
AV3 = """function viserBloc(c, b){
  /* d'abord le marquage posé au découpage ; s'il a été effacé par un
     réaffichage du chapitre, on retrouve le bloc par son texte */
  var bl = (BL[c] || [])[b];
  var cible = bl ? nz(bl.x).slice(0, 80) : '';
  var essais = 0;
  (function boucle(){
    essais++;
    var p = document.getElementById('sect-cours');
    var el = p ? p.querySelector('[data-rb="' + b + '"]') : null;
    if(!el && p && cible){
      var cands = p.querySelectorAll(SEL), i;
      for(i = 0; i < cands.length; i++){
        var z = nz(cands[i].innerText || '');
        if(z.length > 10 && (z.indexOf(cible) === 0 || cible.indexOf(z.slice(0, 60)) === 0)){
          el = cands[i]; break;
        }
      }
      if(!el){
        for(i = 0; i < cands.length; i++){
          if(nz(cands[i].innerText || '').indexOf(cible.slice(0, 50)) >= 0){
            el = cands[i]; break;
          }
        }
      }
    }
    if(el){ flasher(el); return; }
    if(essais < 16) setTimeout(boucle, 120);
  })();
}"""
AP3 = """var VISE = 0;
function viserBloc(c, b){
  /* un nouveau renvoi annule les relances du précédent, sinon deux repères
     s'allumeraient en même temps */
  var jeton = ++VISE;
  /* d'abord le marquage posé au découpage ; s'il a été effacé par un
     réaffichage du chapitre, on retrouve le bloc par son rang puis par son
     texte, débarrassé de sa ponctuation */
  var bl = (BL[c] || [])[b];
  var cible = bl ? nz(bl.x).slice(0, 80) : '';
  function mots(x){
    return nz(x).replace(/[^a-z0-9 ]+/g, ' ').replace(/ +/g, ' ').trim();
  }
  function reperer(){
    var p = document.getElementById('sect-cours');
    if(!p) return null;
    var el = p.querySelector('[data-rb="' + b + '"]');
    if(el || !cible) return el;
    var cands = p.querySelectorAll(SEL), tot = (BL[c] || []).length, i;
    /* même découpage, même sélecteur : à nombre de blocs égal, le bloc
       visé occupe le même rang que dans l'index */
    if(tot && cands.length === tot && cands[b]) return cands[b];
    var cm = mots(cible);
    for(i = 0; i < cands.length; i++){
      var z = mots(cands[i].innerText || '');
      if(z.length > 10 && (z.indexOf(cm) === 0 || cm.indexOf(z.slice(0, 60)) === 0)){
        return cands[i];
      }
    }
    for(i = 0; i < cands.length; i++){
      if(mots(cands[i].innerText || '').indexOf(cm.slice(0, 50)) >= 0){
        return cands[i];
      }
    }
    return null;
  }
  var essais = 0, pose = null;
  (function boucle(){
    essais++;
    if(jeton !== VISE) return;
    var el = reperer();
    if(el){ pose = el; flasher(el); relances(); return; }
    if(essais < 16) setTimeout(boucle, 120);
  })();
  /* l'affichage du chapitre est rejoué par des couches antérieures : le
     bloc repéré se retrouve détaché et le repère disparaît. On le repose
     tant que la page bouge. */
  function relances(){
    [320, 700, 1400, 2400, 4200].forEach(function(ms){
      setTimeout(function(){
        try{
          if(jeton !== VISE) return;
          if(pose && pose.isConnected && pose.classList.contains('rq-flash')) return;
          var p = document.getElementById('sect-cours');
          if(!p || !p.offsetParent) return;
          var el = reperer();
          if(el && el !== pose){ pose = el; flasher(el); }
          else if(el){ el.classList.remove('rq-flash'); void el.offsetWidth;
            el.classList.add('rq-flash'); }
        }catch(e){}
      }, ms);
    });
  }
}"""
assert s.count(AV3) == 1, 'repérage du bloc introuvable (%d)' % s.count(AV3)
s = s.replace(AV3, AP3)
print('repérage du bloc de cours consolidé')

# --------------------------------------- 2. retrait du correctif v231
retires = 0
for ouv, fin in (('<style id="eco-cartes-correctif-v231-style">', '</style>'),
                 ('<script id="eco-cartes-correctif-v231">', '</script>')):
    i = s.find(ouv)
    if i < 0:
        continue
    j = s.find(fin, i)
    assert j > i, 'bloc non refermé : ' + ouv
    s = s[:i] + s[j + len(fin):]
    retires += 1
print('correctif v231 retiré : %d bloc(s)' % retires)

# ------------------------------------------------------ 3. pose la couche
D = json.load(io.open(os.path.join(ICI, DATA), encoding='utf-8'))
charge = 'var CM = ' + json.dumps(D, ensure_ascii=False,
                                  separators=(',', ':')) + ';'
for mot in ('</script>', '<script'):
    assert mot not in charge, 'la charge contient une balise de script'
assert json.loads(charge[len('var CM = '):-1]) == D

js = io.open(os.path.join(ICI, 'cartes232.js'), encoding='utf-8').read()
assert '/* __PAYLOAD__ */' in js
js = js.replace('/* __PAYLOAD__ */', charge, 1)
css = io.open(os.path.join(ICI, 'cartes232.css'), encoding='utf-8').read()

bloc = ('\n<style id="eco-cartes-v232-style">\n' + css + '\n</style>\n'
        '<script id="eco-cartes-v232">\n' + js + '\n</script>\n')
i = s.rfind('</body>')
if i > 0:
    s = s[:i] + bloc + s[i:]
else:
    s = s.rstrip() + '\n' + bloc

io.open(os.path.join(ICI, DST), 'w', encoding='utf-8').write(s)

nb = sum(len(c['br']) for c in D['ch'].values())
ns = sum(len(b.get('e') or []) for c in D['ch'].values() for b in c['br'])
nsc = sum(len(c['sc']) for c in D['ch'].values())
print('cartes posées : %d chapitres · %d branches · %d sous-branches · %d schémas'
      % (len(D['ch']), nb, ns, nsc))
print('couche : %.0f Ko de moteur, %.0f Ko de style, %.0f Ko de données'
      % ((len(js.encode()) - len(charge.encode())) / 1024,
         len(css.encode()) / 1024, len(charge.encode()) / 1024))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
