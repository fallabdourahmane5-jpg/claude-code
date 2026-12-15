# -*- coding: utf-8 -*-
"""Résolution des repères de passage en numéros de bloc.

`ap()` reçoit un fragment du titre réel d'une section du cours. Ce module le
retrouve dans blocs_bruts.json et renvoie le numéro de bloc, de façon que les
renvois pointent vers le passage précis et non vers le début du chapitre.

Un fragment introuvable, ou qui désigne plusieurs sections du même chapitre,
arrête le montage : c'est volontaire, un renvoi approximatif étant pire que pas
de renvoi du tout.
"""

import json
import os
import re
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
BLOCS = os.path.join(ICI, 'blocs_bruts.json')

_B = None


def _charger():
    global _B
    if _B is None:
        with open(BLOCS, encoding='utf-8') as f:
            _B = json.load(f)
    return _B


def nz(s):
    """Normalise : minuscules, sans accents, apostrophes unifiées, espaces
    réduits, ponctuation de bordure ignorée."""
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.replace('’', "'").replace('‘', "'")
    s = s.replace('«', '"').replace('»', '"')
    s = s.replace('—', '-').replace('–', '-').replace('−', '-')
    s = s.lower()
    s = re.sub(r'[^a-z0-9%]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def titres(ch):
    """Liste (index, texte) des blocs de titre d'un chapitre."""
    out = []
    for i, bl in enumerate(_charger()[str(ch)]):
        if bl.get('g') in ('h2', 'h3', 'h4'):
            out.append((i, bl.get('x') or ''))
    return out


def resoudre(ch, fragment):
    """Renvoie (index, titre complet) de la section désignée par `fragment`."""
    ch = str(ch)
    if ch not in _charger():
        raise SystemExit('chapitre inconnu : %s' % ch)
    cible = nz(fragment)
    if not cible:
        raise SystemExit('repère vide pour le chapitre %s' % ch)
    exacts = [(i, t) for i, t in titres(ch) if nz(t) == cible]
    if len(exacts) == 1:
        return exacts[0]
    if len(exacts) > 1:
        raise SystemExit('repère ambigu (%d titres identiques) ch.%s : %r'
                         % (len(exacts), ch, fragment))
    partiels = [(i, t) for i, t in titres(ch) if cible in nz(t)]
    if len(partiels) == 1:
        return partiels[0]
    if not partiels:
        raise SystemExit('repère introuvable ch.%s : %r' % (ch, fragment))
    raise SystemExit('repère ambigu (%d sections) ch.%s : %r\n  %s'
                     % (len(partiels), ch, fragment,
                        '\n  '.join('[%d] %s' % p for p in partiels[:8])))
