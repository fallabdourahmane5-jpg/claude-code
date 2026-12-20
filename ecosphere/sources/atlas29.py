# -*- coding: utf-8 -*-
"""Atlas des idées — chapitre 9 de deuxième année : entrées et compléments."""

import at29a
import at29b

ENTREES = list(at29a.E) + list(at29b.E)

# Compléments de liens sur des entrées déjà présentes dans l'Atlas. Ces auteurs
# y figurent pour d'autres chapitres, et le cours du chapitre 9 justifie d'y
# renvoyer explicitement.
#   'ch' : chapitre de l'entrée à compléter · 'n' : nom exact de l'entrée
#   'li_ajout' : liens ajoutés s'ils sont absents
CORRECTIONS = [
    {'ch': 26, 'n': 'Robert Mundell',
     'li_ajout': [{
         'a': 'Bela Balassa', 'r': 'prolonge',
         't': "Le chapitre 9 de deuxième année montre comment le triangle "
              "d’incompatibilité commande l’enchaînement des degrés "
              "d’intégration : une fois les capitaux libérés par l’Acte unique "
              "de 1986, tenir des changes fixes imposait de renoncer à "
              "l’autonomie monétaire nationale, donc de passer à la monnaie "
              "unique."}]},
    {'ch': 24, 'n': 'Dani Rodrik',
     'li_ajout': [{
         'a': 'Thomas Piketty', 'r': 'complement',
         't': "Le chapitre 9 de deuxième année applique le triangle "
              "d’incompatibilité politique au Brexit : environ 70 % des "
              "électeurs les plus diplômés votent pour le maintien contre 25 % "
              "des moins diplômés, et Bloom et al. (2025) chiffrent la perte "
              "entre 6 et 8 % du PIB britannique."}]},
]
