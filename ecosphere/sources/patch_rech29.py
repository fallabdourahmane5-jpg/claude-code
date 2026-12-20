# -*- coding: utf-8 -*-
"""Section « Recherche » : indexation du chapitre 9 de deuxième année.

La charge est portée par `var D = {...};` au sein du bloc
<script id="eco-recherche-v218">. On la relit, on y ajoute :
  — le chapitre et son nombre de blocs ;
  — les définitions rédigées du chapitre, ou, lorsque la notion est déjà
    définie ailleurs, un renvoi supplémentaire vers le nouveau passage ;
  — les sections, les formules et les faits datés du cours ;
  — les chiffres à retenir et les résumés approfondis ;
puis on la réécrit au format d'origine. Aucune rubrique ne s'appauvrit.
"""

import io
import json
import re
import sys
import unicodedata

import chif_g as chif_f
import don29_notions

import res2_29

import titres_ch29 as titres_ch2728

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v238.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v238_rech.html'

LIB = {'29': '2ᵉ année — ch.9'}
TITRES = {'29': 'L’intégration européenne'}
MAX_DEF = 520
MAX_TXT = 420

B = json.load(io.open('blocs_bruts.json', encoding='utf-8'))


# ------------------------------------------------------------ normalisation

def nz(s):
    s = unicodedata.normalize('NFD', str(s or '')).lower()
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.replace('’', "'").replace('‘', "'").replace('œ', 'oe').replace('æ', 'ae')
    return re.sub(r'\s+', ' ', s).strip()


def mots(s):
    t = re.sub(r"[^a-z0-9àâçéèêëîïôûùüÿ' ]+", ' ', nz(s)).replace("'", ' ')
    return [sing(w) for w in t.split() if len(w) > 1]


def sing(w):
    if len(w) > 5 and w.endswith('eaux'):
        return w[:-1]
    if len(w) > 5 and w.endswith('aux'):
        return w[:-3] + 'al'
    if len(w) > 5 and w.endswith('ail'):
        return w[:-3] + 'al'
    if len(w) > 3 and w.endswith('s') and not w.endswith('ss'):
        return w[:-1]
    return w


ARTICLE = re.compile(r'^(?:le|la|les|l|un|une|des|du|de|d|au|aux|ce|cet|'
                     r'cette|ces|son|sa|ses|leur|leurs|mon|notre)\b\s*')


def cle(s):
    t = ' '.join(mots(s))
    avant = None
    while t and t != avant:
        avant = t
        t = ARTICLE.sub('', t)
    return t or ' '.join(mots(s))


BRUIT = re.compile(
    r'^(introduction|conclusion|idee|idee cle|idee generale|idee centrale|'
    r'exemple|exemples|schema|formule|formules|document|lecture|remarque|'
    r'attention|definition|definitions|resume|synthese|rappel|cl|source|'
    r'reference|references|graphique|tableau|plan|sommaire|transition|'
    r'mot cle a retenir|a retenir|mots cles|point|points|bilan|'
    r'consequence graphique|cas general|cas particulier|le principe|'
    r'principe|le mecanisme|mecanisme|la logique|logique|objectif|objectifs|'
    r'constat|probleme|enjeu|enjeux|limite|limites|critique|critiques|'
    r'pourquoi|comment|en resume|au total|donc|ainsi|mais|or)$')

MARQUE = re.compile(r'^\s*(?:[IVXLC]{1,6}\.|[A-Z]{1,2}\.|\d{1,3}\s*[-.)])\s*')


def titre_propre(s):
    return MARQUE.sub('', str(s or '')).strip(' :·—–-’\'"')


def court(s, n=MAX_TXT):
    s = ' '.join(str(s or '').split())
    return s if len(s) <= n else s[:n - 1].rsplit(' ', 1)[0] + '…'


# --------------------------------------------------------------- repérage

def rx_terme(t):
    return re.compile(r'(?<![a-z0-9])' + re.escape(nz(t)) + r'(?![a-z0-9])')


def premier_bloc(ch, terme):
    """Premier bloc du chapitre qui porte l'expression : encadré de définition
    ou intitulé de section de préférence, sinon premier passage développé.
    Les intitulés de niveau inférieur et les passages courts ne sont retenus
    qu'à défaut, pour qu'un renvoi conduise toujours au passage le plus
    explicite."""
    rx = rx_terme(terme)
    rang = {}
    for i, x in enumerate(B[ch]):
        if not rx.search(nz(x['x'])):
            continue
        if x['g'] == 'db':
            return i
        if x['g'] in ('h2', 'h3'):
            rang.setdefault(1, i)
        elif x['g'] in ('h4', 'h5'):
            rang.setdefault(2, i)
        elif len(x['x']) > 60:
            rang.setdefault(3, i)
        else:
            rang.setdefault(4, i)
    for n in (1, 2, 3, 4):
        if n in rang:
            return rang[n]
    return -1


MOTS_VIDES = set("""a au aux avec ce ces dans de des du elle en et eux il ils
la le les leur lui mais me meme mes moi mon ne nos notre nous on ou par pas
pour qu que qui sa se ses son sur ta te tes toi ton tu un une vos votre vous
est sont ete etre avoir quel quelle quels quelles quoi comment pourquoi entre
selon chez sans sous plus moins tres bien aussi donc or ni car lorsque quand
si alors ainsi cette cet leurs trois quatre deux cinq""".split())


def pleins(s):
    return [w for w in mots(s) if w not in MOTS_VIDES and len(w) > 3]


def ancrer(ch, terme, defi=''):
    """Bloc vers lequel le renvoi doit conduire. L'expression exacte est
    cherchée d'abord ; à défaut, le bloc qui partage le plus de mots pleins
    avec l'intitulé de la notion, puis avec sa définition."""
    b = premier_bloc(ch, terme)
    if b >= 0:
        return b
    for source in (terme, defi):
        cles = set(pleins(source))
        if len(cles) < 2:
            continue
        best, score_max = -1, 0
        for i, x in enumerate(B[ch]):
            if len(x['x']) < 25:
                continue
            m = set(mots(x['x']))
            n = len(cles & m)
            if n < 2 or n < min(2, len(cles)):
                continue
            prime = 2 if x['g'] in ('h2', 'h3', 'db') else (1 if x['g'] in ('h4', 'h5') else 0)
            sc = n * 10 + prime
            if sc > score_max:
                best, score_max = i, sc
        if best >= 0:
            return best
    return -1


def occurrences(ch, terme):
    rx = rx_terme(terme)
    return sum(len(rx.findall(nz(x['x']))) for x in B[ch])


# ------------------------------------------------------------- relecture

s = io.open(SRC, encoding='utf-8').read()
i = s.find('id="eco-recherche-v218"')
assert i > 0, 'bloc « Recherche » introuvable'
j = s.find('var D = ', i)
assert j > 0, 'charge D introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var D = '):].rstrip()
assert brut.endswith(';')
D = json.loads(brut[:-1])
assert json.dumps(D, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la charge ne se réécrit pas à l’identique'

AV = {c: (len(v) if hasattr(v, '__len__') else v) for c, v in D.items()}
print('charge lue :', AV)
assert '29' not in D['ch'], 'chapitre déjà indexé'

# ----------------------------------------------------------- 1. chapitres
for c in ('29',):
    assert c in B, 'chapitre absent de l’index des blocs : ' + c
    D['ch'][c] = {'t': TITRES[c], 'l': LIB[c], 'n': len(B[c]), 'a': 2}
    assert c not in D['ordre'] if 'ordre' in D else True

# Quelques notions nomment un raisonnement plutôt qu'une expression du cours :
# le renvoi est alors fixé sur le passage qui l'expose, et vérifié.
ANCRES = {}
for (c_, t_), b_ in ANCRES.items():
    assert 0 <= b_ < len(B[c_]), (c_, t_, b_)
    assert len(nz(B[c_][b_]['x'])) >= 12, (c_, t_, b_)


# --------------------------------------------------------- 2. définitions
NOTIONS = {'29': don29_notions.NOTIONS}
neuves, renvois_notion, sans_ancre = 0, 0, []
for c in ('29',):
    for terme, defi in NOTIONS[c]:
        k_ = cle(terme)
        b = ANCRES.get((c, terme)) or ancrer(c, terme, defi)
        if b < 0:
            # la notion est définie dans une boîte que l'énumération ne retient
            # pas : on ancre sur la section qui l'introduit
            sans_ancre.append((c, terme))
            continue
        v = D['def'].get(k_)
        if v:
            if not any(str(o[0]) == c for o in v['ou']):
                v['ou'].append([c, b])
                renvois_notion += 1
            continue
        D['def'][k_] = {'t': terme, 'd': court(defi, 1100), 'o': ['redigee'],
                        'ou': [[c, b]], 'al': []}
        neuves += 1

# définitions déjà écrites qui s'appliquent aussi aux nouveaux chapitres :
# on ajoute le renvoi vers le passage pertinent plutôt qu'un doublon
renvois_existants = 0
for k_, v in D['def'].items():
    cibles = [nz(v['t'])] + [a for a in (v.get('al') or [])]
    for c in ('29',):
        if any(str(o[0]) == c for o in v['ou']):
            continue
        if occurrences(c, v['t']) < 2:
            continue
        b = premier_bloc(c, v['t'])
        if b >= 0:
            v['ou'].append([c, b])
            renvois_existants += 1

# ----------------------------------------------------------- 3. sections
sec_av = len(D['sec'])
for c in ('29',):
    for i, x in enumerate(B[c]):
        if x['g'] not in ('h2', 'h3'):
            continue
        t = titre_propre(x['x'])
        if len(t) < 4 or BRUIT.match(nz(t)):
            continue
        D['sec'].append({'c': c, 'b': i, 'n': 1 if x['g'] == 'h2' else 2,
                         't': court(t, 120),
                         'p': court(' › '.join(y for y in x['p'][:2] if y), 150)})

# ----------------------------------------------------------- 4. formules
FML = [
 ('29', None, 'Coût salarial unitaire',
  'Coût salarial unitaire = coût du travail / productivité du travail'),
 ('29', None, 'Solde courant et écart épargne-investissement',
  'CC = S − I'),
 ('29', None, 'Solde courant décomposé en soldes sectoriels',
  'CC = (S privée − I) + (T − G)'),
 ('29', None, 'Taux d’intérêt réel approché',
  'Taux d’intérêt réel ≈ taux d’intérêt nominal − taux d’inflation'),
 ('29', None, 'Ratio de dette publique',
  'Ratio de dette publique = encours de la dette publique / PIB × 100'),
 ('29', None, 'Effet boule de neige de la dette publique',
  'Variation du ratio de dette ≈ (i − g) × d − solde primaire'),
 ('29', None, 'Spread souverain',
  'Spread souverain = taux d’intérêt souverain national − taux d’intérêt souverain allemand'),
 ('29', None, 'Output gap',
  'Output gap = (PIB effectif − PIB potentiel) / PIB potentiel × 100'),
 ('29', None, 'Multiplicateur keynésien en économie ouverte',
  'k = 1 / (1 − c + m), avec c la propension marginale à consommer et m la propension marginale à importer'),
 ('29', None, 'Décomposition du solde public',
  'Solde public effectif = solde structurel + solde conjoncturel + mesures temporaires'),
 ('29', None, 'Position extérieure nette',
  'PEN = actifs financiers extérieurs − engagements financiers extérieurs'),
 ('29', None, 'Règle des 70',
  'Temps de doublement ≈ 70 / taux de croissance annuel en %'),
]

COURS = {'29': io.open('cours_ch29.html', encoding='utf-8').read()}
fml_av = len(D['fml'])
vus_fml = {nz(x['d']) for x in D['fml']}
for c, b, titre, f in FML:
    tete = nz(f).split(' = ')[0][:26]
    assert tete in nz(COURS[c]), ('formule absente du cours', c, f)
    if b is None:
        b = ancrer(c, tete, f)
        assert b >= 0, ('formule non ancrée', c, f)
    assert 0 <= b < len(B[c]), ('bloc hors bornes', c, b)
    assert len(nz(B[c][b]['x'])) >= 12, ('bloc sans texte', c, b)
    if nz(f) in vus_fml:
        continue
    vus_fml.add(nz(f))
    D['fml'].append({'c': c, 'b': b, 't': court(titre, 90), 'd': court(f, 220)})

# -------------------------------------------------------------- 5. faits
RE_AN = re.compile(r'\b(1[5-9]\d\d|20[0-5]\d)\b')
fai_av = len(D['fai'])
vus_fai = {nz(x['d'])[:70] for x in D['fai']}
for c in ('29',):
    for i, x in enumerate(B[c]):
        if x['g'] not in ('p', 'li', 'db'):
            continue
        txt = ' '.join(x['x'].split())
        if not (55 <= len(txt) <= 500):
            continue
        ans = RE_AN.findall(txt)
        if not ans:
            continue
        cl = nz(txt)[:70]
        if cl in vus_fai:
            continue
        vus_fai.add(cl)
        D['fai'].append({'c': c, 'b': i, 'an': int(ans[0]),
                         'd': court(txt, 380),
                         'p': court(' › '.join(y for y in x['p'][:2] if y), 120)})

# ------------------------------------------------------------ 6. chiffres
chf_av = len(D['chf'])
T = titres_ch2728.T
for c in ('29',):
    for rang, liste in (('prio', chif_f.CH[c]['prio']), ('comp', chif_f.CH[c]['comp'])):
        for n, x in enumerate(liste, 1):
            assert T.get('%s%s%d' % (c, rang[0], n)), ('titre manquant', c, rang, n)
            D['chf'].append({'c': c, 'r': rang, 'v': court(x['v'], 90),
                             'u': court(x['u'], 110), 'z': court(x['z'], 60),
                             'p': court(x['p'], 60), 'd': court(x['d'], MAX_DEF),
                             'k': [court(z, 50) for z in x['k'][:8]]})

# ------------------------------------------------------------- 7. résumés
res_av = len(D['res'])
for c, mod in (('29', res2_29.R),):
    v = mod[c]
    idees = [court(t, 120) for t in v['min']]
    D['res'].append({'c': c, 'q': court(v['q'], 320),
                     'd': court(v['ess'], 700), 'i': idees[:14]})

# ----------------------------------------------------------- contrôles
AP = {c: (len(v) if hasattr(v, '__len__') else v) for c, v in D.items()}
print('charge écrite :', AP)
for c in ('ch', 'def', 'sec', 'fml', 'fai', 'atl', 'chf', 'res'):
    assert AP[c] >= AV[c], ('rubrique appauvrie', c, AV[c], AP[c])
assert AP['ch'] == 19, AP['ch']
for c in ('29',):
    assert D['ch'][c]['a'] == 2
for c, v in D['def'].items():
    for ou in v['ou']:
        assert str(ou[0]) in D['ch'], (c, ou)
        assert 0 <= ou[1] < D['ch'][str(ou[0])]['n'], ('renvoi hors bornes', c, ou)
for nom in ('sec', 'fml', 'fai'):
    for x in D[nom]:
        assert str(x['c']) in D['ch'], (nom, x)
        assert 0 <= x['b'] < D['ch'][str(x['c'])]['n'], ('renvoi hors bornes', nom, x)

neuf = 'var D = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';'
s = s[:j] + neuf + s[k:]
io.open(DST, 'w', encoding='utf-8').write(s)

print('définitions   : %d nouvelles · %d renvois depuis une notion · '
      '%d renvois ajoutés à des définitions existantes'
      % (neuves, renvois_notion, renvois_existants))
if sans_ancre:
    print('notions sans ancrage (non indexées) : %d — %s'
          % (len(sans_ancre), ', '.join(t for _, t in sans_ancre[:8])))
print('sections      : +%d' % (len(D['sec']) - sec_av))
print('formules      : +%d' % (len(D['fml']) - fml_av))
print('faits datés   : +%d' % (len(D['fai']) - fai_av))
print('chiffres      : +%d' % (len(D['chf']) - chf_av))
print('résumés       : +%d' % (len(D['res']) - res_av))
for c in ('29',):
    nd = sum(1 for v in D['def'].values() if any(str(o[0]) == c for o in v['ou']))
    print('  ch.%s : %d définitions y renvoient · %d sections · %d faits'
          % (c, nd, sum(1 for x in D['sec'] if x['c'] == c),
             sum(1 for x in D['fai'] if x['c'] == c)))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s) / 1048576))
