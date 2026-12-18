/* =====================================================================
   ÉcoSphère — Assistant IA
   Un chat qui s'appuie sur les contenus de la plateforme. Le navigateur
   ne connaît aucune clé : il ne parle qu'au serveur local, qui appelle
   le modèle et lui remet les passages trouvés dans les cours.
   ===================================================================== */
(function(){
'use strict';
if(window.__ECO_IA) return;
window.__ECO_IA = true;

/* HEAD est injecté par le montage : pour chaque chapitre, le rang d'un titre
   dans la page donne le numéro du bloc visé par un renvoi. */
var HEAD = window.__ECO_IA_HEAD || {};
var LIBCH = window.__ECO_IA_LIBCH || {};
delete window.__ECO_IA_HEAD; delete window.__ECO_IA_LIBCH;

var MEM = 'eco-ia-conversations-v1';
var S = {conv: null, convs: [], contexte: null, enCours: false,
         serveur: null, dernier: null, abandon: null, ch: null};

/* ------------------------------------------------------------- utilitaires */
function esc(t){
  return String(t == null ? '' : t).replace(/&/g,'&amp;').replace(/</g,'&lt;')
    .replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}
function el(id){ return document.getElementById(id); }
function maintenant(){ return Date.now(); }
function quand(t){
  var d = new Date(t), j = new Date(), hier = new Date(j.getTime() - 864e5);
  function p(n){ return (n < 10 ? '0' : '') + n; }
  if(d.toDateString() === j.toDateString()) return p(d.getHours()) + ':' + p(d.getMinutes());
  if(d.toDateString() === hier.toDateString()) return 'hier';
  return p(d.getDate()) + '/' + p(d.getMonth() + 1);
}

/* ------------------------------------------------------------- mémoire */
function lire(){
  try{
    var v = JSON.parse(localStorage.getItem(MEM) || '[]');
    return Array.isArray(v) ? v : [];
  }catch(e){ return []; }
}
function ecrire(){
  try{ localStorage.setItem(MEM, JSON.stringify(S.convs.slice(0, 60))); }catch(e){}
}
function nouvelle(contexte){
  var c = {id: 'c' + maintenant() + Math.random().toString(36).slice(2, 6),
           titre: '', date: maintenant(), msgs: [], contexte: contexte || null};
  S.convs.unshift(c); S.conv = c; ecrire();
  return c;
}

/* ------------------------------------------------- rendu du texte du modèle */
function enLigne(t){
  t = esc(t);
  t = t.replace(/`([^`]+)`/g, function(m, a){ return '<code>' + a + '</code>'; });
  t = t.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  t = t.replace(/(^|[^*])\*([^*\n]+)\*/g, '$1<em>$2</em>');
  t = t.replace(/\[\[(\d+)\]\]/g, function(m, n){
    return '<button class="ia-cit" data-cit="' + n + '" title="Ouvrir ce passage">' + n + '</button>';
  });
  return t;
}
function rendre(md){
  var lignes = String(md || '').split('\n'), h = '', liste = null, tab = null, i;
  function fermer(){
    if(liste){ h += '</' + liste + '>'; liste = null; }
    if(tab){ h += '</tbody></table>'; tab = null; }
  }
  for(i = 0; i < lignes.length; i++){
    var l = lignes[i], m;
    if(/^\s*$/.test(l)){ fermer(); continue; }
    if((m = l.match(/^\s*(#{2,4})\s+(.*)$/))){
      fermer();
      h += '<h' + (m[1].length >= 4 ? 4 : 3) + '>' + enLigne(m[2]) + '</h' +
           (m[1].length >= 4 ? 4 : 3) + '>';
      continue;
    }
    if(/^\s*\|.*\|\s*$/.test(l)){
      var cel = l.replace(/^\s*\|/, '').replace(/\|\s*$/, '').split('|');
      if(/^[\s|:-]+$/.test(l)){ continue; }
      if(!tab){
        if(liste){ h += '</' + liste + '>'; liste = null; }
        tab = 1;
        h += '<table><thead><tr>' + cel.map(function(c){
          return '<th>' + enLigne(c.trim()) + '</th>'; }).join('') + '</tr></thead><tbody>';
      } else {
        h += '<tr>' + cel.map(function(c){
          return '<td>' + enLigne(c.trim()) + '</td>'; }).join('') + '</tr>';
      }
      continue;
    }
    if(tab){ h += '</tbody></table>'; tab = null; }
    if((m = l.match(/^\s*([-–—*•])\s+(.*)$/))){
      if(liste !== 'ul'){ if(liste) h += '</' + liste + '>'; h += '<ul>'; liste = 'ul'; }
      h += '<li>' + enLigne(m[2]) + '</li>';
      continue;
    }
    if((m = l.match(/^\s*\d+[.)]\s+(.*)$/))){
      if(liste !== 'ol'){ if(liste) h += '</' + liste + '>'; h += '<ol>'; liste = 'ol'; }
      h += '<li>' + enLigne(m[1]) + '</li>';
      continue;
    }
    if((m = l.match(/^\s*>\s?(.*)$/))){
      fermer(); h += '<blockquote>' + enLigne(m[1]) + '</blockquote>'; continue;
    }
    if(liste){ h += '</' + liste + '>'; liste = null; }
    h += '<p>' + enLigne(l) + '</p>';
  }
  fermer();
  return h;
}

/* ------------------------------------------------------------- la page */
function batir(){
  if(el('pg-ia')) return true;
  var hote = el('pg-prog') || document.querySelector('.pg');
  if(!hote || !hote.parentNode) return false;
  var pg = document.createElement('div');
  pg.className = 'pg';
  pg.id = 'pg-ia';
  pg.innerHTML =
    '<div class="ia-shell">' +
      '<aside class="ia-cote" id="ia-cote">' +
        '<div class="ia-coteh">' +
          '<button class="ia-neuf" id="ia-neuf">＋ Nouvelle discussion</button>' +
        '</div>' +
        '<div class="ia-liste" id="ia-liste"></div>' +
      '</aside>' +
      '<section class="ia-main">' +
        '<div class="ia-hau">' +
          '<button class="ia-burger" id="ia-burger" aria-label="Mes discussions">☰</button>' +
          '<h1 class="ia-tit" id="ia-tit">Assistant IA</h1>' +
          '<span class="ia-etiq" id="ia-etiq">connexion…</span>' +
        '</div>' +
        '<div class="ia-fil" id="ia-fil"><div class="ia-filin" id="ia-filin"></div></div>' +
        '<div class="ia-bas"><div class="ia-basin">' +
          '<div id="ia-ctx"></div>' +
          '<div class="ia-zone">' +
            '<textarea id="ia-saisie" rows="1" placeholder="Pose ta question — sur tes cours ou sur autre chose…"></textarea>' +
            '<button class="ia-env" id="ia-env" title="Envoyer" disabled>➤</button>' +
          '</div>' +
          '<div class="ia-pied">Entrée pour envoyer · Maj+Entrée pour aller à la ligne. ' +
            'L’assistant peut se tromper : vérifie les passages cités.</div>' +
        '</div></div>' +
      '</section>' +
    '</div>';
  hote.parentNode.insertBefore(pg, hote);

  el('ia-neuf').addEventListener('click', function(){ demarrer(null); });
  el('ia-burger').addEventListener('click', function(){
    el('ia-cote').classList.toggle('on');
  });
  var z = el('ia-saisie');
  z.addEventListener('input', function(){
    this.style.height = 'auto';
    this.style.height = Math.min(this.scrollHeight, 190) + 'px';
    el('ia-env').disabled = !this.value.trim() || S.enCours;
  });
  z.addEventListener('keydown', function(e){
    if(e.key === 'Enter' && !e.shiftKey){ e.preventDefault(); envoyer(); }
  });
  el('ia-env').addEventListener('click', envoyer);
  pg.addEventListener('click', clic);
  hauteur();
  window.addEventListener('resize', hauteur);
  return true;
}

function hauteur(){
  var n = document.querySelector('nav');
  var h = n ? n.getBoundingClientRect().height : 110;
  document.documentElement.style.setProperty('--ia-nav', Math.round(h + 12) + 'px');
}

function nav(){
  if(el('ia-nav')) return;
  var n = document.querySelector('nav');
  if(!n) return;
  var b = document.createElement('button');
  b.className = 'nt'; b.id = 'ia-nav';
  b.setAttribute('onclick', "showPg('ia')");
  b.textContent = '💬 Assistant IA';
  var prem = n.querySelector('.nt');
  if(prem && prem.nextSibling) n.insertBefore(b, prem.nextSibling);
  else n.appendChild(b);
}

/* ------------------------------------------------------------- l'état du serveur */
function sonder(){
  var e = el('ia-etiq');
  if(!e) return;
  fetch('api/sante', {cache: 'no-store'}).then(function(r){ return r.json(); })
  .then(function(d){
    S.serveur = d;
    if(d.pret){
      e.className = 'ia-etiq';
      e.textContent = (d.modele || 'modèle') + (d.web ? ' · web' : '');
    } else {
      e.className = 'ia-etiq ko';
      e.textContent = 'clé manquante';
    }
    peindre();
  })
  .catch(function(){
    S.serveur = {pret: false, hors: true};
    e.className = 'ia-etiq ko'; e.textContent = 'serveur éteint';
    peindre();
  });
}

function blocHorsLigne(){
  var raison = (S.serveur && S.serveur.erreur) ? esc(S.serveur.erreur) : '';
  if(S.serveur && S.serveur.hors){
    return '<div class="ia-off"><b>🔌 Le serveur de l’assistant n’est pas lancé</b>' +
      'Le chat passe par un petit serveur qui tourne sur ton ordinateur : c’est lui ' +
      'qui détient la clé de l’API, pour qu’elle ne se retrouve jamais dans le ' +
      'navigateur. Ouvre un terminal dans le dossier de l’assistant et lance :' +
      '<pre>export ANTHROPIC_API_KEY=ta-clé\npython3 serveur.py ecosphere.html</pre>' +
      'Puis ouvre <code>http://127.0.0.1:8750/</code> — et non le fichier HTML ' +
      'directement, sinon la page n’a personne à qui parler.' +
      '<div style="margin-top:10px"><button class="ia-rj" id="ia-resonde">Réessayer</button></div>' +
      '</div>';
  }
  return '<div class="ia-off"><b>🔑 Le serveur tourne, mais sans clé d’API</b>' +
    (raison ? raison + '<br>' : '') +
    'Arrête-le, définis la clé, puis relance-le :' +
    '<pre>export ANTHROPIC_API_KEY=ta-clé\npython3 serveur.py ecosphere.html</pre>' +
    '<div style="margin-top:10px"><button class="ia-rj" id="ia-resonde">Réessayer</button></div>' +
    '</div>';
}

/* ------------------------------------------------------------- affichage */
var SUGGESTIONS = [
  ['Comprendre un mécanisme',
   'Pourquoi une relance budgétaire n’a-t-elle pas le même effet en changes fixes et flottants ?'],
  ['Croiser des chapitres',
   'Qu’est-ce qui relie le privilège exorbitant du dollar, les déséquilibres mondiaux et les crises de change ?'],
  ['Préparer une dissertation',
   'Aide-moi à préparer le sujet : « La dette publique est-elle un fardeau pour les générations futures ? »'],
  ['Retrouver un auteur',
   'Que dit Hélène Rey sur l’autonomie de la politique monétaire ?']
];

function peindre(){
  if(!el('pg-ia')) return;
  listeConvs();
  var f = el('ia-filin');
  if(!f) return;
  var hs = S.serveur && !S.serveur.pret;
  var h = hs ? blocHorsLigne() : '';
  var c = S.conv;

  if(!c || !c.msgs.length){
    h += '<div class="ia-acc"><div class="ia-acci">💬</div>' +
      '<div class="ia-acct">Pose ta question</div>' +
      '<p class="ia-accs">Je m’appuie sur tes cours des deux années, tes fiches, tes ' +
      'résumés, les définitions, l’Atlas des idées, les dossiers « Autour d’une notion » ' +
      'et les sujets corrigés — et je te montre les passages sur lesquels je m’appuie. ' +
      'Tu peux aussi me parler d’autre chose.</p>' +
      '<div class="ia-sugg">' + SUGGESTIONS.map(function(s){
        return '<button class="ia-sug" data-sug="' + esc(s[1]) + '"><b>' + esc(s[0]) +
               '</b>' + esc(s[1]) + '</button>';
      }).join('') + '</div></div>';
  } else {
    c.msgs.forEach(function(m, i){ h += unMessage(m, i); });
  }
  f.innerHTML = h;
  el('ia-tit').textContent = (c && c.titre) ? c.titre : 'Assistant IA';
  chipContexte();
  bas();
}

function unMessage(m, i){
  if(m.role === 'user'){
    return '<div class="ia-msg ia-q"><div><div class="ia-qb">' +
      (m.contexte && m.contexte.titre ?
        '<span class="ia-ctx">📍 ' + esc(m.contexte.titre) + '</span><br>' : '') +
      esc(m.content) + '</div></div></div>';
  }
  var h = '<div class="ia-msg" data-i="' + i + '">';
  if(m.erreur){
    h += '<div class="ia-err"><b>⚠️ La réponse n’a pas abouti</b>' + esc(m.erreur) +
         '<div><button class="ia-rj" data-reessai="1">Réessayer</button></div></div>';
  } else {
    if(m.info) h += '<div class="ia-info">' + esc(m.info) + '</div>';
    h += '<div class="ia-r">' + rendre(m.content) + '</div>';
    if(m.liens && m.liens.length){
      h += '<div class="ia-web"><div class="ia-webt">🌐 Pages consultées sur le web</div>' +
        m.liens.map(function(l){
          return '<a href="' + esc(l.url) + '" target="_blank" rel="noopener noreferrer">' +
                 esc(l.titre || l.url) + '</a>';
        }).join('') + '</div>';
    }
    if(m.sources && m.sources.length){
      h += '<div class="ia-src" data-src="1"><div class="ia-srch"><span class="ia-car">▶</span>' +
        'Passages d’ÉcoSphère utilisés (' + m.sources.length + ')</div><div class="ia-srcb">' +
        m.sources.map(function(s){
          return '<div class="ia-s" data-ouvre="' + esc(JSON.stringify(s.renvoi)) + '">' +
            '<div class="ia-sn">' + s.n + '</div><div class="ia-sc">' +
            '<div class="ia-st">' + esc(s.titre) + '</div>' +
            '<div class="ia-so">' + esc(etiquette(s)) + '</div></div></div>';
        }).join('') + '</div></div>';
    }
  }
  return h + '</div>';
}

var FAM = {cours: 'Cours', definition: 'Définition', fiche: 'Fiche',
           resume: 'Résumé', atlas: 'Atlas des idées', autour: 'Autour d’une notion',
           sujet: 'Sujet corrigé', auteur: 'Auteur', chiffre: 'Chiffre clé'};
function etiquette(s){
  var a = FAM[s.fam] || s.fam;
  return s.lib ? a + ' · ' + s.lib : a;
}

function listeConvs(){
  var l = el('ia-liste');
  if(!l) return;
  if(!S.convs.length){
    l.innerHTML = '<div class="ia-vide">Tes discussions s’enregistreront ici, ' +
                  'sur cet appareil.</div>';
    return;
  }
  l.innerHTML = S.convs.map(function(c){
    return '<div class="ia-conv' + (S.conv && c.id === S.conv.id ? ' on' : '') +
      '" data-conv="' + c.id + '"><div class="ia-convt">' +
      esc(c.titre || 'Nouvelle discussion') +
      '<div class="ia-convd">' + quand(c.date) + '</div></div>' +
      '<button class="ia-sup" data-supp="' + c.id + '" title="Supprimer">✕</button></div>';
  }).join('');
}

function chipContexte(){
  var d = el('ia-ctx');
  if(!d) return;
  if(!S.contexte){ d.innerHTML = ''; return; }
  d.innerHTML = '<span class="ia-cchip"><span>📍 ' + esc(S.contexte.titre) +
    '</span><button id="ia-ctxx" title="Retirer le contexte">✕</button></span>';
  el('ia-ctxx').addEventListener('click', function(){ S.contexte = null; chipContexte(); });
}

function bas(){
  var f = el('ia-fil');
  if(f) f.scrollTop = f.scrollHeight;
}

/* ------------------------------------------------------------- interactions */
function clic(e){
  var t = e.target;
  var s = t.closest('[data-sug]');
  if(s){ el('ia-saisie').value = s.getAttribute('data-sug'); envoyer(); return; }
  var r = t.closest('#ia-resonde');
  if(r){ sonder(); return; }
  var cv = t.closest('[data-conv]');
  var sp = t.closest('[data-supp]');
  if(sp){
    var id = sp.getAttribute('data-supp');
    S.convs = S.convs.filter(function(c){ return c.id !== id; });
    if(S.conv && S.conv.id === id) S.conv = S.convs[0] || null;
    ecrire(); peindre();
    e.stopPropagation(); return;
  }
  if(cv){
    var i = cv.getAttribute('data-conv');
    S.conv = S.convs.filter(function(c){ return c.id === i; })[0] || null;
    S.contexte = null;
    el('ia-cote').classList.remove('on');
    peindre(); return;
  }
  var h = t.closest('.ia-srch');
  if(h){ h.parentNode.classList.toggle('open'); return; }
  var o = t.closest('[data-ouvre]');
  if(o){ ouvrirRenvoi(JSON.parse(o.getAttribute('data-ouvre'))); return; }
  var c = t.closest('[data-cit]');
  if(c){
    var n = Number(c.getAttribute('data-cit'));
    var msg = t.closest('[data-i]');
    var m = msg && S.conv ? S.conv.msgs[Number(msg.getAttribute('data-i'))] : null;
    var src = m && m.sources ? m.sources.filter(function(x){ return x.n === n; })[0] : null;
    if(src) ouvrirRenvoi(src.renvoi);
    return;
  }
  var rj = t.closest('[data-reessai]');
  if(rj){ reessayer(); return; }
}

function ouvrirRenvoi(k){
  try{
    if(typeof window.__ecoOuvrirRenvoi === 'function'){ window.__ecoOuvrirRenvoi(k); return; }
  }catch(e){}
  try{
    if(k[0] === 'ch' && typeof openCh === 'function'){
      openCh(Number(k[1]) || k[1]);
      if(typeof showSect === 'function') showSect('cours');
    } else if(typeof showPg === 'function'){ showPg('search'); }
  }catch(e2){}
}

/* ------------------------------------------------------------- l'envoi */
function demarrer(contexte, question){
  nouvelle(contexte);
  S.contexte = contexte || null;
  if(typeof showPg === 'function') showPg('ia');
  peindre();
  var z = el('ia-saisie');
  if(question){ z.value = question; envoyer(); }
  else setTimeout(function(){ try{ z.focus(); }catch(e){} }, 60);
}

function envoyer(){
  var z = el('ia-saisie');
  var q = (z.value || '').trim();
  if(!q || S.enCours) return;
  if(!S.conv) nouvelle(S.contexte);
  var c = S.conv;
  if(!c.titre) c.titre = q.slice(0, 90);
  c.date = maintenant();
  c.msgs.push({role: 'user', content: q, contexte: S.contexte});
  S.dernier = {contexte: S.contexte};
  S.contexte = null;
  z.value = ''; z.style.height = 'auto';
  ecrire(); peindre();
  lancer();
}

function reessayer(){
  if(!S.conv || S.enCours) return;
  var m = S.conv.msgs;
  while(m.length && m[m.length - 1].role === 'assistant') m.pop();
  ecrire(); peindre();
  lancer();
}

function lancer(){
  var c = S.conv;
  if(!c) return;
  S.enCours = true;
  el('ia-env').disabled = true;

  var msg = {role: 'assistant', content: '', sources: [], liens: [], etat: 'recherche'};
  c.msgs.push(msg);
  peindre();
  var boite = el('ia-filin').lastElementChild;
  var zoneR = null;
  function etat(txt){
    if(!boite) return;
    boite.innerHTML = '<div class="ia-etat"><span class="ia-pt"></span>' + esc(txt) + '</div>';
    bas();
  }
  etat('Je cherche dans tes cours…');

  var envoiMsgs = c.msgs.filter(function(m){ return m.role === 'user' || (m.role === 'assistant' && m.content); })
                        .map(function(m){ return {role: m.role, content: m.content}; });
  var ctx = null;
  var dernierU = null;
  for(var i = c.msgs.length - 1; i >= 0; i--){ if(c.msgs[i].role === 'user'){ dernierU = c.msgs[i]; break; } }
  if(dernierU && dernierU.contexte) ctx = dernierU.contexte;

  /* une relance parle du même endroit du programme que la réponse
     précédente : on transmet les chapitres de ses sources */
  var prec = [];
  for(var j = c.msgs.length - 2; j >= 0; j--){
    var m0 = c.msgs[j];
    if(m0.role === 'assistant' && m0.sources && m0.sources.length){
      m0.sources.forEach(function(s){ if(s.ch && prec.indexOf(s.ch) < 0) prec.push(s.ch); });
      break;
    }
  }

  var ctl = (typeof AbortController === 'function') ? new AbortController() : null;
  S.abandon = ctl;

  fetch('api/chat', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({messages: envoiMsgs, contexte: ctx,
                          chapitres_precedents: prec.slice(0, 4)}),
    signal: ctl ? ctl.signal : undefined
  }).then(function(r){
    if(!r.ok || !r.body) throw new Error('réponse du serveur : ' + r.status);
    var lec = r.body.getReader(), dec = new TextDecoder(), reste = '';
    function suite(){
      return lec.read().then(function(p){
        if(p.done) return fin();
        reste += dec.decode(p.value, {stream: true});
        var bouts = reste.split('\n\n');
        reste = bouts.pop();
        bouts.forEach(ligne);
        return suite();
      });
    }
    return suite();
  }).catch(function(e){
    msg.erreur = (e && e.name === 'AbortError') ? 'Requête interrompue.'
      : messageErreur(e);
    terminer();
  });

  function ligne(b){
    var l = b.split('\n').filter(function(x){ return x.indexOf('data: ') === 0; });
    if(!l.length) return;
    var brut = l.map(function(x){ return x.slice(6); }).join('\n');
    if(brut === '[FIN]') return;
    var d;
    try{ d = JSON.parse(brut); }catch(e){ return; }
    if(d.t === 'etape'){
      etat(d.quoi === 'recherche' ? 'Je cherche dans tes cours…'
         : d.quoi === 'web' ? 'Je consulte le web…'
         : d.quoi === 'reflexion' ? 'Je réfléchis…' : 'Je rédige…');
    } else if(d.t === 'sources'){
      msg.sources = d.sources || [];
    } else if(d.t === 'info'){
      msg.info = d.message;
    } else if(d.t === 'texte'){
      if(!zoneR){
        boite.innerHTML = '<div class="ia-r"></div>';
        zoneR = boite.querySelector('.ia-r');
      }
      msg.content += d.texte;
      zoneR.innerHTML = rendre(msg.content);
      bas();
    } else if(d.t === 'web'){
      msg.liens = d.liens || [];
    } else if(d.t === 'erreur'){
      msg.erreur = d.message;
    }
  }
  function fin(){ terminer(); }
  function terminer(){
    S.enCours = false; S.abandon = null;
    delete msg.etat;
    if(!msg.content && !msg.erreur) msg.erreur = 'Le modèle n’a rien renvoyé.';
    ecrire(); peindre();
    var z = el('ia-saisie');
    el('ia-env').disabled = !z.value.trim();
  }
}

function messageErreur(e){
  var t = String((e && e.message) || e || '');
  if(/Failed to fetch|NetworkError|load failed/i.test(t)){
    return 'Le serveur de l’assistant ne répond pas. Vérifie qu’il tourne, puis réessaie.';
  }
  return t || 'Erreur inconnue.';
}

/* ------------------------------------- « Demander à l'IA » dans les sections */
function boutonsCours(){
  var p = el('sect-cours');
  if(!p) return;
  var ch = chapitreCourant();
  if(!ch) return;
  /* le chapitre réaffiché remplace le contenu de la section : les boutons
     disparaissent sans que l'attribut change, d'où la seconde condition */
  if(p.getAttribute('data-ia') === String(ch) && p.querySelector('.ia-demh')) return;
  p.setAttribute('data-ia', String(ch));
  var tetes = p.querySelectorAll('h2,h3,h4');
  var idx = HEAD[String(ch)] || [];
  for(var i = 0; i < tetes.length; i++){
    var t = tetes[i];
    if(t.querySelector('.ia-demh')) continue;
    var a = document.createElement('span');
    a.className = 'ia-anch';
    var b = document.createElement('button');
    b.className = 'ia-dem ia-demh';
    b.type = 'button';
    b.textContent = '✨ Demander à l’IA';
    b.setAttribute('data-ia-ch', String(ch));
    b.setAttribute('data-ia-b', String(idx.length === tetes.length ? idx[i] : -1));
    b.setAttribute('data-ia-t', (t.textContent || '').replace(/\s+/g, ' ').trim());
    a.appendChild(b);
    t.appendChild(a);
  }
  if(!el('ia-dem-ch')){
    var h = document.getElementById('cv-sub') || document.getElementById('cv-title');
    if(h && h.parentNode){
      var g = document.createElement('button');
      g.className = 'ia-dem'; g.id = 'ia-dem-ch'; g.type = 'button';
      g.style.marginTop = '9px';
      g.textContent = '✨ Demander à l’IA sur ce chapitre';
      g.setAttribute('data-ia-ch', String(ch));
      g.setAttribute('data-ia-b', '-1');
      h.parentNode.insertBefore(g, h.nextSibling);
    }
  } else {
    el('ia-dem-ch').setAttribute('data-ia-ch', String(ch));
  }
}

function chapitreCourant(){
  /* le titre affiché ne suffit pas : un chapitre de deuxième année s'y lit
     « Chapitre 5 » comme celui de première année. On retient donc la clé
     réellement passée à openCh. */
  if(S.ch != null && HEAD[String(S.ch)]) return S.ch;
  var t = el('cv-title');
  if(!t) return null;
  var m = (t.textContent || '').match(/Chapitre\s+(\d+)/i);
  return m ? Number(m[1]) : null;
}

/* la page Fiches se redessine quand on change de vue ou de filtre, et
   emporte le bouton avec elle : on le repose à chaque remaniement */
function surveillerFiches(){
  var p = el('pg-fc');
  if(!p || p.__ia || typeof MutationObserver !== 'function') return;
  p.__ia = true;
  var o = new MutationObserver(function(){
    if(!el('ia-dem-fc')) boutonFiches();
  });
  o.observe(p, {childList: true, subtree: true});
}

function boutonFiches(){
  var p = el('pg-fc');
  if(!p || el('ia-dem-fc')) return;
  var barre = p.querySelector('.fx-top') || p.querySelector('.fx') ||
              p.querySelector('.fc-controls');
  if(!barre) return;
  var b = document.createElement('button');
  b.className = 'ia-dem'; b.id = 'ia-dem-fc'; b.type = 'button';
  b.style.marginTop = '8px';
  b.textContent = '✨ Demander à l’IA';
  b.addEventListener('click', function(){
    var ch = ficheChapitre();
    if(ch){
      var l = LIBCH[String(ch)] || ('Chapitre ' + ch);
      demarrer({ch: String(ch), lib: l, titre: 'Fiches — ' + l,
                renvoi: ['fc', String(ch)]});
    } else {
      demarrer(null);
    }
  });
  barre.appendChild(b);
}
function ficheChapitre(){
  var s = el('fx-selch');
  if(s && s.value) return Number(s.value) || null;
  var a = document.querySelector('#pg-fc .fx-p.on[data-ch], #pg-fc .fc-chip.on');
  if(a){
    var v = a.getAttribute('data-ch') || ((a.textContent || '').match(/\d+/) || [])[0];
    if(v) return Number(v);
  }
  return null;
}

document.addEventListener('click', function(e){
  var b = e.target.closest('[data-ia-ch]');
  if(!b) return;
  e.preventDefault(); e.stopPropagation();
  var ch = b.getAttribute('data-ia-ch');
  var bl = Number(b.getAttribute('data-ia-b'));
  var lib = LIBCH[ch] || ('Chapitre ' + ch);
  var ctx;
  if(bl >= 0){
    var t = (b.getAttribute('data-ia-t') || '').trim();
    ctx = {ch: ch, lib: lib, titre: t || lib, renvoi: ['ch', ch, bl]};
  } else {
    var ti = el('cv-title');
    ctx = {ch: ch, lib: lib,
           titre: (ti ? ti.textContent : lib) || lib, renvoi: ['ch', ch, 0]};
  }
  demarrer(ctx);
}, true);

/* --------------------------------------------------------------- démarrage */
function brancher(){
  var ancien = window.showPg;
  if(typeof ancien === 'function' && !ancien.__ia){
    var neuf = function(id){
      if(id === 'ia'){ batir(); hauteur(); }
      var r = ancien.apply(this, arguments);
      if(id === 'ia'){
        document.querySelectorAll('.nt').forEach(function(t){ t.classList.remove('on'); });
        var n = el('ia-nav'); if(n) n.classList.add('on');
        peindre(); sonder();
        setTimeout(function(){ try{ el('ia-saisie').focus(); }catch(e){} }, 80);
      }
      if(id === 'fc'){ setTimeout(boutonFiches, 70); setTimeout(surveillerFiches, 90); }
      return r;
    };
    neuf.__ia = true;
    window.showPg = neuf;
  }
  var ouvre = window.openCh;
  if(typeof ouvre === 'function' && !ouvre.__ia){
    var n2 = function(n){
      S.ch = Number(n) || n;
      var r = ouvre.apply(this, arguments);
      setTimeout(boutonsCours, 40);
      setTimeout(boutonsCours, 400);
      return r;
    };
    n2.__ia = true;
    window.openCh = n2;
  }
  /* ouvrir l'assistant depuis n'importe où */
  window.ecoIA = function(contexte, question){ batir(); demarrer(contexte, question); };
}

function amorcer(){
  try{
    S.convs = lire();
    S.conv = S.convs[0] || null;
    if(!batir()) return;
    nav();
    brancher();
    boutonsCours();
    boutonFiches();
    surveillerFiches();
  }catch(e){ try{ console.warn('[assistant]', e); }catch(_){} }
}
if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', amorcer);
else amorcer();
[260, 800, 1800, 3600, 6500].forEach(function(t){ setTimeout(amorcer, t); });
})();
