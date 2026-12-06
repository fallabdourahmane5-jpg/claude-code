# -*- coding: utf-8 -*-
"""Atlas des idées — chapitres 7 et 8 de deuxième année : entrées complètes."""

import at27a
import at27b
import at28a
import at28b

ENTREES = list(at27a.E) + list(at27b.E) + list(at28a.E) + list(at28b.E)

# Compléments de liens sur des entrées déjà présentes dans l'Atlas : ces
# auteurs y figurent pour d'autres chapitres, et le document de cours justifie
# d'y renvoyer explicitement vers les chapitres 7 et 8.
#   'ch' : chapitre de l'entrée à compléter · 'n' : nom exact de l'entrée
#   'li_ajout' : liens ajoutés s'ils sont absents
CORRECTIONS = [
    {'ch': 24, 'n': 'Charles Kindleberger',
     'li_ajout': [{
         'a': 'Robert Triffin', 'r': 'prolonge',
         't': "Le chapitre 7 de deuxième année donne un contenu monétaire à "
              "la stabilité hégémonique : l’émetteur de la monnaie clé assure "
              "de fait la fonction de prêteur en dernier ressort — lignes de "
              "swap de la Réserve fédérale en 2008-2009 — mais le dilemme de "
              "Triffin montre que cette fourniture de liquidité mine à terme "
              "la confiance dans l’actif de réserve."}]},
    {'ch': 26, 'n': 'Carmen Reinhart',
     'li_ajout': [{
         'a': 'Paul Krugman', 'r': 'prolonge',
         't': "Le chapitre 8 de deuxième année classe les crises de change en "
              "trois générations — Krugman 1979, Obstfeld 1994, Krugman 1998 — "
              "et rapproche la fréquence des crises bancaires de la mobilité "
              "internationale des capitaux : la vulnérabilité précède toujours "
              "le déclencheur."}]},
    {'ch': 21, 'n': 'Hélène Rey',
     'li_ajout': [{
         'a': 'Gita Gopinath', 'r': 'prolonge',
         't': "Les chapitres 7 et 8 de deuxième année font des contrôles "
              "ciblés un instrument prudentiel : Rey réduit en 2015 le "
              "trilemme à un dilemme, et Gopinath soutient en 2019 que "
              "l’encadrement des entrées de capitaux se justifie lorsque des "
              "financements étrangers trop faciles encouragent l’endettement."}]},
    {'ch': 25, 'n': 'Henri Bourguinat',
     'li_ajout': [{
         'a': 'Pierre-Noël Giraud', 'r': 'prolonge',
         't': "Le chapitre 8 de deuxième année reprend les trois stades de "
              "Bourguinat — endettement, marchés financiers, spéculation — et "
              "les relie à l’analyse de Giraud : la valeur d’un actif dépend "
              "des revenus futurs attendus, et le crédit amplifie toute "
              "révision d’anticipations."}]},
    {'ch': 21, 'n': 'Robert Lucas',
     'li_ajout': [{
         'a': 'Eugene Fama', 'r': 'complement',
         't': "Le chapitre 8 de deuxième année oppose les deux propositions : "
              "l’efficience informationnelle de Fama porte sur l’information "
              "contenue dans les prix, tandis que le paradoxe de Lucas montre "
              "que le capital ne va pas là où il est rare. Un marché efficient "
              "n’assure donc pas une allocation optimale."}]},
    {'ch': 26, 'n': 'Dominique Plihon',
     'li_ajout': [{
         'a': 'Barry Eichengreen', 'r': 'prolonge',
         't': "Le chapitre 7 de deuxième année part des trois fonctions du "
              "système monétaire international énoncées par Plihon — "
              "circulation des monnaies, ajustement des balances des "
              "paiements, alimentation en liquidités — pour lire la succession "
              "des régimes de l’étalon-or au flottement."}]},
    {'ch': 2, 'n': 'Éric Monnet',
     'li_ajout': [{
         'a': 'Barry Eichengreen', 'r': 'prolonge',
         't': "Le chapitre 7 de deuxième année mobilise l’histoire monétaire "
              "pour montrer que l’étalon-or n’a jamais été aussi automatique "
              "que son principe : les banques centrales pouvaient neutraliser "
              "partiellement les mouvements d’or, et la Banque d’Angleterre a "
              "joué un rôle central dans son fonctionnement effectif."}]},
    {'ch': 8, 'n': 'Joseph Schumpeter',
     'li_ajout': [{
         'a': 'Jézabel Couppey-Soubeyran', 'r': 'prolonge',
         't': "Le chapitre 8 de deuxième année fait du crédit la condition de "
              "l’innovation : une jeune entreprise sans revenus établis ni "
              "garanties ne peut autofinancer son projet, de sorte que "
              "l’incertitude du résultat, les délais longs et l’immatérialité "
              "des actifs rendent le financement privé insuffisant."}]},
    {'ch': 25, 'n': 'John Hicks',
     'li_ajout': [{
         'a': 'Henri Bourguinat', 'r': 'prolonge',
         't': "Le chapitre 8 de deuxième année replace la préférence pour la "
              "liquidité dans le fonctionnement des marchés de capitaux : "
              "organiser la liquidité, c’est permettre de vendre un titre sans "
              "attendre son échéance, ce qui abaisse le coût du financement."}]},
    {'ch': 22, 'n': 'Pierre-Noël Giraud',
     'li_ajout': [{
         'a': 'Eugene Fama', 'r': 'opposition',
         't': "Le chapitre 8 de deuxième année met les deux lectures face à "
              "face : pour Fama les prix reflètent l’information disponible, "
              "pour Giraud la valeur d’un actif porte sur des revenus futurs "
              "attendus, donc sur une anticipation que le crédit amplifie — "
              "d’où la possibilité de bulles sans irrationalité des agents."}]},
]
