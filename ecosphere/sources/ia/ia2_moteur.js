/* ÉcoSphère — assistant hors ligne : enchaînement
   -------------------------------------------------------------------------
   Lire la question, chercher, charger le texte du chapitre concerné si la
   réponse en a besoin, chercher à nouveau avec ce renfort, puis composer.
   Le second passage compte : tant qu'un chapitre n'a pas été déplié, ses
   paragraphes n'existent pas pour l'index, et la réponse se contenterait
   des fiches.                                                              */

var MOTEUR = (function () {
  'use strict';

  var AVEC_COURS = { mecanisme: 1, definition: 1, comparaison: 1, suivi: 1,
    dissertation: 1, plan: 1, exemple: 1, revision: 1, autre: 1 };

  function contexteUnite(contexte) {
    if (!contexte) return null;
    if (contexte.bloc != null && contexte.bloc >= 0 && contexte.ch) {
      return { renvoi: ['ch', String(contexte.ch), contexte.bloc], titre: contexte.titre || '', ch: String(contexte.ch) };
    }
    if (contexte.ch) return { renvoi: ['fc', String(contexte.ch)], titre: contexte.titre || '', ch: String(contexte.ch) };
    return null;
  }

  /* Réunit plusieurs requêtes en un seul classement : la question entière,
     les intitulés reconnus, et la cible d'une relance. Une unité trouvée par
     plusieurs requêtes à la fois monte, ce qui est exactement le signe qu'on
     cherche.                                                                */
  function rassembler(an, opt) {
    var cumul = Object.create(null), garde = Object.create(null);
    var reqs = an.requetes.slice(0, 3);
    for (var r = 0; r < reqs.length; r++) {
      if (!reqs[r] || !String(reqs[r]).trim()) continue;
      var poids = r === 0 ? 1 : 0.72;
      var liste = NOYAU.chercher(reqs[r], opt);
      for (var i = 0; i < liste.length; i++) {
        var u = liste[i].u, cle = u.i;
        var d = poids / (1 + i * 0.13);
        cumul[cle] = (cumul[cle] || 0) + liste[i].s * d;
        if (!garde[cle] || garde[cle].couv < liste[i].couv) garde[cle] = liste[i];
      }
    }
    var out = [];
    for (var k in cumul) out.push({ u: garde[k].u, s: cumul[k], couv: garde[k].couv });
    out.sort(function (a, b) { return b.s - a.s; });
    return out;
  }

  function chapitresTete(res, n) {
    var c = Object.create(null);
    for (var i = 0; i < Math.min(res.length, 14); i++) {
      var u = res[i].u;
      if (!u.ch) continue;
      c[u.ch] = (c[u.ch] || 0) + res[i].s;
    }
    return Object.keys(c).sort(function (a, b) { return c[b] - c[a]; }).slice(0, n || 2);
  }

  function repondre(question, contexte, etat, journal) {
    journal = journal || function () {};
    etat = etat || {};

    if (!NOYAU.pret()) {
      journal('Je lis tes cours…');
      NOYAU.construire(function (m) { journal(m); });
    }

    journal('Je lis la question…');
    var an = ANALYSE.lire(question, contexte, etat.dernier);

    // un chat ouvert depuis un passage précis : ce passage prime
    var ctx = contexteUnite(contexte);
    if (ctx && !an.chapitres.length) an.chapitres = [ctx.ch];
    if (etat.dernier && an.intention === 'suivi' && !an.chapitres.length) {
      an.chapitres = (etat.dernier.ancres && etat.dernier.ancres.chapitres) || [];
    }

    var opt = {
      max: 34,
      familles: REDACTION.poids(an.intention),
      chapitres: an.chapitres.length ? an.chapitres : null,
      annee: an.annee || 0,
      parSource: an.intention === 'exercice' ? 6 : 3
    };

    journal('Je cherche dans les 18 chapitres…');
    var res = rassembler(an, opt);

    // le texte des chapitres n'est déplié qu'au besoin, et seulement pour
    // ceux que la question concerne vraiment
    if (AVEC_COURS[an.intention]) {
      var chs = an.chapitres.length ? an.chapitres.slice(0, 2) : chapitresTete(res, 2);
      var aCharger = [];
      for (var i = 0; i < chs.length; i++) if (!NOYAU.chapitreCharge(chs[i])) aCharger.push(chs[i]);
      if (aCharger.length) {
        journal('J’ouvre ' + (aCharger.length > 1 ? 'les chapitres ' : 'le chapitre ') +
          aCharger.map(NOYAU.libCh).join(' et ') + '…');
        for (var j = 0; j < aCharger.length; j++) NOYAU.moissonChapitre(aCharger[j]);
        journal('Je relis la question avec le cours sous les yeux…');
        res = rassembler(an, opt);
      }
    }

    /* Le passage d'où part la conversation est épinglé en tête. On va le
       chercher par son renvoi plutôt que d'espérer le voir remonter : quand
       la question est vague — « explique-moi ce passage » — la recherche n'a
       rien pour le trouver, et c'est pourtant lui le sujet.                 */
    /* Le passage de départ ne s'impose pas à tout : si la question nomme un
       autre chapitre, ou demande des exercices, de la méthode ou une
       révision, il n'a rien à faire dans les sources.                      */
    var ctxPertinent = ctx && !{ exercice: 1, methode: 1, revision: 1 }[an.intention] &&
      !(an.chapitres.length && an.chapitres.indexOf(ctx.ch) < 0);
    if (ctxPertinent) {
      var cibleCle = JSON.stringify(ctx.renvoi);
      var dedans = [];
      for (var k = res.length - 1; k >= 0; k--) {
        if (res[k].u.renvoi && JSON.stringify(res[k].u.renvoi) === cibleCle) {
          dedans.push(res[k].u);
          res.splice(k, 1);
        }
      }
      if (!dedans.length) dedans = NOYAU.parRenvoi(ctx.renvoi);
      // on ne rappelle le passage qu'au premier tour : ensuite la
      // conversation est lancée, le répéter n'apprend plus rien
      if (dedans.length && !contexte.utilise) an.ctxUnite = dedans[0];
      for (var m = dedans.length - 1; m >= 0; m--) {
        res.unshift({ u: dedans[m], s: 10000 - m, couv: 99 });
      }

      /* Question vague posée depuis un passage : c'est le passage qui porte
         le sujet, on relance donc la recherche avec son intitulé.          */
      if (dedans.length && (!an.entites.length || an.mots.length <= 5) &&
          /\b(ce passage|cette partie|ce point|ce paragraphe|ce chapitre|ca|cela|ici)\b/.test(an.nz)) {
        var tete = dedans[0];
        var sousRes = NOYAU.chercher(tete.titre + ' ' + tete.texte.slice(0, 260), {
          max: 24, familles: opt.familles, chapitres: an.chapitres, parSource: 2
        });
        for (var n2 = 0; n2 < sousRes.length; n2++) {
          var deja = false;
          for (var n3 = 0; n3 < res.length; n3++) if (res[n3].u === sousRes[n2].u) { deja = true; break; }
          if (!deja) res.push({ u: sousRes[n2].u, s: sousRes[n2].s * 1.3, couv: sousRes[n2].couv });
        }
        an.requeteVz = tete.titre + ' ' + tete.texte.slice(0, 220);
        an.entites = ANALYSE.entitesDe(tete.titre).concat(an.entites);
        if (!an.intentions || !Object.keys(an.intentions).length) an.intention = 'mecanisme';
      }
      res.sort(function (a, b) { return b.s - a.s; });
    }

    ANALYSE.juger(an, res);
    journal('Je compose la réponse…');
    var rep = REDACTION.composer(an, res, etat);
    rep.analyse = {
      intention: an.intention, entites: an.entites.map(function (e) { return e.lib; }),
      chapitres: an.chapitres, confiance: an.confiance,
      horsProgramme: an.horsProgramme, relance: an.relance,
      etape: an.etape, cible: an.cible
    };
    return rep;
  }

  return { repondre: repondre, rassembler: rassembler };
})();
