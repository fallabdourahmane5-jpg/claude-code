# -*- coding: utf-8 -*-
"""Deuxième passe : doublons de fond à l'intérieur d'un même chapitre,
seuils plus bas (les cartes d'un chapitre partagent déjà du vocabulaire)."""
import importlib, sys, itertools
from collections import defaultdict
sys.path.insert(0,'.')
import fc_base as F
NOMS = ['fc_ch%02d'%i for i in range(1,11)] + ['fc_ch%d'%i for i in range(21,27)]
par = defaultdict(list)
for n in NOMS:
    m = importlib.import_module(n)
    for k in m.L: par[k['ch']].append((n,k))
def mots(s): return set(F.mots(s))
def jac(a,b): return len(a&b)/len(a|b) if a and b else 0.0
tot=0
for ch, l in par.items():
    S=[(n,k,mots(k['q']),mots(k['r'])) for n,k in l]
    for a,b in itertools.combinations(range(len(S)),2):
        na,ka,qa,ra=S[a]; nb,kb,qb,rb=S[b]
        jq,jr=jac(qa,qb),jac(ra,rb)
        if (jq>=.50 and jr>=.40) or jq>=.70 or (jr>=.62 and len(ra)>6):
            tot+=1
            print(f"[ch{ch} q{jq:.2f} r{jr:.2f}]")
            print('  A:',ka['q']); print('     ',ka['r'][:110])
            print('  B:',kb['q']); print('     ',kb['r'][:110]); print()
print(tot,'paires internes')
