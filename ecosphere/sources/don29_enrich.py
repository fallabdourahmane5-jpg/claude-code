# -*- coding: utf-8 -*-
"""Compléments apportés aux sujets existants par le chapitre 9 de 2e année.

ENRICH : mention ajoutée à la rubrique « Chapitres à mobiliser », en disant ce
que le chapitre 9 apporte au sujet.
ARGS : arguments ajoutés à la fin d'une partie du corrigé, numérotés à la suite.
"""

C9 = '2ᵉ année ch. 9 ('

ENRICH = {
 # ---------------------------------------------------------- première année
 'ch1-13': C9 + "effet de cliquet français, réforme du PSC de 2024, "
   "désendettement différencié selon le niveau de dette, dépense primaire "
   "nette) : donne le cadre européen qui contraint la dette publique, et le "
   "paradoxe selon lequel réduire les investissements pour diminuer la dette "
   "peut compromettre son désendettement futur",
 'ch2-15': C9 + "avantages d’Emerson, première décennie de l’euro, dévaluation "
   "interne, coûts d’une sortie chez Artus et Virard) : fournit le bilan "
   "complet des promesses tenues et des instruments perdus, et montre qu’une "
   "sortie aggraverait la dette qu’elle prétend alléger",
 'ch4-16': C9 + "relation en U inversé d’Aghion et al. 2005, marges comprimées "
   "des entreprises européennes, R&D privée à 1,5 % du PIB contre 2,8 %) : "
   "apporte la preuve empirique européenne qu’une concurrence très forte peut "
   "priver l’innovation de son financement",
 'ch4-18': C9 + "effets de réseau, effet superstar, acquisitions prédatrices, "
   "Digital Markets Act 2022-2024, contrôleurs d’accès) : donne l’instrument "
   "européen conçu pour les marchés où la libre entrée formelle ne suffit plus",
 'ch5-10': C9 + "assouplissement des aides d’État, externalités négatives "
   "environnementales et positives technologiques, PIIEC, NZIA) : montre "
   "comment la régulation européenne de la concurrence s’adapte sans renoncer "
   "à son principe",
 'ch6-4': C9 + "+45 % de productivité aux États-Unis contre +10 % dans la zone "
   "euro entre 2002 et 2025, 70 % de l’écart de niveau de vie selon Draghi, "
   "sous-investissement cumulatif) : fournit les chiffres et le mécanisme du "
   "ralentissement européen",
 'ch6-10': C9 + "retour de la politique industrielle verticale, PIIEC, NZIA face "
   "à l’IRA, projet d’accélération industrielle) : donne le cas européen le "
   "plus récent d’un État qui redevient acteur industriel, et ses limites "
   "financières",
 'ch6-19': C9 + "politique horizontale puis verticale, assouplissement des aides "
   "d’État, sept PIIEC autorisés à décembre 2023, 16-18 Md€ du NZIA contre "
   "400 Md$ de l’IRA) : chiffre l’écart entre le retour affiché des politiques "
   "industrielles et les moyens réellement mobilisés",
 'ch8-13': C9 + "amendes Google, Apple, Qualcomm et Microsoft, article 102 du "
   "TFUE, Digital Markets Act, acquisitions prédatrices) : apporte les "
   "instruments et les sanctions effectives de l’Union face aux plateformes",
 'ch9-1': C9 + "affaire Alstom-Siemens 2019 et concurrence de CRRC, contrôle "
   "européen des concentrations, marché pertinent) : donne le cas d’école où la "
   "délimitation du marché détermine la décision",
 'ch9-3': C9 + "Philippon The Great Reversal 2019, « syndrome du PSG », Nelson "
   "et Winter 1982 avec Kodak et Nokia) : fournit l’argument selon lequel la "
   "taille domestique ne fait ni la compétitivité ni l’innovation durable",
 'ch9-8': C9 + "marchés contestables de Baumol, Panzar et Willig 1982, effets de "
   "réseau, contrôleurs d’accès du DMA) : montre à quelles conditions la seule "
   "menace d’entrée discipline, et quand elle cesse de le faire",
 'ch9-10': C9 + "Digital Markets Act 2022-2024, acquisitions prédatrices, "
   "amendes européennes, effet superstar) : donne le bilan des instruments "
   "européens et la raison pour laquelle le contrôle classique des "
   "concentrations était insuffisant",
 # ---------------------------------------------------------- deuxième année
 'ch21-19': C9 + "PIB/hab de la zone euro passé de 85 % à 78,4 % du niveau "
   "américain, faux coupables de l’OFCE, R&D privée, scale-up de Kammer, "
   "barrières de 44 % et 110 %, rapports Draghi et Letta) : fournit "
   "l’intégralité du diagnostic du décrochage et les leviers identifiés",
 'ch22-7': C9 + "second choc chinois fondé sur la montée en gamme, excédent "
   "chinois de 260 Md€ vis-à-vis de l’UE fin 2025, 29 millions d’emplois "
   "exposés, réorientation liée au protectionnisme américain) : précise la "
   "nature et l’ampleur du second choc pour l’industrie européenne",
 'ch22-13': C9 + "politique industrielle verticale européenne, biens publics "
   "européens, externalités justifiant les aides d’État, besoins de 750-800 Md€ "
   "par an selon Draghi) : donne la justification théorique et le chiffrage de "
   "l’intervention industrielle européenne",
 'ch22-14': C9 + "passage de l’horizontal au vertical dans l’Union, PIIEC, NZIA, "
   "trilemme d’Agarwal) : fournit l’exemple européen le plus récent de "
   "basculement d’une logique à l’autre et ses contradictions",
 'ch22-16': C9 + "Philippon et la note CAE n° 51 de mai 2019, Alstom-Siemens, "
   "assouplissement des aides d’État, DMA) : apporte les deux thèses du débat "
   "européen et la façon dont l’Union tente de les concilier",
 'ch24-11': C9 + "trois atouts et quatre freins de Bensidoun et Péron 2026, "
   "puissance régulatrice, marché de 450 millions de consommateurs, MACF, "
   "décalage entre ambitions et moyens) : fournit la thèse de la puissance "
   "inadaptée plutôt qu’en déclin",
 'ch24-12': C9 + "biens publics européens, passager clandestin, externalités "
   "positives, PIIEC, fonds européen pour la compétitivité) : donne l’échelle "
   "régionale du problème des biens publics et un cas de financement commun",
 'ch25-11': C9 + "externalités budgétaires, passager clandestin allemand des "
   "années 2000, consolidations simultanées, réforme du PSC de 2024) : fournit "
   "le cas le plus abouti de coordination budgétaire contrainte et ses échecs",
 'ch25-13': C9 + "policy mix asymétrique, chocs symétriques et asymétriques, "
   "procyclicité de 2011-2013, PEPP et clause dérogatoire de 2020, OFCE 2024) : "
   "donne la comparaison chiffrée des deux policy mix européens et leurs "
   "enseignements",
 'ch26-5': C9 + "serpent monétaire 1972, SME 1979, crises de 1992-1993 et marges "
   "élargies à ±15 %, rapport Delors) : fournit la trajectoire européenne "
   "complète des changes fixes jusqu’à l’union monétaire",
 'ch26-11': C9 + "crises du SME de 1992-1993, Obstfeld 1994, anticipations "
   "autoréalisatrices d’une sortie de l’euro, sudden stop) : montre que le même "
   "mécanisme autoréalisateur joue sur une parité et sur l’appartenance à une "
   "union monétaire",
 'ch27-3': C9 + "euro comme monnaie internationale, obligations européennes et "
   "actifs sûrs en euros, privilège financier chiffré par Rogoff) : donne le cas "
   "d’une monnaie commune régionale et les conditions de son internationalisation",
 'ch27-9': C9 + "déficit européen d’actifs sûrs, fonds de pension à 22 % du PIB "
   "contre 155 %, projet d’obligations européennes) : explique pourquoi l’euro "
   "ne conteste pas le dollar malgré le poids économique de la zone",
 'ch27-11': C9 + "triangle de Mundell appliqué au SME, crises de 1992-1993, "
   "rapport Delors et passage à la monnaie unique) : fournit la sortie "
   "européenne du dilemme, qui consiste à supprimer la parité plutôt qu’à la "
   "défendre",
 'ch28-5': C9 + "crédit bancaire inadapté à l’innovation, capital-risque, "
   "145 licornes contre plus de 800, scale-up de Kammer, union de l’épargne et "
   "des investissements de mars 2025) : apporte le diagnostic européen complet "
   "du financement de l’innovation",
 'ch28-6': C9 + "seuils de la PDM à −4 % et +6 %, position extérieure nette à "
   "−35 %, endettement privé à 133 %, sudden stop de 2010) : donne les seuils "
   "européens de surveillance et le cas espagnol où un déficit courant devient "
   "insoutenable",
 'ch28-10': C9 + "dette grecque libellée en euros, effet d’une dépréciation de la "
   "drachme, cercle vicieux des monnaies faibles, conditionnalité du MES) : "
   "fournit la démonstration chiffrée qu’une sortie aggrave le poids de la dette "
   "extérieure",
 'ch21-3': C9 + "surveillance asymétrique des soldes courants, excédents du Nord "
   "finançant les déficits du Sud, rattrapage polonais) : montre qu’un déficit "
   "courant peut accompagner un rattrapage et qu’un excédent peut signaler une "
   "demande intérieure insuffisante",
 'ch6-18': C9 + "mauvais positionnement européen dans les innovations radicales, "
   "mid-tech contre high-tech, effet d’aubaine du crédit d’impôt recherche selon "
   "Aghion) : montre que produire des innovations ne suffit pas si l’on ne "
   "parvient pas à les transformer en entreprises de dimension mondiale",
}

ARGS = [
 {'id': 'ch21-19', 'part': 2, 'args': [
   "L’OFCE écarte deux faux coupables : la désindustrialisation, alors que "
   "l’Union conserve une place plus importante pour l’industrie que les "
   "États-Unis, et le temps de travail, environ 1 500 heures par an contre "
   "1 800, qui relève de la croissance extensive et non de la croissance "
   "intensive.",
   "La cause principale est la productivité : le rapport Draghi lui attribue "
   "environ 70 % de l’écart de PIB par habitant, et elle progresse de 45 % aux "
   "États-Unis contre 10 % dans la zone euro entre 2002 et 2025.",
 ]},
 {'id': 'ch24-11', 'part': 3, 'args': [
   "Isabelle Bensidoun et Mathilde Péron (2026) proposent une qualification "
   "précise : l’Union n’est pas une puissance en déclin mais une puissance "
   "inadaptée, dont les règles ont été conçues pour un monde de coopération et "
   "de concurrence loyale.",
   "Ses trois atouts sont réels — puissance régulatrice, marché intérieur de "
   "450 millions de consommateurs, politique industrielle en construction — mais "
   "quatre freins les neutralisent : financements insuffisants, contradictions "
   "stratégiques, temporalité de décision inadaptée, divisions entre États.",
 ]},
 {'id': 'ch25-13', 'part': 3, 'args': [
   "La comparaison des deux crises tranche : tardive et procyclique entre 2010 "
   "et 2013, la réponse européenne a été immédiate en 2020, avec le PEPP porté "
   "à 1 850 milliards d’euros, la clause dérogatoire activée le 20 mars et un "
   "emprunt commun de 750 milliards.",
   "L’OFCE (2024) chiffre le contraste sur vingt-cinq ans : la dette publique "
   "américaine augmente de plus de 64 points de PIB contre 17 dans la zone "
   "euro, les États-Unis ayant privilégié la croissance et la zone euro la "
   "discipline budgétaire.",
 ]},
 {'id': 'ch2-15', 'part': 3, 'args': [
   "Artus et Virard (2017) montrent qu’une sortie de l’euro aggraverait le "
   "problème qu’elle prétend résoudre : une dette de 100 milliards d’euros "
   "vaudrait 200 milliards en monnaie nationale si celle-ci perdait la moitié "
   "de sa valeur, ce qui enclenche le cercle vicieux des monnaies faibles.",
   "La sortie d’un seul pays remettrait de surcroît en cause l’irréversibilité "
   "de l’euro et nourrirait des anticipations autoréalisatrices sur les autres : "
   "la fragmentation constituerait un risque systémique.",
 ]},
 {'id': 'ch22-16', 'part': 2, 'args': [
   "Sébastien Jean, Anne Perrot et Thomas Philippon (CAE, note n° 51, mai 2019) "
   "contestent l’idée d’une politique européenne trop rigoureuse : les prix "
   "européens ont davantage baissé et la concentration y a moins progressé "
   "qu’aux États-Unis.",
   "L’Union a néanmoins assoupli son encadrement des aides d’État au nom des "
   "externalités, négatives dans le domaine environnemental et positives dans le "
   "domaine technologique, où le rendement social de l’innovation dépasse son "
   "rendement privé.",
 ]},
 {'id': 'ch28-5', 'part': 2, 'args': [
   "Alfred Kammer (2025) déplace le diagnostic européen : le problème n’est pas "
   "la création d’entreprises innovantes mais leur croissance, les entreprises "
   "européennes de plus de 25 ans étant environ huit fois plus petites que leurs "
   "homologues américaines en effectifs moyens.",
   "L’écart de financement se mesure : 145 licornes en Europe en 2024 contre plus "
   "de 800 aux États-Unis, et des fonds de pension représentant environ 22 % du "
   "PIB européen contre 155 % du PIB américain.",
 ]},
 {'id': 'ch1-13', 'part': 3, 'args': [
   "La réforme européenne de 2024 tire les conséquences de l’uniformité des "
   "anciennes règles : trajectoires individualisées sur quatre à sept ans, "
   "désendettement moyen minimal de 0,5 point de PIB entre 60 et 90 % de dette "
   "et de 1 point au-delà, suivi par la dépense primaire nette.",
   "Elle ne lève pas pour autant le paradoxe central : en réduisant les "
   "investissements pour diminuer immédiatement la dette, un État peut "
   "compromettre la croissance potentielle dont dépend son désendettement futur.",
 ]},
 {'id': 'ch26-11', 'part': 2, 'args': [
   "Les crises du Système monétaire européen de 1992-1993 en offrent "
   "l’illustration européenne : les marges de fluctuation passent de ±2,25 % à "
   "±15 %, conformément au mécanisme autoréalisateur décrit par Obstfeld en 1994.",
   "Le même mécanisme vaut pour l’appartenance à une union monétaire : "
   "l’anticipation d’une sortie provoque ventes de titres souverains, hausse des "
   "rendements et sudden stop, qui rendent la sortie plus probable.",
 ]},
 {'id': 'ch6-4', 'part': 2, 'args': [
   "Le cas européen est documenté : entre 2002 et 2025, la productivité du "
   "travail progresse d’environ 45 % aux États-Unis contre 10 % dans la zone "
   "euro, et les gains français avoisinent 0,5 % par an contre un ordre de "
   "grandeur de 2 % outre-Atlantique.",
   "L’explication principale est un sous-investissement durable, notamment en "
   "recherche et développement privée : 1,5 % du PIB dans l’Union contre 2,8 % "
   "aux États-Unis, et environ 4 % du chiffre d’affaires des grandes entreprises "
   "technologiques européennes contre 12 % pour les américaines.",
 ]},
 {'id': 'ch27-9', 'part': 3, 'args': [
   "Le cas de l’euro le montre a contrario : la zone dispose du poids "
   "économique mais pas d’un marché profond d’actifs sûrs libellés dans sa "
   "monnaie, faute d’émission commune suffisante et d’investisseurs "
   "institutionnels de long terme — environ 22 % du PIB pour les fonds de "
   "pension contre 155 % aux États-Unis.",
   "L’émission d’obligations européennes, engagée avec NextGenerationEU, "
   "pourrait précisément créer ce marché et faire bénéficier l’Union d’une part "
   "du privilège financier que Rogoff chiffre entre 0,5 et 1 % du PIB par an.",
 ]},
]
