# -*- coding: utf-8 -*-
"""Apports du chapitre 9 de 2ᵉ année à la section « Autour d'une notion ».

Applique aux dossiers existants les retouches déclarées dans pf_29a, pf_29b et
pf_29c : textes d'ensemble réécrits lorsque le chapitre modifie le fil du
raisonnement, ajouts de mécanismes, d'arguments, d'auteurs, de faits et de
sujets, liens de chapitre, notions voisines, et surtout les « apports » —
pour chaque passage précis du chapitre, ce qu'il apporte à la notion et
comment le mobiliser.

Le moteur de rendu n'est pas retouché : la rubrique « Apports des chapitres
récents », sa prise en compte par la recherche et l'étiquette « abordée
ponctuellement » ont été installées par patch_autour_peaufine.py. Les apports
déjà présents sont conservés, les nouveaux s'y ajoutent.
"""

import io
import json
import sys

import pf_base
import pf_rep

import pf_29a     # noqa: F401
import pf_29b     # noqa: F401
import pf_29c     # noqa: F401

from pf_base import MAJ, LIBCH, TITCH

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v238.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238_autour.html'

s = io.open(SRC, encoding='utf-8').read()

# --------------------------------------------------------------- charge utile
i = s.find('id="eco-autour-notion"')
assert i > 0, 'bloc « Autour d’une notion » introuvable'
j = s.find('var D = ', i)
assert j > 0, 'charge D introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var D = '):].rstrip()
assert brut.endswith(';')
D = json.loads(brut[:-1])
assert json.dumps(D, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la charge ne se réécrit pas à l’identique'

dos = {x['cle']: x for x in D['dossiers']}
print('dossiers lus : %d (%d ensembles)' % (len(dos), len(D['ensembles'])))

# ------------------------------------------------- contrôle des noms d'auteur
AUTEURS = set(json.load(io.open('vz_ref_auteurs29.json',
                                encoding='utf-8'))['auteurs'])


def nz(t):
    return ' '.join(str(t).lower().split())[:120]


CHAMPS = (('mec', 't'), ('args', 'a'), ('crit', 't'), ('aut', 'n'),
          ('faits', 'f'), ('diss', 'q'))

bilan = dict(dossiers=0, expl=0, defi=0, court=0, etat=0, ch=0, voisins=0,
             apports=0, deja=0, **{c: 0 for c, _ in CHAMPS})
inconnus = []

for cle, up in MAJ.items():
    x = dos.get(cle)
    assert x is not None, 'dossier inconnu : ' + cle
    bilan['dossiers'] += 1

    for champ in ('expl', 'defi', 'court'):
        if up[champ]:
            x[champ] = up[champ]
            bilan[champ] += 1
    if up['etat']:
        x['etat'] = up['etat']
        bilan['etat'] += 1
    if up['poids'] is not None:
        x['poids'] = up['poids']

    # --- corrections ciblées puis suppressions, sur les index d'origine
    for champ, _ in CHAMPS:
        rempl = up['fix'].get(champ) or {}
        retire = set(up['sup'].get(champ) or [])
        if not rempl and not retire:
            continue
        courant = x.get(champ)
        assert isinstance(courant, list), '%s : champ %s absent' % (cle, champ)
        for idx, item in rempl.items():
            assert 0 <= idx < len(courant), '%s : index %s hors de %s' % (cle, idx, champ)
            courant[idx] = item
        for idx in retire:
            assert 0 <= idx < len(courant), '%s : suppression %s hors de %s' % (cle, idx, champ)
        if retire:
            x[champ] = [it for n, it in enumerate(courant) if n not in retire]

    # --- ajouts, sans jamais dupliquer un item déjà présent
    for champ, cle_texte in CHAMPS:
        ajouts = up['add'].get(champ) or []
        if not ajouts:
            continue
        courant = x.get(champ)
        if not isinstance(courant, list):
            courant = []
            x[champ] = courant
        vus = {nz(it.get(cle_texte, '')) for it in courant if isinstance(it, dict)}
        for it in ajouts:
            if nz(it[cle_texte]) in vus:
                continue
            courant.append(dict(it))
            vus.add(nz(it[cle_texte]))
            bilan[champ] += 1

    # --- liens de chapitre
    liens = x.setdefault('liens', {})
    chs = liens.setdefault('ch', [])
    for N in up['ch']:
        if any(str(c.get('k')) == str(N) for c in chs):
            continue
        n = len(up['add'].get('mec') or []) + len(up['add'].get('aut') or [])
        n += len(up['add'].get('faits') or []) + len(up['add'].get('diss') or [])
        n += sum(1 for a in up['apports'] if a['ch'] == str(N))
        assert N in LIBCH, 'libellé de chapitre manquant : ' + N
        chs.append({'k': str(N), 'n': max(1, n), 'lib': LIBCH[N],
                    'titre': TITCH.get(N, '')})
        bilan['ch'] += 1

    # --- notions voisines
    vois = x.setdefault('voisins', [])
    for v in up['voisins']:
        assert v in dos, '%s : voisin inconnu %s' % (cle, v)
        if v != cle and v not in vois:
            vois.append(v)
            bilan['voisins'] += 1

    # --- apports : le repère est résolu en numéro de bloc, les anciens restent
    if up['apports']:
        apo = x.get('apo')
        if not isinstance(apo, list):
            apo = []
            x['apo'] = apo
        vus = {(a.get('ch'), nz(a.get('pas'))) for a in apo}
        for a in up['apports']:
            if (a['ch'], nz(a['pas'])) in vus:
                bilan['deja'] += 1
                continue
            b, titre = pf_rep.resoudre(a['ch'], a['rep'])
            apo.append({'ch': a['ch'], 'lib': LIBCH[a['ch']], 'b': b,
                        'sec': titre, 'pas': a['pas'], 'ap': a['ap'],
                        'mob': a['mob']})
            vus.add((a['ch'], nz(a['pas'])))
            bilan['apports'] += 1

    # --- contrôle : aucun auteur hors de la base de l'application
    for a in (x.get('aut') or []):
        if a.get('n') not in AUTEURS:
            inconnus.append('%s → %s' % (cle, a.get('n')))

if inconnus:
    raise SystemExit('auteurs absents de la base de l’application :\n  '
                     + '\n  '.join(sorted(set(inconnus))))

# les chapitres restent classés par poids décroissant
for x in D['dossiers']:
    ch = (x.get('liens') or {}).get('ch')
    if isinstance(ch, list):
        ch.sort(key=lambda c: -int(c.get('n') or 0))

neuf = 'var D = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';'
for interdit in ('</script>', '<script'):
    assert interdit not in neuf, 'la charge contient une balise de script'
s = s[:j] + neuf + s[k:]

io.open(DST, 'w', encoding='utf-8').write(s)

print('dossiers retouchés : %d' % bilan['dossiers'])
print('  textes d’ensemble : raisonnement %d · définition %d · résumé %d · état %d'
      % (bilan['expl'], bilan['defi'], bilan['court'], bilan['etat']))
print('  ajouts : mécanismes %d · arguments %d · auteurs %d · faits %d · sujets %d'
      % (bilan['mec'], bilan['args'], bilan['aut'], bilan['faits'], bilan['diss']))
print('  liens de chapitre %d · notions voisines %d' % (bilan['ch'], bilan['voisins']))
print('  apports ajoutés %d (déjà présents : %d)' % (bilan['apports'], bilan['deja']))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576.0))
