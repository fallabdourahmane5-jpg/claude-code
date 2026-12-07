# -*- coding: utf-8 -*-
"""Affiche, pour un chapitre, la carte mentale existante et le plan du cours.

Sert de plan de travail à la rédaction d'une carte interactive : la carte
actuelle donne la structure et les idées, le plan du cours donne les ancres.

    python3 cm_vue.py 21            → carte + plan
    python3 cm_vue.py 21 bornes     → plan seul, avec les numéros de blocs
    python3 cm_vue.py 21 texte a b  → texte des blocs a à b
"""
import io
import json
import sys

V = json.load(io.open(
    '/tmp/claude-0/-home-user-claude-code/c0291a61-f762-553a-8cee-cee4697398a0'
    '/scratchpad/vmaps.json', encoding='utf-8'))
B = json.load(io.open('blocs_bruts.json', encoding='utf-8'))

ch = sys.argv[1]
mode = sys.argv[2] if len(sys.argv) > 2 else 'tout'

if mode == 'texte':
    a, b = int(sys.argv[3]), int(sys.argv[4])
    for i in range(a, min(b, len(B[ch]))):
        x = B[ch][i]
        if len(x['x']) > 6:
            print('%5d %-5s %s' % (i, x['g'], x['x'][:200]))
    sys.exit()

if mode in ('tout', 'carte'):
    v = V[ch]
    print('### CARTE ACTUELLE — ch%s · %s' % (ch, v.get('title')))
    print('    noyau :', v.get('core'))
    for b in v['branches']:
        n = len(b.get('children') or [])
        print('\n  [L1] %s   (%d sous)' % (b['title'], n))
        for c in b.get('children') or []:
            if isinstance(c, str):
                print('        [L2] %s' % c)
            else:
                print('        [L2] %s' % c['title'])
                for g in c.get('children') or []:
                    print('             · %s' % (g if isinstance(g, str) else g['title']))

if mode in ('tout', 'bornes', 'plan'):
    print('\n### PLAN DU COURS — ch%s (%d blocs)' % (ch, len(B[ch])))
    for i, x in enumerate(B[ch]):
        if x['g'] in ('h2', 'h3'):
            print('%5d %-3s %s' % (i, x['g'], x['x'][:110]))
