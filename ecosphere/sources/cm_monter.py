# -*- coding: utf-8 -*-
"""Assemble les cartes interactives à partir des modules par chapitre."""
import importlib
import sys

import cm_base as B

ORDRE = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10',
         '21', '22', '23', '24', '25', '26', '27', '28', '29']

MODULES = sys.argv[1:] or ['cm_ch%s' % c for c in ORDRE]

cartes = []
for m in MODULES:
    mod = importlib.import_module(m)
    cartes.append(mod.C)

ordre = [c.ch for c in sorted(cartes, key=lambda c: ORDRE.index(c.ch))]
pb = B.monter(cartes, 'cm_data.json', ordre)
sys.exit(1 if pb else 0)
