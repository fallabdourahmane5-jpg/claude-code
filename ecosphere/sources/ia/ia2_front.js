/* ÉcoSphère — assistant hors ligne : interface
   -------------------------------------------------------------------------
   Aucun appel réseau, nulle part. L'onglet, les boutons « Demander à l'IA »
   posés dans les cours et les fiches, l'historique des conversations et les
   renvois cliquables fonctionnent à l'identique quand le fichier est ouvert
   seul, sans serveur ni connexion.                                          */

(function () {
  'use strict';
  if (window.__ECO_IA2) return;
  window.__ECO_IA2 = true;

  var HEAD = window.__ECO_IA_HEAD || {};
  var CLE = 'eco-ia-hors-ligne-v1';
  var MAXCONV = 60;

  var S = {
    conv: null, convs: [], contexte: null, enCours: false,
    ch: null, franc: false, pret: false
  };

  function el(id) { return document.getElementById(id); }
  function esc(t) {
    return String(t == null ? '' : t).replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  /* ------------------------------------------------------- persistance */

  function charger() {
    try {
      var b = localStorage.getItem(CLE);
      S.convs = b ? JSON.parse(b) : [];
      S.franc = localStorage.getItem(CLE + '-lu') === '1';
    } catch (e) { S.convs = []; }
    if (!Array.isArray(S.convs)) S.convs = [];
  }

  function garder() {
    try {
      localStorage.setItem(CLE, JSON.stringify(S.convs.slice(0, MAXCONV)));
    } catch (e) {}
  }

  function nouvelle(contexte) {
    var c = { id: 'c' + Date.now() + Math.floor(Math.random() * 1000),
      titre: '', date: Date.now(), msgs: [], contexte: contexte || null };
    S.convs.unshift(c);
    if (S.convs.length > MAXCONV) S.convs.length = MAXCONV;
    S.conv = c;
    S.contexte = contexte || null;
    return c;
  }

  function convCourante() {
    if (!S.conv) {
      if (S.convs.length && S.convs[0].msgs.length) S.conv = S.convs[0];
      else nouvelle(null);
    }
    return S.conv;
  }

  /* ------------------------------------------------------------- vue */

  function batir() {
    if (el('pg-ia')) return;
    var p = document.createElement('section');
    p.id = 'pg-ia';
    p.className = 'pg';
    p.innerHTML =
      '<div class="ia-shell">' +
        '<aside class="ia-cote" id="ia-cote">' +
          '<div class="ia-coteh"><button class="ia-neuf" id="ia-neuf">＋ Nouvelle discussion</button></div>' +
          '<div class="ia-liste" id="ia-liste"></div>' +
        '</aside>' +
        '<div class="ia-main">' +
          '<div class="ia-hau">' +
            '<button class="ia-burger" id="ia-burger">☰</button>' +
            '<h2 class="ia-tit" id="ia-titre">Assistant ÉcoSphère</h2>' +
            '<span class="ia-etiq" id="ia-etiq">hors ligne</span>' +
          '</div>' +
          '<div class="ia-fil" id="ia-fil"><div class="ia-filin" id="ia-filin"></div></div>' +
          '<div class="ia-bas"><div class="ia-basin">' +
            '<div id="ia-ctx"></div>' +
            '<div class="ia-zone">' +
              '<textarea id="ia-saisie" rows="1" placeholder="Pose ta question sur tes cours…"></textarea>' +
              '<button class="ia-env" id="ia-env" disabled>↑</button>' +
            '</div>' +
            '<p class="ia-pied">Réponses composées à partir des 18 chapitres d’ÉcoSphère — ' +
              '<button class="ia-qb" id="ia-apropos">ce que cet assistant sait faire, et ne sait pas faire</button></p>' +
          '</div></div>' +
        '</div>' +
      '</div>';
    var h = document.querySelector('#pg-home');
    (h && h.parentNode ? h.parentNode : document.body).appendChild(p);

    el('ia-neuf').addEventListener('click', function () {
      nouvelle(null); garder(); peindre(); listeConvs();
      var t = el('ia-saisie'); if (t) t.focus();
    });
    el('ia-burger').addEventListener('click', function () {
      el('ia-cote').classList.toggle('ouvert');
    });
    el('ia-apropos').addEventListener('click', function () {
      S.franc = false;
      try { localStorage.removeItem(CLE + '-lu'); } catch (e) {}
      peindre();
    });

    var t = el('ia-saisie');
    t.addEventListener('input', function () {
      el('ia-env').disabled = !t.value.trim() || S.enCours;
      t.style.height = 'auto';
      t.style.height = Math.min(t.scrollHeight, 170) + 'px';
    });
    t.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); envoyer(); }
    });
    el('ia-env').addEventListener('click', envoyer);
    el('pg-ia').addEventListener('click', clic);
    mesurerNav();
  }

  /* la hauteur réelle de la barre de navigation : sans elle le volet de
     saisie passe sous la barre sur iPad et sur téléphone */
  function mesurerNav() {
    var n = document.querySelector('nav') || document.querySelector('header');
    var h = n ? n.getBoundingClientRect().height : 0;
    document.documentElement.style.setProperty('--ia-nav', Math.round(h + 26) + 'px');
  }

  function nav() {
    if (el('ia-nav-bouton')) return;
    var barre = null, ref = null;
    var boutons = document.querySelectorAll('nav button, header nav button, .nav button');
    for (var i = 0; i < boutons.length; i++) {
      var tx = (boutons[i].textContent || '');
      if (/Quiz/i.test(tx)) { ref = boutons[i]; barre = boutons[i].parentNode; break; }
    }
    if (!barre && boutons.length) { ref = boutons[0]; barre = boutons[0].parentNode; }
    if (!barre) return;
    var b = document.createElement('button');
    b.id = 'ia-nav-bouton';
    b.className = ref ? ref.className : '';
    b.textContent = '💬 Assistant IA';
    b.addEventListener('click', function () { ouvrirIA(); });
    barre.insertBefore(b, ref || barre.firstChild);
  }

  function ouvrirIA() {
    batir();
    if (typeof window.showPg === 'function') window.showPg('ia');
    mesurerNav();
    peindre();
    listeConvs();
    preparerBase();
  }

  /* ------------------------------------------------- base de connaissances */
  /* Construite à la première ouverture, pas au chargement de l'application :
     ouvrir ÉcoSphère pour réviser ses fiches ne doit rien coûter de plus.   */

  function preparerBase(apres) {
    if (S.pret) { if (apres) apres(); return; }
    var fil = el('ia-filin');
    if (fil && !fil.querySelector('.ia-prep')) {
      var d = document.createElement('div');
      d.className = 'ia-prep';
      d.innerHTML = '<i></i><span>Je lis tes cours… (une seule fois par session)</span>';
      fil.appendChild(d);
    }
    setTimeout(function () {
      try { NOYAU.construire(); } catch (e) {}
      S.pret = true;
      var p = document.querySelector('#ia-filin .ia-prep');
      if (p) p.remove();
      majEtiquette();
      if (apres) apres();
    }, 40);
  }

  function majEtiquette() {
    var e = el('ia-etiq');
    if (!e) return;
    e.textContent = S.pret ? (NOYAU.taille().toLocaleString('fr-FR') + ' passages') : 'hors ligne';
    e.title = 'Tout se passe dans ce fichier : aucune connexion, aucune clé, aucun serveur.';
  }

  /* --------------------------------------------------------- rendu */

  var FRANC =
    '<div class="ia-franc" id="ia-franc">' +
      '<h4>Ce que cet assistant est — et ce qu’il n’est pas</h4>' +
      '<p>Il fonctionne <strong>entièrement dans ce fichier</strong> : aucune connexion, ' +
      'aucune clé, aucun serveur, aucun coût. En contrepartie, ce n’est pas un modèle ' +
      'de langage : il ne rédige pas de phrases nouvelles.</p>' +
      '<ul>' +
        '<li><strong>Ce qu’il fait :</strong> il comprend ce que tu demandes, cherche dans ' +
        'les 18 chapitres, et <em>compose</em> une réponse structurée — définition, mécanisme ' +
        'étape par étape, scénarios comparés, auteurs, chiffres, plan de dissertation, ' +
        'exercices — en citant chaque passage et en te renvoyant dessus d’un clic.</li>' +
        '<li><strong>Ce qu’il ne fait pas :</strong> il ne répond pas aux questions hors ' +
        'programme (il n’a aucune connaissance générale), il ne rédige pas ta dissertation ' +
        'à ta place, et il ne reformule pas librement : le texte que tu lis vient de tes ' +
        'cours, pas d’une invention.</li>' +
        '<li><strong>Pourquoi c’est voulu :</strong> il ne peut donc pas inventer un auteur, ' +
        'un chiffre ou une citation — le risque principal d’une IA en prépa.</li>' +
      '</ul>' +
      '<button class="ia-ok" id="ia-franc-ok">J’ai compris</button>' +
    '</div>';

  var SUGGESTIONS = [
    'Pourquoi une relance budgétaire n’a-t-elle pas le même effet en changes fixes et flottants ?',
    'Qu’est-ce que le privilège exorbitant ?',
    'Interroge-moi sur le chapitre 7 de deuxième année',
    'Faut-il toujours défendre le libre-échange ?',
    'Comment une crise financière traverse-t-elle les frontières ?',
    'Résume-moi le chapitre 8 de 2ᵉ année'
  ];

  function peindre() {
    var c = convCourante(), fil = el('ia-filin');
    if (!fil) return;
    el('ia-titre').textContent = c.titre || 'Assistant ÉcoSphère';
    var h = '';

    if (!S.franc) h += FRANC;

    if (!c.msgs.length) {
      h += '<div class="ia-acc">' +
        '<div class="ia-acci">💬</div>' +
        '<p class="ia-acct">Pose ta question</p>' +
        '<p class="ia-accs">Sur n’importe quel passage des deux années. Tu peux aussi ' +
        'partir d’un chapitre : le bouton <strong>✨ Demander à l’IA</strong> apparaît sur ' +
        'chaque titre de cours et en haut des fiches.</p>' +
        '<div class="ia-sugg">' + SUGGESTIONS.map(function (q) {
          return '<button class="ia-sug" data-q="' + esc(q) + '">' + esc(q) + '</button>';
        }).join('') + '</div></div>';
    } else {
      for (var i = 0; i < c.msgs.length; i++) h += unMessage(c.msgs[i], i);
    }
    fil.innerHTML = h;
    var ok = el('ia-franc-ok');
    if (ok) ok.addEventListener('click', function () {
      S.franc = true;
      try { localStorage.setItem(CLE + '-lu', '1'); } catch (e) {}
      var f = el('ia-franc'); if (f) f.remove();
    });
    chipContexte();
    defiler();
  }

  function unMessage(m, i) {
    if (m.role === 'user') {
      return '<div class="ia-msg"><div class="ia-q">' + esc(m.texte) + '</div></div>';
    }
    var h = '<div class="ia-msg"><div class="ia-r">' + m.html;
    if (m.sources && m.sources.length) {
      h += '<div class="ia-src" id="src' + i + '">' +
        '<div class="ia-srch" data-src="src' + i + '"><span class="ia-car">▶</span>' +
        m.sources.length + ' passage' + (m.sources.length > 1 ? 's' : '') + ' de tes cours</div>' +
        '<div class="ia-srcb">' + m.sources.map(function (s, j) {
          return '<div class="ia-so"><span class="ia-sn">' + (j + 1) + '</span>' +
            '<div><div class="ia-sc">' + esc(s.titre) + '</div>' +
            '<div class="ia-fam">' + esc(s.fam) + (s.ch ? ' · ' + esc(s.ch) : '') + '</div>' +
            (s.renvoi ? '<button class="ia-ren" data-ren="' + esc(s.renvoi) + '">↗ ouvrir le passage</button>' : '') +
            '</div></div>';
        }).join('') + '</div></div>';
    }
    if (m.suites && m.suites.length) {
      h += '<div class="ia-suites">' + m.suites.map(function (q) {
        return '<button class="ia-suite" data-q="' + esc(q) + '">' + esc(q) + '</button>';
      }).join('') + '</div>';
    }
    h += '</div></div>';
    return h;
  }

  function defiler() {
    var f = el('ia-fil');
    if (f) f.scrollTop = f.scrollHeight;
  }

  function listeConvs() {
    var l = el('ia-liste');
    if (!l) return;
    var vraies = S.convs.filter(function (c) { return c.msgs.length; });
    if (!vraies.length) {
      l.innerHTML = '<p class="ia-vide">Tes discussions s’enregistreront ici, dans ce navigateur.</p>';
      return;
    }
    l.innerHTML = vraies.map(function (c) {
      var d = new Date(c.date);
      return '<div class="ia-conv' + (S.conv && c.id === S.conv.id ? ' on' : '') + '" data-conv="' + c.id + '">' +
        '<div class="ia-convt">' + esc(c.titre || 'Discussion') +
        '<div class="ia-convd">' + d.toLocaleDateString('fr-FR', { day: 'numeric', month: 'short' }) +
        ' · ' + Math.ceil(c.msgs.length / 2) + ' question' + (c.msgs.length > 2 ? 's' : '') + '</div></div>' +
        '<button class="ia-sup" data-sup="' + c.id + '" title="Supprimer">×</button></div>';
    }).join('');
  }

  function chipContexte() {
    var z = el('ia-ctx');
    if (!z) return;
    if (!S.contexte) { z.innerHTML = ''; return; }
    var t = S.contexte.titre || NOYAU.libCh(S.contexte.ch);
    z.innerHTML = '<div class="ia-cchip">📍 ' + esc(t) +
      '<button class="ia-rj" id="ia-ctx-x" title="Retirer le contexte">×</button></div>';
    var x = el('ia-ctx-x');
    if (x) x.addEventListener('click', function () {
      S.contexte = null;
      if (S.conv) S.conv.contexte = null;
      chipContexte();
    });
  }

  /* --------------------------------------------------------- clics */

  function clic(e) {
    var t = e.target;

    var q = t.closest ? t.closest('[data-q]') : null;
    if (q) { poser(q.getAttribute('data-q')); return; }

    var src = t.closest ? t.closest('[data-src]') : null;
    if (src) {
      var b = el(src.getAttribute('data-src'));
      if (b) b.classList.toggle('open');
      return;
    }

    var rev = t.closest ? t.closest('[data-rev]') : null;
    if (rev) {
      var r = el(rev.getAttribute('data-rev'));
      if (r) { r.hidden = !r.hidden; rev.textContent = r.hidden ? 'Voir la réponse' : 'Masquer la réponse'; }
      return;
    }

    var ren = t.closest ? t.closest('[data-ren]') : null;
    if (ren) { ouvrirRenvoi(ren.getAttribute('data-ren')); return; }

    var cit = t.closest ? t.closest('.ia-cit') : null;
    if (cit) {
      var bloc = cit.closest('.ia-r');
      var boite = bloc ? bloc.querySelector('.ia-src') : null;
      if (boite) {
        boite.classList.add('open');
        var n = Number(cit.getAttribute('data-n'));
        var li = boite.querySelectorAll('.ia-so')[n - 1];
        if (li) {
          var bo = li.querySelector('[data-ren]');
          if (bo) { ouvrirRenvoi(bo.getAttribute('data-ren')); return; }
          li.scrollIntoView({ block: 'center' });
        }
      }
      return;
    }

    var cv = t.closest ? t.closest('[data-conv]') : null;
    var sp = t.closest ? t.closest('[data-sup]') : null;
    if (sp) {
      var id = sp.getAttribute('data-sup');
      S.convs = S.convs.filter(function (x) { return x.id !== id; });
      if (S.conv && S.conv.id === id) S.conv = null;
      garder(); peindre(); listeConvs();
      return;
    }
    if (cv) {
      var c2 = S.convs.filter(function (x) { return x.id === cv.getAttribute('data-conv'); })[0];
      if (c2) {
        S.conv = c2;
        S.contexte = c2.contexte || null;
        peindre(); listeConvs();
        el('ia-cote').classList.remove('ouvert');
      }
      return;
    }
  }

  function ouvrirRenvoi(brut) {
    var k;
    try { k = JSON.parse(brut); } catch (e) { return; }
    if (typeof window.__ecoOuvrirRenvoi === 'function') {
      try { window.__ecoOuvrirRenvoi(k); return; } catch (e) {}
    }
    // filet de sécurité si la couche Recherche n'est pas là
    if (k[0] === 'ch' && typeof window.openCh === 'function') window.openCh(k[1]);
    else if (typeof window.showPg === 'function') window.showPg('home');
  }

  /* ------------------------------------------------------- questionner */

  function envoyer() {
    var t = el('ia-saisie');
    var q = t.value.trim();
    if (!q || S.enCours) return;
    t.value = '';
    t.style.height = 'auto';
    el('ia-env').disabled = true;
    poser(q);
  }

  function poser(question) {
    batir();
    if (typeof window.showPg === 'function' &&
        !document.querySelector('#pg-ia.on')) window.showPg('ia');
    var c = convCourante();
    if (!c.titre) c.titre = question.length > 64 ? question.slice(0, 61) + '…' : question;
    c.msgs.push({ role: 'user', texte: question });
    c.date = Date.now();
    garder();
    peindre();
    listeConvs();

    S.enCours = true;
    var fil = el('ia-filin');
    var attente = document.createElement('div');
    attente.className = 'ia-msg';
    attente.innerHTML = '<div class="ia-r"><div class="ia-etat" id="ia-etat">' +
      '<i></i><span>…</span></div></div>';
    fil.appendChild(attente);
    defiler();

    var etapes = [];
    function journal(m) {
      etapes.push(m);
      var z = el('ia-etat');
      if (z) z.innerHTML = '<i></i><span>' + esc(m) + '</span>';
    }

    // on laisse le navigateur peindre l'attente avant de calculer
    setTimeout(function () {
      preparerBase(function () {
        setTimeout(function () { calculer(c, question, attente, journal); }, 20);
      });
    }, 20);
  }

  function dernierTour(c) {
    for (var i = c.msgs.length - 2; i >= 0; i--) {
      if (c.msgs[i].role === 'ia') return c.msgs[i].etat || null;
    }
    return null;
  }

  function calculer(c, question, attente, journal) {
    var rep;
    try {
      rep = MOTEUR.repondre(question, S.contexte, { dernier: dernierTour(c) }, journal);
      if (S.contexte) S.contexte.utilise = true;
    } catch (err) {
      attente.remove();
      S.enCours = false;
      c.msgs.push({
        role: 'ia',
        html: '<div class="ia-err"><strong>⚠️ La réponse n’a pas abouti.</strong>' +
          '<p>Une erreur interne s’est produite pendant la composition : ' +
          esc(String(err && err.message ? err.message : err)) + '</p>' +
          '<button class="ia-suite" data-q="' + esc(question) + '">Réessayer</button></div>',
        sources: [], suites: []
      });
      garder(); peindre();
      return;
    }

    attente.remove();
    S.enCours = false;
    c.msgs.push({
      role: 'ia',
      html: rep.html,
      sources: rep.sources.map(function (u) {
        return {
          titre: u.titre, fam: REDACTION.libFam(u.fam),
          ch: u.ch ? NOYAU.libCh(u.ch) : '',
          renvoi: u.renvoi ? JSON.stringify(u.renvoi) : ''
        };
      }),
      suites: rep.suites,
      // ce qu'il faut pour comprendre une relance au tour suivant
      etat: {
        titre: rep.titre, ancres: rep.ancres, etapesTexte: rep.etapesTexte,
        sterile: rep.sterile, intention: rep.intention
      }
    });
    garder();
    peindre();
    listeConvs();
    var t = el('ia-saisie');
    if (t) t.focus();
  }

  /* -------------------------------- boutons posés dans les cours et fiches */

  function chapitreCourant() {
    /* le titre affiché ne suffit pas : un chapitre de deuxième année s'y lit
       « Chapitre 5 » comme celui de première année. On retient donc la clé
       réellement passée à openCh. */
    if (S.ch != null && HEAD[String(S.ch)]) return S.ch;
    var t = document.querySelector('#cv-title');
    var m = t ? (t.textContent || '').match(/Chapitre\s*(\d+)/i) : null;
    if (!m) return null;
    var n = Number(m[1]);
    if (/Deuxi|2\s*e/i.test(t.textContent || '')) n += 20;
    return String(n);
  }

  function boutonsCours() {
    var p = document.querySelector('#sect-cours');
    if (!p) return;
    var ch = chapitreCourant();
    if (!ch) return;
    /* le chapitre réaffiché remplace le contenu de la section : les boutons
       disparaissent sans que l'attribut change, d'où la seconde condition */
    if (p.getAttribute('data-ia') === String(ch) && p.querySelector('.ia-demh')) return;
    p.setAttribute('data-ia', String(ch));
    var rangs = HEAD[String(ch)] || [];
    var titres = p.querySelectorAll('h2,h3,h4');
    for (var i = 0; i < titres.length; i++) {
      var h = titres[i];
      if (h.querySelector('.ia-anch')) continue;
      var b = rangs[i] != null ? rangs[i] : -1;
      var a = document.createElement('span');
      a.className = 'ia-anch';
      a.innerHTML = '<button class="ia-demh" data-ia-ch="' + esc(ch) + '" data-ia-b="' + b + '">' +
        '✨ Demander à l’IA</button>';
      h.appendChild(a);
    }
  }

  function boutonFiches() {
    var p = document.querySelector('#pg-fc');
    if (!p) return;
    var haut = p.querySelector('.fx-top') || p.querySelector('.fc-top');
    if (!haut || haut.querySelector('.ia-dem')) return;
    var b = document.createElement('button');
    b.className = 'ia-dem';
    b.innerHTML = '✨ Demander à l’IA';
    b.addEventListener('click', function () {
      var sel = document.querySelector('#fx-selch');
      var ch = sel && sel.value && sel.value !== 'all' ? String(sel.value) : null;
      ouvrirAvec(ch ? { ch: ch, bloc: -1, titre: 'Fiches — ' + NOYAU.libCh(ch) } : null);
    });
    haut.appendChild(b);
  }

  function surveiller() {
    var cibles = ['#pg-fc', '#pg-chapter'];
    for (var i = 0; i < cibles.length; i++) {
      var n = document.querySelector(cibles[i]);
      if (!n || n.__iaObs) continue;
      n.__iaObs = true;
      var o = new MutationObserver(function () {
        clearTimeout(window.__iaMin);
        window.__iaMin = setTimeout(function () { boutonsCours(); boutonFiches(); }, 160);
      });
      o.observe(n, { childList: true, subtree: true });
    }
  }

  function ouvrirAvec(contexte) {
    batir();
    nouvelle(contexte);
    garder();
    if (typeof window.showPg === 'function') window.showPg('ia');
    mesurerNav();
    peindre();
    listeConvs();
    preparerBase();
    var t = el('ia-saisie');
    if (t) t.focus();
  }

  /* ------------------------------------------------------- branchements */

  function brancher() {
    var vraiShow = window.showPg;
    if (typeof vraiShow === 'function' && !vraiShow.__ia) {
      window.showPg = function (id) {
        // la section doit exister AVANT que l'application tente de
        // l'afficher : sinon elle cherche un élément qui n'est pas là
        if (id === 'ia') batir();
        var r = vraiShow.apply(this, arguments);
        if (id === 'ia') { mesurerNav(); peindre(); listeConvs(); preparerBase(); }
        if (id === 'chapter') setTimeout(boutonsCours, 120);
        if (id === 'fc') setTimeout(boutonFiches, 120);
        return r;
      };
      window.showPg.__ia = true;
    }
    var vraiOpen = window.openCh;
    if (typeof vraiOpen === 'function' && !vraiOpen.__ia) {
      window.openCh = function (n) {
        S.ch = (Number(n) || n) != null ? String(n) : null;
        var r = vraiOpen.apply(this, arguments);
        setTimeout(boutonsCours, 140);
        return r;
      };
      window.openCh.__ia = true;
    }
    document.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('.ia-demh') : null;
      if (!b) return;
      e.preventDefault();
      e.stopPropagation();
      var ch = b.getAttribute('data-ia-ch');
      var bl = Number(b.getAttribute('data-ia-b'));
      var h = b.closest('h2,h3,h4');
      var titre = h ? (h.textContent || '').replace(/✨\s*Demander à l’IA/, '').trim() : '';
      ouvrirAvec({ ch: ch, bloc: isNaN(bl) ? -1 : bl, titre: titre || NOYAU.libCh(ch) });
    }, true);
    window.addEventListener('resize', mesurerNav);
  }

  function amorcer() {
    charger();
    batir();          // la coquille est posée tout de suite ; elle est vide
    nav();            // et ne coûte rien tant qu'on ne l'ouvre pas
    brancher();
    surveiller();
    setTimeout(function () { boutonsCours(); boutonFiches(); surveiller(); }, 900);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', amorcer);
  } else {
    setTimeout(amorcer, 60);
  }

  /* Poignée de diagnostic : utile pour vérifier l'état de la base sans
     ouvrir la console à l'aveugle, et pour les tests automatisés.         */
  window.__ECO_IA_ETAT = {
    pret: function () { return NOYAU.pret(); },
    taille: function () { return NOYAU.taille(); },
    chapitreCharge: function (k) { return NOYAU.chapitreCharge(k); },
    construire: function () { return NOYAU.construire(); },
    repondre: function (q, ctx) { return MOTEUR.repondre(q, ctx || null, {}, function () {}); }
  };

  window.ecoIA = function (contexte, question) {
    ouvrirAvec(contexte || null);
    if (question) setTimeout(function () { poser(question); }, 120);
  };
})();
