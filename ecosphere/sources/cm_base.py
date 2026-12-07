# -*- coding: utf-8 -*-
"""Socle d'écriture des cartes mentales interactives (section « Cartes », v232).

Une carte de chapitre se compose de branches (le premier niveau, celui que
l'on voit sur la carte d'ensemble), de sous-branches (le deuxième niveau, qui
apparaît quand on ouvre une branche) et de schémas.

Chaque nœud porte une explication typée :
  notion     : définition, distinction avec une notion proche, exemple
  mecanisme  : point de départ, étapes et pourquoi chacune entraîne la
               suivante, résultat, hypothèses qui changent le résultat
  auteur     : idée précise, raisonnement, formulation mobilisable
  fait       : contexte, ce que le fait ou le chiffre permet d'illustrer
  partie     : idée centrale, enchaînement logique des sous-parties

Chaque nœud est ancré sur un bloc du cours : l'ancre est un motif de texte,
résolu en indice de bloc, de sorte qu'un lien ne puisse pas pointer dans le
vide. Le validateur refuse un nœud sans ancre, une explication incomplète, un
schéma orphelin ou une référence de schéma qui ne résout pas.
"""

import io
import json
import re
import unicodedata

BLOCS = json.load(io.open('blocs_bruts.json', encoding='utf-8'))

KINDS = ('notion', 'mecanisme', 'auteur', 'fait', 'partie')
SKINDS = ('chaine', 'compare', 'flux', 'frise', 'arbre')

# longueurs minimales : une explication doit expliquer
MIN = {'def': 90, 'dist': 60, 'ex': 40, 'dep': 30, 'et': 25, 'w': 40,
       'res': 40, 'hyp': 40, 'idee': 70, 'rais': 90, 'form': 70,
       'ctx': 70, 'ill': 70, 'pidee': 90, 'lien': 50, 'lect': 70,
       'pt': 25}


def nz(s):
    s = unicodedata.normalize('NFD', str(s or '')).lower()
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'[^a-z0-9 ]+', ' ', s.replace('’', "'"))
    # les espaces sont ramenés à un seul : une ancre ne doit pas dépendre de la
    # ponctuation qui sépare deux mots du cours
    return re.sub(r' +', ' ', s).strip()


def trouver(ch, motif, depuis=0):
    """Indice du premier bloc du chapitre dont le texte contient `motif`."""
    L = BLOCS[str(ch)]
    r = re.compile(nz(motif))
    for i in range(depuis, len(L)):
        if len(L[i]['x']) >= 12 and r.search(nz(L[i]['x'])):
            return i
    raise AssertionError('ancre introuvable ch%s : %r' % (ch, motif))


def texte(ch, b, n=160):
    return BLOCS[str(ch)][b]['x'][:n]


# =========================================================== explications
def notion(defi, dist=None, ex=None, pts=None, note=None):
    x = {'def': defi}
    if dist:
        x['dist'] = {'t': dist[0], 'e': dist[1]}
    if ex:
        x['ex'] = ex
    return _fin(x, pts, note)


def meca(dep, et, res, hyp=None, pts=None, note=None):
    x = {'dep': dep, 'et': [{'t': t, 'w': w} for (t, w) in et], 'res': res}
    if hyp:
        x['hyp'] = list(hyp)
    return _fin(x, pts, note)


def auteur(idee, rais, form=None, pts=None, note=None):
    x = {'idee': idee, 'rais': rais}
    if form:
        x['form'] = form
    return _fin(x, pts, note)


def fait(ctx, ill, pts=None, note=None):
    return _fin({'ctx': ctx, 'ill': ill}, pts, note)


def partie(idee, liens, pts=None, note=None):
    return _fin({'idee': idee, 'liens': list(liens)}, pts, note)


def _fin(x, pts, note):
    if pts:
        x['pts'] = list(pts)
    if note:
        x['note'] = note
    return x


KDE = {'def': 'notion', 'dep': 'mecanisme', 'idee': None, 'ctx': 'fait'}


def _kind(x):
    if 'def' in x:
        return 'notion'
    if 'dep' in x:
        return 'mecanisme'
    if 'ctx' in x:
        return 'fait'
    if 'liens' in x:
        return 'partie'
    if 'rais' in x:
        return 'auteur'
    raise AssertionError('type d’explication indéterminé : %r' % list(x))


# ================================================================ nœuds
class Carte(object):
    def __init__(self, ch, titre, sous, noyau):
        self.ch = str(ch)
        self.t = titre
        self.s = sous
        self.c = noyau
        self.br = []
        self.sc = []
        self._nb = 0
        self._ns = 0
        self._d = 0

    def zone(self, ancre=None):
        """Fixe le début de la section courante : les ancres suivantes sont
        cherchées à partir de là, pour qu'un motif répété dans l'introduction
        ne détourne pas le renvoi vers un autre passage du cours."""
        self._d = 0 if ancre is None else trouver(self.ch, ancre)
        return self._d

    # --------------------------------------------------------- branches
    def branche(self, titre, x, ancre, sous=(), schemas=(), transversal=False):
        self._nb += 1
        self._ns = 0
        b = {'i': 'b%d' % self._nb, 't': titre, 'k': _kind(x), 'x': x,
             'p': [self.ch, trouver(self.ch, ancre, self._d)], 'e': []}
        if transversal:
            # branche qui rassemble des éléments dispersés dans tout le cours :
            # ses ancres ne suivent pas l'ordre du chapitre
            b['tr'] = 1
        if schemas:
            b['g'] = list(schemas)
        for s in sous:
            b['e'].append(s)
        self.br.append(b)
        return b

    def sous(self, titre, x, ancre, schemas=(), depuis=None):
        self._ns += 1
        n = {'i': 'b%d-%d' % (self._nb + 1, self._ns), 't': titre,
             'k': _kind(x), 'x': x,
             'p': [self.ch, trouver(self.ch, ancre,
                                    self._d if depuis is None else depuis)]}
        if schemas:
            n['g'] = list(schemas)
        return n

    # ---------------------------------------------------------- schémas
    def schema(self, sid, titre, kind, data, lecture, ancre, depuis=0):
        assert kind in SKINDS, kind
        self.sc.append({'i': sid, 't': titre, 'k': kind, 'd': data,
                        'l': lecture,
                        'p': [self.ch, trouver(self.ch, ancre, depuis)]})

    # ------------------------------------------------------------ sortie
    def payload(self):
        br = [{k: v for (k, v) in b.items() if k != 'tr'} for b in self.br]
        return {'t': self.t, 's': self.s, 'c': self.c,
                'br': br, 'sc': self.sc}


# ---------------------------------------------- données des schémas
def chaine(etapes):
    return {'et': [{'t': t, 'w': w} for (t, w) in etapes]}


def compare(cols, lignes):
    return {'cols': list(cols),
            'lignes': [{'c': c, 'v': list(v)} for (c, v) in lignes]}


def flux(routes):
    return {'routes': [{'t': t, 'hops': [{'de': a, 'via': b, 'vers': c}
                                         for (a, b, c) in h]}
                       for (t, h) in routes]}


def frise(evts):
    return {'ev': [{'d': d, 't': t} for (d, t) in evts]}


def arbre(question, branches):
    return {'q': question, 'br': [{'c': c, 'r': r} for (c, r) in branches]}


# ============================================================ validateur
def _long(ou, cle, v, mini, erreurs):
    if not v or len(str(v).strip()) < mini:
        erreurs.append('%s · %s trop court (%d < %d)'
                       % (ou, cle, len(str(v or '')), mini))


def verifier(carte, mini_branches=4, mini_sous=2, mini_schemas=3):
    """Renvoie la liste des points à reprendre."""
    e = []
    ch = carte.ch
    nblocs = len(BLOCS[ch])
    ids = set()
    sids = {s['i'] for s in carte.sc}

    if len(carte.br) < mini_branches:
        e.append('ch%s · %d branches (< %d)' % (ch, len(carte.br), mini_branches))
    if len(carte.sc) < mini_schemas:
        e.append('ch%s · %d schémas (< %d)' % (ch, len(carte.sc), mini_schemas))
    _long('ch%s' % ch, 'sous-titre', carte.s, 110, e)

    vus_sch = set()
    for b in carte.br:
        ou = 'ch%s/%s « %s »' % (ch, b['i'], b['t'][:34])
        if b['i'] in ids:
            e.append(ou + ' · identifiant en double')
        ids.add(b['i'])
        if b['k'] != 'partie':
            e.append(ou + ' · une branche doit être de type partie')
        if len(b['t']) > 58:
            e.append(ou + ' · intitulé trop long pour la carte (%d)' % len(b['t']))
        _verif_x(ou, b['x'], b['k'], e)
        _verif_p(ou, b.get('p'), ch, nblocs, e)
        for g in b.get('g') or []:
            if g not in sids:
                e.append(ou + ' · schéma inconnu : ' + g)
            vus_sch.add(g)
        sous = b.get('e') or []
        for n in sous:
            if b.get('tr'):
                continue
            if n.get('p') and b.get('p') and int(n['p'][1]) < int(b['p'][1]) - 40:
                e.append('ch%s/%s « %s » · ancre en amont de sa branche (%d < %d)'
                         % (ch, n['i'], n['t'][:30], n['p'][1], b['p'][1]))
        if len(sous) < mini_sous:
            e.append(ou + ' · %d sous-branche(s) (< %d)' % (len(sous), mini_sous))
        nb_liens = len((b['x'] or {}).get('liens') or [])
        if nb_liens < min(2, len(sous)):
            e.append(ou + ' · enchaînement des sous-parties trop maigre')
        for n in sous:
            ou2 = 'ch%s/%s « %s »' % (ch, n['i'], n['t'][:34])
            if n['i'] in ids:
                e.append(ou2 + ' · identifiant en double')
            ids.add(n['i'])
            if n['k'] not in KINDS:
                e.append(ou2 + ' · type inconnu : ' + str(n['k']))
            if len(n['t']) > 62:
                e.append(ou2 + ' · intitulé trop long (%d)' % len(n['t']))
            _verif_x(ou2, n['x'], n['k'], e)
            _verif_p(ou2, n.get('p'), ch, nblocs, e)
            for g in n.get('g') or []:
                if g not in sids:
                    e.append(ou2 + ' · schéma inconnu : ' + g)
                vus_sch.add(g)

    for s in carte.sc:
        ou = 'ch%s/%s « %s »' % (ch, s['i'], s['t'][:34])
        if s['i'] not in vus_sch:
            e.append(ou + ' · schéma relié à aucune branche')
        _long(ou, 'lecture', s.get('l'), MIN['lect'], e)
        _verif_p(ou, s.get('p'), ch, nblocs, e)
        _verif_schema(ou, s, e)
    return e


def _verif_p(ou, p, ch, nblocs, e):
    if not p or len(p) != 2:
        e.append(ou + ' · ancre manquante')
        return
    if str(p[0]) != str(ch):
        e.append(ou + ' · ancre vers un autre chapitre')
    if not (0 <= int(p[1]) < nblocs):
        e.append(ou + ' · ancre hors du cours (%s)' % p[1])


def _verif_x(ou, x, k, e):
    if not isinstance(x, dict):
        e.append(ou + ' · explication absente')
        return
    if k == 'notion':
        _long(ou, 'définition', x.get('def'), MIN['def'], e)
        if x.get('dist'):
            _long(ou, 'distinction', x['dist'].get('e'), MIN['dist'], e)
            if not x['dist'].get('t'):
                e.append(ou + ' · distinction sans notion voisine')
        if x.get('ex'):
            _long(ou, 'exemple', x.get('ex'), MIN['ex'], e)
    elif k == 'mecanisme':
        _long(ou, 'point de départ', x.get('dep'), MIN['dep'], e)
        et = x.get('et') or []
        if len(et) < 3:
            e.append(ou + ' · %d étape(s), il en faut au moins 3' % len(et))
        for i, s in enumerate(et, 1):
            _long(ou + ' étape %d' % i, 'intitulé', s.get('t'), MIN['et'], e)
            _long(ou + ' étape %d' % i, 'pourquoi', s.get('w'), MIN['w'], e)
        _long(ou, 'résultat', x.get('res'), MIN['res'], e)
        hyp = x.get('hyp') or []
        if not hyp:
            e.append(ou + ' · aucune hypothèse qui change le résultat')
        for h in hyp:
            _long(ou, 'hypothèse', h, MIN['hyp'], e)
    elif k == 'auteur':
        _long(ou, 'idée', x.get('idee'), MIN['idee'], e)
        _long(ou, 'raisonnement', x.get('rais'), MIN['rais'], e)
        if x.get('form'):
            _long(ou, 'formulation', x.get('form'), MIN['form'], e)
    elif k == 'fait':
        _long(ou, 'contexte', x.get('ctx'), MIN['ctx'], e)
        _long(ou, 'illustration', x.get('ill'), MIN['ill'], e)
    elif k == 'partie':
        _long(ou, 'idée centrale', x.get('idee'), MIN['pidee'], e)
        for l in x.get('liens') or []:
            _long(ou, 'lien', l, MIN['lien'], e)
    for p in x.get('pts') or []:
        _long(ou, 'repère', p, MIN['pt'], e)


def _verif_schema(ou, s, e):
    d = s.get('d') or {}
    k = s['k']
    if k == 'chaine':
        et = d.get('et') or []
        if len(et) < 3:
            e.append(ou + ' · chaîne de %d étape(s)' % len(et))
        for x in et:
            _long(ou, 'étape', x.get('t'), 20, e)
    elif k == 'compare':
        if len(d.get('cols') or []) < 2:
            e.append(ou + ' · comparaison à moins de deux colonnes')
        if len(d.get('lignes') or []) < 3:
            e.append(ou + ' · comparaison à moins de trois lignes')
        for l in d.get('lignes') or []:
            if len(l.get('v') or []) != len(d.get('cols') or []):
                e.append(ou + ' · ligne « %s » mal remplie' % l.get('c'))
    elif k == 'flux':
        r = d.get('routes') or []
        if len(r) < 2:
            e.append(ou + ' · flux à moins de deux parcours')
        for x in r:
            if len(x.get('hops') or []) < 2:
                e.append(ou + ' · parcours « %s » trop court' % x.get('t'))
    elif k == 'frise':
        if len(d.get('ev') or []) < 4:
            e.append(ou + ' · frise de moins de quatre repères')
        for x in d.get('ev') or []:
            _long(ou, 'repère', x.get('t'), 25, e)
    elif k == 'arbre':
        _long(ou, 'question', d.get('q'), 40, e)
        if len(d.get('br') or []) < 2:
            e.append(ou + ' · arbre à moins de deux issues')
        for x in d.get('br') or []:
            _long(ou, 'issue', x.get('r'), 40, e)


# ================================================================ sortie
def monter(cartes, sortie='cm_data.json', ordre=None):
    ch = {}
    pb = []
    for c in cartes:
        pts = verifier(c)
        for p in pts:
            pb.append(p)
        ch[c.ch] = c.payload()
    if pb:
        for p in pb[:60]:
            print('  ⚠ ' + p)
        print('  %d point(s) à reprendre' % len(pb))
    ordre = ordre or sorted(ch, key=int)
    data = {'v': 232, 'ch': ch, 'ord': [str(k) for k in ordre]}
    io.open(sortie, 'w', encoding='utf-8').write(
        json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    nb = sum(len(c['br']) for c in ch.values())
    ns = sum(len(b.get('e') or []) for c in ch.values() for b in c['br'])
    nsc = sum(len(c['sc']) for c in ch.values())
    print('cartes écrites : %d chapitres · %d branches · %d sous-branches · %d schémas'
          % (len(ch), nb, ns, nsc))
    print('%s (%.0f Ko)' % (sortie, len(json.dumps(data, ensure_ascii=False).encode()) / 1024))
    return len(pb)
