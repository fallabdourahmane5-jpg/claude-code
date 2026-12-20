# -*- coding: utf-8 -*-
"""Frise — chapitre 9 de deuxième année (clé 29).

MAJ : repères déjà présents sur la frise, rattachés au chapitre 29.
NOUVEAUX : repères ajoutés par le chapitre 9.
"""

# repères existants auxquels le chapitre 9 s'ajoute : clé = identifiant,
# valeur = titre exact, vérifié au montage
MAJ = {
 'c24_e04': "Création de la CECA",
 'c24_e05': "Mise en œuvre de la politique agricole commune",
 'c25_e05': "Critères de Maastricht",
 'c25_e06': "Pacte de stabilité et de croissance",
 'c27_e16': "Serpent monétaire européen",
 'c26_e01': "Création du Système monétaire européen",
 'c26_e06': "Crises du SME et élargissement des marges",
 'a322': "Robert Mundell",
 'a338': "Mario Draghi",
 'o181': "The future of European competitiveness",
 'c28_o06': "Le rapport Draghi sur la compétitivité européenne",
 'c24_o12': "« Quelle place pour l’Europe dans un monde de rapports de force ? »",
}

NOUVEAUX = [

 # ------------------------------------------------------------- auteurs
 {'id': 'c29_a01', 'type': 'auteur', 'an': 1888,
  'titre': "Jean Monnet",
  'resume': "Inspirateur de la méthode des petits pas : intégrer d’abord ce "
            "qui est techniquement mesurable, en pariant sur un engrenage de "
            "solidarités de fait.",
  'portee': "« L’Europe se fera dans les crises et elle sera la somme des "
            "solutions apportées à ces crises. »",
  'courant': "Construction européenne", 'ch': [29], 'fam': 'institutionnel',
  'auteur': "Jean Monnet", 'fin': 1979, 'vivant': False,
  'oeuvres': ["Mémoires (1976)"]},

 {'id': 'c29_a02', 'type': 'auteur', 'an': 1886,
  'titre': "Robert Schuman",
  'resume': "Propose le 9 mai 1950 de placer la production franco-allemande "
            "de charbon et d’acier sous une haute autorité commune.",
  'portee': "Rendre la guerre « non seulement impensable, mais "
            "matériellement impossible » : l’économie est le moyen, la paix "
            "la fin.",
  'courant': "Construction européenne", 'ch': [29], 'fam': 'institutionnel',
  'auteur': "Robert Schuman", 'fin': 1963, 'vivant': False,
  'oeuvres': ["Déclaration du 9 mai 1950"]},

 {'id': 'c29_a03', 'type': 'auteur', 'an': 1925,
  'titre': "Jacques Delors",
  'resume': "Organise en 1989 la construction de l’Union économique et "
            "monétaire en trois étapes, de la libération des capitaux à la "
            "monnaie unique.",
  'portee': "Tire la conséquence du triangle de Mundell : avec des capitaux "
            "libres, il faut renoncer à l’autonomie monétaire nationale.",
  'courant': "Construction européenne", 'ch': [29], 'fam': 'monetaire',
  'auteur': "Jacques Delors", 'fin': 2023, 'vivant': False,
  'oeuvres': ["Rapport sur l’Union économique et monétaire (1989)"]},

 {'id': 'c29_a04', 'type': 'auteur', 'an': 1935,
  'titre': "Ronald McKinnon",
  'resume': "Complète le critère de Mundell par le degré d’ouverture : plus "
            "les économies commercent entre elles, plus la monnaie commune "
            "leur rapporte.",
  'portee': "C’est le seul critère d’optimalité que la zone euro satisfait "
            "pleinement.",
  'courant': "Macroéconomie internationale", 'ch': [29], 'fam': 'monetaire',
  'auteur': "Ronald McKinnon", 'fin': 2014, 'vivant': False,
  'oeuvres': ["Optimum Currency Areas (1963)"]},

 {'id': 'c29_a05', 'type': 'auteur', 'an': 1932,
  'titre': "Peter Kenen",
  'resume': "Ajoute en 1969 la diversification productive : une économie "
            "diversifiée amortit un choc sectoriel par ses autres branches.",
  'portee': "Le critère est mal rempli dans la zone euro, où les "
            "spécialisations nationales sont marquées.",
  'courant': "Macroéconomie internationale", 'ch': [29], 'fam': 'monetaire',
  'auteur': "Peter Kenen", 'fin': 2012, 'vivant': False,
  'oeuvres': ["The Theory of Optimum Currency Areas: An Eclectic View (1969)"]},

 {'id': 'c29_a06', 'type': 'auteur', 'an': 1952,
  'titre': "Jeffrey Frankel",
  'resume': "Soutient avec Andrew Rose que l’optimalité d’une zone monétaire "
            "peut être satisfaite après coup, l’union intensifiant les "
            "échanges et synchronisant les cycles.",
  'portee': "Thèse de l’endogénéité, opposée aux effets d’agglomération "
            "décrits par Krugman.",
  'courant': "Macroéconomie internationale", 'ch': [29], 'fam': 'monetaire',
  'auteur': "Jeffrey Frankel", 'fin': 0, 'vivant': True,
  'oeuvres': ["The Endogeneity of the Optimum Currency Area Criteria (1998)"]},

 {'id': 'c29_a07', 'type': 'auteur', 'an': 1947,
  'titre': "Gøsta Esping-Andersen",
  'resume': "Classe les États-providence selon leur démarchandisation, leurs "
            "effets de stratification et leur générosité.",
  'portee': "Explique pourquoi l’harmonisation sociale européenne relève du "
            "choix politique et non de l’ajustement technique.",
  'courant': "Sociologie économique", 'ch': [29], 'fam': 'sociologie',
  'auteur': "Gøsta Esping-Andersen", 'fin': 0, 'vivant': True,
  'oeuvres': ["Les trois mondes de l’État-providence (1990)",
              "Social Foundations of Postindustrial Economies (1999)"]},

 {'id': 'c29_a08', 'type': 'auteur', 'an': 1974,
  'titre': "Thomas Philippon",
  'resume': "Montre que les marchés américains se sont concentrés pendant "
            "que les marchés européens s’ouvraient.",
  'portee': "Avec le « syndrome du PSG » : dominer son marché domestique ne "
            "rend pas compétitif à l’international.",
  'courant': "Économie industrielle", 'ch': [29], 'fam': 'micro',
  'auteur': "Thomas Philippon", 'fin': 0, 'vivant': True,
  'oeuvres': ["The Great Reversal (2019)"]},

 {'id': 'c29_a09', 'type': 'auteur', 'an': 1948,
  'titre': "Olivier Blanchard",
  'resume': "Établit avec Daniel Leigh que les multiplicateurs budgétaires "
            "retenus après la crise financière étaient deux à trois fois "
            "trop faibles.",
  'portee': "L’austérité européenne a été bien plus récessive que ne "
            "l’anticipaient ceux qui l’ont décidée.",
  'courant': "Nouvelle économie keynésienne", 'ch': [29], 'fam': 'keynesien',
  'auteur': "Olivier Blanchard", 'fin': 0, 'vivant': True,
  'oeuvres': ["« Growth Forecast Errors and Fiscal Multipliers » (2013)"]},

 {'id': 'c29_a10', 'type': 'auteur', 'an': 1957,
  'titre': "Alberto Alesina",
  'resume': "Défend l’austérité expansionniste : une consolidation crédible "
            "peut, sous conditions, favoriser la croissance.",
  'portee': "Justification théorique des politiques européennes de "
            "2011-2013, démentie par Blanchard et Leigh.",
  'courant': "Économie politique", 'ch': [29], 'fam': 'neoclassique',
  'auteur': "Alberto Alesina", 'fin': 2020, 'vivant': False,
  'oeuvres': ["Travaux sur l’austérité expansionniste"]},

 {'id': 'c29_a11', 'type': 'auteur', 'an': 1951,
  'titre': "Patrick Artus",
  'resume': "Analyse avec Marie-Paule Virard la première décennie de l’euro "
            "et le coût d’une sortie de l’union monétaire.",
  'portee': "Une dette libellée en euros doublerait en monnaie nationale si "
            "celle-ci perdait la moitié de sa valeur.",
  'courant': "Macroéconomie financière", 'ch': [29], 'fam': 'monetaire',
  'auteur': "Patrick Artus", 'fin': 0, 'vivant': True,
  'oeuvres': ["L’euro, par ici la sortie ? (2017)",
              "La France réinventée (2025)"]},

 {'id': 'c29_a12', 'type': 'auteur', 'an': 1969,
  'titre': "Jérôme Creel",
  'resume': "Décrit avec Francesco Saraceno l’« adolescence difficile » de "
            "l’euro : croissance déséquilibrée et réponses inadaptées.",
  'portee': "La crise des dettes souveraines révèle une union monétaire "
            "institutionnellement immature.",
  'courant': "Macroéconomie européenne", 'ch': [29], 'fam': 'keynesien',
  'auteur': "Jérôme Creel", 'fin': 0, 'vivant': True,
  'oeuvres': ["« L’euro a vingt ans et il s’agirait de grandir » (2019)"]},

 {'id': 'c29_a13', 'type': 'auteur', 'an': 1966,
  'titre': "Enrico Letta",
  'resume': "Place l’achèvement du marché unique, et d’abord l’intégration "
            "des marchés de capitaux, au premier rang des priorités.",
  'portee': "L’épargne européenne existe : c’est son allocation qui fait "
            "défaut.",
  'courant': "Économie européenne", 'ch': [29], 'fam': 'institutionnel',
  'auteur': "Enrico Letta", 'fin': 0, 'vivant': True,
  'oeuvres': ["Much More Than a Market (2024)"]},

 # ------------------------------------------------------------ ouvrages
 {'id': 'c29_o01', 'type': 'ouvrage', 'an': 1961,
  'titre': "The Theory of Economic Integration",
  'auteur': "Bela Balassa", 'courant': "Économie de l’intégration",
  'resume': "Distingue cinq degrés d’intégration économique, de la zone de "
            "libre-échange à l’intégration économique totale.",
  'portee': "L’échelle sur laquelle situer l’Union européenne et mesurer son "
            "inachèvement budgétaire et politique.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_o02', 'type': 'ouvrage', 'an': 1990,
  'titre': "One Market, One Money",
  'auteur': "Michael Emerson", 'courant': "Économie européenne",
  'resume': "Recense les gains attendus de la monnaie unique : coûts de "
            "conversion, risque de change, crédibilité, taux plus bas.",
  'portee': "Le bilan des promesses de l’euro, à confronter aux coûts "
            "révélés par la crise des dettes souveraines.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_o03', 'type': 'ouvrage', 'an': 1990,
  'titre': "Les trois mondes de l’État-providence",
  'auteur': "Gøsta Esping-Andersen", 'courant': "Sociologie économique",
  'resume': "Distingue les régimes libéral, conservateur-corporatiste et "
            "social-démocrate selon leur degré de démarchandisation.",
  'portee': "Explique la difficulté d’harmoniser des conceptions "
            "divergentes de la solidarité.",
  'ch': [29], 'fam': 'sociologie'},

 {'id': 'c29_o04', 'type': 'ouvrage', 'an': 1991,
  'titre': "L’Europe sociale, des institutions et des hommes",
  'auteur': "B. Magliulo", 'courant': "Économie européenne",
  'resume': "Qualifie l’Europe sociale de « jambe boiteuse » de la "
            "construction européenne.",
  'portee': "L’intégration économique et monétaire a progressé bien plus "
            "vite que l’intégration sociale.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_o05', 'type': 'ouvrage', 'an': 2016,
  'titre': "L’euro. Comment la monnaie unique menace l’avenir de l’Europe",
  'auteur': "Joseph Stiglitz", 'courant': "Nouvelle économie keynésienne",
  'resume': "Soutient que la conception de la monnaie unique n’a pas tenu "
            "compte des conditions de son bon fonctionnement.",
  'portee': "La monnaie commune peut accentuer les divergences qu’elle "
            "devait réduire ; d’où l’idée de clubs monétaires.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_o06', 'type': 'ouvrage', 'an': 2017,
  'titre': "L’euro, par ici la sortie ?",
  'auteur': "Patrick Artus", 'courant': "Macroéconomie financière",
  'resume': "Analyse la première décennie de l’euro et chiffre le coût d’une "
            "sortie de l’union monétaire.",
  'portee': "Sortir de l’Union européenne reste gérable ; sortir de l’union "
            "monétaire serait potentiellement désastreux.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_o07', 'type': 'ouvrage', 'an': 2024,
  'titre': "Much More Than a Market",
  'auteur': "Enrico Letta", 'courant': "Économie européenne",
  'resume': "Rapport consacré à l’achèvement du marché unique et à "
            "l’intégration des marchés de capitaux.",
  'portee': "Relancé par la Commission en mars 2025 sous le nom d’Union de "
            "l’épargne et des investissements.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_o08', 'type': 'ouvrage', 'an': 2026,
  'titre': "La prospérité retrouvée",
  'auteur': "Antonin Bergeaud", 'courant': "Économie de la croissance",
  'resume': "Identifie trois chantiers : capital humain, orientation de "
            "l’épargne, transformation de l’État bureaucrate en État "
            "investisseur.",
  'portee': "Retrouver la prospérité suppose de réconcilier les Européens "
            "avec le risque financier.",
  'ch': [29], 'fam': 'croissance'},

 # ------------------------------------------------------------ théories
 {'id': 'c29_t01', 'type': 'theorie', 'an': 1961,
  'titre': "Théorie des zones monétaires optimales",
  'auteur': "Robert Mundell", 'courant': "Macroéconomie internationale",
  'resume': "Une zone est optimale lorsque les avantages de la monnaie "
            "commune compensent la perte des politiques monétaires et de "
            "change nationales.",
  'portee': "Trois critères : mobilité des facteurs, ouverture, "
            "diversification productive. La zone euro n’en satisfait qu’un.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_t02', 'type': 'theorie', 'an': 1998,
  'titre': "Endogénéité des critères d’optimalité monétaire",
  'auteur': "Jeffrey Frankel", 'courant': "Macroéconomie internationale",
  'resume': "L’union monétaire intensifie les échanges, ce qui synchronise "
            "les cycles et rend les chocs plus symétriques.",
  'portee': "Une zone peut devenir optimale en fonctionnant : l’adhésion "
            "peut précéder la convergence.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_t03', 'type': 'theorie', 'an': 1993,
  'titre': "Effets d’agglomération et spécialisation régionale",
  'auteur': "Paul Krugman", 'courant': "Nouvelle économie géographique",
  'resume': "L’intégration concentre les activités dans les régions les "
            "mieux dotées et accentue les spécialisations territoriales.",
  'portee': "Thèse opposée à l’endogénéité : l’intégration rendrait les "
            "chocs plus asymétriques.",
  'ch': [29], 'fam': 'mondialisation'},

 {'id': 'c29_t04', 'type': 'theorie', 'an': 2005,
  'titre': "Relation en U inversé entre concurrence et innovation",
  'auteur': "Philippe Aghion", 'courant': "Croissance endogène",
  'resume': "L’innovation est maximale pour un degré intermédiaire de "
            "concurrence : trop faible, elle n’incite pas ; trop forte, elle "
            "ne finance plus.",
  'portee': "Nuance la thèse de Philippon sur l’avantage concurrentiel "
            "européen.",
  'ch': [29], 'fam': 'croissance'},

 # ----------------------------------------------------------- évènements
 {'id': 'c29_e01', 'type': 'evenement', 'an': 1950,
  'titre': "Déclaration Schuman du 9 mai",
  'auteur': "Robert Schuman", 'courant': "Construction européenne",
  'resume': "Propose de placer la production franco-allemande de charbon et "
            "d’acier sous une haute autorité commune.",
  'portee': "Acte fondateur : l’intégration économique au service d’un "
            "projet de paix.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e02', 'type': 'evenement', 'an': 1968,
  'titre': "Achèvement de l’union douanière européenne",
  'auteur': "Communauté économique européenne",
  'courant': "Construction européenne",
  'resume': "Suppression des droits de douane internes et mise en place d’un "
            "tarif extérieur commun.",
  'portee': "Deuxième degré de l’échelle de Balassa, atteint onze ans après "
            "le traité de Rome.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e03', 'type': 'evenement', 'an': 1984,
  'titre': "Rabais britannique obtenu par Margaret Thatcher",
  'auteur': "Margaret Thatcher", 'courant': "Construction européenne",
  'resume': "Réduction de la contribution britannique au budget "
            "communautaire, sur la formule « I want my money back ».",
  'portee': "Installe la logique de juste retour dans les négociations "
            "budgétaires européennes.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e04', 'type': 'evenement', 'an': 1986,
  'titre': "Acte unique européen",
  'auteur': "Communauté économique européenne",
  'courant': "Construction européenne",
  'resume': "Relance les quatre libertés de circulation : biens, services, "
            "capitaux et travailleurs.",
  'portee': "La libération des capitaux rend intenable, au regard du "
            "triangle de Mundell, le maintien de changes fixes avec des "
            "politiques monétaires autonomes.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e05', 'type': 'evenement', 'an': 1989,
  'titre': "Rapport Delors sur l’Union économique et monétaire",
  'auteur': "Jacques Delors", 'courant': "Construction européenne",
  'resume': "Organise la marche vers la monnaie unique en trois étapes, de "
            "la libération des capitaux aux parités irrévocables.",
  'portee': "Inspire directement l’architecture du traité de Maastricht.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_e06', 'type': 'evenement', 'an': 2004,
  'titre': "Adhésion de la Pologne à l’Union européenne",
  'auteur': "Union européenne", 'courant': "Construction européenne",
  'resume': "La Pologne entre dans l’Union en conservant le zloty et dirige "
            "environ 80 % de ses exportations vers le marché intérieur.",
  'portee': "Son PIB par habitant passe d’environ 52 % à près de 80 % de la "
            "moyenne européenne : un rattrapage réussi sans l’euro.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e07', 'type': 'evenement', 'an': 2010,
  'titre': "Création du Fonds européen de stabilité financière",
  'auteur': "Union européenne", 'courant': "Gouvernance européenne",
  'resume': "Dispositif temporaire doté d’une capacité de prêt de 440 "
            "milliards d’euros pour les États en difficulté.",
  'portee': "Première solidarité financière organisée de la zone euro, "
            "assortie d’une conditionnalité.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_e08', 'type': 'evenement', 'an': 2012,
  'titre': "« Whatever it takes » de Mario Draghi, 26 juillet",
  'auteur': "Mario Draghi", 'courant': "Politique monétaire",
  'resume': "Le président de la BCE annonce qu’il fera tout ce qu’il faudra, "
            "dans le cadre de son mandat, pour préserver l’euro.",
  'portee': "Les spreads refluent sans achat massif préalable : la crise "
            "était pour partie une crise d’anticipations.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_e09', 'type': 'evenement', 'an': 2012,
  'titre': "Création du Mécanisme européen de stabilité",
  'auteur': "Union européenne", 'courant': "Gouvernance européenne",
  'resume': "Dispositif permanent doté d’un capital souscrit de 700 "
            "milliards d’euros et d’une capacité de prêt de 500 milliards.",
  'portee': "Filet de sécurité financière régional, dont l’assistance reste "
            "conditionnée à des réformes.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_e10', 'type': 'evenement', 'an': 2013,
  'titre': "Entrée en vigueur du pacte budgétaire européen",
  'auteur': "Union européenne", 'courant': "Gouvernance européenne",
  'resume': "Le TSCG introduit une règle d’or limitant en principe le "
            "déficit structurel à 0,5 % du PIB.",
  'portee': "Avec le Six-Pack de 2011 et le Two-Pack, il durcit la "
            "surveillance budgétaire après la crise des dettes souveraines.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e11', 'type': 'evenement', 'an': 2016,
  'titre': "Référendum sur le Brexit",
  'auteur': "Royaume-Uni", 'courant': "Construction européenne",
  'resume': "Environ 70 % des électeurs les plus diplômés votent pour le "
            "maintien, contre environ 25 % des moins diplômés.",
  'portee': "Sortie effective en 2020 ; Bloom et al. (2025) estiment la "
            "perte entre 6 et 8 % du PIB britannique.",
  'ch': [29], 'fam': 'mondialisation'},

 {'id': 'c29_e12', 'type': 'evenement', 'an': 2020,
  'titre': "Programme d’achats d’urgence face à la pandémie (PEPP)",
  'auteur': "Banque centrale européenne", 'courant': "Politique monétaire",
  'resume': "Annoncé le 18 mars avec 750 milliards d’euros, porté à 1 850 "
            "milliards en décembre, avec des achats flexibles entre pays.",
  'portee': "La BCE cherche cette fois à prévenir la fragmentation "
            "financière plutôt qu’à intervenir après son aggravation.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_e13', 'type': 'evenement', 'an': 2020,
  'titre': "Activation de la clause dérogatoire générale du PSC",
  'auteur': "Commission européenne", 'courant': "Gouvernance européenne",
  'resume': "Le 20 mars, les États sont autorisés à s’écarter temporairement "
            "de leurs obligations d’ajustement budgétaire.",
  'portee': "Première activation de l’histoire du Pacte, maintenue jusqu’à "
            "la fin de 2023.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e14', 'type': 'evenement', 'an': 2020,
  'titre': "Adoption de NextGenerationEU",
  'auteur': "Union européenne", 'courant': "Gouvernance européenne",
  'resume': "750 milliards d’euros aux prix de 2018, dont 390 de subventions, "
            "financés par une dette émise au nom de l’Union.",
  'portee': "Premier emprunt commun d’ampleur : l’Union contribue "
            "directement au financement des politiques budgétaires "
            "nationales.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e15', 'type': 'evenement', 'an': 2022,
  'titre': "Instrument de protection de la transmission",
  'auteur': "Banque centrale européenne", 'courant': "Politique monétaire",
  'resume': "Annoncé en juillet, il permet des achats ciblés de titres "
            "souverains sous conditions de soutenabilité et de respect du "
            "cadre budgétaire.",
  'portee': "Formalise ce que Draghi avait improvisé en 2012, tout en "
            "cherchant à contenir l’aléa moral.",
  'ch': [29], 'fam': 'monetaire'},

 {'id': 'c29_e16', 'type': 'evenement', 'an': 2022,
  'titre': "Digital Markets Act",
  'auteur': "Union européenne", 'courant': "Politique de la concurrence",
  'resume': "Impose des obligations ex ante aux très grandes plateformes "
            "qualifiées de contrôleurs d’accès ; applicable à partir de 2024.",
  'portee': "Répond au constat que l’amende arrive trop tard pour rétablir "
            "la contestabilité d’un marché verrouillé.",
  'ch': [29], 'fam': 'micro'},

 {'id': 'c29_e17', 'type': 'evenement', 'an': 2024,
  'titre': "Réforme du Pacte de stabilité et de croissance",
  'auteur': "Union européenne", 'courant': "Gouvernance européenne",
  'resume': "Trajectoires budgétaires individualisées sur quatre à sept ans, "
            "désendettement minimal différencié, suivi de la dépense "
            "primaire nette.",
  'portee': "Passe de l’uniformisation à la différenciation, sans résoudre "
            "la coordination à l’échelle de la zone.",
  'ch': [29], 'fam': 'institutionnel'},

 {'id': 'c29_e18', 'type': 'evenement', 'an': 2025,
  'titre': "Union de l’épargne et des investissements",
  'auteur': "Commission européenne", 'courant': "Économie européenne",
  'resume': "Relance en mars du projet d’union des marchés de capitaux : "
            "fonds propres, capital-risque, épargne de long terme.",
  'portee': "L’épargne des ménages européens atteint environ 1 600 milliards "
            "d’euros, contre 963 aux États-Unis, mais reste mal orientée.",
  'ch': [29], 'fam': 'monetaire'},
]
