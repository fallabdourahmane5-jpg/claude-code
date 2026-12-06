# -*- coding: utf-8 -*-
"""Contrôle de forme des sujets de dissertation des chapitres 27 et 28."""
import importlib
import re
import sys

import don26_suj1

MODELE = set(don26_suj1.S1[0])
P = re.compile(r'^\s*[IVX]+\.\s')
SP = re.compile(r'^\s*[A-Z]\.\s')
AR = re.compile(r'^\s*\d+\)\s')


def verifier(S, nom):
    pb = []
    for s in S:
        t = s.get('title', '?')
        if set(s) != MODELE:
            pb.append('%s : champs %s' % (t[:48], set(s) ^ MODELE))
        p = [x for x in s['plan'] if P.match(x)]
        sp = [x for x in s['plan'] if SP.match(x) and not P.match(x)]
        ar = [x for x in s['plan'] if AR.match(x)]
        if (len(p), len(sp), len(ar)) != (3, 9, 27):
            pb.append('%s : plan %d/%d/%d' % (t[:48], len(p), len(sp), len(ar)))
        if len(s['plan']) != 39:
            pb.append('%s : %d items' % (t[:48], len(s['plan'])))
        for champ, mini in (('intro', 500), ('conclusion', 900),
                            ('problematique', 150), ('mobiliser', 150),
                            ('commentaire', 300)):
            if len(s[champ]) < mini:
                pb.append('%s : %s trop court (%d)' % (t[:48], champ, len(s[champ])))
        for x in s['plan']:
            if len(x) < 30:
                pb.append('%s : item trop court « %s »' % (t[:40], x))
    print('%-16s %2d sujets · %d points à reprendre' % (nom, len(S), len(pb)))
    for x in pb:
        print('   !', x)
    return pb


if __name__ == '__main__':
    total = []
    for nom in sys.argv[1:]:
        mod = importlib.import_module(nom)
        S = getattr(mod, [a for a in dir(mod) if a.startswith('S')][0])
        total += verifier(S, nom)
    print('%d points au total' % len(total))
