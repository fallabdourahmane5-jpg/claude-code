# -*- coding: utf-8 -*-
"""Atlas des idées : ajout du chapitre 9 de deuxième année (clé 29).

Le contenu de l'Atlas est une charge JSON compacte (`var DATA = {...};`) placée
dans le bloc <script id="eco-atlas-idees">. On la relit, on y insère le
chapitre, on complète quelques entrées existantes par des liens vers le nouveau
chapitre, puis on réécrit la charge au format d'origine.
"""

import json
import sys

import atlas29

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v238.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238_atl.html'

CHAP = {
    29: {'lib': '2ᵉ année — Chapitre 9',
         'titre': 'L’intégration européenne',
         'sous': ('Projet politique et cinq étapes de Balassa · système '
                  'politique hybride, budget, PAC et cohésion · concurrence et '
                  'Europe sociale · du serpent monétaire à l’euro, BCE et '
                  'policy mix asymétrique · zone monétaire optimale et chocs '
                  'asymétriques · crise des dettes souveraines, austérité et '
                  'tournant de 2020 · règles budgétaires réformées · '
                  'décrochage, productivité et financement de l’innovation.')},
}

REL = {'oppose': 'opposition'}

s = open(SRC, encoding='utf-8').read()

i = s.find('id="eco-atlas-idees"')
assert i > 0, 'bloc Atlas introuvable'
j = s.find('var DATA = ', i)
assert j > 0, 'charge DATA introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var DATA = '):].rstrip()
assert brut.endswith(';')
D = json.loads(brut[:-1])
assert json.dumps(D, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la charge Atlas ne se réécrit pas à l’identique'

cles = [int(c['k']) for c in D['chapitres']]
assert 29 not in cles, 'chapitre déjà présent dans l’Atlas'
print('Atlas lu : %d chapitres, %d idées'
      % (len(D['chapitres']), sum(len(c['e']) for c in D['chapitres'])))

# ------------------------------------------------------------- corrections
for cor in atlas29.CORRECTIONS:
    vus = 0
    for c in D['chapitres']:
        if int(c['k']) != cor['ch']:
            continue
        for x in c['e']:
            if x['n'] != cor['n']:
                continue
            deja = {l['a'] for l in x['li']}
            for l in cor.get('li_ajout', []):
                if l['a'] not in deja:
                    x['li'].append(dict(l))
            vus += 1
    assert vus >= 1, 'entrée introuvable : chapitre %d · %s' % (cor['ch'], cor['n'])
    print('complété : chapitre %-3d · %-26s (%d entrée(s))' % (cor['ch'], cor['n'], vus))

# ---------------------------------------------------------- nouveau chapitre
entrees = []
for x in atlas29.ENTREES:
    assert x['ch'] == 29, x['n']
    entrees.append({'n': x['n'], 'd': x['d'], 'c': x['c'], 'ti': x['ti'],
                    'af': x['af'], 'me': x['me'], 'ex': x['ex'],
                    'po': x['po'], 'di': x['di'], 'co': x['co'],
                    'ou': x['ou'], 'no': list(x['no']),
                    'li': [dict(l, r=REL.get(l['r'], l['r']))
                           for l in x['li']], 'ch': 29})
assert entrees
# le modèle de champs doit être exactement celui des chapitres déjà posés
modele = set(D['chapitres'][-1]['e'][0])
for x in entrees:
    assert set(x) == modele, set(x) ^ modele

D['chapitres'].append({'k': 29, 'annee': 2, 'lib': CHAP[29]['lib'],
                       'titre': CHAP[29]['titre'], 'sous': CHAP[29]['sous'],
                       'e': entrees})

# ------------------------------------------------------------- contrôles
noms = set()
for c in D['chapitres']:
    for x in c['e']:
        noms.add(x['n'])
orphelins = {}
for x in entrees:
    for l in x['li']:
        assert l['r'] in ('complement', 'opposition', 'prolonge'), l['r']
        if l['a'] not in noms:
            orphelins[l['a']] = orphelins.get(l['a'], 0) + 1
if orphelins:
    print('liens non cliquables (auteur absent de l’Atlas) : '
          + ', '.join('%s ×%d' % (a, n) for a, n in sorted(orphelins.items())))

neuf = 'var DATA = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';'
s = s[:j] + neuf + s[k:]

open(DST, 'w', encoding='utf-8').write(s)
print('Atlas écrit : %d chapitres, %d idées (dont %d pour le ch.29)'
      % (len(D['chapitres']), sum(len(c['e']) for c in D['chapitres']),
         len(entrees)))
print('%s -> %s (%.2f Mo)' % (SRC, DST, len(s.encode('utf-8')) / 1048576))
