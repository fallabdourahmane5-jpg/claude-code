# -*- coding: utf-8 -*-
"""Construction du corpus interrogeable de l'assistant.

Rassemble en un seul fichier les contenus des deux années — cours, fiches,
résumés, définitions, Atlas des idées, dossiers « Autour d'une notion »,
sujets, auteurs et chiffres — découpés en passages citables.

Chaque passage porte le renvoi qui permet de l'ouvrir dans l'application :
le même tuple que celui qu'attend window.__ecoOuvrirRenvoi, déjà utilisé par
les sections Recherche, Cartes et Autour d'une notion.
"""

import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, '..')


def lire(nom, base=ICI):
    with open(os.path.join(base, nom), encoding='utf-8') as f:
        return json.load(f)


BLOCS = lire('blocs_bruts.json', SRC)
RECH = lire('rech.json')
AUTOUR = lire('autour.json')
ATLAS = lire('atlas.json')
RESUMES = lire('resumes.json')
FICHES = lire('fiches.json')
SUJETS = lire('sujets.json')
AUTEURS = lire('auteurs.json')

CH = RECH['ch']          # {clé: {t: titre, l: libellé, n: blocs, a: année}}
LIB = {k: v['l'] for k, v in CH.items()}
TIT = {k: v['t'] for k, v in CH.items()}
ANNEE = {k: v['a'] for k, v in CH.items()}

PASSAGES = []
MAXI = 2600               # un passage trop long se découpe en parties


def propre(t):
    return re.sub(r'\s+', ' ', str(t or '')).strip()


def ajouter(fam, ch, titre, texte, renvoi, sous=''):
    """Ajoute un passage, découpé si son texte dépasse la taille retenue."""
    texte = propre(texte)
    if len(texte) < 25:
        return
    ch = str(ch) if ch is not None else None
    morceaux = []
    if len(texte) <= MAXI:
        morceaux = [texte]
    else:
        phrases = re.split(r'(?<=[.!?…])\s+', texte)
        cour = ''
        for p in phrases:
            if cour and len(cour) + len(p) + 1 > MAXI:
                morceaux.append(cour)
                cour = p
            else:
                cour = (cour + ' ' + p).strip()
        if cour:
            morceaux.append(cour)
    for n, m in enumerate(morceaux):
        PASSAGES.append({
            'id': 'p%d' % len(PASSAGES),
            'fam': fam,
            'ch': ch,
            'lib': LIB.get(ch, '') if ch else '',
            'annee': ANNEE.get(ch) if ch else None,
            'titre': propre(titre) + (' (%d/%d)' % (n + 1, len(morceaux))
                                      if len(morceaux) > 1 else ''),
            'sous': propre(sous),
            'texte': m,
            'renvoi': renvoi,
        })


# ----------------------------------------------------------------- 1. cours
TITRES = ('h2', 'h3', 'h4')

# un titre de section trop général ne dit pas où l'on se trouve : on lui
# adjoint la section qui le contient, pour que le renvoi reste lisible
GENERIQUES = re.compile(
    r'^(idée|idee|idée clé|idée fondamentale|idée générale|mécanisme|mecanisme|'
    r'mécanisme complet|exemple|exemples|pourquoi|pourquoi \?|conclusion|'
    r'problématique|problematique|nuance|limite|limites|précision|precision|'
    r'remarque|attention|lecture|à retenir|a retenir|définition|definition|'
    r'rappel|synthèse|synthese|transition|application|paradoxe|enjeu|'
    r'premier cas|deuxième cas|troisième cas|cas 1|cas 2|note)\b',
    re.I)


def intitule(titre, chemin):
    """Titre affiché d'un passage de cours, complété s'il est trop général."""
    t = propre(titre)
    court = len(t) < 34 or GENERIQUES.match(t)
    if court and chemin:
        parent = next((p for p in reversed(chemin) if propre(p) != t), '')
        if parent:
            return '%s — %s' % (propre(parent), t)
    return t


def charger_cours():
    for ch in sorted(BLOCS, key=lambda k: (ANNEE.get(k, 9), int(k))):
        blocs = BLOCS[ch]
        courant = None
        for i, b in enumerate(blocs):
            g = b.get('g')
            x = propre(b.get('x'))
            if b.get('dt'):
                x = propre(b['dt']) + ' : ' + propre(b.get('dd'))
            if not x:
                continue
            if g in TITRES:
                if courant:
                    vider(ch, courant)
                chemin = [p for p in (b.get('p') or [])[1:] if propre(p)]
                courant = {'b': i, 'titre': intitule(x, chemin), 'corps': [],
                           'chemin': ' › '.join(chemin)}
            elif courant:
                courant['corps'].append(x)
            else:
                courant = {'b': i, 'titre': TIT.get(ch, ''), 'corps': [x], 'chemin': ''}
        if courant:
            vider(ch, courant)


def vider(ch, s):
    texte = s['titre']
    if s['corps']:
        texte += ' — ' + ' '.join(s['corps'])
    ajouter('cours', ch, s['titre'], texte, ['ch', ch, s['b']], s['chemin'])


# ------------------------------------------------------------ 2. définitions
def charger_definitions():
    for cle, d in RECH['def'].items():
        ou = d.get('ou') or []
        renvoi = ['ch', str(ou[0][0]), ou[0][1]] if ou else None
        ch = str(ou[0][0]) if ou else None
        chs = ', '.join(sorted({LIB.get(str(o[0]), '') for o in ou[:6]} - {''}))
        ajouter('definition', ch, d.get('t') or cle,
                '%s : %s' % (d.get('t') or cle, d.get('d') or ''),
                renvoi or ['ch', ch or '1', 0],
                'Définition du cours · ' + chs)


# ---------------------------------------------------------------- 3. fiches
def charger_fiches():
    for f in FICHES:
        ch = str(f.get('ch') or '')
        if ch not in CH:
            continue
        ajouter('fiche', ch, propre(f.get('term')),
                '%s — %s' % (propre(f.get('term')), propre(f.get('def'))),
                ['fc', ch], 'Fiche · ' + (f.get('type') or ''))


# --------------------------------------------------------------- 4. résumés
CHAMPS_RES = [('q', 'Question directrice'), ('ess', 'L’essentiel'),
              ('ae', 'Auteurs et exemples'), ('arg', 'Arguments'),
              ('deb', 'Débats'), ('lien', 'Liens avec les autres chapitres'),
              ('min', 'En une minute')]


def charger_resumes():
    for ch, r in RESUMES['ch'].items():
        tit = RESUMES['titres'].get(ch, TIT.get(ch, ''))
        for cle, etiq in CHAMPS_RES:
            v = r.get(cle)
            if not v:
                continue
            if isinstance(v, list):
                v = ' '.join(propre(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))
                             for x in v)
            elif isinstance(v, dict):
                v = ' '.join('%s : %s' % (a, b) for a, b in v.items())
            ajouter('resume', ch, 'Résumé — %s · %s' % (tit, etiq), v,
                    ['re', ch], 'Résumé de chapitre')
        parties = r.get('parties') or []
        for p in parties:
            if isinstance(p, dict):
                t = propre(p.get('t') or p.get('titre') or '')
                c = p.get('c') or p.get('d') or p.get('texte') or ''
                if isinstance(c, list):
                    c = ' '.join(propre(x) for x in c)
                ajouter('resume', ch, 'Résumé — %s · %s' % (tit, t),
                        (t + ' — ' + propre(c)) if t else c,
                        ['re', ch], 'Résumé de chapitre')


# ------------------------------------------------------------ 5. Atlas
def charger_atlas():
    for c in ATLAS['chapitres']:
        ch = str(c['k'])
        for e in c.get('e') or []:
            t = '%s — %s' % (propre(e.get('n')), propre(e.get('ti')))
            corps = [propre(e.get('af'))]
            for cle in ('po', 'ct', 'ex', 'li', 'ap'):
                v = e.get(cle)
                if isinstance(v, str):
                    corps.append(propre(v))
                elif isinstance(v, list):
                    corps.append(' '.join(propre(x) for x in v if isinstance(x, str)))
            ajouter('atlas', ch, t, t + ' — ' + ' '.join(x for x in corps if x),
                    ['at', ch], 'Atlas des idées · ' + propre(e.get('c')))


# ------------------------------------------------------- 6. Autour d'une notion
def charger_autour():
    ens = {e['num']: e['titre'] for e in AUTOUR['ensembles']}
    for d in AUTOUR['dossiers']:
        if d.get('etat') != 'redige':
            continue
        cle, tit = d['cle'], propre(d.get('titre'))
        sous = 'Autour d’une notion · ' + propre(ens.get(d.get('ens'), ''))
        chs = [str(c['k']) for c in ((d.get('liens') or {}).get('ch') or [])]
        ch = chs[0] if chs else None
        base = [propre(d.get('defi')), propre(d.get('expl'))]
        ajouter('autour', ch, '%s — définition et raisonnement' % tit,
                '%s. %s' % (tit, ' '.join(x for x in base if x)), ['do', cle], sous)
        mec = ' '.join('%s : %s' % (propre(m.get('t')), propre(m.get('e')))
                       for m in (d.get('mec') or []))
        if mec:
            ajouter('autour', ch, '%s — mécanismes' % tit, mec, ['do', cle], sous)
        args = ' '.join('%s (conditions : %s ; limites : %s)'
                        % (propre(a.get('a')), propre(a.get('cond')), propre(a.get('lim')))
                        for a in (d.get('args') or []))
        if args:
            ajouter('autour', ch, '%s — arguments, conditions et limites' % tit,
                    args, ['do', cle], sous)
        crit = ' '.join('%s — réponse : %s' % (propre(c.get('t')), propre(c.get('rep')))
                        for c in (d.get('crit') or []))
        if crit:
            ajouter('autour', ch, '%s — critiques et débats' % tit, crit, ['do', cle], sous)
        aut = ' '.join('%s : %s %s' % (propre(a.get('n')), propre(a.get('i')), propre(a.get('p')))
                       for a in (d.get('aut') or []))
        if aut:
            ajouter('autour', ch, '%s — auteurs' % tit, aut, ['do', cle], sous)
        faits = ' '.join('%s (%s)' % (propre(f.get('f')), propre(f.get('p')))
                         for f in (d.get('faits') or []))
        if faits:
            ajouter('autour', ch, '%s — faits et chiffres' % tit, faits, ['do', cle], sous)
        diss = ' '.join('%s — %s %s %s' % (propre(s.get('q')), propre(s.get('f')),
                                           propre(s.get('r')), propre(s.get('ex')))
                        for s in (d.get('diss') or []))
        if diss:
            ajouter('autour', ch, '%s — en dissertation' % tit, diss, ['do', cle], sous)
        apo = ' '.join('%s (%s) : %s Comment le mobiliser : %s'
                       % (propre(a.get('pas')), propre(a.get('sec')),
                          propre(a.get('ap')), propre(a.get('mob')))
                       for a in (d.get('apo') or []))
        if apo:
            ajouter('autour', ch, '%s — apports des chapitres récents' % tit,
                    apo, ['do', cle], sous)


# ---------------------------------------------------------------- 7. sujets
def charger_sujets():
    for s in SUJETS:
        ch = str(s.get('chapter') or '')
        if ch not in CH:
            continue
        tit = propre(s.get('title'))
        ajouter('sujet', ch, 'Sujet — %s' % tit,
                '%s. Chapitres à mobiliser : %s. %s Problématique : %s'
                % (tit, propre(s.get('mobiliser')), propre(s.get('commentaire')),
                   propre(s.get('problematique'))),
                ['su', ch], 'Sujet de dissertation corrigé')
        plan = s.get('plan') or []
        if plan:
            ajouter('sujet', ch, 'Sujet — %s · plan détaillé' % tit,
                    '%s. Plan : %s Introduction : %s Conclusion : %s'
                    % (tit, ' '.join(propre(x) for x in plan),
                       propre(s.get('intro')), propre(s.get('conclusion'))),
                    ['su', ch], 'Sujet de dissertation corrigé')


# --------------------------------------------------------------- 8. auteurs
def charger_auteurs():
    for a in AUTEURS:
        nom = propre(a.get('name'))
        if not nom:
            continue
        corps = [nom, propre(a.get('dates')), propre(a.get('courant')),
                 propre(a.get('idea')), propre(a.get('detail'))]
        oe = a.get('oeuvres') or []
        if oe:
            corps.append('Œuvres : ' + ' ; '.join(propre(x) for x in oe))
        for cle in ('phrase', 'citation', 'mobiliser', 'exemple'):
            if a.get(cle):
                corps.append(propre(a[cle]))
        ajouter('auteur', None, nom, ' — '.join(x for x in corps if x),
                ['au', nom], 'Auteur · ' + propre(a.get('courant')))


# -------------------------------------------------------------- 9. chiffres
def charger_chiffres():
    for c in RECH['chf']:
        ch = str(c.get('c') or '')
        if ch not in CH:
            continue
        t = '%s %s' % (propre(c.get('v')), propre(c.get('u')))
        ajouter('chiffre', ch, t.strip(),
                '%s — %s, %s. %s %s' % (t, propre(c.get('z')), propre(c.get('p')),
                                        propre(c.get('d')),
                                        ' '.join(propre(k) for k in (c.get('k') or []))),
                ['ci', ch], 'Chiffre clé')


if __name__ == '__main__':
    charger_cours()
    charger_definitions()
    charger_fiches()
    charger_resumes()
    charger_atlas()
    charger_autour()
    charger_sujets()
    charger_auteurs()
    charger_chiffres()

    from collections import Counter
    n = Counter(p['fam'] for p in PASSAGES)
    sortie = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, 'corpus.json')
    meta = {'chapitres': {k: {'titre': TIT[k], 'lib': LIB[k], 'annee': ANNEE[k]}
                          for k in CH}}
    with open(sortie, 'w', encoding='utf-8') as f:
        json.dump({'meta': meta, 'passages': PASSAGES}, f, ensure_ascii=False)
    total = sum(len(p['texte']) for p in PASSAGES)
    print('passages : %d  (%.1f Mo de texte)' % (len(PASSAGES), total / 1048576))
    for fam, c in n.most_common():
        print('   %-12s %5d' % (fam, c))
    print('→ %s (%.1f Mo)' % (sortie, os.path.getsize(sortie) / 1048576))
