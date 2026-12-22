# -*- coding: utf-8 -*-
"""Socle des retouches de la section « Autour d'une notion ».

Chaque dossier retouché déclare :
  - le texte du raisonnement réécrit, lorsque les nouveaux chapitres en
    modifient le fil (`expl`), et au besoin sa définition (`defi`) ou son
    résumé (`court`) ;
  - des corrections ciblées sur les items existants (`fix`), des suppressions
    de répétitions ou de rattachements erronés (`sup`), des ajouts (`add`) ;
  - les chapitres à ajouter à ses liens (`ch`) et ses notions voisines ;
  - ses « apports » : pour chaque passage précis d'un nouveau chapitre, ce
    qu'il apporte à la notion et comment le mobiliser en dissertation.

Le repère du passage n'est pas écrit à la main : `ap()` reçoit un fragment du
titre réel de la section du cours, et le montage le résout en numéro de bloc
en cherchant dans blocs_bruts.json. Un fragment introuvable, ou qui désigne
plusieurs sections, arrête le montage.

`fix` et `sup` désignent toujours les index de la liste D'ORIGINE : le montage
applique d'abord les remplacements, puis retire les éléments supprimés, puis
ajoute les nouveaux.
"""

MAJ = {}

LIBCH = {'1': 'Chapitre 1', '2': 'Chapitre 2', '3': 'Chapitre 3',
         '4': 'Chapitre 4', '5': 'Chapitre 5', '6': 'Chapitre 6',
         '7': 'Chapitre 7', '8': 'Chapitre 8', '9': 'Chapitre 9',
         '10': 'Chapitre 10',
         '21': '2ᵉ année — ch.1', '22': '2ᵉ année — ch.2',
         '23': '2ᵉ année — ch.3', '24': '2ᵉ année — ch.4',
         '25': '2ᵉ année — ch.5', '26': '2ᵉ année — ch.6',
         '27': '2ᵉ année — ch.7', '28': '2ᵉ année — ch.8',
         '29': '2ᵉ année — ch.9'}

TITCH = {
    '25': 'L’équilibre macroéconomique : IS-LM, IS-LM-BP et OG-DG',
    '26': 'Taux de change et systèmes de change',
    '27': 'L’évolution du système monétaire international depuis le XIXe siècle',
    '28': 'Constitution et fonctionnement du marché mondial des capitaux',
    '29': 'L’intégration européenne',
}


def ap(ch, reperage, titre, apport, mobiliser):
    """Un apport d'un passage précis d'un chapitre à la notion.

    ch        : clé du chapitre ('25' … '28')
    reperage  : fragment exact du titre de la section, tel qu'il figure dans
                le cours — il sert à retrouver le bloc visé
    titre     : intitulé affiché du passage
    apport    : ce que ce passage apporte à la notion
    mobiliser : comment s'en servir dans une dissertation
    """
    return {'ch': str(ch), 'rep': reperage, 'pas': titre,
            'ap': apport, 'mob': mobiliser}


def _verifier(cle, nom, table, attendu):
    """Garde-fou : une clé répétée dans un littéral Python est écrasée en
    silence, ce qui ferait disparaître une correction sans le dire."""
    for champ, contenu in (table or {}).items():
        assert isinstance(contenu, attendu), \
            '%s : %s[%r] mal formé' % (cle, nom, champ)


def dossier(cle, expl=None, defi=None, court=None, fix=None, sup=None,
            add=None, ch=None, apports=None, voisins=None, etat=None,
            poids=None):
    if cle in MAJ:
        raise SystemExit('dossier déclaré deux fois : %s' % cle)
    _verifier(cle, 'fix', fix, dict)
    _verifier(cle, 'sup', sup, (list, tuple, set))
    _verifier(cle, 'add', add, (list, tuple))
    MAJ[cle] = {'expl': expl, 'defi': defi, 'court': court, 'etat': etat,
                'poids': poids,
                'fix': fix or {}, 'sup': sup or {}, 'add': add or {},
                'ch': [str(c) for c in (ch or [])],
                'apports': apports or [], 'voisins': voisins or []}
    return MAJ[cle]


def mec(t, e):
    return {'t': t, 'e': e}


def arg(a, cond, lim):
    return {'a': a, 'cond': cond, 'lim': lim}


def crit(t, qui, rep):
    return {'t': t, 'qui': qui, 'rep': rep}


def aut(n, i, p):
    return {'n': n, 'i': i, 'p': p}


def fait(f, p):
    return {'f': f, 'p': p}


def diss(q, f, r, ex):
    return {'q': q, 'f': f, 'r': r, 'ex': ex}
