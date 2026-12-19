/* ÉcoSphère — assistant hors ligne : lecture de la question
   -------------------------------------------------------------------------
   Deux choses à établir avant de chercher quoi que ce soit : ce que la
   question demande (une définition ? un mécanisme ? un plan ?) et de quoi
   elle parle. La seconde est la plus délicate en français d'élève, où « la
   planche à billets » et « création monétaire » désignent la même chose, et
   où « réexplique cette étape » ne désigne rien du tout sans la réponse qui
   précède.                                                                 */

var ANALYSE = (function () {
  'use strict';

  var nz = NOYAU.nz, mots = NOYAU.mots;

  /* ------------------------------------------------------- intentions */
  /* Chaque intention est reconnue par des marqueurs pondérés. On cumule
     plutôt qu'on ne tranche : « pourquoi faut-il définir le libre-échange »
     tient à la fois de la définition et du mécanisme, et la réponse gagne
     à le savoir.                                                           */

  var MARQUEURS = [
    ['definition', 3.0, /\b(qu est ce que|qu est ce qu|c est quoi|ca veut dire|que veut dire|que signifie|definition de|definis|definir|comment definir)\b/],
    ['definition', 1.6, /\b(definition|sens du terme|notion de)\b/],

    ['mecanisme', 3.0, /\bcomment\b[^?]{0,46}\b(marche|fonctionne|se passe|agit|joue|se transmet|se propage|se diffuse|se forme|se declenche|s enclenche)\b/],
    ['mecanisme', 2.4, /\b(par quel (canal|mecanisme|voie)|quel est le mecanisme|mecanisme de|enchainement|etape par etape|pas a pas)\b/],
    ['mecanisme', 2.0, /\b(pourquoi)\b/],
    ['mecanisme', 1.5, /\b(comment)\b/],
    ['mecanisme', 1.4, /\b(explique|expliquer|explication|detaille|deroule)\b/],
    ['mecanisme', 1.2, /\b(consequence|effet|entraine|provoque|conduit a|aboutit)\b/],

    ['comparaison', 3.2, /\b(difference entre|differences entre|comparer|comparaison entre|opposer|distinguer|distinction entre|en quoi .* differe|par rapport a)\b/],
    ['comparaison', 2.2, /\b(plutot que|contre|versus|vs|ou bien|et inversement|a l inverse)\b/],
    ['comparaison', 1.8, /\b(meme effet|pas le meme|change t il|varie t il|selon que)\b/],

    ['auteur', 3.0, /\b(qui est|qui etait|quel auteur|quels auteurs|qui a dit|qui defend|qui soutient|these de|position de|apport de)\b/],
    ['auteur', 1.6, /\b(selon|pour|d apres) (keynes|marx|smith|ricardo|schumpeter|friedman|hayek|mundell|krugman|solow|sen|piketty|rueff|triffin|obstfeld|aglietta|plihon|rogoff)\b/],
    ['auteur', 1.3, /\b(auteur|economiste|courant de pensee|ecole)\b/],

    ['chiffre', 2.6, /\b(combien|quel pourcentage|quelle part|quel montant|quel taux|chiffre|chiffres|statistique|donnees chiffrees|ordre de grandeur)\b/],

    ['exemple', 2.4, /\b(exemple|exemples|illustration|illustre|cas concret|un cas|concretement)\b/],

    ['dissertation', 3.2, /\b(dissertation|disserte|sujet de dissertation|plan detaille|aide moi (a|pour) (la |le |une )?(disserte|dissertation|plan)|construire un plan|faire un plan)\b/],
    ['dissertation', 2.2, /\b(faut il|peut on|doit on|est il (possible|souhaitable|legitime)|dans quelle mesure|jusqu a quel point|est ce que l on peut)\b/],
    ['dissertation', 1.8, /\b(problematique|annonce de plan|axes|parties|argumenter|argument|contre argument)\b/],

    ['methode', 3.0, /\b(methode|methodologie|comment rediger|comment faire une|comment construire|accroche|chapeau|transition|barème|bareme|correcteur|grille|note|copie)\b/],
    ['methode', 1.8, /\b(introduction|conclusion) (de|d une|pour)\b/],

    ['exercice', 3.4, /\b(exercice|exercices|entraine moi|entrainement|interroge moi|teste moi|pose moi|fais moi reviser|quiz|qcm|questions sur|vrai ou faux|colle)\b/],

    ['revision', 2.8, /\b(resume|resumer|revise|reviser|revision|l essentiel|fiche de revision|synthese du chapitre|recapitule|recap|a retenir)\b/],

    ['plan', 1.4, /\b(plan|structure|organisation)\b/]
  ];

  /* Marqueurs explicites : ils désignent la réponse précédente où qu'ils
     soient. Les marqueurs contextuels, eux, ne valent que s'il y a bien une
     réponse précédente — sans quoi « Comment fonctionne la photosynthèse ? »
     passerait pour une demande de réexplication.                           */
  var RELANCE = [
    /\b(reprends|reprend|re explique|reexplique|explique (moi )?(mieux|encore|a nouveau|de nouveau)|redis|redit|recommence|reformule)\b/,
    /\b(j ai pas compris|je n ai pas compris|pas compris|je comprends pas|je ne comprends pas|c est pas clair|ce n est pas clair|pas tres clair|flou)\b/,
    /\b(approfondis|plus de detail|plus de details|va plus loin|et ensuite|et apres|la suite)\b/,
    /\b(cette etape|cet etape|ce point|ce passage|cette partie|ce moment|cette phrase|le passage sur|la partie sur|l etape)\b/
  ];

  var RELANCE_CTX = [
    /\b(developpe|en detail|precise|precision|continue)\b/,
    /^(et |mais |donc |alors |ok |d accord )?(pourquoi|comment|et|lequel|laquelle|lesquels)\b.{0,30}$/,
    /^(et |mais )\b/
  ];

  var ETAPE_NOM = { premier: 1, premiere: 1, deuxieme: 2, second: 2, seconde: 2, troisieme: 3,
    quatrieme: 4, cinquieme: 5, sixieme: 6, septieme: 7, dernier: -1, derniere: -1 };

  /* --------------------------------------------------------- entités */
  /* On rapproche la question des intitulés réellement présents dans
     l'application : définitions, notions, auteurs, dossiers, idées de
     l'Atlas, nœuds de visualisation. Un intitulé long qui apparaît en
     entier dans la question est un indice bien plus sûr qu'un mot isolé.   */

  var ENT = null;      // forme normalisée -> { lib, fam, unites[] }
  var ENT_TRI = null;  // intitulés triés du plus long au plus court

  function construireEntites() {
    if (ENT) return;
    ENT = Object.create(null);
    var U = NOYAU.unites();
    var retenues = { def: 1, notion: 1, auteur: 1, dossier: 1, atlas: 1, vznoeud: 1, formule: 1, courbe: 1 };
    for (var i = 0; i < U.length; i++) {
      var u = U[i];
      if (!retenues[u.fam]) continue;
      var lib = String(u.titre || '').replace(/\s*\([^)]*\)\s*$/, '').trim();
      if (lib.length < 4 || lib.length > 64) continue;
      var c = nz(lib);
      if (!c || c.split(' ').length > 7) continue;
      var e = ENT[c] || (ENT[c] = { lib: lib, fam: u.fam, unites: [], n: 0 });
      e.unites.push(u.i); e.n++;
      if (u.fam === 'def' || u.fam === 'auteur') e.fam = u.fam;
    }
    ENT_TRI = Object.keys(ENT).sort(function (a, b) { return b.length - a.length; });
  }

  function entitesDe(texte) {
    construireEntites();
    var c = ' ' + nz(texte) + ' ', trouve = [], pris = [];
    for (var i = 0; i < ENT_TRI.length; i++) {
      var k = ENT_TRI[i];
      if (k.length < 5) break;
      var pos = c.indexOf(' ' + k + ' ');
      if (pos < 0) continue;
      var chevauche = false;
      for (var j = 0; j < pris.length; j++) {
        if (pos < pris[j][1] && pos + k.length + 2 > pris[j][0]) { chevauche = true; break; }
      }
      if (chevauche) continue;
      pris.push([pos, pos + k.length + 2]);
      trouve.push({ cle: k, lib: ENT[k].lib, fam: ENT[k].fam, n: ENT[k].n, pos: pos });
      if (trouve.length >= 6) break;
    }
    trouve.sort(function (a, b) { return a.pos - b.pos; });
    return trouve;
  }

  /* ------------------------------------------------------- chapitres */

  var TITRES_CH = null;

  function construireTitres() {
    if (TITRES_CH) return;
    TITRES_CH = [];
    var vus = {};
    (window.visualisationsStrategiques || []).forEach(function (v) {
      (v.chapitres || []).forEach(function (c) {
        var k = String(c.k);
        if (vus[k] || !c.lib) return;
        vus[k] = 1;
      });
    });
    var U = NOYAU.unites();
    for (var i = 0; i < U.length; i++) {
      if (U[i].fam !== 'resume' || !U[i].ch) continue;
      var t = nz(U[i].titre);
      if (t.length > 8) TITRES_CH.push([t, String(U[i].ch)]);
    }
  }

  function chapitresDe(texte) {
    construireTitres();
    var c = nz(texte), out = [], m;
    // « chapitre 7 de deuxième année », « ch.7 2e année », « 2e année chapitre 7 »
    var re = /(?:(1re|1ere|premiere|2e|2eme|deuxieme)\s*(?:annee)?\s*)?(?:chapitre|chap|ch)\s*\.?\s*(\d{1,2})(?:\s*(?:de|en)?\s*(1re|1ere|premiere|2e|2eme|deuxieme)\s*annee)?/g;
    while ((m = re.exec(c))) {
      var an = m[1] || m[3] || '';
      var n = Number(m[2]);
      if (!n || n > 28) continue;
      var deux = /2|deuxieme/.test(an);
      if (n >= 21) out.push(String(n));
      else if (deux) out.push(String(n + 20));
      else if (an) out.push(String(n));
      else { out.push(String(n)); if (n <= 8) out.push(String(n + 20)); }
    }
    for (var i = 0; i < TITRES_CH.length; i++) {
      if (c.indexOf(TITRES_CH[i][0]) >= 0 && out.indexOf(TITRES_CH[i][1]) < 0) out.push(TITRES_CH[i][1]);
    }
    return out;
  }

  /* -------------------------------------------- vocabulaire du programme */
  /* Sert à distinguer une question d'économie d'une question qui ne l'est
     pas. On ne se fie pas au score de recherche seul : l'index trouve
     toujours quelque chose, même pour « recette du gâteau au chocolat ».   */

  var VOC = null;
  function construireVoc() {
    if (VOC) return;
    VOC = Object.create(null);
    var U = NOYAU.unites();
    for (var i = 0; i < U.length; i++) {
      var u = U[i];
      if (u.fam !== 'def' && u.fam !== 'notion' && u.fam !== 'auteur' && u.fam !== 'formule') continue;
      var ms = mots(u.titre);
      for (var j = 0; j < ms.length; j++) VOC[ms[j]] = 1;
    }
    ('economie economique marche prix offre demande production croissance ' +
     'monnaie banque taux change capital travail emploi chomage inflation ' +
     'commerce echange exportation importation balance paiement budget dette ' +
     'etat politique entreprise salaire revenu profit investissement epargne ' +
     'crise financiere mondialisation developpement inegalite redistribution ' +
     'concurrence innovation productivite institution').split(' ')
      .forEach(function (m) { VOC[NOYAU.racine(m)] = 1; });
  }

  function partProgramme(texte) {
    construireVoc();
    var ms = mots(texte);
    if (!ms.length) return 0;
    var n = 0;
    for (var i = 0; i < ms.length; i++) if (VOC[ms[i]]) n++;
    return n / ms.length;
  }

  /* Mots partagés avec la réponse précédente : signe qu'on reste dessus. */
  function partageAvec(ms, prec) {
    if (!prec) return false;
    var sac = Object.create(null);
    var src = [prec.titre || ''].concat((prec.ancres && prec.ancres.notions) || [])
      .concat((prec.ancres && prec.ancres.etapes) || []);
    for (var i = 0; i < src.length; i++) {
      var w = mots(src[i]);
      for (var j = 0; j < w.length; j++) sac[w[j]] = 1;
    }
    for (var k = 0; k < ms.length; k++) if (sac[ms[k]]) return true;
    return false;
  }

  /* Les deux termes mis face à face dans la question. */
  function cotesDe(cp) {
    var m = cp.match(/\b(?:difference|differences|distinction|comparaison|ecart)s?\s+entre\s+(.{2,52}?)\s+et\s+(.{2,52}?)\s*[?.,;!]*$/);
    if (!m) m = cp.match(/\bcompare[rz]?\s+(.{2,52}?)\s+(?:et|a|avec)\s+(.{2,52}?)\s*[?.,;!]*$/);
    if (!m) m = cp.match(/\b(.{3,46}?)\s+(?:ou|contre|vs|versus|face a)\s+(.{3,46}?)\s*[?.,;!]*$/);
    if (!m) return [];
    var a = nettoyerCote(m[1]), b = nettoyerCote(m[2]);
    return (a && b && a !== b) ? [a, b] : [];
  }

  function nettoyerCote(t) {
    return String(t || '')
      .replace(/^(la |le |les |l |un |une |des |du |de la |de |en )+/, '')
      .replace(/\s+(est|sont|a|ont)\b.*$/, '')
      .replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim();
  }

  /* ------------------------------------------------------------ lire */

  function lire(question, contexte, tourPrecedent) {
    var brut = String(question || '').trim();
    var c = nz(brut);
    // même normalisation, mais la ponctuation reste : elle borne les
    // expressions du type « le passage sur les capitaux, reprends … »
    var cp = NOYAU.sansAccents(brut).toLowerCase()
      .replace(/[^a-z0-9,;.:!?()]+/g, ' ').replace(/\s+/g, ' ').trim();
    var r = {
      brut: brut, nz: c, mots: mots(brut),
      intentions: {}, intention: 'autre',
      entites: [], chapitres: [], annee: 0,
      relance: false, etape: 0, cible: '',
      partProg: partProgramme(brut), horsProgramme: false,
      contexte: contexte || null
    };

    // intentions
    for (var i = 0; i < MARQUEURS.length; i++) {
      var m = MARQUEURS[i];
      if (m[2].test(c)) r.intentions[m[0]] = (r.intentions[m[0]] || 0) + m[1];
    }

    // relance
    var j;
    for (j = 0; j < RELANCE.length; j++) if (RELANCE[j].test(c)) { r.relance = true; r.relanceNette = true; break; }
    if (!r.relance && tourPrecedent) {
      for (j = 0; j < RELANCE_CTX.length; j++) if (RELANCE_CTX[j].test(c)) { r.relance = true; break; }
    }
    var peuDeMots = r.mots.length <= 7;

    // entités et chapitres
    r.entites = entitesDe(brut);
    r.chapitres = chapitresDe(brut);
    if (/\b(2e|2eme|deuxieme)\s*annee\b/.test(c)) r.annee = 2;
    else if (/\b(1re|1ere|premiere)\s*annee\b/.test(c)) r.annee = 1;

    // numéro d'étape évoqué par une relance
    var me = c.match(/\b(?:etape|point|partie|paragraphe)\s*(?:numero\s*)?(\d{1,2})\b/);
    if (me) r.etape = Number(me[1]);
    if (!r.etape) {
      var mn = c.match(/\b(premier|premiere|deuxieme|second|seconde|troisieme|quatrieme|cinquieme|sixieme|septieme|dernier|derniere)\s+(?:etape|point|partie|paragraphe|argument)\b/);
      if (mn) r.etape = ETAPE_NOM[mn[1]] || 0;
    }

    // la cible d'une relance : « le passage sur les capitaux »
    var mc = cp.match(/\b(?:passage|partie|point|etape|moment|phrase|histoire|truc|bout)\s+(?:sur|de|du|des|d|avec|concernant|a propos de)\s+(?:la |le |les |l |des |du |de )?([a-z0-9 ]{3,40})/);
    if (mc) r.cible = mc[1].trim();
    if (!r.cible) {
      var mp = cp.match(/\bsur\s+(?:la |le |les |l )?([a-z0-9 ]{4,40})[,;.!?]*$/);
      if (mp && r.relance) r.cible = mp[1].trim();
    }
    // un mot vide resté seul en fin de capture n'aide pas à chercher
    if (r.cible) {
      r.cible = r.cible.replace(/\s+(reprend|reprends|redis|explique|developpe|precise|continue|stp|merci|juste|un peu|svp)\b.*$/, '').trim();
      if (r.cible.split(' ').length > 6) r.cible = r.cible.split(' ').slice(0, 6).join(' ');
    }

    /* Une question courte et sans entité n'est pas pour autant une relance :
       « Quelle est la capitale de l'Australie ? » n'en est pas une. Il faut
       qu'elle s'accroche à quelque chose — un pronom, une conjonction
       d'enchaînement, ou un mot déjà présent dans la réponse précédente.    */
    var accroche = /\b(ca|cela|ce|cette|cet|celui|celle|ceux|y|en|le meme|la meme|pareil|idem|du coup|alors)\b/.test(c) ||
      /^(et|mais|donc|alors|ok|d accord|oui|non)\b/.test(c);
    if (tourPrecedent && !r.entites.length && !r.chapitres.length && peuDeMots && accroche) r.relance = true;
    if (tourPrecedent && !r.entites.length && accroche && r.mots.length <= 12 &&
        partageAvec(r.mots, tourPrecedent)) r.relance = true;

    /* Les deux côtés d'une comparaison, lus directement dans la question :
       les cours ne nomment pas toujours « changes flottants » comme un
       intitulé à eux, mais « entre X et Y » les désigne sans ambiguïté.     */
    r.cotes = cotesDe(cp);

    // intention dominante
    var best = '', bs = 0;
    for (var k in r.intentions) if (r.intentions[k] > bs) { bs = r.intentions[k]; best = k; }
    r.intention = best || (r.entites.length === 1 ? 'definition' : 'autre');
    r.force = bs;

    // deux entités citées et pas d'autre intention nette : c'est une comparaison
    if (r.entites.length >= 2 && bs < 2.6 &&
        /\b(et|ou|contre|vs|versus|face a|par rapport)\b/.test(c)) r.intention = 'comparaison';
    if (r.cotes.length === 2 && (r.intention === 'autre' || r.intentions.comparaison >= 2)) {
      r.intention = 'comparaison';
    }

    /* Une relance l'emporte parce que la question ne se suffit pas à
       elle-même. Mais pas contre une intention explicite et forte : « Comment
       rédiger une bonne accroche ? » demande la méthode, même posée après
       une autre réponse.                                                    */
    if (r.relance && (r.relanceNette || bs < 2.4) &&
        (!r.entites.length || peuDeMots || r.etape || r.cible)) {
      r.intentionInitiale = r.intention;
      r.intention = 'suivi';
    }

    // Première présomption de hors-programme. Elle sera confirmée, ou non,
    // par ce que la recherche rapporte : l'index trouve toujours quelque
    // chose, mais pas toujours quelque chose qui répond.
    r.horsProgrammePresume = (!r.entites.length && !r.chapitres.length &&
      r.intention !== 'suivi' && r.partProg < 0.45 && r.mots.length >= 2);

    // requêtes de recherche
    r.requetes = [brut];
    if (r.entites.length) r.requetes.push(r.entites.map(function (e) { return e.lib; }).join(' '));
    if (r.cotes.length === 2) r.requetes.push(r.cotes.join(' '));
    if (r.cible) r.requetes.push(r.cible);

    /* Requête servant à choisir une visualisation : elle doit porter du
       contenu, pas des tournures. « Explique-moi ce passage » n'en porte
       aucun, et le moteur la remplacera par l'intitulé du passage visé.    */
    r.requeteVz = brut + (r.entites.length
      ? ' ' + r.entites.map(function (e) { return e.lib; }).join(' ') : '') +
      (r.cotes.length === 2 ? ' ' + r.cotes.join(' ') : '');

    return r;
  }

  /* ------------------------------------------- confirmer le hors-programme */
  /* L'index rapporte toujours quelque chose : pour « la capitale de
     l'Australie » il rapportera « capital ». On tranche sur deux signes
     plus sûrs — un mot de la question introuvable dans toute la base, et la
     part des notions de la question que la meilleure réponse couvre.       */

  function juger(an, resultats) {
    var racines = [], i;
    var ms = an.mots;
    for (i = 0; i < ms.length; i++) if (racines.indexOf(ms[i]) < 0) racines.push(ms[i]);
    var inconnus = [];
    for (i = 0; i < racines.length; i++) if (NOYAU.frequence(racines[i]) === 0) inconnus.push(racines[i]);

    var couvMax = 0, n = Math.max(1, racines.length);
    for (i = 0; i < Math.min(resultats.length, 6); i++) {
      couvMax = Math.max(couvMax, (resultats[i].couv || 0) / n);
    }
    var tete = resultats.length ? resultats[0].s : 0;

    an.inconnus = inconnus;
    an.couverture = couvMax;
    an.tete = tete;

    /* Les demandes qui portent sur l'application elle-même — méthode,
       exercices, révision, plan — ne se jugent pas à la couverture : elles
       ne citent aucune notion et c'est normal.                             */
    var surLApp = { methode: 1, exercice: 1, revision: 1, dissertation: 1, plan: 1, suivi: 1 };
    if (surLApp[an.intention] || an.entites.length || an.chapitres.length) {
      an.confiance = (an.entites.length || an.chapitres.length || couvMax >= 0.6) ? 'forte' : 'moyenne';
      an.horsProgramme = false;
      return an;
    }

    if (couvMax >= 0.8 || tete >= 25) an.confiance = 'forte';
    else if (tete >= 14 && couvMax >= 0.5) an.confiance = 'moyenne';
    else an.confiance = 'faible';

    // un mot de la question introuvable dans toute la base, et rien de
    // solide trouvé par ailleurs : la question sort du programme
    an.horsProgramme = (an.confiance === 'faible' ||
      (inconnus.length > 0 && couvMax < 0.75));
    return an;
  }

  return {
    lire: lire, juger: juger, entitesDe: entitesDe, chapitresDe: chapitresDe,
    partProgramme: partProgramme,
    entites: function () { construireEntites(); return ENT; }
  };
})();
