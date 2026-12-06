# -*- coding: utf-8 -*-
"""Frise chronologique : items du chapitre 7 de deuxième année (clé 27).

MAJ : items déjà présents auxquels le chapitre 27 est ajouté.
NOUVEAUX : items ajoutés, tous adossés au document de cours.
"""

MAJ = {
 # auteurs déjà présents
 'a322': "Robert Mundell", 'a359': "Paul Volcker",
 'a250': "Dominique Plihon", 'a320': "Dominique Plihon",
 'a252': "Milton Friedman", 'a318': "Milton Friedman",
 'a321': "Henri Bourguinat", 'a210': "John Hicks",
 # événements et périodes déjà présents
 'f023': "Accords de Bretton Woods",
 'c24_e02': "Conférence de Bretton Woods : 44 pays",
 'c24_e03': "Plan Marshall et échec de la Charte de La Havane",
 'f028': "Microprocesseur et fin de la convertibilité dollar-or",
 'f032': "Second choc pétrolier et choc Volcker",
 'f020': "Tarif Hawley-Smoot",
 'f042': "Création de l'euro",
 'c26_e01': "Création du Système monétaire européen",
 'c26_e04': "Accords du Plaza",
 'c26_e05': "Accords du Louvre",
 'c26_e08': "GENIUS Act et stablecoins adossés au dollar",
}

C = "L’évolution du système monétaire international"
NOUVEAUX = []


def A(i, an, titre, resume, portee, courant, auteur, fin, vivant, oeuvres,
      fam='monetaire'):
    NOUVEAUX.append({'id': i, 'type': 'auteur', 'an': an, 'titre': titre,
                     'resume': resume, 'portee': portee, 'courant': courant,
                     'ch': [27], 'fam': fam, 'auteur': auteur, 'fin': fin,
                     'vivant': vivant, 'oeuvres': oeuvres})


def O(i, an, titre, resume, portee, auteur, fam='monetaire'):
    NOUVEAUX.append({'id': i, 'type': 'ouvrage', 'an': an, 'titre': titre,
                     'resume': resume, 'portee': portee, 'ch': [27],
                     'fam': fam, 'auteur': auteur})


def T(i, an, titre, resume, portee, auteur, fam='monetaire'):
    NOUVEAUX.append({'id': i, 'type': 'theorie', 'an': an, 'titre': titre,
                     'resume': resume, 'portee': portee, 'ch': [27],
                     'fam': fam, 'auteur': auteur})


def E(i, an, titre, resume, portee, fam='monetaire'):
    NOUVEAUX.append({'id': i, 'type': 'evenement', 'an': an, 'titre': titre,
                     'resume': resume, 'portee': portee, 'ch': [27],
                     'fam': fam})


# ------------------------------------------------------------------ auteurs
A('c27_a01', 1711, "David Hume",
  "Décrit en 1752 le price-specie flow mechanism : les mouvements d’or "
  "corrigent automatiquement les déséquilibres des balances des paiements.",
  "Le modèle de référence de l’autorégulation monétaire, dont l’histoire "
  "mesurera l’écart aux faits.",
  "Économie classique", "David Hume", 1776, False,
  ["Of the Balance of Trade (1752)"])
A('c27_a02', 1788, "Robert Peel",
  "Fait adopter en 1844 le Bank Charter Act, qui subordonne l’émission de "
  "billets au-delà d’un plafond fiduciaire à une couverture en or.",
  "La traduction législative du Currency Principle, dont le débat se rejoue "
  "aujourd’hui à propos des stablecoins.",
  "Currency School", "Robert Peel", 1850, False,
  ["Bank Charter Act (1844)"])
A('c27_a03', 1874, "Winston Churchill",
  "Rétablit en 1925 la convertibilité-or de la livre sterling à sa parité "
  "d’avant-guerre, imposant une politique déflationniste durable.",
  "L’exemple historique le plus net du conflit entre équilibre extérieur et "
  "équilibre intérieur.",
  "Politique économique britannique", "Winston Churchill", 1965, False,
  ["Décision de rétablissement de la convertibilité-or (1925)"],
  fam='histoire')
A('c27_a04', 1892, "Harry Dexter White",
  "Porte à Bretton Woods le projet américain : or, dollar pivot, changes fixes "
  "ajustables et institution de surveillance des parités.",
  "Le plan retenu en 1944, dont l’adoption traduit la concentration de l’or "
  "aux États-Unis plutôt qu’une supériorité technique.",
  "Négociateur de Bretton Woods", "Harry Dexter White", 1948, False,
  ["Plan américain pour un fonds de stabilisation (1942-1944)"],
  fam='institutionnel')
A('c27_a05', 1896, "Jacques Rueff",
  "Énonce la « régulation par la faillite » de l’étalon-or et dénonce le "
  "« merveilleux secret du déficit sans pleurs » du dollar.",
  "Les deux formules qui nomment le coût de la discipline monétaire et le "
  "privilège de l’émetteur.",
  "Libéralisme monétaire", "Jacques Rueff", 1978, False,
  ["L’âge de l’inflation (1963)"])
A('c27_a06', 1911, "Robert Triffin",
  "Met en évidence en 1960 la contradiction entre la fourniture de liquidités "
  "internationales et la confiance dans la convertibilité du dollar.",
  "Le mécanisme central du chapitre, applicable à la livre sterling comme à la "
  "dette américaine d’aujourd’hui.",
  "Économie monétaire internationale", "Robert Triffin", 1993, False,
  ["Gold and the Dollar Crisis (1960)"])
A('c27_a07', 1917, "John Connally",
  "Résume en 1971 l’asymétrie du système : « le dollar est notre monnaie, mais "
  "c’est votre problème ».",
  "La formule qui date la rupture de la convergence d’intérêts sur laquelle "
  "reposait Bretton Woods.",
  "Politique monétaire américaine", "John Connally", 1993, False,
  ["Déclaration de 1971 comme secrétaire américain au Trésor"],
  fam='histoire')
A('c27_a08', 1926, "Valéry Giscard d’Estaing",
  "Forge en 1964 l’expression « privilège exorbitant » pour dénoncer les "
  "avantages liés au rôle international du dollar.",
  "Une formule politique devenue un concept d’analyse, repris par Barry "
  "Eichengreen.",
  "Politique économique française", "Valéry Giscard d’Estaing", 2020, False,
  ["Déclarations de 1964 sur le rôle international du dollar"])
A('c27_a09', 1950, "André Orléan",
  "Distingue avec Michel Aglietta trois formes de confiance monétaire : "
  "méthodique, hiérarchique et éthique.",
  "La grille qui permet d’analyser cryptoactifs et monnaies numériques sans "
  "se limiter à la technique.",
  "Économie des conventions", "André Orléan", 0, True,
  ["La monnaie, entre violence et confiance (2002)"])
A('c27_a10', 1952, "Barry Eichengreen",
  "Analyse le privilège exorbitant du dollar et les conditions de sa remise en "
  "cause.",
  "Quatre avantages distincts que Rogoff évalue à 0,5 à 1 % du PIB américain "
  "par an.",
  "Histoire monétaire internationale", "Barry Eichengreen", 0, True,
  ["Un privilège exorbitant (2011)"])
A('c27_a11', 1953, "Kenneth Rogoff",
  "Mesure le privilège financier américain et énonce les trois risques pesant "
  "sur la pérennité de l’hégémonie du dollar.",
  "La référence à placer en troisième partie d’un sujet sur l’avenir du "
  "dollar.",
  "Macroéconomie et finance internationale", "Kenneth Rogoff", 0, True,
  ["Our Dollar, Your Problem (2025)"])
A('c27_a12', 1967, "Pierre-Olivier Gourinchas",
  "Formule avec Hélène Rey le nouveau dilemme de Triffin, fondé sur la demande "
  "mondiale d’actifs sûrs américains.",
  "La contradiction de 1960 réécrite avec les bons du Trésor à la place de "
  "l’or.",
  "Macroéconomie internationale", "Pierre-Olivier Gourinchas", 0, True,
  ["Travaux sur le nouveau dilemme de Triffin (2011)"])
A('c27_a13', 1947, "Jacques Mistral",
  "Propose une périodisation reliant l’ouverture de l’économie mondiale, la "
  "nature du capitalisme, les puissances et les régimes monétaires.",
  "La lecture d’ensemble du chapitre : les transformations monétaires suivent "
  "les rapports de puissance.",
  "Économie politique internationale", "Jacques Mistral", 0, True,
  ["Guerre et paix entre les monnaies (2021)"])
A('c27_a14', 1957, "Jim O’Neill",
  "Forge en 2001 l’acronyme BRIC pour désigner le Brésil, la Russie, l’Inde et "
  "la Chine.",
  "Le groupe pèse 32,1 % du PIB mondial en PPA en 2023, mais sa puissance "
  "commerciale ne produit pas de monnaie internationale.",
  "Économie des pays émergents", "Jim O’Neill", 0, True,
  ["Building Better Global Economic BRICs (2001)"],
  fam='mondialisation')
A('c27_a15', 1930, "George Soros",
  "Spécule en septembre 1992 contre la livre sterling et contribue à sa sortie "
  "du mécanisme de change européen.",
  "L’illustration concrète d’une crise de change autoréalisatrice de deuxième "
  "génération.",
  "Finance de marché", "George Soros", 0, True,
  ["Spéculation contre la livre sterling (1992)"])

# ----------------------------------------------------------------- ouvrages
O('c27_o01', 1752, "Of the Balance of Trade",
  "Hume y décrit le mécanisme d’ajustement automatique des balances des "
  "paiements par les flux d’or et la variation des prix intérieurs.",
  "Le texte fondateur de l’autorégulation sous étalon métallique.",
  "David Hume")
O('c27_o02', 1923, "A Tract on Monetary Reform",
  "Keynes y qualifie l’or de « relique barbare » et conteste une contrainte "
  "monétaire susceptible d’aggraver les difficultés intérieures.",
  "La critique de principe de l’étalon-or, au-delà du cas britannique de 1925.",
  "John Maynard Keynes")
O('c27_o03', 1925, "The Economic Consequences of Mr. Churchill",
  "Keynes y démontre que le retour à l’ancienne parité oblige l’économie "
  "britannique à une déflation socialement coûteuse.",
  "Le refus de sacrifier l’équilibre intérieur à la défense d’une parité.",
  "John Maynard Keynes")
O('c27_o04', 1960, "Gold and the Dollar Crisis",
  "Triffin y établit que la diffusion internationale du dollar fragilise sa "
  "convertibilité en or à mesure qu’elle la rend nécessaire.",
  "Le diagnostic qui annonce onze ans à l’avance la fin de Bretton Woods.",
  "Robert Triffin")
O('c27_o05', 1963, "L’âge de l’inflation",
  "Rueff y dénonce « le merveilleux secret du déficit sans pleurs » dont "
  "bénéficie l’émetteur de la monnaie internationale.",
  "La critique française du privilège du dollar sous Bretton Woods.",
  "Jacques Rueff")
O('c27_o06', 2011, "Un privilège exorbitant",
  "Eichengreen y analyse les avantages que les États-Unis tirent de "
  "l’émission de la principale monnaie internationale.",
  "Le privilège y apparaît comme un fait financier mesurable, non comme une "
  "dénonciation politique.",
  "Barry Eichengreen")
O('c27_o07', 2014, "Le dollar et le système monétaire international",
  "Aglietta et Coudert y identifient les quatre conditions d’une monnaie "
  "internationale et décrivent l’« orgie d’endettement » postérieure à 1973.",
  "La grille qui permet d’évaluer les chances du yuan et de l’euro.",
  "Michel Aglietta et Virginie Coudert")
O('c27_o08', 2021, "Guerre et paix entre les monnaies",
  "Mistral y relie les régimes monétaires aux transformations du capitalisme "
  "et aux rapports de puissance entre États.",
  "La conclusion la plus solide d’un sujet sur l’avenir du système monétaire "
  "international.",
  "Jacques Mistral")
O('c27_o09', 2025, "La nouvelle guerre des monnaies",
  "De Boissieu et Schwartz y distinguent la guerre des changes, la guerre par "
  "les politiques monétaires et la guerre des monnaies 2.0.",
  "La typologie qui évite de confondre les rivalités actuelles avec celles des "
  "années 1930.",
  "Christian de Boissieu et Philippe Schwartz")

# ---------------------------------------------------------------- théories
T('c27_t01', 1752, "Price-specie flow mechanism",
  "Un déficit extérieur provoque une sortie d’or, une contraction monétaire, "
  "une baisse des prix, un gain de compétitivité et le rééquilibrage.",
  "L’ajustement suppose la flexibilité des prix et l’absence de stérilisation "
  "des mouvements d’or.",
  "David Hume")
T('c27_t02', 1844, "Currency School contre Banking School",
  "Faut-il encadrer l’émission monétaire par les réserves métalliques ou la "
  "laisser suivre les besoins du crédit ?",
  "Le débat traverse du Peel’s Act aux exigences de réserves imposées "
  "aujourd’hui aux stablecoins.",
  "David Ricardo et Robert Peel")
T('c27_t03', 1960, "Dilemme de Triffin",
  "Il faut émettre assez de monnaie internationale pour fournir la liquidité "
  "mondiale, et en limiter l’émission pour préserver la confiance.",
  "Le mécanisme explique la fin de Bretton Woods et, sous sa forme nouvelle, "
  "la soutenabilité de la dette américaine.",
  "Robert Triffin")
T('c27_t04', 1942, "Plan bancor et International Clearing Union",
  "Keynes propose une monnaie supranationale créée ex nihilo et un ajustement "
  "symétrique obligeant aussi les pays excédentaires.",
  "Son rejet montre que l’architecture monétaire se décide par le rapport de "
  "puissance.",
  "John Maynard Keynes", fam='institutionnel')
T('c27_t05', 2011, "Nouveau dilemme de Triffin",
  "La demande mondiale d’actifs sûrs pousse les États-Unis à émettre une dette "
  "croissante dont l’accumulation peut éroder la confiance.",
  "La contradiction de Triffin survit à la fin de la convertibilité-or.",
  "Pierre-Olivier Gourinchas et Hélène Rey")

# -------------------------------------------------------------- événements
E('c27_e01', 1844, "Peel’s Act : le Currency Principle devient loi",
  "Au-delà d’une émission fiduciaire de 14 millions de livres, tout billet "
  "supplémentaire de la Banque d’Angleterre doit être couvert par de l’or.",
  "La loi ne contrôle pas les dépôts bancaires : la création monétaire lui "
  "échappe en partie.")
E('c27_e02', 1914, "Suspension de la convertibilité-or et financement de la guerre",
  "Les États abandonnent la convertibilité et restreignent les mouvements d’or "
  "pour financer des dépenses militaires considérables.",
  "Entre 1914 et 1919, les prix sont multipliés par 2,2 au Royaume-Uni, 3,5 en "
  "France et 6 en Allemagne.", fam='histoire')
E('c27_e03', 1922, "Conférence de Gênes et étalon de change-or",
  "Les banques centrales peuvent désormais détenir des devises de réserve — "
  "livre sterling et dollar — à côté de l’or.",
  "Le système économise l’or mais ajoute une asymétrie en faveur des pays "
  "émetteurs des monnaies de réserve.", fam='institutionnel')
E('c27_e04', 1923, "Hyperinflation allemande et Rentenmark",
  "En novembre 1923, les prix doublent environ toutes les cinquante heures ; "
  "une nouvelle monnaie est introduite le 15 novembre.",
  "En octobre 1923, environ 99 % du financement des dépenses publiques repose "
  "sur la création monétaire.", fam='histoire')
E('c27_e05', 1925, "Retour de la livre sterling à sa parité d’avant-guerre",
  "Churchill rétablit la convertibilité à 7,32 grammes d’or alors que les prix "
  "britanniques ont fortement augmenté.",
  "Le chômage britannique se situe entre 10 et 15 % avant même la crise de "
  "1929.", fam='histoire')
E('c27_e06', 1928, "Stabilisation du franc Poincaré",
  "La France stabilise sa monnaie à une valeur-or environ cinq fois plus "
  "faible que sa définition antérieure.",
  "Le chômage français avoisine 4 %, contre 10 à 15 % au Royaume-Uni : deux "
  "stratégies monétaires, deux coûts sociaux.", fam='histoire')
E('c27_e07', 1931, "Le Royaume-Uni abandonne l’étalon-or",
  "La Banque d’Angleterre suspend la convertibilité en septembre ; la livre "
  "perd environ 30 % de sa valeur en quelques mois.",
  "L’abandon du pilier historique du système déclenche l’effet d’entraînement "
  "des dévaluations compétitives.", fam='histoire')
E('c27_e08', 1934, "Dévaluation du dollar : l’once passe à 35 dollars",
  "Roosevelt porte le prix officiel de l’or de 20,67 à 35 dollars l’once, soit "
  "une dévaluation d’environ 40,9 % de la valeur-or du dollar.",
  "Cette parité deviendra la référence du système de Bretton Woods dix ans "
  "plus tard.", fam='histoire')
E('c27_e09', 1936, "La France quitte le bloc-or",
  "Après la Belgique en 1935, la France abandonne sa parité-or et dévalue sous "
  "le Front populaire.",
  "La fin du bloc-or confirme l’échec de la reconstruction monétaire de "
  "l’entre-deux-guerres.", fam='histoire')
E('c27_e10', 1947, "Lettre de Snyder : le dollar aussi bon que l’or",
  "Le secrétaire américain au Trésor réaffirme l’engagement de convertir en or "
  "les dollars détenus par les autorités monétaires étrangères.",
  "C’est cette garantie qui fait accepter aux banques centrales de détenir des "
  "réserves en dollars.", fam='institutionnel')
E('c27_e11', 1961, "Création du pool de l’or",
  "Les États-Unis et plusieurs banques centrales occidentales coordonnent "
  "leurs ventes d’or pour défendre la parité officielle.",
  "Les interventions épuisent les réserves participantes : le pool est "
  "abandonné en 1968.")
E('c27_e12', 1967, "Dévaluation de la livre sterling",
  "Après des pressions persistantes sur sa parité, la livre est dévaluée "
  "d’environ 14,3 %.",
  "Les anticipations de dévaluation deviennent autoréalisatrices : les sorties "
  "de capitaux aggravent les tensions qu’elles anticipent.")
E('c27_e13', 1968, "Fin du pool de l’or et double marché",
  "Les transactions entre banques centrales restent à 35 dollars l’once tandis "
  "que le prix varie librement sur le marché privé.",
  "La parité officielle est maintenue artificiellement : le système évolue de "
  "fait vers un étalon-dollar.")
E('c27_e14', 1969, "Création des droits de tirage spéciaux",
  "Le FMI crée un actif de réserve international ex nihilo pour réduire la "
  "dépendance du système à la création de dollars.",
  "Une réponse partielle au problème de liquidité identifié par Triffin, "
  "héritière lointaine du bancor.", fam='institutionnel')
E('c27_e15', 1971, "15 août : Nixon suspend la convertibilité du dollar en or",
  "Les États-Unis annoncent la suspension de la convertibilité et instaurent "
  "une surtaxe de 10 % sur leurs importations.",
  "Le fondement du système de Bretton Woods disparaît ; les accords du "
  "Smithsonian de décembre échouent à le sauver.", fam='histoire')
E('c27_e16', 1972, "Serpent monétaire européen",
  "Les accords de Bâle limitent à 2,25 % l’écart maximal entre deux monnaies "
  "européennes, à l’intérieur d’un tunnel de ± 2,25 % face au dollar.",
  "Les divergences économiques rendent le dispositif intenable et conduisent "
  "au SME de 1979.", fam='institutionnel')
E('c27_e17', 1976, "Accords de la Jamaïque",
  "Kingston reconnaît la liberté des États de choisir leur régime de change et "
  "consacre la démonétisation de l’or.",
  "Triffin y voit une « comédie bouffonne » : les accords entérinent le "
  "flottement plutôt qu’ils n’organisent un système.", fam='institutionnel')
E('c27_e18', 1992, "Crise du SME et sortie de la livre sterling",
  "La libéralisation des capitaux rend les parités vulnérables : la livre "
  "quitte le mécanisme de change européen en septembre.",
  "Les marges sont élargies à ± 15 % en 1993 ; la crise renforce la "
  "justification de la monnaie unique.")
E('c27_e19', 2016, "Le renminbi entre dans le panier des DTS",
  "La devise chinoise rejoint le dollar, l’euro, le yen et la livre sterling "
  "dans le panier qui détermine la valeur du DTS.",
  "Une reconnaissance symbolique du poids chinois, que la convertibilité "
  "incomplète du yuan limite encore.", fam='mondialisation')
E('c27_e20', 2021, "Allocation exceptionnelle de 650 milliards de dollars de DTS",
  "Le FMI alloue des DTS proportionnellement aux quotes-parts pour soutenir "
  "les économies après la crise sanitaire.",
  "80 % reviennent à des pays déjà dotés de réserves importantes, contre 20 % "
  "aux 136 pays les plus demandeurs.", fam='institutionnel')
