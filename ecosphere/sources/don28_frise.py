# -*- coding: utf-8 -*-
"""Frise chronologique : items du chapitre 8 de deuxième année (clé 28).

MAJ : items déjà présents auxquels le chapitre 28 est ajouté.
NOUVEAUX : items ajoutés, tous adossés au document de cours.
"""

MAJ = {
 # auteurs déjà présents
 'a210': "John Hicks", 'a321': "Henri Bourguinat",
 'a230': "Robert Lucas", 'a250': "Dominique Plihon",
 'a320': "Dominique Plihon", 'a322': "Robert Mundell",
 'a359': "Paul Volcker",
 # événements et périodes déjà présents
 'f020': "Tarif Hawley-Smoot",
 'f028': "Microprocesseur et fin de la convertibilité dollar-or",
 'f032': "Second choc pétrolier et choc Volcker",
 'f035': "Plan Brady et Consensus de Washington",
 'f043': "Défaut partiel de l'Argentine",
 'f023': "Accords de Bretton Woods",
}

C = "Constitution et fonctionnement du marché mondial des capitaux"
NOUVEAUX = []


def A(i, an, titre, resume, portee, courant, auteur, fin, vivant, oeuvres,
      fam='monetaire'):
    NOUVEAUX.append({'id': i, 'type': 'auteur', 'an': an, 'titre': titre,
                     'resume': resume, 'portee': portee, 'courant': courant,
                     'ch': [28], 'fam': fam, 'auteur': auteur, 'fin': fin,
                     'vivant': vivant, 'oeuvres': oeuvres})


def O(i, an, titre, resume, portee, auteur, fam='monetaire'):
    NOUVEAUX.append({'id': i, 'type': 'ouvrage', 'an': an, 'titre': titre,
                     'resume': resume, 'portee': portee, 'ch': [28],
                     'fam': fam, 'auteur': auteur})


def T(i, an, titre, resume, portee, auteur, fam='monetaire'):
    NOUVEAUX.append({'id': i, 'type': 'theorie', 'an': an, 'titre': titre,
                     'resume': resume, 'portee': portee, 'ch': [28],
                     'fam': fam, 'auteur': auteur})


def E(i, an, titre, resume, portee, fam='monetaire'):
    NOUVEAUX.append({'id': i, 'type': 'evenement', 'an': an, 'titre': titre,
                     'resume': resume, 'portee': portee, 'ch': [28],
                     'fam': fam})


# ------------------------------------------------------------------ auteurs
A('c28_a01', 1939, "Eugene Fama",
  "Définit l’efficience informationnelle : les prix d’un marché intègrent "
  "l’information disponible et fournissent des signaux.",
  "L’argument théorique en faveur des marchés, que la formation des bulles "
  "vient contredire.",
  "Théorie financière", "Eugene Fama", 0, True,
  ["Travaux sur l’efficience des marchés financiers"])
A('c28_a02', 1952, "Maurice Obstfeld",
  "Modélise en 1994 les crises de change autoréalisatrices : l’anticipation "
  "d’un abandon de parité en augmente le coût et le provoque.",
  "La crédibilité d’un engagement devient elle-même un déterminant de sa "
  "soutenabilité.",
  "Macroéconomie internationale", "Maurice Obstfeld", 0, True,
  ["Modèles de crises de change autoréalisatrices (1994)"])
A('c28_a03', 1971, "Gita Gopinath",
  "Défend l’idée que des contrôles ciblés des capitaux peuvent constituer un "
  "instrument prudentiel.",
  "Le débat se déplace : non plus ouvrir ou fermer, mais choisir quels flux "
  "encadrer et à quel moment.",
  "Macroéconomie internationale", "Gita Gopinath", 0, True,
  ["Travaux au FMI sur les flux de capitaux (2019)"])
A('c28_a04', 1975, "Atif Mian",
  "Analyse le supercycle de la dette : l’épargne abondante finance une "
  "consommation à crédit qui finit par freiner la demande.",
  "La dette des uns est l’épargne des autres : l’usage des fonds décide de la "
  "soutenabilité.",
  "Macroéconomie de la dette", "Atif Mian", 0, True,
  ["« Briser le supercycle de la dette », Finance & Development (2024)"])
A('c28_a05', 1972, "Jézabel Couppey-Soubeyran",
  "Estime qu’environ deux tiers des investissements verts étudiés sont peu ou "
  "pas rentables pour un financeur privé.",
  "Le verrou de la transition écologique est la rentabilité privée, non le "
  "volume d’épargne disponible.",
  "Économie monétaire et financière", "Jézabel Couppey-Soubeyran", 0, True,
  ["Travaux sur le financement de la transition écologique"],
  fam='institutionnel')
A('c28_a06', 1951, "Jean Pisani-Ferry",
  "Chiffre avec Selma Mahfouz l’effort français de la transition écologique à "
  "70 à 100 milliards d’euros supplémentaires par an.",
  "L’ordre de grandeur sans lequel un développement sur le financement de la "
  "transition reste abstrait.",
  "Économie des politiques publiques", "Jean Pisani-Ferry", 0, True,
  ["Rapport sur les incidences économiques de l’action pour le climat"],
  fam='institutionnel')
A('c28_a07', 1953, "Kenneth Rogoff",
  "Montre avec Carmen Reinhart la récurrence historique des crises "
  "financières et mesure le privilège financier américain.",
  "L’ouverture financière n’invente pas les crises : elle en augmente la "
  "fréquence.",
  "Macroéconomie et finance internationale", "Kenneth Rogoff", 0, True,
  ["This Time Is Different (2009)", "Our Dollar, Your Problem (2025)"])

# ----------------------------------------------------------------- ouvrages
O('c28_o01', 1974, "Les configurations financières de Hicks",
  "Hicks oppose l’économie d’endettement, dominée par le crédit bancaire, à "
  "l’économie de marchés de capitaux, dominée par l’émission de titres.",
  "La typologie qui permet de qualifier un système financier en une phrase et "
  "de dater ses transitions.",
  "John Hicks")
O('c28_o02', 1987, "Les vertiges de la finance internationale",
  "Bourguinat y résume la globalisation financière par les 3D et distingue "
  "trois stades de la finance internationale.",
  "La référence attendue dans tout sujet sur l’intégration des marchés de "
  "capitaux.",
  "Henri Bourguinat")
O('c28_o03', 1990, "Why Doesn’t Capital Flow from Rich to Poor Countries?",
  "Lucas y constate que les capitaux ne se dirigent pas vers les pays "
  "faiblement dotés en capital comme la théorie le prédit.",
  "Le contre-exemple le plus solide à l’idée que la globalisation améliore "
  "mécaniquement l’allocation du capital.",
  "Robert Lucas")
O('c28_o04', 2009, "This Time Is Different",
  "Reinhart et Rogoff y recensent huit siècles de crises financières et "
  "montrent la régularité des signaux qui les précèdent.",
  "Les phases de forte mobilité des capitaux coïncident avec les épisodes de "
  "crises bancaires les plus nombreux.",
  "Carmen Reinhart et Kenneth Rogoff")
O('c28_o05', 2025, "Les capitalismes contemporains",
  "Plihon y analyse le passage du capitalisme fordiste au capitalisme "
  "actionnarial et la concentration de la gestion de l’épargne.",
  "Les investisseurs institutionnels détiennent plus de 50 % des actions en "
  "France et aux États-Unis.",
  "Dominique Plihon")
O('c28_o06', 2024, "Le rapport Draghi sur la compétitivité européenne",
  "Il chiffre l’effort d’investissement supplémentaire nécessaire à l’Union "
  "européenne à un ordre de grandeur allant jusqu’à 800 milliards d’euros par "
  "an.",
  "Le déséquilibre européen est une épargne disponible face à un "
  "investissement insuffisant.",
  "Mario Draghi", fam='institutionnel')
O('c28_o07', 2026, "The New Global Imbalances",
  "Rey et ses coauteurs y documentent la réouverture des déséquilibres "
  "mondiaux et le poids croissant des flux privés de portefeuille.",
  "Depuis 2018, la somme des excédents augmente d’environ 25 % et celle des "
  "déficits d’environ 35 %.",
  "Hélène Rey et al.")

# ---------------------------------------------------------------- théories
T('c28_t01', 1974, "Économie d’endettement et économie de marchés",
  "Le financement externe est dominé soit par le crédit bancaire, soit par "
  "l’émission de titres ; une économie réelle combine les deux.",
  "La typologie situe les trois périodes : marchés avant 1930, crédit de 1945 "
  "aux années 1970, marchés depuis 1980.",
  "John Hicks")
T('c28_t02', 1987, "Les 3D de la globalisation financière",
  "Désintermédiation, déréglementation et décloisonnement se renforcent "
  "mutuellement pour constituer un marché mondial des capitaux.",
  "Sans déréglementation pas de décloisonnement, et sans décloisonnement la "
  "désintermédiation serait restée nationale.",
  "Henri Bourguinat")
T('c28_t03', 1990, "Paradoxe de Lucas",
  "Les capitaux ne circulent pas des pays riches vers les pays pauvres autant "
  "que le prédisent les rendements marginaux décroissants.",
  "Liquidité des marchés, rendement corrigé du risque et capital humain "
  "l’expliquent.",
  "Robert Lucas")
T('c28_t04', 1979, "Crises de change de première génération",
  "Des déséquilibres persistants rendent la parité indéfendable : les réserves "
  "s’épuisent et la dévaluation devient inévitable.",
  "Le Mexique de 1994-1995 en est l’illustration canonique.",
  "Paul Krugman")
T('c28_t05', 1994, "Crises de change de deuxième génération",
  "Les marchés anticipent que les autorités préféreront l’activité à la "
  "parité : l’anticipation augmente le coût de la défense et se vérifie.",
  "La sortie de la livre sterling du mécanisme de change européen en 1992.",
  "Maurice Obstfeld")
T('c28_t06', 1998, "Crises de change de troisième génération",
  "La fragilité des bilans — dettes courtes en devises, actifs incertains — "
  "transforme la chute de la monnaie en crise bancaire et souveraine.",
  "La Thaïlande et la crise asiatique de 1997-1998.",
  "Paul Krugman")
T('c28_t07', 2015, "Du trilemme au dilemme",
  "Le cycle financier mondial transmet les variations des taux étrangers au "
  "crédit domestique, quel que soit le régime de change.",
  "L’autonomie monétaire reste limitée même en changes flottants.",
  "Hélène Rey")
T('c28_t08', 1973, "La stabilité comme bien public mondial",
  "Kindleberger énumère cinq fonctions de l’hégémon, dont la fourniture de "
  "prêts contracycliques et le rôle de prêteur en dernier ressort.",
  "Le cadre qui relie les désordres de l’entre-deux-guerres et la protection "
  "offerte aujourd’hui par le système financier américain.",
  "Charles Kindleberger", fam='institutionnel')

# -------------------------------------------------------------- événements
E('c28_e01', 1867, "Loi française sur les sociétés anonymes",
  "La loi libéralise la constitution des sociétés anonymes et facilite la "
  "mobilisation de capitaux par actions.",
  "La deuxième révolution industrielle exige des investissements que les "
  "ressources propres ne suffisent plus à financer.", fam='institutionnel')
E('c28_e02', 1933, "Glass-Steagall Act : séparation des activités bancaires",
  "Les États-Unis séparent certaines activités de banque commerciale et de "
  "banque d’investissement après la crise de 1929.",
  "La spécialisation des établissements caractérise l’économie d’endettement, "
  "avant le retour de la banque universelle.", fam='institutionnel')
E('c28_e03', 1984, "Loi bancaire française et banque universelle",
  "Un même groupe peut combiner dépôts, crédit, opérations de marché et "
  "gestion d’actifs.",
  "Le décloisonnement interne efface les frontières entre métiers bancaires.",
  fam='institutionnel')
E('c28_e04', 1987, "Fin de l’encadrement du crédit en France",
  "Les autorités abandonnent le contrôle administratif de la progression des "
  "prêts bancaires au profit de règles prudentielles.",
  "Autour de 1980, le financement bancaire représentait encore près de 90 % "
  "des besoins de financement.", fam='institutionnel')
E('c28_e05', 1982, "Crise de la dette mexicaine et banques « too big to fail »",
  "Les difficultés de paiement du Mexique exposent des banques américaines "
  "très engagées et font craindre une contagion.",
  "L’anticipation d’un sauvetage engendre un aléa moral : la prise de risque "
  "s’en trouve encouragée.")
E('c28_e06', 1989, "Consensus de Washington",
  "Williamson désigne par cette expression un ensemble de recommandations "
  "formulées à propos de l’Amérique latine.",
  "Ouverture commerciale, privatisations, libéralisation financière et "
  "discipline budgétaire orientent les programmes d’ajustement.",
  fam='institutionnel')
E('c28_e07', 1994, "Crise du peso mexicain",
  "Sorties de capitaux, baisse des réserves puis abandon de l’ancrage : le "
  "peso chute d’environ 60 %.",
  "Le PIB réel recule d’environ 6,2 % en 1995 et la formation brute de capital "
  "de 30,9 %.")
E('c28_e08', 1997, "Crise asiatique : de la Thaïlande à la région",
  "Entrées de capitaux, crédit immobilier, défiance bancaire, sudden stop puis "
  "effondrement du baht.",
  "La contagion emprunte trois canaux : commercial, confiance et financier ; "
  "la Chine et l’Inde, moins ouvertes, sont moins touchées.")
E('c28_e09', 2001, "Défaut argentin et abandon du currency board",
  "La parité fixe avec le dollar prive l’Argentine d’autonomie monétaire ; le "
  "défaut survient fin 2001, la parité tombe début 2002.",
  "La pauvreté touche environ la moitié de la population au plus fort de la "
  "crise.")
E('c28_e10', 2008, "Subprimes : de la dette privée à la dette publique",
  "Défauts des ménages, pertes bancaires, récession, puis interventions "
  "publiques et baisse des recettes fiscales.",
  "La titrisation avait diffusé les créances dans de nombreux portefeuilles, "
  "rendant la localisation du risque difficile.")
E('c28_e11', 2017, "Première obligation souveraine verte française",
  "La France émet une obligation verte d’environ 7 milliards d’euros, affectée "
  "à des projets à bénéfice environnemental.",
  "La crédibilité de l’instrument dépend de la transparence des critères et de "
  "la traçabilité des fonds.", fam='institutionnel')
E('c28_e12', 2022, "Défauts du Sri Lanka et du Ghana",
  "L’épuisement des réserves et le poids des échéances conduisent à la "
  "suspension des paiements sur une partie de la dette extérieure.",
  "Au Sri Lanka, les seuls intérêts absorbent plus de 70 % des recettes "
  "publiques en 2022.")
E('c28_e13', 2022, "COP27 : fonds pour les pertes et préjudices",
  "La conférence crée un fonds consacré aux dommages subis par les pays les "
  "plus exposés au changement climatique.",
  "Les financements climatiques internationaux passent de 58,5 milliards de "
  "dollars en 2016 à 115,9 milliards en 2022.", fam='institutionnel')
E('c28_e14', 2024, "COP29 : objectif de 300 milliards de dollars par an",
  "Les États fixent un objectif d’au moins 300 milliards de dollars par an "
  "d’ici 2035 pour le financement climatique des pays en développement.",
  "Il faut distinguer les objectifs annoncés, les engagements pris et les "
  "sommes effectivement versées.", fam='institutionnel')
