# -*- coding: utf-8 -*-
"""Section « Recherche » : indexation des chapitres 7 et 8 de deuxième année.

La charge est portée par `var D = {...};` au sein du bloc
<script id="eco-recherche-v218">. On la relit, on y ajoute :
  — les deux chapitres et leur nombre de blocs ;
  — les définitions rédigées des deux chapitres, ou, lorsque la notion est
    déjà définie ailleurs, un renvoi supplémentaire vers le nouveau passage ;
  — les sections, les formules et les faits datés des deux cours ;
  — les chiffres à retenir et les résumés approfondis ;
puis on la réécrit au format d'origine. Aucune rubrique ne s'appauvrit.
"""

import io
import json
import re
import sys
import unicodedata

import chif_f
import don27_notions
import don28_notions
import res2_27
import res2_28
import titres_ch2728

SRC = sys.argv[1] if len(sys.argv) > 1 else 'app_v231_res.html'
DST = sys.argv[2] if len(sys.argv) > 2 else 'app_v231_rech.html'

LIB = {'27': '2ᵉ année — ch.7', '28': '2ᵉ année — ch.8'}
TITRES = {'27': 'L’évolution du système monétaire international depuis le XIXe siècle',
          '28': 'Constitution et fonctionnement du marché mondial des capitaux'}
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
assert '27' not in D['ch'] and '28' not in D['ch'], 'chapitre déjà indexé'

# ----------------------------------------------------------- 1. chapitres
for c in ('27', '28'):
    assert c in B, 'chapitre absent de l’index des blocs : ' + c
    D['ch'][c] = {'t': TITRES[c], 'l': LIB[c], 'n': len(B[c]), 'a': 2}
    assert c not in D['ordre'] if 'ordre' in D else True

# Quelques notions nomment un raisonnement plutôt qu'une expression du cours :
# le renvoi est alors fixé sur le passage qui l'expose, et vérifié.
ANCRES = {
 ('27', 'Plan Keynes'): 1664,
 ('27', 'Dévaluation, dépréciation, réévaluation'): 1888,
 ('28', 'Haut et bas de la balance des paiements'): 51,
 ('28', 'Identité CC = S − I'): 626,
 ('28', 'Crise de change de première génération'): 849,
 ('28', 'Crise de change de deuxième génération'): 864,
 ('28', 'Crise de change de troisième génération'): 878,
}
for (c_, t_), b_ in ANCRES.items():
    assert 0 <= b_ < len(B[c_]), (c_, t_, b_)
    assert len(nz(B[c_][b_]['x'])) >= 12, (c_, t_, b_)


# --------------------------------------------------------- 2. définitions
NOTIONS = {'27': don27_notions.NOTIONS, '28': don28_notions.NOTIONS}
neuves, renvois_notion, sans_ancre = 0, 0, []
for c in ('27', '28'):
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
    for c in ('27', '28'):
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
for c in ('27', '28'):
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
 ('27', 538, 'Parité officielle livre sterling / franc sous l’étalon-or',
  '1 livre = 25,22 francs'),
 ('27', 525, 'Coût d’un règlement en devises après dépréciation du franc',
  '100 × 30 = 3 000 francs'),
 ('27', 1449, 'Valeur-or conservée par le dollar après la dévaluation de 1934',
  'Nouvelle valeur-or du dollar / ancienne valeur-or du dollar = 20,67 / 35 ≈ 0,5906'),
 ('27', 1444, 'Parité du dollar en or sous Bretton Woods',
  '1 once d’or = 35 dollars'),
 ('27', 2238, 'Position extérieure nette',
  'PEN = Avoirs extérieurs − Engagements extérieurs'),
 ('27', 2977, 'Solde courant et écart épargne-investissement',
  'CC = S − I, avec CC le solde courant, S l’épargne et I l’investissement'),
 ('28', 626, 'Solde courant et écart épargne-investissement, relation simplifiée',
  'CC = S − I'),
 ('28', 62, 'Taux d’autofinancement',
  'Taux d’autofinancement = (épargne brute / FBCF) × 100'),
 ('28', 121, 'Équation quantitative de la monnaie',
  'M × V = P × T'),
 ('28', 226, 'Ratio cours sur bénéfice',
  'Ratio cours/bénéfice = cours de l’action / bénéfice par action'),
 ('28', 638, 'Solde courant décomposé en soldes sectoriels',
  'X − M = (S − I) + (T − G)'),
 ('28', 844, 'Ratio d’endettement public',
  'Ratio d’endettement = dette publique / PIB'),
]
COURS = {'27': io.open('cours_ch27.html', encoding='utf-8').read(),
         '28': io.open('cours_ch28.html', encoding='utf-8').read()}
fml_av = len(D['fml'])
vus_fml = {nz(x['d']) for x in D['fml']}
for c, b, titre, f in FML:
    assert 0 <= b < len(B[c]), ('bloc hors bornes', c, b)
    assert len(nz(B[c][b]['x'])) >= 12, ('bloc sans texte', c, b)
    tete = nz(f).split(' = ')[0][:26]
    assert tete in nz(COURS[c]), ('formule absente du cours', c, f)
    if nz(f) in vus_fml:
        continue
    vus_fml.add(nz(f))
    D['fml'].append({'c': c, 'b': b, 't': court(titre, 90), 'd': court(f, 220)})

# -------------------------------------------------------------- 5. faits
RE_AN = re.compile(r'\b(1[5-9]\d\d|20[0-5]\d)\b')
fai_av = len(D['fai'])
vus_fai = {nz(x['d'])[:70] for x in D['fai']}
for c in ('27', '28'):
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
for c in ('27', '28'):
    for rang, liste in (('prio', chif_f.CH[c]['prio']), ('comp', chif_f.CH[c]['comp'])):
        for n, x in enumerate(liste, 1):
            assert T.get('%s%s%d' % (c, rang[0], n)), ('titre manquant', c, rang, n)
            D['chf'].append({'c': c, 'r': rang, 'v': court(x['v'], 90),
                             'u': court(x['u'], 110), 'z': court(x['z'], 60),
                             'p': court(x['p'], 60), 'd': court(x['d'], MAX_DEF),
                             'k': [court(z, 50) for z in x['k'][:8]]})

# ------------------------------------------------------------- 7. résumés
res_av = len(D['res'])
for c, mod in (('27', res2_27.R), ('28', res2_28.R)):
    v = mod[c]
    idees = [court(t, 120) for t in v['min']]
    D['res'].append({'c': c, 'q': court(v['q'], 320),
                     'd': court(v['ess'], 700), 'i': idees[:14]})

# ----------------------------------------------------------- contrôles
AP = {c: (len(v) if hasattr(v, '__len__') else v) for c, v in D.items()}
print('charge écrite :', AP)
for c in ('ch', 'def', 'sec', 'fml', 'fai', 'atl', 'chf', 'res'):
    assert AP[c] >= AV[c], ('rubrique appauvrie', c, AV[c], AP[c])
assert AP['ch'] == 18, AP['ch']
for c in ('27', '28'):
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
for c in ('27', '28'):
    nd = sum(1 for v in D['def'].values() if any(str(o[0]) == c for o in v['ou']))
    print('  ch.%s : %d définitions y renvoient · %d sections · %d faits'
          % (c, nd, sum(1 for x in D['sec'] if x['c'] == c),
             sum(1 for x in D['fai'] if x['c'] == c)))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s) / 1048576))
