# -*- coding: utf-8 -*-
"""Socle d'écriture de la banque de quiz des chapitres 27 et 28.

Chaque question est ancrée sur un bloc du cours (`b`) et rattachée à la
sous-partie qui contient ce bloc. Le validateur vérifie l'ancrage, la
cohérence des réponses, la présence des justifications et la répartition des
positions de la bonne réponse dans les QCM.
"""
import collections
import io
import json
import random
import re
import unicodedata

import don78_sp

BLOCS = json.load(io.open('blocs_2728.json', encoding='utf-8'))
NIVEAUX = ('connaitre', 'comprendre', 'appliquer', 'raisonner')


def nz(s):
    s = unicodedata.normalize('NFD', str(s or '')).lower()
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9 ]+', ' ', s.replace('’', "'")).strip()


class Lot(object):
    def __init__(self, ch):
        self.ch = int(ch)
        self.Q = []
        self.n = 0

    # ------------------------------------------------------------- fabrique
    def _base(self, typ, sp, niv, b, q):
        assert niv in NIVEAUX, niv
        assert sp in {s['cle'] for s in don78_sp.SP[str(self.ch)]}, sp
        s = [x for x in don78_sp.SP[str(self.ch)] if x['cle'] == sp][0]
        assert s['a'] <= b < s['b'], (sp, b, s['a'], s['b'])
        assert 0 <= b < len(BLOCS[str(self.ch)]), (b, len(BLOCS[str(self.ch)]))
        self.n += 1
        return {'id': 'ch%d-q%03d' % (self.ch, self.n), 'ch': self.ch,
                'sp': sp, 'niv': niv, 'type': typ, 'q': q, 'b': b}

    def qcm(self, sp, niv, b, q, opts, ans, exp, why):
        assert len(opts) == 4, (q, len(opts))
        assert 0 <= ans < len(opts)
        assert len(why) == len(opts) - 1, (q, len(why), len(opts))
        d = self._base('qcm', sp, niv, b, q)
        d.update({'opts': list(opts), 'ans': ans, 'exp': exp, 'why': list(why)})
        self.Q.append(d)
        return d

    def qcmm(self, sp, niv, b, q, opts, ans, exp, why):
        assert 4 <= len(opts) <= 6, (q, len(opts))
        assert len(why) == len(opts), (q, len(why), len(opts))
        assert 2 <= len(ans) < len(opts), (q, ans)
        d = self._base('qcmm', sp, niv, b, q)
        d.update({'opts': list(opts), 'ans': sorted(ans), 'exp': exp,
                  'why': list(why)})
        self.Q.append(d)
        return d

    def vf(self, sp, niv, b, q, ans, exp, src=''):
        d = self._base('vf', sp, niv, b, q)
        d.update({'ans': bool(ans), 'exp': exp, 'src': src})
        self.Q.append(d)
        return d

    def assoc(self, sp, niv, b, q, paires, exp):
        assert 3 <= len(paires) <= 5, (q, len(paires))
        d = self._base('assoc', sp, niv, b, q)
        d.update({'ans': [list(p) for p in paires], 'exp': exp})
        self.Q.append(d)
        return d

    def ordre(self, sp, niv, b, q, etapes, exp):
        assert 4 <= len(etapes) <= 6, (q, len(etapes))
        d = self._base('ordre', sp, niv, b, q)
        d.update({'ans': list(etapes), 'exp': exp})
        self.Q.append(d)
        return d

    def courte(self, sp, niv, b, q, modele, cles, exp):
        assert len(modele) > 120, (q, len(modele))
        assert 3 <= len(cles) <= 5, (q, len(cles))
        d = self._base('courte', sp, niv, b, q)
        d.update({'ans': {'modele': modele,
                          'cles': [{'f': list(f), 'l': l} for (f, l) in cles]},
                  'exp': exp})
        self.Q.append(d)
        return d


def verifier(Q, ch, mini_par_sp=4):
    """Contrôles de forme. Renvoie la liste des points à reprendre."""
    pb = []
    cles = [s['cle'] for s in don78_sp.SP[str(ch)]]
    par_sp = collections.Counter(q['sp'] for q in Q)
    for c in cles:
        if par_sp[c] < mini_par_sp:
            pb.append('sous-partie peu couverte : %s (%d)' % (c, par_sp[c]))
    vus = {}
    for q in Q:
        k = nz(q['q'])
        if k in vus:
            pb.append('énoncé en double : ' + q['q'][:70])
        vus[k] = 1
        if len(q['q']) < 25:
            pb.append('énoncé trop court : ' + q['q'])
        if q['type'] in ('qcm', 'qcmm', 'vf', 'courte') and len(q.get('exp', '')) < 120:
            pb.append('corrigé trop court : ' + q['q'][:60])
        if q['type'] == 'qcm':
            if len(set(nz(o) for o in q['opts'])) != len(q['opts']):
                pb.append('propositions identiques : ' + q['q'][:60])
            for w in q['why']:
                if len(w) < 30:
                    pb.append('justification trop courte : ' + q['q'][:60])
        txt = BLOCS[str(ch)][q['b']]['x']
        if len(txt) < 12:
            pb.append('ancrage sur un bloc vide : %s (b=%d)' % (q['q'][:50], q['b']))
    # répartition des positions de bonne réponse
    pos = collections.Counter(q['ans'] for q in Q if q['type'] == 'qcm')
    tot = sum(pos.values())
    if tot:
        for i in range(4):
            part = pos[i] / tot
            if part < 0.15 or part > 0.35:
                pb.append('position %s déséquilibrée : %.0f %%' % ('ABCD'[i], part * 100))
    return pb


def bilan(Q, ch):
    par_sp = collections.Counter(q['sp'] for q in Q)
    par_t = collections.Counter(q['type'] for q in Q)
    par_n = collections.Counter(q['niv'] for q in Q)
    pos = collections.Counter(q['ans'] for q in Q if q['type'] == 'qcm')
    tot = sum(pos.values()) or 1
    print('ch %d : %d questions · %d/%d sous-parties couvertes'
          % (ch, len(Q), len([c for c in par_sp if par_sp[c]]),
             len(don78_sp.SP[str(ch)])))
    print('   types   : ' + ' · '.join('%s %d' % kv for kv in sorted(par_t.items())))
    print('   niveaux : ' + ' · '.join('%s %d' % kv for kv in sorted(par_n.items())))
    print('   bonne réponse : ' + ' · '.join(
        '%s %.0f %%' % ('ABCD'[i], pos[i] / tot * 100) for i in range(4)))
    creux = sorted((n, c) for c, n in par_sp.items())[:3]
    print('   sous-parties les moins couvertes : '
          + ' · '.join('%s (%d)' % (c, n) for n, c in creux))


def lot(ch):
    return Lot(ch)


def equilibrer(Q, graine=0):
    """Répartit la position de la bonne réponse des QCM entre A, B, C et D.

    Les propositions sont permutées en bloc : la justification d'une
    proposition fausse reste attachée à cette proposition (`why` est réindexé),
    de sorte que la validation et le corrigé suivent toujours le contenu de la
    bonne réponse. La permutation est déterministe pour une graine donnée.
    """
    r = random.Random(graine)
    qcms = [q for q in Q if q['type'] == 'qcm']
    cibles = [i % 4 for i in range(len(qcms))]
    r.shuffle(cibles)
    for q, cible in zip(qcms, cibles):
        ans, opts, why = q['ans'], q['opts'], q['why']
        pourquoi = {i: why[i if i < ans else i - 1]
                    for i in range(len(opts)) if i != ans}
        faux = [i for i in range(len(opts)) if i != ans]
        r.shuffle(faux)
        places = [p for p in range(len(opts)) if p != cible]
        ordre = {}
        ordre[cible] = ans
        for p, i in zip(places, faux):
            ordre[p] = i
        q['opts'] = [opts[ordre[p]] for p in range(len(opts))]
        q['ans'] = cible
        q['why'] = [pourquoi[ordre[p]] for p in range(len(opts)) if p != cible]
    return Q


def trouver(ch, motif, depuis=0, sp=None):
    """Indice du premier bloc dont le texte contient `motif` (expression
    régulière, sans accent ni casse). Permet d'ancrer une question sur un
    passage identifiable plutôt que sur un numéro."""
    L = BLOCS[str(ch)]
    a, b = depuis, len(L)
    if sp:
        s = [x for x in don78_sp.SP[str(ch)] if x['cle'] == sp][0]
        a, b = max(a, s['a']), s['b']
    r = re.compile(nz(motif))
    for i in range(a, b):
        if len(L[i]['x']) >= 12 and r.search(nz(L[i]['x'])):
            return i
    raise AssertionError('motif introuvable ch%s %r (sp=%s)' % (ch, motif, sp))
