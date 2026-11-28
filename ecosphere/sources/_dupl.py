# -*- coding: utf-8 -*-
"""Repère les doublons de fond : deux cartes qui demandent la même
information avec des mots différents."""
import importlib, sys, itertools
sys.path.insert(0,'.')
import fc_base as F

NOMS = ['fc_ch%02d'%i for i in range(1,11)] + ['fc_ch%d'%i for i in range(21,27)]
C = []
for n in NOMS:
    m = importlib.import_module(n)
    for k in m.L: C.append((n, k))

def mots(s): return set(F.mots(s))

def sig(k):
    return mots(k['q']) | mots(k['r'])

SIG = [(n, k, mots(k['q']), mots(k['r']), sig(k)) for n, k in C]

def jac(a, b):
    if not a or not b: return 0.0
    return len(a & b) / len(a | b)

# index inversé pour éviter 5 M de comparaisons
from collections import defaultdict
idx = defaultdict(list)
for i, (n,k,q,r,s) in enumerate(SIG):
    for w in s:
        idx[w].append(i)

vus = set()
pairs = []
for w, l in idx.items():
    if len(l) > 220: continue          # mots trop fréquents
    for a, b in itertools.combinations(l, 2):
        if (a,b) in vus: continue
        vus.add((a,b))
        na,ka,qa,ra,sa = SIG[a]; nb,kb,qb,rb,sb = SIG[b]
        jq, jr, js = jac(qa,qb), jac(ra,rb), jac(sa,sb)
        if js >= .60 or (jq >= .55 and jr >= .45) or jr >= .72:
            pairs.append((round(js,2), round(jq,2), round(jr,2), a, b))
pairs.sort(reverse=True)
print(len(pairs), 'paires suspectes\n')
for js,jq,jr,a,b in pairs[:200]:
    na,ka,_,_,_ = SIG[a]; nb,kb,_,_,_ = SIG[b]
    print(f"[{js} q{jq} r{jr}] ch{ka['ch']} / ch{kb['ch']}")
    print('  A:', ka['q'])
    print('     ', ka['r'][:120])
    print('  B:', kb['q'])
    print('     ', kb['r'][:120])
    print()
