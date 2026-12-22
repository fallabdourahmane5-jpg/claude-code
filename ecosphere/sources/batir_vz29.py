# -*- coding: utf-8 -*-
"""Reconstruit les sept visualisations récentes en y intégrant le chapitre 9.

Reprend le montage de batir_neuf.py, avec deux changements : le chapitre 9 de
2ᵉ année entre dans le calcul des liens — texte du cours, fiches, Atlas,
sujets, auteurs — et les enrichissements déclarés dans vz_29.py sont appliqués
aux thèmes concernés avant le contrôle. Écrit vz_neuf29.json.
"""

import importlib
import io
import json
import re
import sys
import unicodedata

import vz_base
import vz_29

MODULES = ['vz_n%d' % i for i in range(1, 8)]

REF = json.load(io.open('vz_ref29.json', encoding='utf-8'))
BLOCS = json.load(io.open('blocs_bruts.json', encoding='utf-8'))

ORDRE = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10',
         '21', '22', '23', '24', '25', '26', '27', '28', '29']
LIBCH = {'21': '2ᵉ année — ch.1', '22': '2ᵉ année — ch.2',
         '23': '2ᵉ année — ch.3', '24': '2ᵉ année — ch.4',
         '25': '2ᵉ année — ch.5', '26': '2ᵉ année — ch.6',
         '27': '2ᵉ année — ch.7', '28': '2ᵉ année — ch.8',
         '29': '2ᵉ année — ch.9'}


def libch(k):
    return LIBCH.get(str(k), 'Chapitre ' + str(k))


def nz(s):
    s = unicodedata.normalize('NFD', str(s or '')).lower()
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.replace('’', "'").replace('‘', "'").replace('œ', 'oe')
    return re.sub(r'\s+', ' ', s)


TXT = {k: nz(' '.join(b['x'] for b in BLOCS[k])) for k in ORDRE}
TITRES = REF['ch_titres']
NOTIONS = {k: REF['notions'].get(k, []) for k in ORDRE}
AUTEURS = set(REF['auteurs'])
NAUT = {nz(a): a for a in REF['auteurs']}
DOS = {d['cle']: d for d in REF['dos']}
ATL = REF['atl']
SUJ = REF['sujets']


def auteur_ok(nom):
    return bool(nom) and (nom in AUTEURS or nz(nom) in NAUT)


def liens_de(termes):
    ex = [nz(t) for t in termes if nz(t)]
    chap = [(k, sum(TXT[k].count(x) for x in ex)) for k in ORDRE]
    chap = sorted([c for c in chap if c[1]], key=lambda t: -t[1])
    ch = [{'k': k, 'n': n, 'lib': libch(k), 'titre': TITRES.get(k, '')}
          for k, n in chap[:6]]
    fi, vus = [], set()
    for k in ORDRE:
        for t in NOTIONS[k]:
            if nz(t) in vus:
                continue
            if any(x in nz(t) for x in ex):
                fi.append({'k': k, 't': t})
                vus.add(nz(t))
    at = []
    for a in ATL:
        foin = nz(a['ti'] + ' ' + ' '.join(a.get('no') or []))
        if any(x in foin for x in ex):
            at.append({'k': a['k'], 'n': a['n'], 'ti': a['ti']})
    su = [{'id': s['id'], 'ch': s['ch'], 't': s['t']}
          for s in SUJ if any(x in nz(s['t']) for x in ex)]
    au, vua = [], set()
    for a in at:
        n = a['n']
        if n in vua or not auteur_ok(n):
            continue
        au.append(n)
        vua.add(n)
    return {'ch': ch, 'fi': fi[:8], 'at': at[:8], 'su': su[:6], 'au': au[:10]}


def appliquer(x, up):
    """Ajoute à un thème les nœuds, liens et clés de lecture du chapitre 9."""
    ids = {n['id'] for n in x['noeuds']}
    for n in up['noeuds']:
        assert n['id'] not in ids, '%s : nœud déjà présent %s' % (x['cle'], n['id'])
        x['noeuds'].append(n)
        ids.add(n['id'])
    for l in up['liens']:
        assert l['de'] in ids, '%s : lien depuis un nœud inconnu %s' % (x['cle'], l['de'])
        assert l['vers'] in ids, '%s : lien vers un nœud inconnu %s' % (x['cle'], l['vers'])
        paire = (l['de'], l['vers'])
        assert paire not in {(a['de'], a['vers']) for a in x['liens']}, \
            '%s : lien déjà présent %s → %s' % (x['cle'], l['de'], l['vers'])
        x['liens'].append(l)
    for vieux, neuf in up['lecture_remplace'].items():
        trouve = [i for i, (a, _) in enumerate(x['lecture']) if a == vieux]
        assert len(trouve) == 1, '%s : clé de lecture « %s » introuvable' % (x['cle'], vieux)
        x['lecture'][trouve[0]] = neuf
    for cl in up['lecture_ajout']:
        assert cl[0] not in [a for a, _ in x['lecture']], \
            '%s : clé de lecture en double « %s »' % (x['cle'], cl[0])
        x['lecture'].append(cl)
    if up['kicker']:
        x['kicker'] = up['kicker']
    if up['resume']:
        x['resume'] = up['resume']
    if up['bandes']:
        x['bandes'] = up['bandes']


def main():
    for m in MODULES:
        importlib.import_module(m)
    VISUS = vz_base.VISUS
    par_cle = {x['cle']: x for x in VISUS}

    for cle, up in vz_29.AJOUTS.items():
        assert cle in par_cle, 'visualisation inconnue : ' + cle
        appliquer(par_cle[cle], up)
    print('thèmes enrichis : %d sur %d' % (len(vz_29.AJOUTS), len(VISUS)))

    pb = vz_base.controler(VISUS, set(DOS), auteur_ok)
    if pb:
        print('PROBLÈMES (%d) :' % len(pb))
        for p in pb[:80]:
            print('   ', p)
        sys.exit(1)

    tot = {'ch': 0, 'fi': 0, 'at': 0, 'su': 0, 'au': 0, 'dos': 0}
    charge = []
    for x in VISUS:
        chs = {}
        noeuds = []
        for n in x['noeuds']:
            L = liens_de(n['termes'])
            for c in L['ch']:
                chs[c['k']] = chs.get(c['k'], 0) + c['n']
            dos = [{'cle': d, 't': DOS[d]['t'], 'ens': DOS[d]['ens']}
                   for d in n['dos']]
            for cle in tot:
                tot[cle] += len(dos) if cle == 'dos' else len(L[cle])
            m = dict(n)
            m.pop('termes', None)
            m['lk'] = dict(L)
            m['lk']['dos'] = dos
            noeuds.append(m)
        y = dict(x)
        y['noeuds'] = noeuds
        ordre = sorted(chs.items(), key=lambda t: -t[1])
        y['chapitres'] = [{'k': k, 'n': v, 'lib': libch(k)} for k, v in ordre[:6]]
        charge.append(y)

    json.dump(charge, io.open('vz_neuf29.json', 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))

    print('visualisations  : %d' % len(VISUS))
    print('nœuds           : %d' % sum(len(x['noeuds']) for x in VISUS))
    print('liens expliqués : %d' % sum(len(x['liens']) for x in VISUS))
    print('liens calculés  : chapitres %d · fiches %d · Atlas %d · sujets %d · '
          'auteurs %d · dossiers %d'
          % (tot['ch'], tot['fi'], tot['at'], tot['su'], tot['au'], tot['dos']))
    for x in charge:
        print('   %-26s %2d nœuds %2d liens  ch: %s'
              % (x['cle'], len(x['noeuds']), len(x['liens']),
                 ' '.join('%s(%d)' % (c['k'], c['n']) for c in x['chapitres'])))


if __name__ == '__main__':
    main()
