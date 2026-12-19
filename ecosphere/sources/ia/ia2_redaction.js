/* ÉcoSphère — assistant hors ligne : composition de la réponse
   -------------------------------------------------------------------------
   Ce module n'écrit pas de prose nouvelle : il compose. Il choisit la forme
   qu'appelle la question, va chercher dans l'application les éléments qui y
   répondent, les met dans l'ordre et surtout rend visibles les liens entre
   eux — pourquoi telle étape entraîne la suivante, à quelle condition un
   effet se produit, ce qui l'enraye. Les phrases de liaison sont écrites ;
   le contenu, lui, est toujours celui des cours, cité et renvoyé.          */

var REDACTION = (function () {
  'use strict';

  var nz = NOYAU.nz;

  /* ------------------------------------------------------------ outils */

  function esc(t) {
    return String(t == null ? '' : t)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function phrases(t) {
    return String(t || '').split(/(?<=[.!?])\s+(?=[A-ZÀ-ÜŒ«"])/)
      .map(function (x) { return x.trim(); }).filter(function (x) { return x.length > 2; });
  }

  function premieres(t, n) { return phrases(t).slice(0, n || 1).join(' '); }

  /* Certains passages commencent par leur propre intitulé ; l'afficher à
     la suite du titre le ferait lire deux fois.                            */
  function corps(u, n) {
    var t = String(u.texte || '').trim(), ti = String(u.titre || '').trim();
    if (ti && t.slice(0, ti.length) === ti) t = t.slice(ti.length).replace(/^[\s—–:.-]+/, '');
    return couper(t, n);
  }

  function couper(t, n) {
    t = String(t || '').trim();
    if (t.length <= n) return t;
    var c = t.slice(0, n), p = c.lastIndexOf('. ');
    if (p > n * 0.5) return c.slice(0, p + 1);
    p = c.lastIndexOf(' ');
    return (p > 0 ? c.slice(0, p) : c) + '…';
  }

  /* Un dossier de rédaction : il accumule les sources au fil de l'écriture
     et leur attribue un numéro stable, pour que [[3]] désigne toujours la
     même chose dans une réponse donnée.                                    */
  function Feuille() {
    this.sources = [];
    this.vus = Object.create(null);
    this.html = [];
    this.suites = [];
    this.ancres = { chapitres: [], notions: [], etapes: [], vz: '', noeud: '' };
    this.etapesTexte = [];
  }

  /* Enregistre une étape telle qu'elle a été rendue : une relance doit
     pouvoir rappeler ce qui a été dit avant de l'approfondir.              */
  Feuille.prototype.etape = function (titre, texte) {
    this.ancres.etapes.push(titre);
    this.etapesTexte.push(texte || '');
    return this;
  };

  Feuille.prototype.src = function (u) {
    if (!u) return 0;
    var cle = u.i != null ? 'u' + u.i : JSON.stringify(u.renvoi);
    if (this.vus[cle]) return this.vus[cle];
    this.sources.push(u);
    this.vus[cle] = this.sources.length;
    if (u.ch && this.ancres.chapitres.indexOf(u.ch) < 0) this.ancres.chapitres.push(u.ch);
    return this.sources.length;
  };

  Feuille.prototype.cite = function (u) {
    var n = this.src(u);
    return n ? ' <button class="ia-cit" data-n="' + n + '">' + n + '</button>' : '';
  };

  Feuille.prototype.push = function (h) { this.html.push(h); return this; };

  Feuille.prototype.titre = function (t, st) {
    this.push('<div class="ia-h"><h3>' + esc(t) + '</h3>' +
      (st ? '<p class="ia-st">' + esc(st) + '</p>' : '') + '</div>');
    return this;
  };

  Feuille.prototype.section = function (t) {
    this.push('<h4 class="ia-s">' + esc(t) + '</h4>'); return this;
  };

  Feuille.prototype.para = function (t, u) {
    if (!t) return this;
    this.push('<p>' + esc(t) + (u ? this.cite(u) : '') + '</p>'); return this;
  };

  Feuille.prototype.note = function (t) {
    this.push('<p class="ia-note">' + t + '</p>'); return this;
  };

  Feuille.prototype.suite = function (q) {
    if (q && this.suites.indexOf(q) < 0 && this.suites.length < 4) this.suites.push(q);
    return this;
  };

  /* ---------------------------------------------------------- renvois */

  function libFam(f) { return (NOYAU.FAM[f] && NOYAU.FAM[f].lib) || 'Passage'; }

  /* Familles mises à zéro pour ne garder que les visualisations. */
  var SEULES_VZ = (function () {
    var o = {}, gardees = { vznoeud: 1.4, vzmec: 1.5, vzlien: 1.5, vztheme: 1.9, vzlect: 1.1 };
    for (var k in NOYAU.FAM) o[k] = gardees[k] || 0;
    return o;
  })();

  function boutonRenvoi(u, feuille) {
    if (!u || !u.renvoi) return '';
    var ou = u.ch ? NOYAU.libCh(u.ch) : libFam(u.fam);
    return '<button class="ia-ren" data-ren="' + esc(JSON.stringify(u.renvoi)) + '">' +
      '↗ ' + esc(ou) + ' — ' + esc(couper(u.titre, 54)) + '</button>';
  }

  /* --------------------------------------------- sélection des sources */

  function premier(res, fams, min) {
    for (var i = 0; i < res.length; i++) {
      if (fams.indexOf(res[i].u.fam) >= 0 && (!min || res[i].s >= min)) return res[i].u;
    }
    return null;
  }

  function tous(res, fams, n) {
    var o = [];
    for (var i = 0; i < res.length && o.length < (n || 99); i++) {
      if (fams.indexOf(res[i].u.fam) >= 0) o.push(res[i].u);
    }
    return o;
  }

  function chapitresDe(res, n) {
    var c = Object.create(null);
    for (var i = 0; i < res.length; i++) {
      var u = res[i].u;
      if (!u.ch) continue;
      c[u.ch] = (c[u.ch] || 0) + res[i].s;
    }
    return Object.keys(c).sort(function (a, b) { return c[b] - c[a]; }).slice(0, n || 3);
  }

  /* ================================================ 1. la définition */

  function definition(an, res, f) {
    var terme = an.entites.length ? an.entites[0].lib : (an.brut || '').replace(/[?!.]+$/, '');
    var d = premier(res, ['def']) || premier(res, ['notion']) || premier(res, ['fiche']);
    if (!d) return null;

    f.titre(d.titre || terme, 'Définition' + (d.ch ? ' · ' + NOYAU.libCh(d.ch) : ''));
    f.para(d.texte, d);

    // une reformulation, quand les cours en proposent une autre formulation
    var autre = null, i;
    for (i = 0; i < res.length; i++) {
      var u = res[i].u;
      if (u === d) continue;
      if ((u.fam === 'fiche' || u.fam === 'notion') && nz(u.titre).indexOf(nz(d.titre)) >= 0) { autre = u; break; }
      if (u.fam === 'fiche' && res[i].s > 18 && nz(u.texte).indexOf(nz(d.titre).split(' ')[0]) >= 0) { autre = autre || u; }
    }
    if (autre && nz(autre.texte) !== nz(d.texte)) {
      f.section('Dit autrement');
      f.para(couper(autre.texte, 420), autre);
    }

    // où la notion travaille dans les cours
    var ou = [];
    if (d.ou && d.ou.length) {
      var vus = {};
      for (i = 0; i < d.ou.length && ou.length < 5; i++) {
        var k = String(d.ou[i][0]);
        if (vus[k]) continue;
        vus[k] = 1;
        ou.push({ ch: k, b: d.ou[i][1] });
      }
    }
    if (ou.length > 1) {
      f.section('Où cette notion travaille');
      f.push('<p>Le terme ne sert pas qu’ici : les cours le remettent en jeu dans ' +
        ou.length + ' chapitres, et c’est souvent là que se trouve l’argument d’une copie.</p>');
      var l = ou.map(function (o) {
        return '<button class="ia-ren" data-ren="' + esc(JSON.stringify(['ch', o.ch, o.b])) +
          '">↗ ' + esc(NOYAU.libCh(o.ch)) + '</button>';
      });
      f.push('<div class="ia-rens">' + l.join('') + '</div>');
    }

    // le mécanisme attaché à la notion, s'il en existe un
    var mec = premier(res, ['vzmec', 'vzlien'], 12);
    if (mec) {
      f.section('Ce que la notion met en marche');
      f.para(couper(mec.texte, 460), mec);
      f.suite('Explique-moi le mécanisme en détail');
    }

    // notions voisines, sans affirmer de distinction que les cours ne font pas
    var voisines = [];
    for (i = 0; i < res.length && voisines.length < 5; i++) {
      var v = res[i].u;
      if (v === d || v.fam !== 'def') continue;
      if (nz(v.titre) === nz(d.titre)) continue;
      voisines.push(v);
    }
    if (voisines.length) {
      f.section('Notions voisines');
      f.push('<div class="ia-rens">' + voisines.map(function (v) {
        return boutonRenvoi(v, f);
      }).join('') + '</div>');
    }

    f.suite('Donne-moi un exemple tiré des cours');
    f.suite('Quels auteurs mobiliser sur cette notion ?');
    f.ancres.notions.push(d.titre);
    return f;
  }

  /* ================================================= 2. le mécanisme */
  /* Le cœur du travail. On cherche d'abord une chaîne déjà construite dans
     les visualisations : ses étapes sont explicitées et ses flèches portent
     le motif du passage d'une étape à l'autre. À défaut, on reconstitue une
     progression à partir du cours, dans l'ordre des blocs.                 */

  function trouverChaine(an, res) {
    var vz = NOYAU.vz(), i, j;
    /* Point d'entrée : le nœud dont le mécanisme répond, ou bien la flèche
       elle-même quand la question porte sur un passage — « comment X se
       retourne-t-il en Y » désigne une flèche, pas un nœud.                */
    /* On choisit d'abord la visualisation, ensuite le nœud. Une question
       posée sur un sujet accroche plusieurs nœuds de la visualisation qui le
       traite vraiment, alors qu'elle n'en accroche qu'un, au passage, dans
       celles qui n'en parlent qu'en voisin. Ce choix se fait sur une
       recherche réservée aux visualisations : dans le classement général,
       les paragraphes du cours, bien plus nombreux, noieraient le signal.  */
    var vzRes = NOYAU.chercher(an.requeteVz || an.brut || '', { max: 30, familles: SEULES_VZ, parSource: 8 });
    var agr = Object.create(null);
    for (i = 0; i < vzRes.length; i++) {
      var w = vzRes[i].u;
      if (!w.vz) continue;
      var a = agr[w.vz] || (agr[w.vz] = { s: 0, n: {}, theme: 0 });
      a.s += vzRes[i].s;
      // une flèche désigne deux nœuds : les compter tous les deux, sans quoi
      // une visualisation touchée par ses seuls liens paraît hors sujet
      if (w.noeud) a.n[w.noeud] = 1;
      if (w.de) a.n[w.de] = 1;
      if (w.vers) a.n[w.vers] = 1;
      if (w.fam === 'vztheme') a.theme = vzRes[i].s;
    }
    var cleVz = '', meilleurAgr = 0;
    for (var kv in agr) {
      var sv = agr[kv].s * (1 + 0.22 * Math.min(4, Object.keys(agr[kv].n).length - 1)) +
        agr[kv].theme * 2;
      if (sv > meilleurAgr) { meilleurAgr = sv; cleVz = kv; }
    }
    if (!cleVz) return null;

    var meilleur = null, score = 0, parLien = null;
    var pool = vzRes.concat(res);
    for (i = 0; i < pool.length; i++) {
      var u = pool[i].u;
      if (u.vz !== cleVz) continue;
      if (u.fam !== 'vzmec' && u.fam !== 'vznoeud' && u.fam !== 'vzlien') continue;
      var s = pool[i].s * (u.fam === 'vzmec' ? 1.1 : (u.fam === 'vzlien' ? 1.05 : 1));
      if (s > score) { score = s; meilleur = u; parLien = (u.fam === 'vzlien') ? u : null; }
    }
    if (!meilleur) return null;
    score = Math.max(score, meilleurAgr / 6);
    var v = null;
    for (i = 0; i < vz.length; i++) if (vz[i].cle === meilleur.vz) { v = vz[i]; break; }
    if (!v) return null;
    // une flèche renvoie au nœud d'arrivée : c'est lui que la question vise
    var idNoeud = parLien ? parLien.vers : meilleur.noeud;
    var nd = v.__index && v.__index[idNoeud];
    if (!nd && parLien) nd = v.__index[parLien.de];
    if (!nd) return null;

    // 2. les flèches qui entrent dans ce nœud et celles qui en sortent :
    //    elles disent d'où vient le mécanisme et où il mène
    var entrants = [], sortants = [];
    for (j = 0; j < (v.liens || []).length; j++) {
      var l = v.liens[j];
      if (!l.expl) continue;
      if (l.vers === nd.id) entrants.push(l);
      if (l.de === nd.id) sortants.push(l);
    }
    return { v: v, nd: nd, entrants: entrants, sortants: sortants, score: score };
  }

  /* Chemin entre deux nœuds d'une même visualisation : c'est ce qui permet
     de répondre « comment X mène-t-il à Y » en suivant les flèches plutôt
     qu'en juxtaposant deux extraits.                                       */
  function chemin(v, depart, arrivee) {
    var adj = Object.create(null);
    (v.liens || []).forEach(function (l, i) {
      (adj[l.de] = adj[l.de] || []).push({ vers: l.vers, i: i });
    });
    var file = [[depart]], vus = Object.create(null);
    vus[depart] = 1;
    while (file.length) {
      var ch = file.shift(), dernier = ch[ch.length - 1];
      if (dernier === arrivee) return ch;
      if (ch.length > 5) continue;
      var vo = adj[dernier] || [];
      for (var i = 0; i < vo.length; i++) {
        if (vus[vo[i].vers]) continue;
        vus[vo[i].vers] = 1;
        file.push(ch.concat([vo[i].vers]));
      }
    }
    return null;
  }

  function etapesDuCours(an, res, chs) {
    // reconstitution à partir du cours : on prend les passages du chapitre
    // dominant et on les remet dans l'ordre de lecture
    var ch = chs[0];
    if (!ch) return [];
    var liste = [];
    for (var i = 0; i < res.length; i++) {
      var u = res[i].u;
      if (u.ch !== ch) continue;
      if (u.fam !== 'cours' && u.fam !== 'sect') continue;
      liste.push(u);
    }
    liste.sort(function (a, b) { return (a.bloc || 0) - (b.bloc || 0); });
    return liste.slice(0, 6);
  }

  /* Scénarios comparés : quand la question oppose deux situations et qu'une
     visualisation les tient côte à côte, c'est cette mise en parallèle qu'il
     faut rendre, pas l'un des deux cas pris isolément. Les flèches issues du
     nœud commun disent pourquoi le même choc ne donne pas le même résultat. */

  function scenarios(an, res, f) {
    var vz = NOYAU.vz(), i, j;
    // même principe que pour la chaîne : le choix de la visualisation se
    // fait sur un classement qui ne contient qu'elles
    var vzRes = NOYAU.chercher(an.requeteVz || an.brut || '', { max: 30, familles: SEULES_VZ, parSource: 8 });
    var parVz = Object.create(null);
    for (i = 0; i < vzRes.length; i++) {
      var u = vzRes[i].u;
      if (!u.vz) continue;
      var g = parVz[u.vz] || (parVz[u.vz] = { noeuds: {}, s: 0, theme: 0 });
      if (u.noeud && !g.noeuds[u.noeud]) g.noeuds[u.noeud] = vzRes[i].s;
      if (u.de && !g.noeuds[u.de]) g.noeuds[u.de] = vzRes[i].s * 0.8;
      if (u.vers && !g.noeuds[u.vers]) g.noeuds[u.vers] = vzRes[i].s * 0.9;
      if (u.fam === 'vztheme') g.theme = vzRes[i].s;
      g.s += vzRes[i].s;
    }
    var cle = '', best = 0;
    for (var k in parVz) {
      // une visualisation dont le thème lui-même répond à la question passe
      // devant une autre dont un seul nœud a été accroché au passage
      var sc = parVz[k].s + parVz[k].theme * 2;
      if (sc > best) { best = sc; cle = k; }
    }
    if (!cle) return null;
    var v = null;
    for (i = 0; i < vz.length; i++) if (vz[i].cle === cle) { v = vz[i]; break; }
    if (!v) return null;
    /* Seules certaines visualisations tiennent des cas côte à côte. Une
       boucle de rétroaction ou un schéma de flux se lit dans l'ordre : la
       mettre en colonnes la rendrait fausse.                               */
    if (['duel', 'strates', 'arbre'].indexOf(v.type) < 0) return null;

    var ids = Object.keys(parVz[cle].noeuds).sort(function (a, b) {
      return parVz[cle].noeuds[b] - parVz[cle].noeuds[a];
    });
    var noeuds = ids.map(function (id) { return v.__index[id]; })
      .filter(function (x) { return x && x.role !== 'coeur'; });

    /* Un seul cas accroché alors que la question en oppose deux : ses frères
       dans la même bande sont les autres réponses au même choc, et c'est
       justement ce que la question demande de mettre en regard.            */
    if (noeuds.length < 2 && noeuds.length) {
      var ref = noeuds[0], freres = [];
      for (i = 0; i < (v.noeuds || []).length; i++) {
        var x = v.noeuds[i];
        if (x.id === ref.id || x.role === 'coeur') continue;
        if (x.grp === ref.grp && (x.par || null) === (ref.par || null)) freres.push(x);
      }
      if (freres.length) noeuds = [ref].concat(freres.slice(0, 3));
    }
    /* Toujours rien : on prend la bande la plus fournie, celle qui déploie
       les cas — « Quatre configurations », « Les raisons d'intervenir ».   */
    var bande = '';
    if (noeuds.length < 2) {
      var groupes = Object.create(null);
      for (i = 0; i < (v.noeuds || []).length; i++) {
        var y = v.noeuds[i];
        if (y.role === 'coeur') continue;
        (groupes[y.grp] = groupes[y.grp] || []).push(y);
      }
      var meilleurG = null, tailleG = 1;
      for (var gk in groupes) if (groupes[gk].length > tailleG) { tailleG = groupes[gk].length; meilleurG = gk; }
      if (meilleurG) {
        noeuds = groupes[meilleurG];
        (v.bandes || []).forEach(function (bb) { if (String(bb[0]) === String(meilleurG)) bande = bb[1]; });
      }
    }
    if (noeuds.length < 2) return null;
    noeuds = noeuds.slice(0, 4);
    ids = noeuds.map(function (x) { return x.id; });
    // on garde l'ordre de la visualisation, pas celui du score : c'est
    // l'ordre dans lequel le cours présente les cas
    var rang = {};
    (v.noeuds || []).forEach(function (x, idx) { rang[x.id] = idx; });
    noeuds.sort(function (a, b) { return rang[a.id] - rang[b.id]; });

    f.titre((an.brut || '').replace(/\s*\?\s*$/, '') || v.titre,
      'Scénarios comparés · ' + v.titre);
    if (v.resume) f.para(couper(v.resume, 560));

    // le point de départ commun
    var coeur = null;
    for (i = 0; i < (v.noeuds || []).length; i++) if (v.noeuds[i].role === 'coeur') { coeur = v.noeuds[i]; break; }
    if (coeur) {
      f.section('Le point de départ, commun aux deux cas');
      f.push('<p><strong>' + esc(coeur.t) + '</strong> — ' + esc(coeur.r || couper(coeur.defi, 420)) + '</p>');
    }

    // les cas, côte à côte
    f.section(bande ? bande : 'Ce que devient ce point de départ selon le cas');
    for (i = 0; i < noeuds.length; i++) {
      var nd = noeuds[i];
      var uNd = NOYAU.uniteNoeud(v.cle, nd.id);
      var h = '<div class="ia-cas"><p class="ia-cast">' + esc(nd.t) + (uNd ? f.cite(uNd) : '') + '</p>';
      if (nd.r) h += '<p>' + esc(nd.r) + '</p>';
      var mec = (nd.mec || []).slice(0, 3);
      if (mec.length) {
        h += '<ul>' + mec.map(function (m) {
          return '<li><strong>' + esc(m.t) + '</strong> — ' + esc(couper(m.e, 330)) + '</li>';
        }).join('') + '</ul>';
      }
      h += '</div>';
      f.push(h);
      f.etape(nd.t, (nd.r || '') + ' ' + mec.map(function (m) { return m.t + ' : ' + m.e; }).join(' '));
      f.ancres.notions.push(nd.t);
    }

    // pourquoi les cas divergent : les flèches qui viennent du nœud commun
    var depuisCoeur = [];
    for (j = 0; j < (v.liens || []).length; j++) {
      var l = v.liens[j];
      if (!l.expl) continue;
      if (ids.indexOf(l.vers) >= 0 && (!coeur || l.de === coeur.id || ids.indexOf(l.de) < 0)) depuisCoeur.push(l);
    }
    if (depuisCoeur.length) {
      f.section('Pourquoi le résultat diffère');
      for (j = 0; j < Math.min(4, depuisCoeur.length); j++) {
        var lc = depuisCoeur[j], dst = v.__index[lc.vers];
        f.push('<p>→ <strong>' + esc(dst ? dst.t : lc.vers) + '</strong>' +
          (lc.lab ? ' <em>(' + esc(lc.lab) + ')</em>' : '') +
          '<br><span class="ia-pq">Pourquoi : ' + esc(lc.expl) + '</span></p>');
      }
    }

    // les flèches entre les cas eux-mêmes : la symétrie, l'arbitrage
    var entreCas = [];
    for (j = 0; j < (v.liens || []).length; j++) {
      var le = v.liens[j];
      if (le.expl && ids.indexOf(le.de) >= 0 && ids.indexOf(le.vers) >= 0) entreCas.push(le);
    }
    if (entreCas.length) {
      f.section('Ce qui relie les cas entre eux');
      for (j = 0; j < Math.min(3, entreCas.length); j++) {
        var lb = entreCas[j];
        f.push('<p>' + esc((v.__index[lb.de] || {}).t || lb.de) + ' → ' +
          esc((v.__index[lb.vers] || {}).t || lb.vers) +
          '<br><span class="ia-pq">' + esc(lb.expl) + '</span></p>');
      }
    }

    // la clé de lecture que la visualisation donne elle-même
    if ((v.lecture || []).length) {
      f.section('La chose à retenir');
      var lec = v.lecture[1] || v.lecture[0];
      f.push('<p><strong>' + esc(lec[0]) + '</strong> — ' + esc(lec[1]) + '</p>');
    }

    var dansCours = tous(res, ['cours', 'sect', 'def', 'dossier', 'fiche'], 3);
    if (dansCours.length) {
      f.section('Dans le cours');
      f.push('<ul>' + dansCours.map(function (u2) {
        return '<li><strong>' + esc(u2.titre) + '</strong> — ' + esc(corps(u2, 300)) + f.cite(u2) + '</li>';
      }).join('') + '</ul>');
    }

    f.push('<div class="ia-rens"><button class="ia-ren" data-ren="' +
      esc(JSON.stringify(['vz', v.cle])) + '">↗ Ouvrir la visualisation</button>' +
      (v.chapitres || []).slice(0, 3).map(function (c) {
        return '<button class="ia-ren" data-ren="' + esc(JSON.stringify(['fc', String(c.k)])) +
          '">↗ ' + esc(c.lib || NOYAU.libCh(String(c.k))) + '</button>';
      }).join('') + '</div>');

    f.ancres.vz = v.cle;
    (v.chapitres || []).slice(0, 3).forEach(function (c) {
      if (f.ancres.chapitres.indexOf(String(c.k)) < 0) f.ancres.chapitres.push(String(c.k));
    });
    f.suite('Reprends le premier cas');
    f.suite('Quel plan de dissertation là-dessus ?');
    return f;
  }

  function mecanisme(an, res, f) {
    // deux situations mises face à face dans une même visualisation : la
    // comparaison vaut mieux que le détail d'un seul cas
    if ((an.cotes && an.cotes.length === 2) ||
        (an.intentions && an.intentions.comparaison >= 2) ||
        /\b(pas le meme|meme effet|selon que|selon le regime|quatre cas|deux cas|configurations?|dans les deux cas)\b/.test(an.nz || '')) {
      var sc = scenarios(an, res, f);
      if (sc) return sc;
    }

    var ch = trouverChaine(an, res);
    var titre = (an.brut || '').replace(/\s*\?\s*$/, '');

    if (ch && ch.score > 10) {
      var v = ch.v, nd = ch.nd;
      f.titre(nd.t, 'Mécanisme · ' + v.titre + (nd.lk && nd.lk.ch && nd.lk.ch[0] ? ' · ' + nd.lk.ch[0].lib : ''));

      var uNoeud = null;
      for (var z = 0; z < res.length; z++) if (res[z].u.fam === 'vznoeud' && res[z].u.noeud === nd.id) { uNoeud = res[z].u; break; }
      if (!uNoeud) uNoeud = { i: null, renvoi: ['vz', v.cle], titre: nd.t, ch: '', fam: 'vznoeud', texte: nd.defi || nd.r || '' };

      if (nd.r) f.para(nd.r, uNoeud);

      // ce qui amène le mécanisme
      if (ch.entrants.length) {
        f.section('Ce qui déclenche');
        for (var a = 0; a < Math.min(2, ch.entrants.length); a++) {
          var le = ch.entrants[a], src = v.__index[le.de];
          f.push('<p><strong>' + esc(src ? src.t : le.de) + '</strong> → ' +
            esc(nd.t) + '<br><span class="ia-pq">Pourquoi : ' + esc(le.expl) + '</span></p>');
        }
      }

      // le déroulé, étape par étape
      var mec = nd.mec || [];
      if (mec.length) {
        f.section('Le déroulé, étape par étape');
        var li = [];
        for (var b = 0; b < mec.length; b++) {
          li.push('<li><strong>' + esc(mec[b].t) + '</strong><br>' + esc(mec[b].e) + '</li>');
          f.etape(mec[b].t, mec[b].e);
        }
        f.push('<ol class="ia-etapes">' + li.join('') + '</ol>');
        f.push('<p class="ia-note">Les étapes s’enchaînent : chacune crée la situation que la suivante exploite. ' +
          'Dis-moi « reprends l’étape 2 » si l’une d’elles reste obscure.</p>');
      } else if (nd.defi) {
        f.section('Le détail');
        f.para(nd.defi, uNoeud);
      }

      // où cela mène
      if (ch.sortants.length) {
        f.section('Ce que cela entraîne ensuite');
        for (var c = 0; c < Math.min(3, ch.sortants.length); c++) {
          var ls = ch.sortants[c], dst = v.__index[ls.vers];
          var rel = ls.t ? ' <em>(' + esc(ls.t) + ')</em>' : '';
          f.push('<p>' + esc(nd.t) + ' → <strong>' + esc(dst ? dst.t : ls.vers) + '</strong>' + rel +
            '<br><span class="ia-pq">Pourquoi : ' + esc(ls.expl) + '</span></p>');
        }
      }

      // ce qui peut l'enrayer
      var freins = (nd.opp || []).concat([]);
      if (freins.length) {
        f.section('Ce qui peut l’enrayer');
        f.push('<ul>' + freins.slice(0, 3).map(function (o) {
          return '<li>' + esc(typeof o === 'string' ? o : (o.t ? o.t + ' — ' + (o.e || '') : JSON.stringify(o))) + '</li>';
        }).join('') + '</ul>');
      }

      // de quoi l'ancrer dans une copie
      if ((nd.faits || []).length) {
        f.section('À citer');
        f.push('<ul>' + nd.faits.slice(0, 3).map(function (x) {
          return '<li>' + esc(x.f) + (x.p ? ' <span class="ia-pq">' + esc(x.p) + '</span>' : '') + '</li>';
        }).join('') + '</ul>');
      }
      if ((nd.aut || []).length) {
        f.section('Auteurs mobilisables');
        f.push('<ul>' + nd.aut.slice(0, 4).map(function (x) {
          return '<li>' + esc(typeof x === 'string' ? x : (x.n || '') + (x.e ? ' — ' + x.e : '')) + '</li>';
        }).join('') + '</ul>');
      }

      // le mécanisme vient d'une visualisation : il faut dire d'où elle le
      // tient, sans quoi la réponse flotte au-dessus des chapitres
      var passages = tous(res, ['cours', 'sect', 'fiche', 'def', 'dossier'], 3);
      if (passages.length) {
        f.section('Dans le cours');
        f.push('<ul>' + passages.map(function (u) {
          return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 300)) + f.cite(u) + '</li>';
        }).join('') + '</ul>');
      }
      var liens = [];
      if (nd.lk && nd.lk.ch) {
        liens = nd.lk.ch.slice(0, 3).map(function (c) {
          return '<button class="ia-ren" data-ren="' + esc(JSON.stringify(['ch', String(c.k), c.n || 0])) +
            '">↗ ' + esc(c.lib || NOYAU.libCh(String(c.k))) + '</button>';
        });
      }
      liens.push('<button class="ia-ren" data-ren="' + esc(JSON.stringify(['vz', v.cle])) +
        '">↗ Ouvrir la visualisation</button>');
      f.push('<div class="ia-rens">' + liens.join('') + '</div>');

      f.ancres.vz = v.cle; f.ancres.noeud = nd.id;
      f.ancres.notions.push(nd.t);
      if (nd.lk && nd.lk.ch) nd.lk.ch.slice(0, 3).forEach(function (c) {
        if (f.ancres.chapitres.indexOf(String(c.k)) < 0) f.ancres.chapitres.push(String(c.k));
      });
      f.suite('Reprends l’étape 1');
      f.suite('Quels auteurs mobiliser là-dessus ?');
      f.suite('Donne-moi un exercice sur ce mécanisme');
      return f;
    }

    // pas de chaîne toute faite : on en reconstruit une depuis le cours
    var chs = chapitresDe(res, 2);
    var etapes = etapesDuCours(an, res, chs);
    f.titre(titre || 'Le mécanisme', 'Reconstitué depuis le cours' + (chs[0] ? ' · ' + NOYAU.libCh(chs[0]) : ''));

    var tete = premier(res, ['fiche', 'def', 'notion', 'dossier', 'vzlien']);
    if (tete) {
      f.section('En une phrase');
      f.para(couper(tete.texte, 430), tete);
      f.ancres.notions.push(tete.titre);
    }

    if (etapes.length >= 2) {
      f.section('Le déroulé dans le cours');
      f.push('<p>Les passages ci-dessous se suivent dans le chapitre : ils forment l’enchaînement dans l’ordre où le cours le construit.</p>');
      var items = etapes.map(function (u) {
        f.etape(u.titre, couper(u.texte, 400));
        return '<li><strong>' + esc(u.titre) + '</strong><br>' + esc(corps(u, 400)) + f.cite(u) + '</li>';
      });
      f.push('<ol class="ia-etapes">' + items.join('') + '</ol>');
    } else {
      var app = tous(res, ['vzmec', 'vzlien', 'dossier', 'fiche', 'cours'], 5);
      if (app.length) {
        f.section('Les éléments de réponse dans tes cours');
        f.push('<ul>' + app.map(function (u) {
          return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 360)) + f.cite(u) + '</li>';
        }).join('') + '</ul>');
      }
    }
    f.suite('Donne-moi un exemple');
    f.suite('Quelles sont les limites de ce raisonnement ?');
    return f;
  }

  /* ================================================ 3. la comparaison */

  function comparaison(an, res, f) {
    // les deux côtés peuvent venir du catalogue d'intitulés, ou simplement
    // de la tournure « entre X et Y » quand les cours ne les isolent pas
    var a = an.entites[0], b = an.entites[1];
    if ((!a || !b) && an.cotes && an.cotes.length === 2) {
      a = a || { lib: an.cotes[0] };
      b = { lib: an.cotes[1] };
      if (nz(a.lib) === nz(b.lib)) b = null;
    }
    if (!a || !b) return mecanisme(an, res, f);

    // une visualisation qui tient les deux cas côte à côte dit mieux la
    // comparaison qu'un tableau reconstruit
    var sc = scenarios(an, res, f);
    if (sc) return sc;

    f.titre(a.lib + ' / ' + b.lib, 'Comparaison');

    function dossierDe(e) {
      var r = NOYAU.chercher(e.lib, { max: 14, expression: e.lib });
      return {
        def: premier(r, ['def']) || premier(r, ['notion']),
        fic: premier(r, ['fiche']),
        mec: premier(r, ['vzmec', 'vzlien']),
        dos: premier(r, ['dossier']),
        res: r
      };
    }
    var A = dossierDe(a), B = dossierDe(b);

    // le tableau ne compare que des lignes réellement documentées des deux
    // côtés : une colonne vide ferait croire à une différence qui n'est pas
    // dans les cours
    var lignes = [];
    if (A.def && B.def) lignes.push(['Définition', couper(A.def.texte, 300), couper(B.def.texte, 300), A.def, B.def]);
    if (A.mec && B.mec) lignes.push(['Mécanisme en jeu', couper(A.mec.texte, 300), couper(B.mec.texte, 300), A.mec, B.mec]);
    if (A.fic && B.fic) lignes.push(['Ce qu’il faut retenir', couper(A.fic.texte, 260), couper(B.fic.texte, 260), A.fic, B.fic]);

    if (lignes.length) {
      f.push('<div class="ia-tab"><table><thead><tr><th></th><th>' + esc(a.lib) +
        '</th><th>' + esc(b.lib) + '</th></tr></thead><tbody>' +
        lignes.map(function (l) {
          return '<tr><th>' + esc(l[0]) + '</th><td>' + esc(l[1]) + f.cite(l[3]) +
            '</td><td>' + esc(l[2]) + f.cite(l[4]) + '</td></tr>';
        }).join('') + '</tbody></table></div>');
    }

    // ce qui les relie ou les oppose, quand une visualisation le dit
    var pont = null;
    for (var i = 0; i < res.length; i++) {
      var u = res[i].u;
      if (u.fam !== 'vzlien') continue;
      var t = nz(u.titre);
      if (t.indexOf(nz(a.lib)) >= 0 || t.indexOf(nz(b.lib)) >= 0) { pont = u; break; }
    }
    if (pont) {
      f.section('Ce qui relie les deux');
      f.push('<p><strong>' + esc(pont.titre) + '</strong><br><span class="ia-pq">Pourquoi : ' +
        esc(pont.texte) + '</span>' + f.cite(pont) + '</p>');
    }

    var dd = A.dos || B.dos;
    if (dd) {
      f.section('Le dossier qui traite l’opposition');
      f.para(couper(dd.texte, 420), dd);
      f.push('<div class="ia-rens">' + boutonRenvoi(dd, f) + '</div>');
    }

    if (!lignes.length) {
      f.note('Les cours ne mettent pas ces deux notions face à face dans un même passage : ' +
        'ce que je rapporte vient de deux endroits différents, à toi de construire la comparaison.');
      var e5 = tous(res, ['def', 'notion', 'fiche', 'cours', 'dossier'], 6);
      f.push('<ul>' + e5.map(function (u) {
        return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 320)) + f.cite(u) + '</li>';
      }).join('') + '</ul>');
    }

    f.suite('Quel plan de dissertation pour comparer les deux ?');
    f.suite('Donne-moi un exemple de chaque');
    f.ancres.notions.push(a.lib, b.lib);
    return f;
  }

  /* ===================================================== 4. l'auteur */

  function auteur(an, res, f) {
    var au = premier(res, ['auteur']);
    if (!au) return definition(an, res, f) || null;
    f.titre(au.titre, 'Auteur' + (au.ch ? ' · ' + NOYAU.libCh(au.ch) : ''));
    f.para(au.texte, au);

    var idees = [];
    for (var i = 0; i < res.length && idees.length < 4; i++) {
      var u = res[i].u;
      if (u.fam === 'atlas' && nz(u.auteur || '').indexOf(nz(au.titre).split(' ').pop()) >= 0) idees.push(u);
    }
    if (!idees.length) {
      var r2 = NOYAU.chercher(au.titre, { max: 20, expression: au.titre });
      idees = tous(r2, ['atlas'], 4);
    }
    if (idees.length) {
      f.section('Ses idées dans l’Atlas');
      f.push('<ul>' + idees.map(function (u) {
        return '<li><strong>' + esc(u.titre) + '</strong>' + f.cite(u) + '</li>';
      }).join('') + '</ul>');
      f.push('<div class="ia-rens">' + idees.slice(0, 3).map(function (u) { return boutonRenvoi(u, f); }).join('') + '</div>');
    }

    var mob = tous(res, ['vzmec', 'vzlien', 'dossier', 'fiche'], 3);
    if (mob.length) {
      f.section('Comment le mobiliser');
      f.push('<ul>' + mob.map(function (u) {
        return '<li>' + esc(corps(u, 330)) + f.cite(u) + '</li>';
      }).join('') + '</ul>');
    }
    f.suite('Quelles critiques lui sont adressées ?');
    f.suite('Dans quels sujets le citer ?');
    return f;
  }

  /* ================================================ 5. la dissertation */

  function similitude(a, b) {
    var A = nz(a).split(' '), B = nz(b).split(' '), n = 0;
    for (var i = 0; i < A.length; i++) if (A[i].length > 3 && B.indexOf(A[i]) >= 0) n++;
    return n / Math.max(1, Math.min(A.length, B.length));
  }

  function dissertation(an, res, f) {
    var sujets = NOYAU.sujets(), i;
    var titre = (an.brut || '').replace(/^.*?(aide|plan|dissert\w*)\s*(moi|sur|pour|de|du)?\s*:?\s*/i, '').trim() || an.brut;

    // un corrigé existe-t-il pour ce sujet, ou pour un sujet très proche ?
    var best = null, bs = 0;
    for (i = 0; i < sujets.length; i++) {
      var s = similitude(titre, sujets[i].title || '');
      if (s > bs) { bs = s; best = sujets[i]; }
    }

    if (best && bs >= 0.62) {
      f.titre(best.title, 'Sujet corrigé dans ÉcoSphère · ' + NOYAU.libCh(String(best.chapter)));
      f.note('Ce sujet figure déjà corrigé dans la section <strong>Sujets</strong>. Voici son ossature ; ' +
        'le corrigé complet s’ouvre d’un clic en bas de cette réponse.');
      if (best.problematique) { f.section('Problématique'); f.para(best.problematique); }
      if (best.mobiliser) { f.section('Ce qu’il faut mobiliser'); f.para(best.mobiliser); }
      if ((best.plan || []).length) {
        f.section('Plan détaillé');
        f.push('<div class="ia-plan">' + best.plan.map(function (l) {
          var niv = /^[IVX]+\./.test(l) ? 1 : (/^[A-Z]\./.test(l) ? 2 : 3);
          return '<p class="ia-p' + niv + '">' + esc(l) + '</p>';
        }).join('') + '</div>');
      }
      if (best.commentaire) { f.section('Ce que le sujet attend'); f.para(couper(best.commentaire, 700)); }
      f.push('<div class="ia-rens"><button class="ia-ren" data-ren="' +
        esc(JSON.stringify(['su', String(best.chapter)])) + '">↗ Ouvrir le corrigé complet</button></div>');
      f.suite('Rédige-moi l’analyse des termes');
      f.suite('Quels auteurs citer dans ce sujet ?');
      return f;
    }

    /* Pas de corrigé : on monte l'échafaudage que la méthode du programme
       demande, en remplissant chaque case avec ce que les cours contiennent.
       Ce n'est pas une dissertation rédigée, et la réponse le dit.          */
    f.titre(titre, 'Préparation de dissertation');
    f.note('Je ne rédige pas la dissertation : je monte l’échafaudage à partir de tes cours. ' +
      'Les définitions, arguments et références ci-dessous viennent tous d’un passage précis, ' +
      'cité et ouvrable.');

    // 1. les termes
    var termes = an.entites.slice(0, 3);
    if (!termes.length) {
      var dd = tous(res, ['def'], 3);
      termes = dd.map(function (u) { return { lib: u.titre }; });
    }
    if (termes.length) {
      f.section('1. Les termes à analyser');
      var li = [];
      for (i = 0; i < termes.length; i++) {
        var r = NOYAU.chercher(termes[i].lib, { max: 8, expression: termes[i].lib });
        var d = premier(r, ['def']) || premier(r, ['notion']);
        li.push('<li><strong>' + esc(termes[i].lib) + '</strong> — ' +
          (d ? esc(corps(d, 330)) + f.cite(d) : '<em>pas de définition isolée dans les cours</em>') + '</li>');
      }
      f.push('<ul>' + li.join('') + '</ul>');
      f.push('<p class="ia-note">Définir ne suffit pas : montre ce que chaque mot engage, ' +
        'et fais sortir de là ta problématique.</p>');
    }

    // 2. la tension
    var dos = premier(res, ['dossier']);
    var lien = premier(res, ['vzlien', 'vzmec']);
    if (dos || lien) {
      f.section('2. La tension du sujet');
      if (dos) f.para(couper(dos.texte, 520), dos);
      if (lien && lien !== dos) f.push('<p><span class="ia-pq">' + esc(corps(lien, 400)) + '</span>' + f.cite(lien) + '</p>');
    }

    // 3. les chapitres
    var chs = chapitresDe(res, 4);
    if (chs.length) {
      f.section('3. Les chapitres à mobiliser');
      f.push('<div class="ia-rens">' + chs.map(function (k) {
        return '<button class="ia-ren" data-ren="' + esc(JSON.stringify(['fc', k])) + '">↗ ' +
          esc(NOYAU.libCh(k)) + '</button>';
      }).join('') + '</div>');
    }

    // 4. les arguments disponibles
    var args = tous(res, ['vzmec', 'vznoeud', 'dossier', 'fiche', 'cours'], 6);
    if (args.length) {
      f.section('4. Des arguments disponibles');
      f.push('<ul>' + args.map(function (u) {
        return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 320)) + f.cite(u) + '</li>';
      }).join('') + '</ul>');
    }

    // 5. références
    var refs = tous(res, ['auteur', 'atlas'], 4), chiff = tous(res, ['chiffre', 'fait'], 4);
    if (refs.length || chiff.length) {
      f.section('5. Références et chiffres');
      if (refs.length) f.push('<ul>' + refs.map(function (u) {
        return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 240)) + f.cite(u) + '</li>';
      }).join('') + '</ul>');
      if (chiff.length) f.push('<ul>' + chiff.map(function (u) {
        return '<li>' + esc(couper(u.titre + ' — ' + u.texte, 240)) + f.cite(u) + '</li>';
      }).join('') + '</ul>');
    }

    // 6. ce que le correcteur attend
    var me = NOYAU.chercher('introduction accroche analyse des termes problematique annonce du plan', { max: 6, familles: { methode: 2 } });
    var mu = premier(me, ['methode']);
    if (mu) {
      f.section('6. Ce que le correcteur attend de l’introduction');
      f.para(couper(mu.texte, 520), mu);
      f.push('<div class="ia-rens"><button class="ia-ren" data-ren="' +
        esc(JSON.stringify(['me', 'intro'])) + '">↗ Méthode Dissertation</button></div>');
    }

    f.suite('Propose-moi un plan en deux parties');
    f.suite('Quels contre-arguments prévoir ?');
    return f;
  }

  /* ==================================================== 6. la méthode */

  function methode(an, res, f) {
    var tout = tous(res, ['methode'], 8);
    // les pièces rédigées avant les cases de la grille : une consigne de
    // relecture ne remplace pas un modèle
    var m = tout.filter(function (u) { return !u.grille; }).slice(0, 3);
    if (!m.length) m = tout.slice(0, 2);
    if (!m.length) return null;
    f.titre(m[0].titre, 'Méthode de la dissertation');
    for (var i = 0; i < m.length; i++) f.para(couper(m[i].texte, 900), m[i]);
    f.push('<div class="ia-rens"><button class="ia-ren" data-ren="' +
      esc(JSON.stringify(['me', m[0].methode || 'intro'])) + '">↗ Ouvrir la section Méthode</button></div>');
    f.suite('Montre-moi un exemple d’introduction rédigée');
    f.suite('Quels sont les critères de la grille ?');
    return f;
  }

  /* ================================================== 7. les exercices */

  function exercice(an, res, f) {
    var chs = an.chapitres.length ? an.chapitres : chapitresDe(res, 2);
    var sujet = an.entites.length ? an.entites[0].lib : (chs[0] ? NOYAU.libCh(chs[0]) : 'ton programme');

    // un chapitre nommé dans la question est une consigne, pas une
    // préférence : on n'interroge que sur lui
    var impose = an.chapitres.length ? an.chapitres : null;
    var qs = [], i, vus = {};
    for (i = 0; i < res.length && qs.length < 8; i++) {
      var u = res[i].u;
      if (u.fam !== 'quiz' && u.fam !== 'fiche') continue;
      if (impose && impose.indexOf(u.ch) < 0) continue;
      var c = nz(u.titre);
      if (vus[c]) continue;
      vus[c] = 1;
      qs.push(u);
    }
    /* Interroger sur un chapitre entier n'est pas une recherche : on puise
       directement dans sa banque, en étalant le tirage sur tout le chapitre
       plutôt qu'en prenant huit questions du même paragraphe.              */
    if (qs.length < 8 && chs.length) {
      var U = NOYAU.unites(), pool = [];
      for (i = 0; i < U.length; i++) {
        var v = U[i];
        if (v.fam !== 'quiz' && v.fam !== 'fiche') continue;
        if (chs.indexOf(v.ch) < 0) continue;
        if (vus[nz(v.titre)]) continue;
        pool.push(v);
      }
      var pas = Math.max(1, Math.floor(pool.length / Math.max(1, 8 - qs.length)));
      for (i = 0; i < pool.length && qs.length < 8; i += pas) {
        var c2 = nz(pool[i].titre);
        if (vus[c2]) continue;
        vus[c2] = 1; qs.push(pool[i]);
      }
    }
    if (!qs.length) return null;

    f.titre('Entraînement — ' + sujet, qs.length + ' questions tirées de tes cours');
    f.note('Réponds de tête, puis découvre la correction. Toutes les questions viennent ' +
      'de la banque de l’application : aucune n’est inventée.');

    var QZ = NOYAU.quiz();
    for (i = 0; i < qs.length; i++) {
      var q = qs[i], corps = '', rep = '';
      if (q.fam === 'quiz' && q.quiz != null && QZ[q.quiz]) {
        var z = QZ[q.quiz];
        if ((z.opts || []).length) {
          corps = '<ol class="ia-opts" type="A">' + z.opts.map(function (o) {
            return '<li>' + esc(o) + '</li>';
          }).join('') + '</ol>';
          var lettre = 'ABCDEFGH'[z.ans] || '?';
          rep = 'Réponse : <strong>' + lettre + '</strong>' +
            (z.opts[z.ans] ? ' — ' + esc(z.opts[z.ans]) : '') +
            (z.exp && !/^Bonne r/.test(z.exp) ? '<br>' + esc(z.exp) : '');
        } else {
          rep = esc(z.exp || '');
        }
      } else {
        rep = esc(q.texte || '');
      }
      f.push('<div class="ia-exo"><p class="ia-exq"><span>' + (i + 1) + '</span>' + esc(q.titre) + '</p>' +
        corps + '<button class="ia-rev" data-rev="exo' + i + '">Voir la réponse</button>' +
        '<div class="ia-rep" id="exo' + i + '" hidden>' + rep + f.cite(q) + '</div></div>');
    }
    if (chs[0]) {
      f.push('<div class="ia-rens"><button class="ia-ren" data-ren="' +
        esc(JSON.stringify(['fc', chs[0]])) + '">↗ Toutes les fiches du chapitre</button></div>');
    }
    f.suite('Donne-moi des questions plus difficiles');
    f.suite('Corrige-moi : pose-moi une question ouverte');
    return f;
  }

  /* =================================================== 8. la révision */

  function revision(an, res, f) {
    var chs = an.chapitres.length ? an.chapitres : chapitresDe(res, 1);
    var k = chs[0];
    if (!k) return null;

    var rr = NOYAU.chercher(NOYAU.libCh(k), { max: 60, chapitres: [k] });
    var resume = null, U = NOYAU.unites();
    for (var i = 0; i < U.length; i++) if (U[i].fam === 'resume' && U[i].ch === k) { resume = U[i]; break; }

    var nomCh = resume ? String(resume.titre).replace(/^R[ée]sum[ée]\s*[—–-]\s*/i, '') : '';
    f.titre(nomCh || NOYAU.libCh(k), 'Révision · ' + NOYAU.libCh(k));
    if (resume) { f.section('L’essentiel'); f.para(resume.texte, resume); }

    function lot(fam, n, titre, rendu) {
      var l = [];
      for (var j = 0; j < U.length && l.length < n; j++) if (U[j].fam === fam && U[j].ch === k) l.push(U[j]);
      if (!l.length) return;
      f.section(titre);
      f.push('<ul>' + l.map(rendu).join('') + '</ul>');
    }
    lot('def', 8, 'Les définitions à savoir', function (u) {
      return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 200)) + f.cite(u) + '</li>';
    });
    lot('chiffre', 6, 'Les chiffres', function (u) {
      return '<li>' + esc(u.titre) + ' — ' + esc(corps(u, 170)) + f.cite(u) + '</li>';
    });
    lot('auteur', 6, 'Les auteurs', function (u) {
      return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 150)) + f.cite(u) + '</li>';
    });
    lot('sujet', 5, 'Les sujets déjà corrigés', function (u) {
      return '<li>' + esc(u.titre) + '</li>';
    });

    f.push('<div class="ia-rens">' +
      '<button class="ia-ren" data-ren="' + esc(JSON.stringify(['ch', k, 0])) + '">↗ Ouvrir le chapitre</button>' +
      '<button class="ia-ren" data-ren="' + esc(JSON.stringify(['re', k])) + '">↗ Résumé complet</button>' +
      '<button class="ia-ren" data-ren="' + esc(JSON.stringify(['fc', k])) + '">↗ Fiches</button>' +
      '<button class="ia-ren" data-ren="' + esc(JSON.stringify(['su', k])) + '">↗ Sujets</button>' +
      '</div>');
    f.suite('Interroge-moi sur ce chapitre');
    f.suite('Quels sont les mécanismes clés du chapitre ?');
    return f;
  }

  /* ===================================================== 9. le chiffre */

  function chiffre(an, res, f) {
    var c = tous(res, ['chiffre', 'fait'], 6);
    if (!c.length) return null;
    f.titre(an.entites.length ? an.entites[0].lib : 'Les chiffres', 'Repères chiffrés des cours');
    f.push('<ul>' + c.map(function (u) {
      return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 300)) + f.cite(u) + '</li>';
    }).join('') + '</ul>');
    f.note('Ces chiffres sont ceux de tes cours, avec leur date. Je n’en ajoute aucun : ' +
      'un chiffre inventé coûte plus cher en copie qu’un chiffre absent.');
    f.push('<div class="ia-rens"><button class="ia-ren" data-ren="' +
      esc(JSON.stringify(['ci', (c[0].renvoi && c[0].renvoi[1]) || ''])) + '">↗ Section Chiffres</button></div>');
    return f;
  }

  /* ==================================================== 10. l'exemple */

  function exemple(an, res, f) {
    var ex = tous(res, ['fait', 'chiffre', 'atlas', 'fiche'], 6);
    if (!ex.length) return null;
    f.titre('Exemples — ' + (an.entites.length ? an.entites[0].lib : 'ta question'), 'Tirés des cours');
    f.push('<ul>' + ex.map(function (u) {
      return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 320)) + f.cite(u) + '</li>';
    }).join('') + '</ul>');
    f.suite('Comment l’utiliser dans une copie ?');
    return f;
  }

  /* ================================================= 11. la relance */
  /* Une relance ne se cherche pas toute seule : elle se résout contre la
     réponse précédente. Trois cas — un numéro d'étape, un bout de phrase
     désigné, ou rien de précis, et il faut alors approfondir le même point. */

  function suivi(an, res, f, etat) {
    var prec = etat && etat.dernier;
    // une réponse qui n'a rien trouvé ne fournit aucun point d'appui :
    // relancer dessus ne ferait qu'empiler du vide
    if (!prec || prec.sterile) return null;

    /* Une relance désigne d'abord un endroit de la réponse précédente. On
       cherche donc l'étape visée avant d'aller chercher ailleurs : « le
       passage sur les capitaux » veut dire « celle de tes étapes qui parle
       des capitaux », pas « tout ce que les cours disent des capitaux ».    */
    var etapes = (prec.ancres && prec.ancres.etapes) || [];
    if (!an.etape && an.cible && etapes.length) {
      var ms = NOYAU.mots(an.cible), meilleurE = 0, bsE = 0;
      for (var q = 0; q < etapes.length; q++) {
        var txt = etapes[q] + ' ' + (prec.etapesTexte && prec.etapesTexte[q] ? prec.etapesTexte[q] : '');
        var sac = Object.create(null);
        NOYAU.mots(txt).forEach(function (w) { sac[w] = 1; });
        var n2 = 0;
        for (var w2 = 0; w2 < ms.length; w2++) if (sac[ms[w2]]) n2++;
        if (n2 > bsE) { bsE = n2; meilleurE = q + 1; }
      }
      if (bsE > 0) an.etape = meilleurE;
    }

    // 1. une étape nommée par son numéro, ou retrouvée par son sujet
    if (an.etape && etapes.length) {
      var n = an.etape > 0 ? an.etape : etapes.length;
      var et = etapes[n - 1];
      if (et) {
        var r = NOYAU.chercher(et + ' ' + (prec.ancres.notions || []).join(' '), {
          max: 14, chapitres: prec.ancres.chapitres, parSource: 2
        });
        f.titre('Étape ' + n + ' — ' + et, 'Reprise détaillée');
        f.note(an.cible
          ? 'Tu me parles de « ' + esc(an.cible) + ' » : c’est l’étape ' + n +
            ' de ma réponse précédente. Je ne reprends que celle-là.'
          : 'Je reprends uniquement cette étape de ma réponse précédente.');
        var dit = etapeTexte(prec, n - 1);
        if (dit) { f.section('Ce que j’ai dit'); f.para(dit); }
        var plus = tous(r, ['vzmec', 'vzlien', 'cours', 'fiche', 'def', 'dossier'], 4);
        if (plus.length) {
          f.section('Ce que le cours ajoute');
          f.push('<ul>' + plus.map(function (u) {
            return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 380)) + f.cite(u) + '</li>';
          }).join('') + '</ul>');
        }
        f.ancres.chapitres = (prec.ancres.chapitres || []).slice();
        f.ancres.etapes = prec.ancres.etapes.slice();
        f.suite('Et l’étape suivante ?');
        return f;
      }
    }

    // 2. un point désigné par son sujet
    var cible = an.cible || (an.entites.length ? an.entites[0].lib : '');
    if (cible) {
      var r2 = NOYAU.chercher(cible + ' ' + (prec.ancres.notions || []).join(' '), {
        max: 16, chapitres: prec.ancres.chapitres, parSource: 2, expression: cible
      });
      if (r2.length) {
        f.titre('Reprise — ' + cible, 'Dans le fil de la réponse précédente');
        f.note('Je reste sur ' + esc(prec.ancres.chapitres.length ? prec.ancres.chapitres.map(NOYAU.libCh).join(', ') : 'le même point') +
          ' et je ne traite que ce que tu me désignes.');
        var ch2 = trouverChaine(an, r2);
        if (ch2 && ch2.score > 8) {
          var sous = { brut: cible, entites: an.entites, chapitres: prec.ancres.chapitres };
          mecanisme(sous, r2, f);
        } else {
          var e2 = tous(r2, ['vzmec', 'vzlien', 'def', 'cours', 'fiche', 'dossier'], 5);
          f.push('<ul>' + e2.map(function (u) {
            return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 400)) + f.cite(u) + '</li>';
          }).join('') + '</ul>');
        }
        f.ancres.chapitres = (prec.ancres.chapitres || []).slice();
        f.suite('Reprends depuis le début');
        return f;
      }
    }

    // 3. rien de précis : on approfondit le même sujet
    var sujet = (prec.ancres.notions || []).join(' ') || prec.titre || '';
    if (!sujet) return null;
    var r3 = NOYAU.chercher(sujet, { max: 18, chapitres: prec.ancres.chapitres, parSource: 2 });
    f.titre('Encore sur — ' + couper(prec.titre || sujet, 60), 'Approfondissement');
    f.note('Tu me demandes d’aller plus loin sur le même point ; je ne change pas de sujet.');
    var plus3 = tous(r3, ['vzmec', 'vzlien', 'dossier', 'cours', 'fiche', 'atlas'], 6);
    f.push('<ul>' + plus3.map(function (u) {
      return '<li><strong>' + esc(u.titre) + '</strong> — ' + esc(corps(u, 380)) + f.cite(u) + '</li>';
    }).join('') + '</ul>');
    f.ancres.chapitres = (prec.ancres.chapitres || []).slice();
    f.ancres.notions = (prec.ancres.notions || []).slice();
    return f;
  }

  function etapeTexte(prec, i) {
    if (!prec || !prec.etapesTexte) return '';
    return prec.etapesTexte[i] || '';
  }

  /* ============================================ 12. rien de solide */

  function rien(an, res, f) {
    var dehors = an.horsProgramme;
    f.titre(dehors ? 'Hors de tes cours' : 'Je ne trouve pas de quoi répondre',
      dehors ? 'Cette question ne relève pas du programme chargé' : 'Rien d’assez net dans ÉcoSphère');

    if (dehors) {
      f.push('<p>Je travaille <strong>uniquement</strong> sur le contenu d’ÉcoSphère : les 18 chapitres ' +
        'd’ESH, leurs fiches, définitions, auteurs, dossiers et sujets. Je n’ai pas de connaissances ' +
        'générales et je n’ai accès à aucun réseau, donc je ne peux pas répondre à une question ' +
        'qui sort de ce périmètre — et je préfère te le dire plutôt que d’inventer.</p>');
      if ((an.inconnus || []).length) {
        f.push('<p class="ia-note">Les mots que je ne trouve nulle part dans tes cours : <em>' +
          esc(an.inconnus.slice(0, 6).join(', ')) + '</em>.</p>');
      }
    } else {
      f.push('<p>J’ai cherché dans les 18 chapitres et je ne trouve rien d’assez précis pour te répondre ' +
        'sans extrapoler. Plutôt que de bricoler une réponse à partir de passages qui ne traitent pas ' +
        'vraiment ta question, je préfère te montrer ce qui s’en approche le plus.</p>');
    }

    var proches = [];
    for (var i = 0; i < res.length && proches.length < 5; i++) {
      if (res[i].u.fam === 'quiz') continue;
      proches.push(res[i].u);
    }
    if (proches.length) {
      f.section('Ce qui s’en approche');
      f.push('<ul>' + proches.map(function (u) {
        return '<li><strong>' + esc(u.titre) + '</strong> <span class="ia-fam">' + esc(libFam(u.fam)) +
          (u.ch ? ' · ' + esc(NOYAU.libCh(u.ch)) : '') + '</span>' + f.cite(u) + '</li>';
      }).join('') + '</ul>');
    }
    f.push('<p class="ia-note">Essaie plutôt avec le vocabulaire du cours — « régime de change », ' +
      '« multiplicateur », « avantage comparatif » — ou demande-moi un chapitre précis.</p>');
    f.suite('Interroge-moi sur un chapitre');
    f.suite('Qu’est-ce que la contrainte extérieure ?');
    return f;
  }

  /* ===================================================== aiguillage */

  var POIDS_FAM = {
    definition:   { def: 2.2, notion: 1.6, fiche: 1.3, quiz: 0.35, sujet: 0.4, corrige: 0.4 },
    mecanisme:    { vzmec: 2.0, vzlien: 1.7, vznoeud: 1.5, vztheme: 1.6, cours: 1.4, dossier: 1.3, quiz: 0.3, corrige: 0.5 },
    comparaison:  { def: 1.6, vzlien: 1.6, dossier: 1.5, vznoeud: 1.3, vztheme: 1.8, quiz: 0.3 },
    auteur:       { auteur: 2.6, atlas: 1.9, fiche: 1.1, quiz: 0.3 },
    chiffre:      { chiffre: 2.6, fait: 2.0, quiz: 0.3, sujet: 0.3 },
    exemple:      { fait: 2.0, chiffre: 1.7, atlas: 1.4, quiz: 0.4 },
    dissertation: { corrige: 1.8, dossier: 1.6, sujet: 1.5, vzmec: 1.2, auteur: 1.2, methode: 1.2, quiz: 0.25 },
    methode:      { methode: 3.2, corrige: 1.1, quiz: 0.2, fiche: 0.5 },
    exercice:     { quiz: 2.6, fiche: 2.2, def: 0.7, corrige: 0.3 },
    revision:     { resume: 2.6, def: 1.4, chiffre: 1.2, auteur: 1.1, quiz: 0.4 },
    plan:         { corrige: 2.0, sujet: 1.6, dossier: 1.3, quiz: 0.25 },
    suivi:        { vzmec: 1.6, vzlien: 1.5, cours: 1.4, def: 1.2, quiz: 0.3 },
    autre:        { quiz: 0.5 }
  };

  var COMPOSEURS = {
    definition: definition, mecanisme: mecanisme, comparaison: comparaison,
    auteur: auteur, chiffre: chiffre, exemple: exemple,
    dissertation: dissertation, plan: dissertation, methode: methode,
    exercice: exercice, revision: revision, suivi: suivi
  };

  function poids(intention) { return POIDS_FAM[intention] || POIDS_FAM.autre; }

  function composer(an, res, etat) {
    var f = new Feuille();
    var fn = COMPOSEURS[an.intention];
    var fait = null, sterile = false;

    function remettreAZero() {
      f.html = []; f.sources = []; f.vus = Object.create(null); f.suites = [];
      f.ancres = { chapitres: [], notions: [], etapes: [], vz: '', noeud: '' };
      f.etapesTexte = [];
    }

    if (an.horsProgramme) { fait = rien(an, res, f); sterile = true; }
    else {
      if (fn) {
        try { fait = fn(an, res, f, etat); } catch (e) { fait = null; remettreAZero(); }
      }
      // une relance sans point d'appui, ou un composeur qui ne trouve rien :
      // on retombe sur le déroulé général avant d'avouer l'échec
      if (!fait && an.intention !== 'mecanisme') {
        remettreAZero();
        var repli = an.intentionInitiale && COMPOSEURS[an.intentionInitiale];
        if (repli && an.intentionInitiale !== an.intention) {
          try { fait = repli(an, res, f, etat); } catch (e) { fait = null; remettreAZero(); }
        }
        if (!fait) { try { fait = mecanisme(an, res, f); } catch (e) { fait = null; remettreAZero(); } }
      }
      if (!fait) { remettreAZero(); fait = rien(an, res, f); sterile = true; }
    }

    /* Quand la conversation part d'un passage précis, la réponse doit
       commencer par le rappeler : c'est de là que l'élève regarde.         */
    if (an.ctxUnite && f.html.length > 1 && !an.horsProgramme) {
      var cu = an.ctxUnite;
      f.html.splice(1, 0,
        '<h4 class="ia-s">Le passage d’où tu pars</h4>' +
        '<p><strong>' + esc(cu.titre) + '</strong> — ' + esc(corps(cu, 420)) +
        f.cite(cu) + '</p>' +
        (cu.renvoi ? '<div class="ia-rens">' + boutonRenvoi(cu, f) + '</div>' : ''));
    }

    var html = f.html.join('\n');
    return {
      html: html,
      sources: f.sources,
      suites: f.suites,
      ancres: f.ancres,
      sterile: sterile,
      titre: (html.match(/<h3>([^<]*)<\/h3>/) || [])[1] || '',
      etapesTexte: f.etapesTexte,
      intention: an.intention
    };
  }

  return {
    composer: composer, poids: poids, esc: esc, couper: couper,
    libFam: libFam, phrases: phrases
  };
})();
