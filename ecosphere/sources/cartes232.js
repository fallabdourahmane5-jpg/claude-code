/* ÉcoSphère — section « Cartes » (v232)
   Une carte d'ensemble par chapitre, des branches qui s'ouvrent sur une vraie
   explication, des sous-branches explorables, et des schémas reliés aux
   branches qu'ils éclairent. Le contenu détaillé reste dans le volet : la
   carte, elle, ne porte que des intitulés courts. */
(function(){
'use strict';
if(window.__ECO_CM232) return;
window.__ECO_CM232 = true;

/* __PAYLOAD__ */

var CH = CM.ch, ORD = CM.ord;
var CLE = 'eco.cartes.v232';

/* ------------------------------------------------------------- état */
var S = {ch:null, b:null, n:null, sc:null, z:1, tx:0, ty:0};

function lire(){
  try{
    var o = JSON.parse(localStorage.getItem(CLE) || '{}');
    if(o && o.ch && CH[o.ch]) S.ch = String(o.ch);
  }catch(e){}
  if(!S.ch) S.ch = ORD[0];
}
function noter(){
  try{ localStorage.setItem(CLE, JSON.stringify({ch:S.ch})); }catch(e){}
}

/* ------------------------------------------------------------ outils */
function esc(s){
  return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;')
    .replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}
/* le gras est la seule mise en forme admise dans les textes */
function rich(s){
  return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>');
}
function chLib(k){
  k = String(k);
  return Number(k) >= 21 ? '2ᵉ année — ch.' + (Number(k) - 20) : 'Chapitre ' + k;
}
function chLong(k){
  k = String(k);
  return Number(k) >= 21 ? 'Deuxième année, chapitre ' + (Number(k) - 20)
                         : 'Chapitre ' + k;
}
var KL = {notion:'Notion', mecanisme:'Mécanisme', auteur:'Auteur',
          fait:'Repère', partie:'Partie du cours'};

function branche(id){
  var c = CH[S.ch]; if(!c) return null;
  for(var i = 0; i < c.br.length; i++) if(c.br[i].i === id) return c.br[i];
  return null;
}
function noeud(bid, nid){
  var b = branche(bid); if(!b) return null;
  var e = b.e || [];
  for(var i = 0; i < e.length; i++) if(e[i].i === nid) return e[i];
  return null;
}
function courant(){
  if(S.n) return noeud(S.b, S.n);
  if(S.b) return branche(S.b);
  return null;
}
function schema(id){
  var c = CH[S.ch]; if(!c) return null;
  var sc = c.sc || [];
  for(var i = 0; i < sc.length; i++) if(sc[i].i === id) return sc[i];
  return null;
}

/* ------------------------------------------------- repli des libellés */
function plier(txt, max){
  var mots = String(txt || '').split(/\s+/).filter(Boolean);
  var l = [], ligne = '';
  mots.forEach(function(m){
    var t = ligne ? ligne + ' ' + m : m;
    if(t.length > max && ligne){ l.push(ligne); ligne = m; } else ligne = t;
  });
  if(ligne) l.push(ligne);
  if(l.length > 4){ l = l.slice(0, 4); l[3] = l[3].replace(/.{2}$/, '…'); }
  return l;
}

/* ================================================= carte (SVG radial) */
var LARG = 1180, HAUT = 720;
/* emprise réelle des nœuds dessinés : « Recentrer » s'y ajuste, de sorte que
   la carte remplisse le cadre quel que soit le nombre de branches. */
var VUE = {x:0, y:0, w:LARG, h:HAUT};
function emprise(x0, y0, w, h){
  VUE.x = Math.min(VUE.x, x0); VUE.y = Math.min(VUE.y, y0);
  VUE.w = Math.max(VUE.w, x0 + w); VUE.h = Math.max(VUE.h, y0 + h);
}

function boite(x, y, w, lignes, cls, fs, kind, nSous){
  var h = Math.max(38, lignes.length * (fs + 4) + 20);
  var y0 = y - h / 2, x0 = x - w / 2;
  emprise(x0, y0 - 16, w, h + 20);
  var dep = y0 + h / 2 - ((lignes.length - 1) * (fs + 4)) / 2 + fs * 0.34;
  var t = '<g class="' + cls + '">'
    + '<rect class="cm-box" x="' + x0 + '" y="' + y0 + '" width="' + w
    + '" height="' + h + '" rx="13"/>';
  lignes.forEach(function(ln, i){
    t += '<text class="cm-lab" x="' + x + '" y="' + (dep + i * (fs + 4))
      + '" text-anchor="middle">' + esc(ln) + '</text>';
  });
  if(kind){
    t += '<text class="cm-kind" x="' + x + '" y="' + (y0 - 7)
      + '" text-anchor="middle">' + esc(kind.toUpperCase()) + '</text>';
  }
  if(nSous){
    t += '<circle class="cm-dot" cx="' + (x0 + w - 11) + '" cy="' + (y0 + 12)
      + '" r="8.5"/>'
      + '<text class="cm-badge" x="' + (x0 + w - 11) + '" y="' + (y0 + 15.4)
      + '" text-anchor="middle" style="fill:#131720">' + nSous + '</text>';
  }
  return t + '</g>';
}

function dessiner(){
  var c = CH[S.ch];
  var cx = LARG / 2, cy = HAUT / 2;
  VUE = {x:cx - 40, y:cy - 40, w:cx + 40, h:cy + 40};
  var svg = '<svg viewBox="0 0 ' + LARG + ' ' + HAUT + '" width="' + LARG
          + '" height="' + HAUT + '" xmlns="http://www.w3.org/2000/svg">';
  var liens = '', noeuds = '';

  if(!S.b){
    /* ---- vue d'ensemble : le noyau et les grandes branches */
    var br = c.br, n = br.length;
    var rx = n > 7 ? 420 : 380, ry = n > 5 ? 248 : 210;
    var w = n > 7 ? 196 : 212;
    br.forEach(function(b, i){
      var a = -Math.PI / 2 + (i * 2 * Math.PI) / n;
      var x = cx + rx * Math.cos(a), y = cy + ry * Math.sin(a);
      var dx = Math.max(60, Math.abs(x - cx) * 0.45);
      var sx = cx + (x > cx ? 96 : -96), sy = cy + (y > cy ? 20 : -20);
      liens += '<path class="cm-link' + (S.b === b.i ? ' cm-lk-on' : '')
        + '" d="M ' + sx + ' ' + sy + ' C ' + (sx + (x > cx ? dx : -dx)) + ' '
        + sy + ', ' + (x - (x > cx ? dx : -dx)) + ' ' + y + ', ' + x + ' '
        + y + '"/>';
      noeuds += boite(x, y, w, plier(b.t, 24),
        'cm-g' + (S.b === b.i ? ' on' : '') + '" data-b="' + b.i, 13,
        '', (b.e || []).length);
    });
    noeuds += boite(cx, cy, 236, plier(c.c || c.t, 22), 'cm-g cm-core" data-b="',
      15, '', 0);
  }else{
    /* ---- vue d'une branche : la branche au centre, ses sous-branches */
    var b = branche(S.b), e = b.e || [], m = e.length || 1;
    var rx2 = m > 6 ? 430 : 376, ry2 = m > 4 ? 250 : 196;
    var w2 = m > 6 ? 200 : 216;
    e.forEach(function(s, i){
      var a = -Math.PI / 2 + (i * 2 * Math.PI) / m;
      var x = cx + rx2 * Math.cos(a), y = cy + ry2 * Math.sin(a);
      var dx = Math.max(60, Math.abs(x - cx) * 0.45);
      var sx = cx + (x > cx ? 104 : -104), sy = cy + (y > cy ? 20 : -20);
      liens += '<path class="cm-link' + (S.n === s.i ? ' cm-lk-on' : '')
        + '" d="M ' + sx + ' ' + sy + ' C ' + (sx + (x > cx ? dx : -dx)) + ' '
        + sy + ', ' + (x - (x > cx ? dx : -dx)) + ' ' + y + ', ' + x + ' '
        + y + '"/>';
      noeuds += boite(x, y, w2, plier(s.t, 25),
        'cm-g cm-sub' + (S.n === s.i ? ' on' : '') + '" data-b="' + S.b
        + '" data-n="' + s.i, 12, KL[s.k] || '', 0);
    });
    noeuds += boite(cx, cy, 250, plier(b.t, 21),
      'cm-g cm-core' + (!S.n ? ' on' : '') + '" data-b="' + S.b, 15, '', 0);
  }
  return svg + liens + noeuds + '</svg>';
}

/* ================================================= volet d'explication */
function liste(arr){
  return '<ul class="cm-ul">' + (arr || []).map(function(x){
    return '<li class="cm-li">' + rich(x) + '</li>';
  }).join('') + '</ul>';
}
function sec(titre, corps){
  if(!corps) return '';
  return '<div class="cm-sec"><h3 class="cm-sh">' + esc(titre) + '</h3>'
       + corps + '</div>';
}

function corpsNotion(x){
  var h = sec('Définition', '<p class="cm-p">' + rich(x.def) + '</p>');
  if(x.dist && x.dist.t){
    h += sec('À ne pas confondre', '<div class="cm-note cm-dist"><strong>'
      + rich(x.dist.t) + '</strong> — ' + rich(x.dist.e) + '</div>');
  }
  if(x.ex) h += sec('Exemple', '<p class="cm-p">' + rich(x.ex) + '</p>');
  return h;
}
function corpsMecanisme(x){
  var h = '<div class="cm-io">';
  if(x.dep) h += '<div class="cm-dep"><b>Point de départ</b>' + rich(x.dep) + '</div>';
  h += '</div>';
  h += sec('Étapes', '<div class="cm-steps">' + (x.et || []).map(function(e){
    return '<div class="cm-step"><div class="cm-st">' + rich(e.t) + '</div>'
      + (e.w ? '<div class="cm-sw">' + rich(e.w) + '</div>' : '') + '</div>';
  }).join('') + '</div>');
  if(x.res){
    h += '<div class="cm-io"><div class="cm-res"><b>Résultat</b>'
      + rich(x.res) + '</div></div>';
  }
  if(x.hyp && x.hyp.length){
    h += sec('Hypothèses qui changent le résultat', liste(x.hyp));
  }
  return h;
}
function corpsAuteur(x){
  var h = sec('Idée', '<p class="cm-p">' + rich(x.idee) + '</p>');
  if(x.rais) h += sec('Raisonnement', '<p class="cm-p">' + rich(x.rais) + '</p>');
  if(x.form){
    h += sec('À mobiliser en dissertation',
      '<div class="cm-note cm-form">« ' + rich(x.form) + ' »</div>');
  }
  return h;
}
function corpsFait(x){
  var h = sec('Contexte', '<p class="cm-p">' + rich(x.ctx) + '</p>');
  if(x.ill) h += sec('Ce que cela permet d’illustrer',
    '<p class="cm-p">' + rich(x.ill) + '</p>');
  return h;
}
function corpsPartie(x){
  var h = sec('Idée centrale', '<p class="cm-p">' + rich(x.idee) + '</p>');
  if(x.liens && x.liens.length){
    h += sec('Comment les sous-parties s’enchaînent', liste(x.liens));
  }
  return h;
}

function corps(o){
  var x = o.x || {}, h = '';
  if(o.k === 'notion') h = corpsNotion(x);
  else if(o.k === 'mecanisme') h = corpsMecanisme(x);
  else if(o.k === 'auteur') h = corpsAuteur(x);
  else if(o.k === 'fait') h = corpsFait(x);
  else h = corpsPartie(x);
  if(x.pts && x.pts.length) h += sec('Repères à retenir', liste(x.pts));
  if(x.note) h += sec('Nuance', '<div class="cm-note">' + rich(x.note) + '</div>');
  return h;
}

function volet(){
  var o = courant(), c = CH[S.ch];
  var z = document.getElementById('cm-panel');
  if(!z) return;
  if(!o){
    z.innerHTML = '<div class="cm-ptop"><span class="cm-pk k-partie">'
      + 'Vue d’ensemble</span><h2>' + esc(c.t) + '</h2>'
      + '<div class="cm-ppath">' + esc(chLong(S.ch)) + '</div></div>'
      + '<div class="cm-pbody">'
      + sec('Ce que porte le chapitre', '<p class="cm-p">' + rich(c.s) + '</p>')
      + sec('Les grandes branches', '<div class="cm-go">' + c.br.map(function(b){
          return '<button class="cm-gob" data-b="' + esc(b.i) + '">'
            + esc(b.t) + '</button>';
        }).join('') + '</div>')
      + (c.sc && c.sc.length ? sec('Schémas du chapitre',
          '<div class="cm-go">' + c.sc.map(function(s){
            return '<button class="cm-gob cm-schema" data-sc="' + esc(s.i)
              + '">' + esc(s.t) + '</button>';
          }).join('') + '</div>') : '')
      + '</div>';
    z.classList.remove('cm-open');
    return;
  }
  var b = branche(S.b);
  var chemin = esc(chLong(S.ch)) + ' › ' + esc(b.t)
             + (S.n ? ' › ' + esc(o.t) : '');
  var pied = '';
  if(!S.n && (o.e || []).length){
    pied += sec('Explorer les sous-branches', '<div class="cm-go">'
      + o.e.map(function(s){
          return '<button class="cm-gob" data-b="' + esc(S.b) + '" data-n="'
            + esc(s.i) + '">' + esc(s.t) + '</button>';
        }).join('') + '</div>');
  }
  var g = (o.g || []).map(schema).filter(Boolean);
  if(g.length){
    pied += sec('Schémas à ouvrir', '<div class="cm-go">' + g.map(function(s){
      return '<button class="cm-gob cm-schema" data-sc="' + esc(s.i) + '">'
        + esc(s.t) + '</button>';
    }).join('') + '</div>');
  }
  if(o.p){
    pied += '<div class="cm-sec"><div class="cm-go">'
      + '<button class="cm-gob cm-cours" data-p="' + esc(o.p[0]) + ':'
      + esc(o.p[1]) + '">Lire le passage du cours →</button></div></div>';
  }
  z.innerHTML = '<button class="cm-close" data-fermer="1">← Carte</button>'
    + '<div class="cm-ptop"><span class="cm-pk k-' + esc(o.k || 'partie') + '">'
    + esc(KL[o.k] || 'Partie du cours') + '</span><h2>' + esc(o.t) + '</h2>'
    + '<div class="cm-ppath">' + chemin + '</div></div>'
    + '<div class="cm-pbody">' + corps(o) + pied + '</div>';
  z.classList.add('cm-open');
  hauteurVolet();
  var bd = z.querySelector('.cm-pbody'); if(bd) bd.scrollTop = 0;
}

/* ======================================================== les schémas */
function schChaine(d){
  var h = '<div class="cm-chain">';
  (d.et || []).forEach(function(e, i){
    if(i) h += '<div class="cm-car">↓</div>';
    h += '<div class="cm-cstep">' + rich(e.t)
      + (e.w ? '<small>' + rich(e.w) + '</small>' : '') + '</div>';
  });
  return h + '</div>';
}
function schCompare(d){
  var h = '<table class="cm-cmp"><thead><tr><th></th>'
    + (d.cols || []).map(function(c){ return '<th>' + esc(c) + '</th>'; }).join('')
    + '</tr></thead><tbody>';
  (d.lignes || []).forEach(function(l){
    h += '<tr><th>' + rich(l.c) + '</th>'
      + (l.v || []).map(function(v){ return '<td>' + rich(v) + '</td>'; }).join('')
      + '</tr>';
  });
  /* un tableau à plusieurs colonnes dépasse la largeur d'une carte : on le
     laisse défiler horizontalement plutôt que déborder */
  return '<div class="cm-cmpw">' + h + '</tbody></table></div>';
}
function schFlux(d){
  return '<div class="cm-flux">' + (d.routes || []).map(function(r){
    return '<div class="cm-route"><b>' + esc(r.t) + '</b>'
      + (r.hops || []).map(function(o){
          return '<div class="cm-hop"><em>' + esc(o.de) + '</em>'
            + '<i>— ' + esc(o.via) + ' →</i><em>' + esc(o.vers) + '</em></div>';
        }).join('') + '</div>';
  }).join('') + '</div>';
}
function schFrise(d){
  return '<div class="cm-frise">' + (d.ev || []).map(function(e){
    return '<div class="cm-fe"><b>' + esc(e.d) + '</b><div>' + rich(e.t)
      + '</div></div>';
  }).join('') + '</div>';
}
function schArbre(d){
  return '<div class="cm-tree"><div class="cm-q">' + rich(d.q) + '</div>'
    + '<div class="cm-br">' + (d.br || []).map(function(b){
        return '<div class="cm-brx"><b>' + rich(b.c) + '</b>' + rich(b.r)
          + '</div>';
      }).join('') + '</div></div>';
}
var SCH = {chaine:schChaine, compare:schCompare, flux:schFlux,
           frise:schFrise, arbre:schArbre};
var SCL = {chaine:'Chaîne causale', compare:'Comparaison', flux:'Flux',
           frise:'Frise', arbre:'Arbre de décision'};

function carteSchema(s){
  var f = SCH[s.k] || schChaine;
  var ou = (CH[S.ch].br || []).filter(function(b){
    if((b.g || []).indexOf(s.i) >= 0) return true;
    return (b.e || []).some(function(n){ return (n.g || []).indexOf(s.i) >= 0; });
  });
  var liens = ou.slice(0, 3).map(function(b){
    return '<button class="cm-gob" data-b="' + esc(b.i) + '">↑ ' + esc(b.t)
      + '</button>';
  }).join('');
  return '<div class="cm-card cm-sc k-' + esc(s.k) + '" id="cm-sc-'
    + esc(s.i) + '">'
    + '<div class="cm-sctop"><h4>' + esc(s.t) + '</h4><span class="cm-tag t-'
    + esc(s.k) + '">' + esc(SCL[s.k] || 'Schéma') + '</span></div>'
    + f(s.d || {})
    + (s.l ? '<div class="cm-lect"><b>Lecture</b>' + rich(s.l) + '</div>' : '')
    + '<div class="cm-scfoot">' + liens
    + (s.p ? '<button class="cm-gob cm-cours" data-p="' + esc(s.p[0]) + ':'
        + esc(s.p[1]) + '">Passage du cours →</button>' : '')
    + '</div></div>';
}

/* =========================================================== sommaire */
function sommaire(){
  var c = CH[S.ch];
  var h = '<h3>Sommaire du chapitre</h3><p class="cm-sub">' + esc(c.t) + '</p>'
        + '<div class="cm-nav">';
  h += '<button class="cm-nb' + (!S.b ? ' on' : '') + '" data-b=""><i>◎</i>'
    + 'Vue d’ensemble</button>';
  c.br.forEach(function(b){
    h += '<button class="cm-nb' + (S.b === b.i && !S.n ? ' on' : '')
      + '" data-b="' + esc(b.i) + '"><i>▸</i>' + esc(b.t) + '</button>';
    if(S.b === b.i && (b.e || []).length){
      h += '<div class="cm-nn">' + b.e.map(function(s){
        return '<button class="cm-ns' + (S.n === s.i ? ' on' : '')
          + '" data-b="' + esc(b.i) + '" data-n="' + esc(s.i) + '">'
          + esc(s.t) + '</button>';
      }).join('') + '</div>';
    }
  });
  h += '</div>';
  if((c.sc || []).length){
    h += '<div class="cm-sidefoot"><h3>Schémas</h3><div class="cm-nav">'
      + c.sc.map(function(s){
          return '<button class="cm-ns" data-sc="' + esc(s.i) + '">'
            + esc(s.t) + '</button>';
        }).join('') + '</div></div>';
  }
  return h;
}

/* ============================================================== rendu */
function filAriane(){
  var c = CH[S.ch], b = S.b ? branche(S.b) : null, n = S.n ? courant() : null;
  var h = '<div class="cm-crumb">'
    + '<button class="cm-cb' + (!S.b ? ' on' : '') + '" data-b="">'
    + esc(chLib(S.ch)) + '</button>';
  if(b){
    h += '<span>›</span><button class="cm-cb' + (!S.n ? ' on' : '')
      + '" data-b="' + esc(b.i) + '">' + esc(b.t) + '</button>';
  }
  if(n && S.n){
    h += '<span>›</span><button class="cm-cb on" data-b="' + esc(S.b)
      + '" data-n="' + esc(S.n) + '">' + esc(n.t) + '</button>';
  }
  h += '</div><div class="cm-tools">'
    + '<button class="cm-tool" data-z="-" title="Dézoomer">−</button>'
    + '<button class="cm-tool cm-wide" data-z="0" title="Recentrer">Recentrer</button>'
    + '<button class="cm-tool" data-z="+" title="Zoomer">+</button></div>';
  return h;
}

function appliquer(){
  var cv = document.getElementById('cm-canvas');
  if(cv) cv.style.transform = 'translate(' + S.tx + 'px,' + S.ty + 'px) scale('
    + S.z + ')';
}
function recentrer(){
  var st = document.getElementById('cm-stage');
  if(!st) return;
  var w = st.clientWidth || 900, h = st.clientHeight || 600;
  var lw = Math.max(260, VUE.w - VUE.x), lh = Math.max(200, VUE.h - VUE.y);
  S.z = Math.min(1.25, Math.max(0.3, Math.min((w - 54) / lw, (h - 72) / lh)));
  S.tx = (w - lw * S.z) / 2 - VUE.x * S.z;
  S.ty = (h - lh * S.z) / 2 - VUE.y * S.z;
  appliquer();
}

/* sur téléphone le volet monte depuis le bas ; la barre de navigation de
   l'application est fixe et occupe une hauteur variable selon la largeur de
   l'écran. On la mesure pour que le haut du volet — son étiquette et son
   bouton de retour — reste visible. */
function hauteurVolet(){
  var z = document.getElementById('cm-panel');
  if(!z) return;
  var h = 0, n = document.querySelector('nav');
  if(n){
    var cs = window.getComputedStyle(n);
    if(cs.position === 'fixed' || cs.position === 'sticky'){
      var r = n.getBoundingClientRect();
      if(r.top <= 2) h = Math.round(r.height);
    }
  }
  z.style.setProperty('--cm-nav', (h || 0) + 'px');
}

function rendu(garderVue){
  var c = CH[S.ch];
  var z = document.getElementById('pg-maps');
  if(!z) return;
  var r = z.querySelector('.cm');
  if(!r) return;
  r.querySelector('#cm-years').innerHTML = annees();
  r.querySelector('#cm-side').innerHTML = sommaire();
  r.querySelector('#cm-bar').innerHTML = filAriane();
  r.querySelector('#cm-canvas').innerHTML = dessiner();
  r.querySelector('#cm-sgrid').innerHTML = (c.sc || []).map(carteSchema).join('');
  r.querySelector('#cm-scount').textContent = (c.sc || []).length
    + ' schéma' + ((c.sc || []).length > 1 ? 's' : '');
  volet();
  if(!garderVue) recentrer(); else appliquer();
}

function annees(){
  var a1 = ORD.filter(function(k){ return Number(k) < 21; });
  var a2 = ORD.filter(function(k){ return Number(k) >= 21; });
  function grp(lib, ks){
    return '<div class="cm-year"><span>' + lib + '</span>' + ks.map(function(k){
      return '<button class="cm-chch' + (S.ch === k ? ' on' : '')
        + '" data-ch="' + esc(k) + '" title="' + esc(CH[k].t) + '">'
        + (Number(k) >= 21 ? 'Ch. ' + (Number(k) - 20) : 'Ch. ' + k)
        + '</button>';
    }).join('') + '</div>';
  }
  return grp('1ʳᵉ année', a1) + grp('2ᵉ année', a2);
}

/* ====================================================== interactions */
function allerBranche(bid, nid){
  S.b = bid || null;
  S.n = nid || null;
  rendu(true);
  if(!bid) recentrer();
}
function allerSchema(id){
  var el = document.getElementById('cm-sc-' + id);
  if(!el) return;
  var tous = document.querySelectorAll('#pg-maps .cm-sc');
  for(var i = 0; i < tous.length; i++) tous[i].classList.remove('cm-vise');
  el.classList.add('cm-vise');
  el.scrollIntoView({behavior:'smooth', block:'center'});
  setTimeout(function(){ el.classList.remove('cm-vise'); }, 2600);
}
function allerCours(p){
  var t = String(p).split(':'), ch = t[0], b = Number(t[1]);
  try{
    if(typeof window.__ecoOuvrirRenvoi === 'function'){
      window.__ecoOuvrirRenvoi(['ch', ch, b]);
      return;
    }
  }catch(e){}
  try{
    if(typeof openCh === 'function') openCh(Number(ch) || ch);
    if(typeof showSect === 'function') showSect('cours');
    var n = 0;
    (function cherche(){
      n++;
      var p2 = document.getElementById('sect-cours');
      var el = p2 ? p2.querySelector('[data-rb="' + b + '"]') : null;
      if(el){
        el.scrollIntoView({behavior:'smooth', block:'center'});
        el.style.transition = 'background .4s';
        el.style.background = '#7c6af72e';
        setTimeout(function(){ el.style.background = ''; }, 2400);
        return;
      }
      if(n < 16) setTimeout(cherche, 180);
    })();
  }catch(e){}
}

function clics(e){
  var t = e.target;
  var f = t.closest('[data-fermer]');
  if(f){ var pz = document.getElementById('cm-panel');
    if(pz) pz.classList.remove('cm-open'); return; }
  var zc = t.closest('[data-ch]');
  if(zc){ S.ch = zc.getAttribute('data-ch'); S.b = null; S.n = null;
    noter(); rendu(); return; }
  var zz = t.closest('[data-z]');
  if(zz){
    var k = zz.getAttribute('data-z');
    if(k === '0'){ recentrer(); return; }
    var st = document.getElementById('cm-stage');
    var w = st.clientWidth / 2, h = st.clientHeight / 2, old = S.z;
    S.z = Math.min(2.2, Math.max(0.28, S.z * (k === '+' ? 1.18 : 0.85)));
    S.tx = w - (w - S.tx) * (S.z / old);
    S.ty = h - (h - S.ty) * (S.z / old);
    appliquer(); return;
  }
  var zs = t.closest('[data-sc]');
  if(zs){ allerSchema(zs.getAttribute('data-sc')); return; }
  var zp = t.closest('[data-p]');
  if(zp){ allerCours(zp.getAttribute('data-p')); return; }
  var zb = t.closest('[data-b]');
  if(zb){
    allerBranche(zb.getAttribute('data-b') || null,
                 zb.getAttribute('data-n') || null);
    return;
  }
}

function glisser(st){
  var on = false, sx = 0, sy = 0, bouge = false;
  st.addEventListener('mousedown', function(e){
    if(e.target.closest('button')) return;
    on = true; bouge = false; sx = e.clientX - S.tx; sy = e.clientY - S.ty;
  });
  window.addEventListener('mouseup', function(){ on = false; });
  window.addEventListener('mousemove', function(e){
    if(!on) return;
    bouge = true; S.tx = e.clientX - sx; S.ty = e.clientY - sy; appliquer();
  });
  st.addEventListener('wheel', function(e){
    e.preventDefault();
    var r = st.getBoundingClientRect(), old = S.z;
    S.z = Math.min(2.2, Math.max(0.28, S.z * (e.deltaY < 0 ? 1.1 : 0.91)));
    var mx = e.clientX - r.left, my = e.clientY - r.top;
    S.tx = mx - (mx - S.tx) * (S.z / old);
    S.ty = my - (my - S.ty) * (S.z / old);
    appliquer();
  }, {passive:false});
  /* tactile : un doigt déplace, deux doigts zooment */
  var d0 = 0, z0 = 1;
  st.addEventListener('touchstart', function(e){
    if(e.touches.length === 1){
      on = true; sx = e.touches[0].clientX - S.tx; sy = e.touches[0].clientY - S.ty;
    }else if(e.touches.length === 2){
      on = false; z0 = S.z;
      d0 = Math.hypot(e.touches[0].clientX - e.touches[1].clientX,
                      e.touches[0].clientY - e.touches[1].clientY);
    }
  }, {passive:true});
  st.addEventListener('touchmove', function(e){
    if(e.touches.length === 1 && on){
      S.tx = e.touches[0].clientX - sx; S.ty = e.touches[0].clientY - sy;
      appliquer(); e.preventDefault();
    }else if(e.touches.length === 2 && d0){
      var d = Math.hypot(e.touches[0].clientX - e.touches[1].clientX,
                         e.touches[0].clientY - e.touches[1].clientY);
      S.z = Math.min(2.2, Math.max(0.28, z0 * (d / d0)));
      appliquer(); e.preventDefault();
    }
  }, {passive:false});
  st.addEventListener('touchend', function(){ on = false; d0 = 0; });
}

/* ============================================================ montage */
var SQUELETTE =
  '<div class="cm">'
+ '  <div class="cm-hero">'
+ '    <h1>Cartes mentales interactives</h1>'
+ '    <p>Une carte d’ensemble par chapitre. Ouvrez une branche pour lire son '
+ '       explication, explorez ses sous-branches, puis ouvrez les schémas '
+ '       depuis la branche qu’ils éclairent.</p>'
+ '    <div class="cm-years" id="cm-years"></div>'
+ '  </div>'
+ '  <div class="cm-main">'
+ '    <aside class="cm-card cm-side" id="cm-side"></aside>'
+ '    <div class="cm-card cm-stage" id="cm-stage">'
+ '      <div class="cm-bar" id="cm-bar"></div>'
+ '      <div class="cm-canvas" id="cm-canvas"></div>'
+ '      <div class="cm-hint">Glissez pour déplacer · molette ou pincement pour zoomer</div>'
+ '    </div>'
+ '    <section class="cm-card cm-panel" id="cm-panel"></section>'
+ '  </div>'
+ '  <div class="cm-schemas">'
+ '    <h3>Schémas du chapitre</h3>'
+ '    <p>Chaque schéma est relié aux branches qu’il éclaire : <span id="cm-scount"></span>.</p>'
+ '    <div class="cm-sgrid" id="cm-sgrid"></div>'
+ '  </div>'
+ '</div>';

function monter(){
  var z = document.getElementById('pg-maps');
  if(!z || z.querySelector('.cm')) return false;
  z.innerHTML = SQUELETTE;
  lire();
  var st = document.getElementById('cm-stage');
  z.addEventListener('click', clics);
  glisser(st);
  window.addEventListener('resize', function(){
    clearTimeout(window.__cmRz);
    window.__cmRz = setTimeout(function(){ recentrer(); hauteurVolet(); }, 180);
  });
  rendu();
  return true;
}

/* le moteur précédent ne doit plus réécrire la section */
function neutraliser(){
  try{ window.renderMaps = function(ch){
    if(ch != null && CH[String(ch)]){ S.ch = String(ch); S.b = null; S.n = null;
      noter(); if(document.querySelector('#pg-maps .cm')) rendu(); }
  }; }catch(e){}
  try{ window.renderVisualMap = function(){}; }catch(e){}
}

function ouvrirCarte(ch){
  if(ch != null && CH[String(ch)]){ S.ch = String(ch); S.b = null; S.n = null; noter(); }
  if(typeof showPg === 'function') showPg('maps');
  setTimeout(function(){ if(document.querySelector('#pg-maps .cm')) rendu(); }, 60);
}
window.ECO_CARTE = ouvrirCarte;

function demarrer(){
  neutraliser();
  monter();
}
if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer);
else demarrer();
[300, 900, 2000, 4000, 7000].forEach(function(t){ setTimeout(function(){
  neutraliser(); monter();
}, t); });

if(typeof window.showPg === 'function'){
  var vieux = window.showPg;
  window.showPg = function(pg){
    var r = vieux.apply(this, arguments);
    if(pg === 'maps'){
      setTimeout(function(){ if(!monter()) recentrer(); }, 40);
      setTimeout(function(){ recentrer(); }, 260);
    }
    return r;
  };
}
})();
