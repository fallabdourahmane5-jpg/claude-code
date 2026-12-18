# -*- coding: utf-8 -*-
"""Recherche dans le corpus d'ÉcoSphère.

Index lexical BM25 construit en mémoire au démarrage du serveur, avec
quelques ajustements propres au corpus : prime au titre du passage, prime
à l'expression exacte, et possibilité de restreindre à un chapitre lorsque
la question part d'un passage précis.
"""

import json
import math
import re
import unicodedata
from collections import Counter, defaultdict

# mots trop fréquents pour discriminer quoi que ce soit
VIDES = set("""
a à afin ai aie ainsi alors annee annees après apres au aucun aucune auquel aussi
autre autres aux avaient avait avant avec avoir ayant bien c car ce ceci cela celle
celles celui cependant certain certaine certains ces cet cette ceux chacun chaque
chez ci comme commentd dans de dedans dehors deja déjà depuis des desquels deux
doit doivent donc dont du duquel elle elles en encore entre es est et eta etaient
etait etant etc ete etre être eux fait faire fais fait font furent haut hors ici il
ils j je jusqu jusque l la laquelle le lequel les lesquels leur leurs lors lorsque
lui m ma mais me meme même mes moi moins mon n ne ni non nos notre nous on ont ou
où par parce pas peu peut peuvent plus plusieurs plutot plutôt pour pourquoi pres
près puis qu quand que quel quelle quelles quels qui quoi s sa sans se selon sera
seront ses si sien soit son sont sous sur t ta te tel telle tels tes toi ton tous
tout toute toutes tres très tu un une vers vos votre vous y
""".split())

# suffixes rognés pour rapprocher les formes d'un même mot
SUFFIXES = ('issements', 'issement', 'ations', 'ation', 'ements', 'ement',
            'ements', 'aient', 'ances', 'ance', 'ences', 'ence', 'ions',
            'eurs', 'euse', 'elle', 'ives', 'ive', 'ers', 'ier', 'ees',
            'ent', 'ons', 'ant', 'eur', 'es', 'er', 'e', 's')


def sans_accents(t):
    t = unicodedata.normalize('NFD', t or '')
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return t.replace('\u2019', "'").replace('\u0153', 'oe').replace('\u00e6', 'ae')


def racine(m):
    if len(m) <= 4:
        return m
    for s in SUFFIXES:
        if len(m) - len(s) >= 4 and m.endswith(s):
            return m[:-len(s)]
    return m


def mots(t, garder_vides=False):
    t = sans_accents(str(t or '')).lower()
    bruts = re.findall(r"[a-z0-9]+(?:'[a-z]+)?", t)
    out = []
    for m in bruts:
        m = m.split("'")[-1] if "'" in m and len(m.split("'")[-1]) > 2 else m
        if len(m) < 2:
            continue
        if not garder_vides and m in VIDES:
            continue
        out.append(racine(m))
    return out


def texte_nz(t):
    """Forme comparable d'un texte, pour la prime à l'expression exacte."""
    return re.sub(r'[^a-z0-9 ]+', ' ', sans_accents(str(t or '')).lower())


class Index:
    """Index BM25 sur les passages du corpus."""

    K1 = 1.4
    B = 0.72
    # un passage de tel ou tel type n'a pas le même intérêt pour une question
    POIDS_FAM = {'cours': 1.00, 'autour': 0.98, 'definition': 0.96,
                 'resume': 0.94, 'atlas': 0.92, 'fiche': 0.88,
                 'sujet': 0.88, 'auteur': 0.90, 'chiffre': 0.86}

    def __init__(self, corpus):
        self.meta = corpus['meta']
        self.passages = corpus['passages']
        self.n = len(self.passages)
        self.post = defaultdict(list)      # terme → [(doc, fréquence), ...]
        self.lg = [0] * self.n
        self.tit = []                      # ensemble des racines du titre
        self.sac = []                      # ensemble des racines du passage
        self.cmp = []                      # texte comparable, pour l'expression
        for i, p in enumerate(self.passages):
            t = mots(p['titre'])
            c = mots(p['texte']) + t + t + mots(p.get('sous'))
            self.tit.append(set(t))
            self.sac.append(set(c))
            self.cmp.append(texte_nz(p['titre'] + ' ' + p['texte']))
            self.lg[i] = len(c)
            for m, f in Counter(c).items():
                self.post[m].append((i, f))
        self.moy = (sum(self.lg) / self.n) if self.n else 1.0
        self.idf = {}
        for m, lst in self.post.items():
            df = len(lst)
            self.idf[m] = math.log(1 + (self.n - df + 0.5) / (df + 0.5))
        self.par_cle = {}
        for i, p in enumerate(self.passages):
            r = p.get('renvoi') or []
            if len(r) >= 2 and r[0] in ('do', 'au'):
                self.par_cle.setdefault(str(r[1]), []).append(i)

    # ------------------------------------------------------------------
    def chercher(self, requete, k=14, chapitres=None, familles=None,
                 expression=None):
        """Renvoie les k passages les plus proches de la requête.

        chapitres  : restreint (sans exclure) à ces chapitres, par une prime
        familles   : ne garde que ces familles de passages
        expression : chaîne dont la présence littérale vaut une prime
        """
        termes = mots(requete)
        if not termes:
            return []
        poids = Counter(termes)
        score = defaultdict(float)
        for m, qf in poids.items():
            lst = self.post.get(m)
            if not lst:
                continue
            idf = self.idf[m]
            for i, f in lst:
                d = f * (self.K1 + 1) / (
                    f + self.K1 * (1 - self.B + self.B * self.lg[i] / self.moy))
                score[i] += idf * d * (1 + 0.25 * math.log(1 + qf))
        if not score:
            return []
        cibles = set(str(c) for c in (chapitres or []))
        rac = set(termes)
        exp = texte_nz(expression) if expression else ''
        exp = exp if len(exp) >= 12 else ''
        out = []
        for i, s in score.items():
            p = self.passages[i]
            if familles and p['fam'] not in familles:
                continue
            s *= self.POIDS_FAM.get(p['fam'], 0.9)
            # un passage qui couvre plusieurs notions de la question vaut mieux
            # qu'un passage qui en répète une seule : sans cela, « relance
            # budgétaire en changes fixes » ramène des passages sur la seule
            # relance budgétaire
            s *= 0.5 + 0.5 * (len(rac & self.sac[i]) / max(1, len(rac)))
            # et un titre qui porte les mots de la question vaut mieux qu'un corps
            couv = len(rac & self.tit[i]) / max(1, len(rac))
            s *= 1 + 0.55 * couv
            if cibles and p['ch'] in cibles:
                s *= 1.6
            if exp and exp in self.cmp[i]:
                s *= 1.8
            out.append((s, i))
        out.sort(key=lambda x: -x[0])
        # pas plus de trois passages du même renvoi, pour varier les sources
        vus, res = Counter(), []
        for s, i in out:
            p = self.passages[i]
            cle = json.dumps(p['renvoi'], ensure_ascii=False)
            if vus[cle] >= 2:
                continue
            vus[cle] += 1
            res.append(dict(p, score=round(s, 3)))
            if len(res) >= k:
                break
        return res

    def par_renvoi(self, renvoi):
        """Passages portant exactement ce renvoi (pour le contexte d'ouverture)."""
        cle = json.dumps(renvoi, ensure_ascii=False)
        return [p for p in self.passages
                if json.dumps(p['renvoi'], ensure_ascii=False) == cle]

    def chapitre(self, ch):
        return self.meta['chapitres'].get(str(ch))


def charger(chemin):
    with open(chemin, encoding='utf-8') as f:
        return Index(json.load(f))
