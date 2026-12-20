# -*- coding: utf-8 -*-
"""Deuxième année — chapitre 9 (ch. 29), compléments de couverture.

Introduction : trois grands problèmes, hétérogénéité, rôle des crises,
l'Europe comme espace d'analyse. Politique de cohésion. Partie K : les crises
comme moteur de l'intégration.
"""
from cm_base import trouver
from fc_base import lot, c

L = lot(29)


def B(motif, depuis=0):
    return trouver('29', motif, depuis)


# =============================================== introduction
c('Quelles dimensions du déclin européen Patrick Artus relève-t-il ?',
  'Un déclin qui touche la croissance, la démographie, la technologie, l’industrie, la défense et le poids géopolitique.',
  x='Le constat interdit de réduire la question européenne à un écart de PIB par habitant : plusieurs dimensions se renforcent mutuellement.',
  t='aut', b=B('Artus'))

c('Quelles dépendances structurelles Branko Milanovic souligne-t-il en Europe ?',
  'La dépendance énergétique et la contrainte démographique liée au vieillissement.',
  x='Les États-Unis disposent de capacités nationales de production d’énergie, et l’immigration qui pourrait compenser le vieillissement se heurte à des contestations politiques.',
  t='aut', b=B('Milanovic'))

c('Quels sont les trois grands problèmes économiques de l’Union relevés en introduction ?',
  'Une croissance durablement faible, des dépendances stratégiques et le caractère sous-optimal de la zone monétaire.',
  x='Ces difficultés ne sont pas indépendantes : l’hétérogénéité complique les politiques communes, qui pèsent à leur tour sur la croissance.',
  t='fait', b=B('B. Les trois grands problèmes'))

c('En quoi l’hétérogénéité des économies européennes complique-t-elle l’action commune ?',
  'Des structures productives, des rythmes de croissance et des soldes extérieurs différents rendent une même politique adaptée à certains pays et inadaptée à d’autres.',
  x='La BCE ne pouvant fixer qu’un seul taux directeur, l’hétérogénéité se traduit mécaniquement par des effets divergents selon les États membres.',
  t='mec', b=B('C. L’hétérogénéité des économies européennes'))

c('Pourquoi l’Europe constitue-t-elle un espace privilégié d’analyse de la mondialisation ?',
  'Parce qu’elle concentre ouverture commerciale, intégration financière, mobilité des facteurs et coordination des politiques dans un même ensemble institutionnel.',
  x='Les mécanismes étudiés dans les autres chapitres y sont observables simultanément, ce qui en fait un terrain d’application de tout le programme.',
  t='fait', b=B('E. L’Europe : un espace privilégié'))

c('Quelles questions la souveraineté européenne soulève-t-elle selon l’introduction ?',
  'Qui décide, à quel niveau, avec quelles ressources et sous quel contrôle démocratique.',
  x='Ces questions traversent tout le chapitre : partage des compétences, budget plafonné, règles budgétaires et logique intergouvernementale y répondent partiellement.',
  t='fait', b=B('La souveraineté européenne pose quatre questions'))

# =============================================== politique de cohésion
c('Quel est l’objet de la politique européenne de cohésion ?',
  'Réduire les écarts de développement entre les régions, par les fonds structurels et les financements de la Banque européenne d’investissement.',
  x='Elle représente environ 30,4 % du budget européen, et son poids augmente mécaniquement à chaque élargissement vers des pays moins développés.',
  t='def', b=B('J. La politique de cohésion'))

c('Quand la Banque européenne d’investissement a-t-elle été créée, et pour quoi faire ?',
  'En 1958, afin de contribuer au financement de projets répondant aux objectifs économiques et sociaux de l’Union.',
  x='Face à la crise sanitaire, son fonds de garantie paneuropéen visait à mobiliser jusqu’à 200 milliards d’euros de financements pour les entreprises.',
  t='fait', b=B('1958'))

# =============================================== les crises comme moteur
c('Quelle formule de Jean Monnet sert de fil conducteur au chapitre ?',
  '« L’Europe se fera dans les crises et elle sera la somme des solutions apportées à ces crises. »',
  x='Écrite dans ses Mémoires de 1976, elle se vérifie de la CECA à NextGenerationEU, mais se discute : une réponse peut préparer la difficulté suivante.',
  t='aut', b=B('Monnet'))

c('Qu’appelle-t-on eurosclérose ?',
  'Le ralentissement de la dynamique d’intégration européenne associé aux difficultés économiques des années 1970 et du début des années 1980.',
  x='Fin des Trente Glorieuses, chocs pétroliers, difficultés de coordination monétaire et contrainte extérieure en forment le contexte.',
  t='def', b=B('Eurosclérose'))

c('Qu’a révélé l’expérience française du début des années 1980 ?',
  'Qu’une relance isolée creuse le déficit extérieur, provoque des tensions sur la monnaie et des sorties de capitaux.',
  x='L’épisode montre les limites de politiques nationales insuffisamment coordonnées, et prépare la relance de l’intégration par l’Acte unique de 1986.',
  t='mec', b=B('La France au début des années 1980'))

c('Quelles réponses institutionnelles la crise des dettes souveraines a-t-elle produites ?',
  'La création du MES et le renforcement de la surveillance macroéconomique.',
  x='La crise sanitaire ira plus loin, avec le PEPP, la clause dérogatoire générale et un emprunt commun : chaque crise élargit la réponse précédente.',
  t='fait', b=B('K. Les crises constituent un moteur'))

c('Que montre Robert Boyer en 2023 sur les crises européennes ?',
  'Les crises successives ont suscité des avancées institutionnelles inédites : « quoi qu’il en coûte » de la BCE, emprunt commun, ébauche de politique industrielle.',
  x='L’analyse précise l’intuition de Monnet : ce sont les crises, et non la planification, qui permettent de dépasser les résistances nationales.',
  t='aut', b=B('Boyer'))

c('De combien la dette publique française a-t-elle progressé entre 2007 et 2025 ?',
  'D’environ 58 points de pourcentage du PIB.',
  x='La progression réduit les marges de manœuvre disponibles pour les crises futures, alors même que la croissance est révisée autour de 0,5 %.',
  t='fait', b=B('58 points'))

c('Pourquoi les solutions apportées à une crise peuvent-elles préparer la suivante ?',
  'Parce qu’un soutien massif reconstitue une dette dont la réduction ultérieure, menée en croissance faible, devient elle-même procyclique.',
  x='L’enchaînement est explicite après 2020 : relance, reprise, endettement accru, consolidation nécessaire, risque de ralentissement économique.',
  t='mec', b=B('Les solutions apportées aux crises'))

c('Quelles trois questions restent en suspens à l’issue de l’analyse du policy mix européen ?',
  'Comment repenser les règles budgétaires, comment améliorer l’optimalité de la zone euro, comment enrayer le décrochage.',
  x='Les deux premières concernent l’organisation de l’Union économique et monétaire, la troisième fait l’objet de la dernière partie du chapitre.',
  t='fait', b=B('Comment repenser les règles budgétaires'))

# =============================================== compléments
c('Que recouvre l’idée de clubs monétaires avancée après Stiglitz ?',
  'Regrouper dans une même union monétaire des économies suffisamment homogènes pour qu’une politique commune leur convienne.',
  x='La solution bute sur la répartition des pays entre ensembles : à quel groupe la France devrait-elle appartenir ?',
  t='def', b=B('clubs monetaires'))

c('Quel instrument la BCE a-t-elle annoncé en juillet 2022 ?',
  'L’Instrument de protection de la transmission, qui permet des achats ciblés de titres souverains sous conditions.',
  x='Respect du cadre budgétaire, absence de déséquilibres graves et soutenabilité de la dette en conditionnent l’activation, afin de contenir l’aléa moral.',
  t='fait', b=B('TPI'))

c('Pourquoi la fragmentation de la zone euro constituerait-elle un risque systémique ?',
  'Parce que la sortie d’un pays remettrait en cause l’irréversibilité de la monnaie et déclencherait des anticipations sur les autres États endettés.',
  x='Un risque systémique désigne la propagation d’une difficulté localisée à l’ensemble d’un système, au point de compromettre son fonctionnement.',
  t='mec', b=B('Risque systémique'))

c('Quelle condition Alfred Kammer pose-t-il pour répondre aux défis européens ?',
  'Approfondir l’intégration : mobiliser l’épargne, approfondir les marchés de capitaux, financer les investissements stratégiques et coordonner les politiques.',
  x='Les avantages économiques attendus doivent toutefois être confrontés aux difficultés politiques et institutionnelles de leur mise en œuvre.',
  t='aut', b=B('Kammer'))
