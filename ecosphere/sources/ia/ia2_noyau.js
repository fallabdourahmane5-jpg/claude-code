/* ÉcoSphère — assistant hors ligne : noyau
   -------------------------------------------------------------------------
   Rien n'est téléchargé, rien n'est envoyé : la base de connaissances est
   reconstruite dans la page à partir de ce que l'application contient déjà.
   C'est ce qui permet à l'assistant de tout exploiter sans ajouter un seul
   mégaoctet au fichier, et de rester juste quand des chapitres s'ajoutent.  */

var NOYAU = (function () {
  'use strict';

  /* ---------------------------------------------------------------- mots */

  var VIDES = {};
  ('a à afin ai aie ainsi alors annee annees apres au aucun aucune auquel aussi ' +
   'autre autres aux avaient avait avant avec avoir ayant bien c car ce ceci cela ' +
   'celle celles celui cependant certain certaine certains ces cet cette ceux ' +
   'chacun chaque chez ci comme dans de dedans dehors deja depuis des desquels ' +
   'doit doivent donc dont du duquel elle elles en encore entre es est et etaient ' +
   'etait etant etc ete etre eux fait faire fais font furent haut hors ici il ils ' +
   'j je jusqu jusque l la laquelle le lequel les lesquels leur leurs lors lorsque ' +
   'lui m ma mais me meme mes moi moins mon n ne ni non nos notre nous on ont ou ' +
   'par parce pas peu peut peuvent plus plusieurs plutot pour pres puis qu quand ' +
   'que quel quelle quelles quels qui quoi s sa sans se selon sera seront ses si ' +
   'sien soit son sont sous sur t ta te tel telle tels tes toi ton tous tout toute ' +
   'toutes tres tu un une vers vos votre vous y').split(' ').forEach(function (m) { VIDES[m] = 1; });

  var SUFFIXES = ['issements', 'issement', 'ations', 'ation', 'ements', 'ement',
    'aient', 'ances', 'ance', 'ences', 'ence', 'ions', 'eurs', 'euse', 'elle',
    'ives', 'ive', 'ers', 'ier', 'ees', 'ent', 'ons', 'ant', 'eur', 'es', 'er',
    'e', 's'];

  var ACC = /[\u0300-\u036f]/g;

  function sansAccents(t) {
    return String(t == null ? '' : t)
      .normalize('NFD').replace(ACC, '')
      .replace(/\u2019/g, "'").replace(/\u0153/g, 'oe').replace(/\u00e6/g, 'ae');
  }

  function racine(m) {
    if (m.length <= 4) return m;
    for (var i = 0; i < SUFFIXES.length; i++) {
      var s = SUFFIXES[i];
      if (m.length - s.length >= 4 && m.slice(-s.length) === s) return m.slice(0, -s.length);
    }
    return m;
  }

  var RE_MOT = /[a-z0-9]+(?:'[a-z]+)?/g;

  function mots(t, garderVides) {
    var s = sansAccents(t).toLowerCase(), out = [], m;
    RE_MOT.lastIndex = 0;
    while ((m = RE_MOT.exec(s))) {
      var w = m[0];
      if (w.indexOf("'") >= 0) {
        var q = w.split("'");
        w = q[q.length - 1].length > 2 ? q[q.length - 1] : q[0];
      }
      if (w.length < 2) continue;
      if (!garderVides && VIDES[w]) continue;
      out.push(racine(w));
    }
    return out;
  }

  function nz(t) {
    return sansAccents(t).toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim();
  }

  /* ------------------------------------------------- lexique du programme */
  /* Variantes, sigles et formulations d'élève rapportés au vocabulaire des
     cours. Sans cela, « la planche à billets » ne trouve pas « création
     monétaire », et « BCE » ne trouve rien du tout.                        */

  var LEXIQUE = [
    ['smi', 'systeme monetaire international'],
    ['bdp', 'balance des paiements'],
    ['bce', 'banque centrale europeenne'],
    ['fed', 'reserve federale etats unis banque centrale'],
    ['fmi', 'fonds monetaire international'],
    ['omc', 'organisation mondiale du commerce'],
    ['gatt', 'accord general tarifs douaniers commerce'],
    ['pib', 'produit interieur brut'],
    ['pnb', 'produit national brut'],
    ['ide', 'investissement direct etranger'],
    ['peco', 'pays europe centrale orientale'],
    ['zmo', 'zone monetaire optimale'],
    ['pac', 'politique agricole commune'],
    ['psc', 'pacte de stabilite et de croissance'],
    ['uem', 'union economique et monetaire'],
    ['sme', 'systeme monetaire europeen'],
    ['tcen', 'taux de change effectif nominal'],
    ['tcer', 'taux de change effectif reel'],
    ['ppa', 'parite de pouvoir achat'],
    ['pti', 'parite des taux interet'],
    ['nty', 'nouvelle theorie du commerce international'],
    ['hos', 'heckscher ohlin samuelson dotation facteurs'],
    ['dit', 'division internationale du travail'],
    ['ditm', 'division internationale du travail'],
    ['rmi', 'revenu minimum insertion'],
    ['pme', 'petite moyenne entreprise'],
    ['csu', 'cout salarial unitaire'],
    ['ocde', 'organisation cooperation developpement economique'],
    ['ue', 'union europeenne'],
    ['planche a billets', 'creation monetaire emission'],
    ['imprimer de la monnaie', 'creation monetaire'],
    ['faire tourner la planche', 'creation monetaire'],
    ['argent magique', 'creation monetaire dette publique'],
    ['banque centrale', 'politique monetaire taux directeur'],
    ['devaluation', 'depreciation taux de change competitivite'],
    ['devaluer', 'depreciation devaluation taux de change'],
    ['relance', 'politique budgetaire expansionniste multiplicateur demande'],
    ['austerite', 'consolidation budgetaire rigueur restriction'],
    ['rigueur', 'austerite consolidation budgetaire'],
    ['dette', 'dette publique endettement soutenabilite'],
    ['deficit', 'deficit public solde budgetaire'],
    ['chomage', 'emploi sous emploi marche du travail'],
    ['inflation', 'hausse des prix niveau general des prix'],
    ['deflation', 'baisse des prix spirale deflationniste'],
    ['stagflation', 'inflation chomage courbe de phillips'],
    ['krach', 'crise financiere effondrement bulle'],
    ['bulle', 'bulle speculative crise financiere'],
    ['subprimes', 'crise 2008 crise financiere titrisation'],
    ['crise de 2008', 'crise financiere subprimes grande recession'],
    ['grande depression', 'crise de 1929 annees trente'],
    ['1929', 'grande depression crise'],
    ['protectionnisme', 'barriere douaniere tarif protection commerciale'],
    ['libre echange', 'ouverture commerciale avantage comparatif'],
    ['mondialisation', 'globalisation integration internationale'],
    ['delocalisation', 'fragmentation chaine de valeur competitivite'],
    ['croissance verte', 'soutenabilite developpement durable'],
    ['transition ecologique', 'soutenabilite environnement croissance'],
    ['inegalites', 'repartition distribution des revenus'],
    ['pauvrete', 'inegalites redistribution developpement'],
    ['productivite', 'gains de productivite progres technique'],
    ['progres technique', 'innovation productivite croissance endogene'],
    ['destruction creatrice', 'schumpeter innovation'],
    ['main invisible', 'smith marche concurrence'],
    ['triangle', 'triangle des incompatibilites mundell'],
    ['trilemme', 'triangle des incompatibilites mundell'],
    ['privilege exorbitant', 'dollar monnaie internationale asymetrie'],
    ['monnaie internationale', 'dollar reserve liquidite internationale'],
    ['etalon or', 'etalon or convertibilite hume'],
    ['bretton woods', 'systeme de bretton woods changes fixes dollar or'],
    ['changes fixes', 'regime de change fixe parite'],
    ['changes flottants', 'regime de change flexible flottement'],
    ['changes flexibles', 'regime de change flexible flottement'],
    ['capitaux', 'mobilite des capitaux flux financiers internationaux'],
    ['flux de capitaux', 'mobilite des capitaux entrees sorties'],
    ['contrainte exterieure', 'equilibre exterieur balance des paiements'],
    ['marshall lerner', 'condition de marshall lerner courbe en j'],
    ['courbe en j', 'marshall lerner depreciation balance commerciale'],
    ['boule de neige', 'effet boule de neige dette taux croissance'],
    ['alea moral', 'asymetrie information risque'],
    ['antiselection', 'selection adverse asymetrie information'],
    ['passager clandestin', 'bien collectif action collective'],
    ['externalite', 'defaillance de marche effet externe'],
    ['bien public', 'bien collectif non rivalite non exclusion'],
    ['etat providence', 'protection sociale redistribution'],
    ['keynesien', 'keynes demande effective multiplicateur'],
    ['neoclassique', 'classique offre equilibre marche'],
    ['monetariste', 'friedman masse monetaire inflation'],
    ['liberal', 'liberalisme marche concurrence'],
    ['marxiste', 'marx capitalisme exploitation'],
    ['dissert', 'dissertation sujet plan'],
    ['disserte', 'dissertation sujet plan'],
    ['copie', 'dissertation devoir'],
    ['colle', 'khôlle oral exercice'],
    ['khôlle', 'oral exercice'],
    ['exo', 'exercice entrainement'],
    ['entrainement', 'exercice revision'],
    ['ccp', 'crises changes generation'],
    ['qcm', 'quiz question choix multiple']
  ];

  var LEX_MOT = {}, LEX_EXPR = [];
  LEXIQUE.forEach(function (p) {
    var cle = nz(p[0]);
    if (cle.indexOf(' ') < 0) LEX_MOT[racine(cle)] = mots(p[1]);
    else LEX_EXPR.push([cle, mots(p[1])]);
  });

  /* ------------------------------------------------------- base de faits */

  var U = [];              // unités de connaissance
  var parRenvoi = {};      // clé de renvoi -> indices
  var chCharges = {};      // chapitres dont le cours a été moissonné
  var LIB = {};            // clé de chapitre -> libellé court
  var PRET = false;

  function libCh(k) {
    if (LIB[k]) return LIB[k];
    var n = Number(k);
    return n >= 21 ? '2ᵉ année — ch.' + (n - 20) : 'Chapitre ' + k;
  }

  function anCh(k) { return Number(k) >= 21 ? 2 : 1; }

  function ajouter(u) {
    u.i = U.length;
    u.texte = u.texte || '';
    u.titre = u.titre || '';
    U.push(u);
    if (u.renvoi) {
      var c = JSON.stringify(u.renvoi);
      (parRenvoi[c] = parRenvoi[c] || []).push(u.i);
    }
    return u;
  }

  /* Familles : code court, libellé affiché, poids de base dans le classement.
     Le poids traduit la densité pédagogique, pas l'importance du contenu :
     une définition répond vite, une section de cours demande d'y aller.     */
  var FAM = {
    def:      { lib: 'Définition',            p: 1.25 },
    notion:   { lib: 'Notion',                p: 1.05 },
    formule:  { lib: 'Formule',               p: 1.00 },
    cours:    { lib: 'Cours',                 p: 1.30 },
    sect:     { lib: 'Passage du cours',      p: 0.70 },
    auteur:   { lib: 'Auteur',                p: 1.10 },
    fait:     { lib: 'Fait',                  p: 0.95 },
    dossier:  { lib: 'Autour d’une notion',   p: 1.15 },
    atlas:    { lib: 'Atlas des idées',       p: 1.00 },
    chiffre:  { lib: 'Chiffre',               p: 1.00 },
    resume:   { lib: 'Résumé',                p: 1.05 },
    sujet:    { lib: 'Sujet',                 p: 0.90 },
    fiche:    { lib: 'Fiche',                 p: 1.10 },
    visu:     { lib: 'Visualisation',         p: 0.85 },
    vznoeud:  { lib: 'Visualisation',         p: 1.30 },
    vzmec:    { lib: 'Mécanisme',             p: 1.35 },
    vzlien:   { lib: 'Lien expliqué',         p: 1.20 },
    vztheme:  { lib: 'Visualisation',         p: 1.15 },
    vzlect:   { lib: 'Clé de lecture',        p: 1.00 },
    corrige:  { lib: 'Corrigé',               p: 1.05 },
    courbe:   { lib: 'Courbe',                p: 1.00 },
    quiz:     { lib: 'Question',              p: 0.80 },
    methode:  { lib: 'Méthode',               p: 1.05 }
  };

  /* --------------------------------------- 1. les entrées déjà indexées */

  function depuisEntrees(journal) {
    var R = window.__ECO_RECHERCHE;
    if (!R || typeof R.entrees !== 'function') return 0;
    var E;
    try { E = R.entrees() || []; } catch (e) { return 0; }
    var n = 0;
    for (var i = 0; i < E.length; i++) {
      var e = E[i];
      if (!e || !e.y) continue;
      if (!FAM[e.y]) continue;
      var txt = e.d || '';
      if (!txt && e.kw) txt = e.kw;
      var u = {
        fam: e.y,
        ch: e.c != null ? String(e.c) : '',
        titre: e.t || '',
        sous: e.path || e.aut || '',
        texte: txt,
        renvoi: e.k || null,
        an: e.c != null ? anCh(String(e.c)) : 0,
        src: 'entree'
      };
      if (e.y === 'sect') { u.bloc = e.b; u.chemin = e.path || ''; }
      // les définitions savent où le terme réapparaît : c'est ce qui permet
      // de dire dans quels chapitres une notion travaille
      if (e.y === 'def' && e.ou && e.ou.length) u.ou = e.ou;
      if (e.y === 'atlas') u.auteur = e.aut || '';
      if (e.y === 'fiche') u.fiche = e.b;
      if (e.y === 'dossier') u.etat = e.etat || '';
      if (e.y === 'fait' && e.an) u.annee = e.an;
      ajouter(u); n++;
    }
    if (journal) journal(n + ' fiches de connaissance');
    return n;
  }

  /* ------------------------------------- 2. les visualisations complètes */
  /* Source la plus précieuse : chaque nœud porte une explication et un
     mécanisme pas à pas, chaque flèche porte le motif du lien. C'est là
     que l'assistant trouve de quoi dire pourquoi une étape entraîne la
     suivante, au lieu de juxtaposer des extraits.                          */

  var VZ = [];
  var U_NOEUD = Object.create(null);   // « clé|nœud » -> indice de l'unité

  function depuisVisualisations(journal) {
    var V = window.visualisationsStrategiques;
    if (!Array.isArray(V)) return 0;
    VZ = V;
    var n = 0;
    for (var a = 0; a < V.length; a++) {
      var v = V[a], chs = (v.chapitres || []).map(function (c) { return String(c.k); });
      var chPrinc = chs[0] || '';
      var index = {};
      (v.noeuds || []).forEach(function (x) { index[x.id] = x; });
      v.__index = index;

      // le thème lui-même : une question peut viser la visualisation plutôt
      // qu'un de ses nœuds, et c'est elle qu'il faut alors reconnaître
      ajouter({
        fam: 'vztheme', ch: chPrinc, an: anCh(chPrinc),
        titre: v.titre || '', sous: v.kicker || '',
        texte: [v.resume].concat((v.lecture || []).map(function (l) { return l[0] + ' ' + l[1]; })).join(' '),
        renvoi: ['vz', v.cle], vz: v.cle, chs: chs, src: 'vz'
      }); n++;

      for (var b = 0; b < (v.noeuds || []).length; b++) {
        var nd = v.noeuds[b];
        var chNd = (nd.lk && nd.lk.ch && nd.lk.ch[0] && String(nd.lk.ch[0].k)) || chPrinc;
        U_NOEUD[v.cle + '|' + nd.id] = U.length;
        ajouter({
          fam: 'vznoeud', ch: chNd, an: anCh(chNd),
          titre: nd.t || '', sous: v.titre || '',
          texte: [nd.r, nd.defi].filter(Boolean).join(' '),
          renvoi: ['vz', v.cle], vz: v.cle, noeud: nd.id,
          chs: chs, src: 'vz'
        }); n++;
        for (var c = 0; c < (nd.mec || []).length; c++) {
          var m = nd.mec[c];
          ajouter({
            fam: 'vzmec', ch: chNd, an: anCh(chNd),
            titre: m.t || '', sous: nd.t || '',
            texte: m.e || '',
            renvoi: ['vz', v.cle], vz: v.cle, noeud: nd.id, etape: c,
            chs: chs, src: 'vz'
          }); n++;
        }
        for (var d = 0; d < (nd.faits || []).length; d++) {
          var f = nd.faits[d];
          ajouter({
            fam: 'fait', ch: chNd, an: anCh(chNd),
            titre: nd.t || '', sous: v.titre || '',
            texte: [f.f, f.p].filter(Boolean).join(' — '),
            renvoi: ['vz', v.cle], vz: v.cle, noeud: nd.id, chs: chs, src: 'vz'
          }); n++;
        }
      }
      for (var e2 = 0; e2 < (v.liens || []).length; e2++) {
        var l = v.liens[e2];
        var de = index[l.de], ve = index[l.vers];
        if (!l.expl) continue;
        ajouter({
          fam: 'vzlien', ch: chPrinc, an: anCh(chPrinc),
          titre: (de ? de.t : l.de) + ' → ' + (ve ? ve.t : l.vers),
          sous: v.titre || '',
          texte: l.expl,
          renvoi: ['vz', v.cle], vz: v.cle, lien: e2,
          de: l.de, vers: l.vers, rel: l.t || '', lab: l.lab || '',
          chs: chs, src: 'vz'
        }); n++;
      }
      for (var f2 = 0; f2 < (v.lecture || []).length; f2++) {
        var lc = v.lecture[f2];
        ajouter({
          fam: 'vzlect', ch: chPrinc, an: anCh(chPrinc),
          titre: lc[0] || '', sous: v.titre || '', texte: lc[1] || '',
          renvoi: ['vz', v.cle], vz: v.cle, chs: chs, src: 'vz'
        }); n++;
      }
    }
    if (journal) journal(V.length + ' visualisations dépliées');
    return n;
  }

  /* ------------------------------------------ 3. les corrigés de sujets */

  var SUJ = [];

  function depuisSujets(journal) {
    var S = window.SUBJECTS_BANK_PREMIUM;
    if (!Array.isArray(S)) return 0;
    SUJ = S;
    var n = 0;
    for (var i = 0; i < S.length; i++) {
      var s = S[i], ch = String(s.chapter), base = { ch: ch, an: anCh(ch), renvoi: ['su', ch], sujet: i };
      var parts = [
        ['Problématique', s.problematique], ['Analyse attendue', s.commentaire],
        ['Introduction', s.intro], ['Conclusion', s.conclusion],
        ['Ce qu’il faut mobiliser', s.mobiliser],
        ['Plan détaillé', (s.plan || []).join(' ')]
      ];
      for (var j = 0; j < parts.length; j++) {
        if (!parts[j][1]) continue;
        ajouter({
          fam: 'corrige', ch: base.ch, an: base.an, renvoi: base.renvoi, sujet: i,
          titre: parts[j][0], sous: s.title || '', texte: String(parts[j][1]),
          src: 'sujet'
        }); n++;
      }
    }
    if (journal) journal(S.length + ' sujets corrigés');
    return n;
  }

  /* ----------------------------------------- 4. courbes, méthode, quiz */

  var QUIZ = [], COURBES = [];

  function depuisReste(journal) {
    var n = 0, i, j;

    var C = (window.__ECO_COURBES && window.__ECO_COURBES.fiches) || [];
    COURBES = C;
    for (i = 0; i < C.length; i++) {
      var f = C[i], ch = String((f.ch && f.ch[0]) || '');
      var bouts = [f.st, f.q, f.depart].filter(Boolean);
      (f.hyp || []).forEach(function (h) { bouts.push(h); });
      (f.pente || []).forEach(function (p) { bouts.push(p.s + ' : ' + p.d); });
      ajouter({
        fam: 'courbe', ch: ch, an: f.an || anCh(ch), titre: f.t || '',
        sous: f.st || '', texte: bouts.join(' '), renvoi: ['co', f.id],
        courbe: f.id, src: 'courbe'
      }); n++;
    }

    var M = window.__ECO_METHODE || {};
    for (i = 0; i < (M.pieces || []).length; i++) {
      var p2 = M.pieces[i];
      var t = [p2.st, p2.chapeau].filter(Boolean);
      (p2.paras || []).forEach(function (x) { t.push(typeof x === 'string' ? x : (x.txt || '')); });
      ajouter({
        fam: 'methode', ch: '', an: 0, titre: p2.t || '', sous: p2.meta || '',
        texte: t.join(' ').replace(/\[\[u:([^\]]+)\]\]/g, '$1'),
        renvoi: ['me', p2.id], methode: p2.id, src: 'methode'
      }); n++;
    }
    for (i = 0; i < (M.grille || []).length; i++) {
      var g = M.grille[i];
      for (j = 0; j < (g.items || []).length; j++) {
        var it = g.items[j];
        ajouter({
          fam: 'methode', ch: '', an: 0, titre: g.t || '', sous: 'Grille d’autoévaluation',
          texte: [it.t, it.aide].filter(Boolean).join(' '),
          renvoi: ['me', 'grille'], grille: true, src: 'methode'
        }); n++;
      }
    }

    var Q = window.__ECO_ADV_ALL_BANK;
    if (!Array.isArray(Q)) {
      Q = [];
      var B = window.ECOSPHERE_QUESTION_BANK || {};
      Object.keys(B).forEach(function (k) { (B[k] || []).forEach(function (q) { Q.push(q); }); });
    }
    QUIZ = Q;
    for (i = 0; i < Q.length; i++) {
      var q2 = Q[i];
      if (!q2 || !q2.q) continue;
      ajouter({
        fam: 'quiz', ch: String(q2.ch == null ? '' : q2.ch), an: anCh(String(q2.ch)),
        titre: q2.q, sous: '', texte: [q2.exp, (q2.opts || []).join(' ')].filter(Boolean).join(' '),
        renvoi: null, quiz: i, src: 'quiz'
      }); n++;
    }

    if (journal) journal(C.length + ' courbes, ' + Q.length + ' questions');
    return n;
  }

  /* ----------------------------- 5. le texte des cours, à la demande */
  /* Le corps des chapitres n'existe qu'une fois rendu dans la page. On le
     reconstitue sans rien montrer : la page affichée ne change pas, la
     position de lecture non plus, et le chapitre d'origine est remis.      */

  function moissonChapitre(k) {
    k = String(k);
    if (chCharges[k]) return chCharges[k];
    var sect = document.querySelector('#sect-cours');
    if (!sect || typeof window.openCh !== 'function') { chCharges[k] = []; return []; }

    var rangs = (window.__ECO_IA_HEAD && window.__ECO_IA_HEAD[k]) || [];
    var sauve = sect.innerHTML;
    var vraiShow = window.showPg, vraiTo = window.scrollTo;
    window.showPg = function () {};
    window.scrollTo = function () {};
    var blocs = [];
    try {
      window.openCh(k);
      var noeuds = sect.querySelectorAll('h2,h3,h4,p,li,td,blockquote,.cours-encadre');
      var courant = null, chemin = [], rang = -1;
      for (var i = 0; i < noeuds.length; i++) {
        var el = noeuds[i];
        if (el.closest && el.closest('.ia-anch')) continue;
        var tag = el.tagName.toLowerCase();
        var txt = (el.innerText || el.textContent || '')
          .replace(/✨\s*Demander à l[’']IA/g, '').replace(/\s+/g, ' ').trim();
        if (!txt) continue;
        if (tag === 'h2' || tag === 'h3' || tag === 'h4') {
          if (courant && courant.txt.length > 40) blocs.push(courant);
          rang++;
          var niv = Number(tag[1]);
          chemin = chemin.slice(0, niv - 1);
          chemin[niv - 1] = txt;
          // le corps seulement : le titre est stocké à part, le répéter
          // dans le texte le ferait apparaître deux fois à l'écran
          courant = {
            b: rangs[rang] != null ? rangs[rang] : -1,
            t: txt, chemin: chemin.slice(0, niv).filter(Boolean),
            txt: '', niv: niv
          };
        } else if (courant && courant.txt.length < 2800) {
          courant.txt += (courant.txt ? ' ' : '') + txt;
        }
      }
      if (courant && courant.txt.length > 40) blocs.push(courant);
    } catch (e) { blocs = []; }
    window.showPg = vraiShow;
    window.scrollTo = vraiTo;
    try { sect.innerHTML = sauve; } catch (e) {}

    chCharges[k] = blocs;
    var n = 0;
    for (var j = 0; j < blocs.length; j++) {
      var b = blocs[j];
      ajouter({
        fam: 'cours', ch: k, an: anCh(k),
        titre: b.t, sous: b.chemin.slice(0, -1).join(' › '),
        texte: b.txt, renvoi: ['ch', k, b.b], bloc: b.b, niv: b.niv,
        src: 'cours'
      });
      n++;
    }
    indexerDepuis(U.length - n);
    return blocs;
  }

  /* -------------------------------------------------------------- index */

  /* Deux listes inversées seulement — corps et titre. Tout le reste (la
     couverture des notions de la question, la prime au titre) se déduit du
     même parcours, et l'expression exacte n'est vérifiée que sur les
     meilleurs candidats : sur iPad, chaque structure gardée en mémoire se
     paie, et un index qui tient en place vaut mieux qu'un index bavard.   */
  var POST = null;   // terme -> [doc, fréquence, doc, fréquence, ...]
  var POSTT = null;  // idem, pour les mots du titre
  var LONG = null;   // longueur de chaque document
  var LMOY = 0;
  var K1 = 1.4, B = 0.72;

  function indexerDepuis(depart) {
    if (!POST) { POST = Object.create(null); POSTT = Object.create(null); LONG = []; }
    var somme = LMOY * depart;
    for (var i = depart; i < U.length; i++) {
      var u = U[i];
      var ms = mots(u.titre + ' ' + u.titre + ' ' + (u.sous || '') + ' ' + u.texte);
      var freq = Object.create(null);
      for (var j = 0; j < ms.length; j++) freq[ms[j]] = (freq[ms[j]] || 0) + 1;
      var cles = Object.keys(freq);
      for (var k = 0; k < cles.length; k++) {
        var t = cles[k];
        (POST[t] || (POST[t] = [])).push(i, freq[t]);
      }
      var vus = Object.create(null);
      var mt = mots(u.titre);
      for (var m = 0; m < mt.length; m++) {
        if (vus[mt[m]]) continue;
        vus[mt[m]] = 1;
        (POSTT[mt[m]] || (POSTT[mt[m]] = [])).push(i);
      }
      LONG[i] = ms.length || 1;
      somme += LONG[i];
    }
    LMOY = somme / Math.max(1, U.length);
  }

  function comparable(u) { return nz(u.titre + ' ' + u.texte); }

  /* ------------------------------------------------------- construction */

  function construire(journal) {
    if (PRET) return U.length;
    var t0 = (window.performance && performance.now()) || Date.now();
    try {
      var L = window.ECO_CHAP_LABEL || {};
      Object.keys(L).forEach(function (k) { LIB[k] = L[k]; });
      (window.visualisationsStrategiques || []).forEach(function (v) {
        (v.chapitres || []).forEach(function (c) { if (c.lib) LIB[String(c.k)] = c.lib; });
      });
    } catch (e) {}
    depuisEntrees(journal);
    depuisVisualisations(journal);
    depuisSujets(journal);
    depuisReste(journal);
    indexerDepuis(0);
    PRET = true;
    var ms = Math.round(((window.performance && performance.now()) || Date.now()) - t0);
    if (journal) journal(U.length + ' unités indexées en ' + ms + ' ms');
    return U.length;
  }

  /* ---------------------------------------------------------- recherche */

  function etendre(rac) {
    var out = {}, i;
    for (i = 0; i < rac.length; i++) out[rac[i]] = 1;
    for (i = 0; i < rac.length; i++) {
      var ex = LEX_MOT[rac[i]];
      if (ex) for (var j = 0; j < ex.length; j++) if (!out[ex[j]]) out[ex[j]] = 0.55;
    }
    return out;
  }

  function chercher(req, opt) {
    opt = opt || {};
    if (!PRET) construire();
    var texte = String(req || '');
    var cmpReq = nz(texte);
    LEX_EXPR.forEach(function (p) {
      if (cmpReq.indexOf(p[0]) >= 0) texte += ' ' + p[1].join(' ');
    });
    var rac = mots(texte);
    if (!rac.length) return [];
    var pond = etendre(rac);
    var termes = Object.keys(pond);
    var racSet = Object.create(null);
    rac.forEach(function (r) { racSet[r] = 1; });
    var nRac = Object.keys(racSet).length;

    var N = U.length;
    var score = Object.create(null), couv = Object.create(null), ctit = Object.create(null);
    for (var a = 0; a < termes.length; a++) {
      var t = termes[a], p = POST[t];
      if (!p) continue;
      var df = p.length / 2;
      if (df > N * 0.45) continue;                      // terme trop banal
      var idf = Math.log(1 + (N - df + 0.5) / (df + 0.5));
      var w = pond[t], noyauReq = racSet[t] ? 1 : 0;
      for (var b = 0; b < p.length; b += 2) {
        var d = p[b], f = p[b + 1];
        var s = idf * (f * (K1 + 1)) / (f + K1 * (1 - B + B * LONG[d] / LMOY));
        score[d] = (score[d] || 0) + s * w;
        if (noyauReq) couv[d] = (couv[d] || 0) + 1;
      }
      if (noyauReq) {
        var pt = POSTT[t];
        if (pt) for (var e = 0; e < pt.length; e++) ctit[pt[e]] = (ctit[pt[e]] || 0) + 1;
      }
    }

    var fams = opt.familles || null, cibles = opt.chapitres || null;
    var out = [];
    for (var cle in score) {
      var i = +cle, u = U[i], s2 = score[i];
      if (fams && fams[u.fam] === 0) continue;
      s2 *= (fams && fams[u.fam] != null ? fams[u.fam] : 1) * (FAM[u.fam] ? FAM[u.fam].p : 0.9);
      // une unité qui couvre plusieurs notions de la question vaut mieux
      // qu'une unité qui en martèle une seule
      var cv = couv[i] || 0;
      s2 *= 0.45 + 0.55 * (cv / Math.max(1, nRac));
      s2 *= 1 + 0.6 * ((ctit[i] || 0) / Math.max(1, nRac));
      if (cibles && u.ch && cibles.indexOf(u.ch) >= 0) s2 *= 1.7;
      if (opt.annee && u.an === opt.annee) s2 *= 1.15;
      if (u.texte.length < 60) s2 *= 0.75;
      out.push([s2, i, cv]);
    }
    out.sort(function (x, y) { return y[0] - x[0]; });

    // prime à l'expression exacte, calculée seulement sur la tête de liste
    var expr = opt.expression ? nz(opt.expression) : (cmpReq.length > 11 ? cmpReq : '');
    if (expr) {
      var borne = Math.min(out.length, 320), remis = false;
      for (var g = 0; g < borne; g++) {
        if (comparable(U[out[g][1]]).indexOf(expr) >= 0) { out[g][0] *= 1.9; remis = true; }
      }
      if (remis) out.sort(function (x, y) { return y[0] - x[0]; });
    }

    var max = opt.max || 24, vus = {}, res = [];
    for (var c = 0; c < out.length && res.length < max; c++) {
      var i2 = out[c][1], u2 = U[i2];
      var cl = u2.renvoi ? JSON.stringify(u2.renvoi) : 'x' + i2;
      vus[cl] = (vus[cl] || 0) + 1;
      if (vus[cl] > (opt.parSource || 3)) continue;
      res.push({ u: u2, s: out[c][0], couv: out[c][2] });
    }
    return res;
  }

  /* ------------------------------------------------------------- accès */

  function unites() { return U; }
  function taille() { return U.length; }
  function chapitres() {
    var s = {};
    for (var i = 0; i < U.length; i++) if (U[i].ch) s[U[i].ch] = 1;
    return Object.keys(s);
  }
  function parFamille(f) {
    var o = [];
    for (var i = 0; i < U.length; i++) if (U[i].fam === f) o.push(U[i]);
    return o;
  }
  function chapitreCharge(k) { return !!chCharges[String(k)]; }

  /* Nombre d'unités contenant une racine. Une racine absente de toute la
     base est le signe le plus net qu'une question sort du programme.      */
  function frequence(rac) {
    if (!POST) return 0;
    var p = POST[rac];
    return p ? p.length / 2 : 0;
  }

  return {
    mots: mots, nz: nz, racine: racine, sansAccents: sansAccents,
    construire: construire, chercher: chercher, unites: unites, taille: taille,
    parFamille: parFamille, chapitres: chapitres, libCh: libCh, anCh: anCh,
    moissonChapitre: moissonChapitre, chapitreCharge: chapitreCharge,
    frequence: frequence,
    parRenvoi: function (renvoi) {
      var l = parRenvoi[JSON.stringify(renvoi)] || [];
      return l.map(function (i) { return U[i]; });
    },
    uniteNoeud: function (cle, id) { var i = U_NOEUD[cle + '|' + id]; return i == null ? null : U[i]; },
    FAM: FAM, pret: function () { return PRET; },
    vz: function () { return VZ; }, sujets: function () { return SUJ; },
    quiz: function () { return QUIZ; }, courbes: function () { return COURBES; },
    LEX_MOT: LEX_MOT, VIDES: VIDES
  };
})();
