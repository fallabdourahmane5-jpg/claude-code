# -*- coding: utf-8 -*-
"""Auteurs du chapitre 8 de deuxième année (clé 28).

AUTEURS : fiches complètes. Un auteur déjà présent reçoit le nouveau chapitre
et, le cas échéant, ses œuvres manquantes.
AJOUT : auteurs déjà présents simplement rattachés au chapitre.
MAJ : phrase ajoutée à la fiche d'un auteur déjà présent.
"""

AUTEURS = [
 {'name': "Eugene Fama", 'dates': "1939-",
  'courant': "Théorie financière", 'chapters': [28],
  'idea': "L’efficience informationnelle : les prix des actifs intègrent "
          "l’information disponible",
  'oeuvres': ["Travaux sur l’efficience des marchés financiers"],
  'detail': "Fama définit un marché informationnellement efficient comme un "
            "marché dont les prix intègrent l’information disponible, selon "
            "l’ensemble d’informations retenu. Une information nouvelle entraîne "
            "une révision des anticipations, donc une variation des prix, qui "
            "fournit un signal pour les décisions de placement et "
            "d’investissement. C’est l’un des avantages attendus de la "
            "globalisation financière : les marchés produisent de l’information "
            "et permettent de départager les projets. L’exemple contemporain de "
            "l’intelligence artificielle en montre aussi la fragilité : des "
            "anticipations de profits élevés font monter les valorisations et "
            "facilitent les levées de fonds, mais les cours peuvent se retourner "
            "si les résultats déçoivent.",
  'phrase': "Fama fournit l’argument théorique en faveur des marchés : les prix "
            "sont des signaux. C’est précisément ce que la formation des bulles "
            "vient contredire."},

 {'name': "Maurice Obstfeld", 'dates': "1952-",
  'courant': "Macroéconomie internationale", 'chapters': [28],
  'idea': "Les crises de change de deuxième génération : l’anticipation d’un "
          "abandon de parité se vérifie elle-même",
  'oeuvres': ["Modèles de crises de change autoréalisatrices (1994)"],
  'detail': "Obstfeld montre en 1994 qu’une crise de change peut survenir sans "
            "dégradation préalable des fondamentaux. Il suffit que les marchés "
            "anticipent que les autorités préféreront abandonner la parité plutôt "
            "que supporter le coût économique de sa défense. L’anticipation "
            "provoque des ventes de la monnaie, oblige à relever les taux, pénalise "
            "le crédit et l’activité, et rend donc l’abandon plus probable : elle "
            "se vérifie elle-même. La sortie de la livre sterling du mécanisme de "
            "change européen en septembre 1992 en offre l’illustration : les taux "
            "allemands sont élevés après la réunification, l’économie britannique "
            "est faible, et les spéculateurs parient sur le choix de l’activité.",
  'phrase': "Obstfeld permet de sortir du raisonnement en termes de seuls "
            "fondamentaux : la crédibilité d’un engagement est elle-même un "
            "déterminant de sa soutenabilité."},

 {'name': "Gita Gopinath", 'dates': "1971-",
  'courant': "Macroéconomie internationale", 'chapters': [28],
  'idea': "Des contrôles ciblés des capitaux peuvent constituer un instrument "
          "prudentiel",
  'oeuvres': ["Travaux au FMI sur les flux de capitaux et les instruments "
              "macroprudentiels (2019)"],
  'detail': "Gopinath défend l’idée que les contrôles de capitaux ne sont pas "
            "nécessairement une entorse à l’ouverture financière, mais peuvent "
            "constituer un instrument prudentiel lorsque des financements "
            "étrangers trop faciles encouragent l’accumulation de dettes courtes "
            "et libellées en devises. La logique est préventive : encadrer en "
            "amont les entrées les plus volatiles réduit le montant à refinancer "
            "si les prêteurs se retirent, alors que freiner les sorties pendant "
            "la crise intervient quand les engagements ont déjà été contractés. "
            "Réserve obligatoire non rémunérée au Chili et en Colombie, taxation "
            "des flux entrants au Brésil, plafonds sur les dettes en devises "
            "illustrent ces outils.",
  'phrase': "Gopinath fait basculer le débat : la question n’est plus d’ouvrir ou "
            "de fermer, mais de choisir quels flux encadrer et à quel moment."},

 {'name': "Atif Mian", 'dates': "1975-",
  'courant': "Macroéconomie de la dette", 'chapters': [28],
  'idea': "Le supercycle de la dette : l’épargne abondante finance une "
          "consommation à crédit qui finit par freiner la demande",
  'oeuvres': ["« Briser le supercycle de la dette », Finance & Development "
              "(mars 2024)"],
  'detail': "Mian rappelle que l’endettement a deux versants : la capacité "
            "d’emprunt des ménages et des gouvernements a pour contrepartie "
            "l’abondance de l’épargne des plus riches et de certains pays "
            "excédentaires. Il souligne qu’une part importante de cette épargne a "
            "financé la consommation à crédit plutôt que l’investissement, avec "
            "peu d’effets sur les revenus futurs des débiteurs. Le mécanisme se "
            "retourne : les remboursements compriment la consommation des "
            "débiteurs, tandis que les créanciers consomment une faible part des "
            "sommes reçues, de sorte que la demande globale est freinée. La dette "
            "publique mondiale, après le bond de 2020, remonterait vers 100 % du "
            "PIB mondial à la fin de la décennie.",
  'phrase': "Mian relie inégalités et endettement : l’épargne des uns est la "
            "dette des autres, et ce qu’elle finance détermine si la dette est "
            "soutenable."},

 {'name': "Jézabel Couppey-Soubeyran", 'dates': "1972-",
  'courant': "Économie monétaire et financière", 'chapters': [28],
  'idea': "La transition écologique se heurte à un problème de rentabilité "
          "privée, non de volume d’épargne",
  'oeuvres': ["Travaux sur le financement de la transition écologique",
              "« L’euro numérique, les risques d’une mise en œuvre en deçà des "
              "enjeux », L’Économie mondiale 2027"],
  'detail': "Couppey-Soubeyran estime qu’environ deux tiers des investissements "
            "verts étudiés seraient peu ou pas rentables pour un financeur privé. "
            "Le problème du financement de la transition n’est donc pas seulement "
            "un problème de volume d’épargne : le rendement social de ces projets "
            "dépasse leur rendement privé, de sorte que la demande de financement "
            "excède les fonds que les investisseurs acceptent d’apporter. Elle "
            "analyse par ailleurs les résistances du secteur bancaire à l’euro "
            "numérique : les banques craignent la conversion de dépôts peu "
            "rémunérés, ce qui conduit à un plafond de détention envisagé autour "
            "de 3 000 euros et à l’absence de rémunération.",
  'phrase': "Elle fournit l’argument décisif contre l’idée que les marchés "
            "financeront spontanément la transition : la rentabilité privée est "
            "le verrou, pas l’épargne."},

 {'name': "Jean Pisani-Ferry", 'dates': "1951-",
  'courant': "Économie des politiques publiques", 'chapters': [28],
  'idea': "Chiffrer l’effort d’investissement supplémentaire qu’exige la "
          "transition écologique",
  'oeuvres': ["Rapport sur les incidences économiques de l’action pour le "
              "climat, avec Selma Mahfouz"],
  'detail': "Avec Selma Mahfouz, Pisani-Ferry établit la référence française du "
            "chiffrage de la transition : 70 à 100 milliards d’euros "
            "d’investissements supplémentaires par an. Rapporté aux ordres de "
            "grandeur internationaux — 2 à 3 % du PIB pour la décarbonation, 3 à "
            "4 % en incluant la biodiversité, environ 2 500 milliards de dollars "
            "par an dans le monde et plus de 600 milliards d’euros par an pour "
            "l’Union européenne jusqu’en 2030 —, ce montant pose la question du "
            "partage entre financement privé et financement public, et celle de "
            "la réorientation des flux existants lorsque les ressources nouvelles "
            "sont difficiles à mobiliser.",
  'phrase': "Le rapport donne les ordres de grandeur sans lesquels un "
            "développement sur le financement de la transition reste abstrait."},

 {'name': "Kenneth Rogoff", 'dates': "1953-",
  'courant': "Macroéconomie et finance internationale", 'chapters': [27, 28],
  'idea': "La récurrence historique des crises financières et la mesure du "
          "privilège financier américain",
  'oeuvres': ["This Time Is Different: Eight Centuries of Financial Folly, avec "
              "Carmen Reinhart (2009)",
              "Our Dollar, Your Problem (2025)"],
  'detail': "Avec Carmen Reinhart, Rogoff montre que l’idée selon laquelle "
            "« cette fois, c’est différent » conduit régulièrement les agents à "
            "sous-estimer des fragilités déjà observées : la montée du levier, du "
            "crédit ou de l’endettement extérieur signale une vulnérabilité, même "
            "si la date du retournement reste incertaine. Leur graphique le plus "
            "cité rapproche la mobilité internationale des capitaux de la "
            "fréquence des crises bancaires : les phases de forte mobilité, avant "
            "1914 et depuis les années 1980, coïncident avec les épisodes les plus "
            "nombreux. Rogoff évalue par ailleurs à 0,5 à 1 % du PIB par an "
            "l’avantage que les États-Unis tirent du rôle international du dollar.",
  'phrase': "Reinhart et Rogoff fournissent la perspective longue : l’ouverture "
            "financière n’invente pas les crises, elle en augmente la fréquence."},
]

# auteurs déjà présents dans la section, rattachés au chapitre 28
AJOUT = [
 "John Hicks", "Henri Bourguinat", "Jean-Baptiste Say", "John Maynard Keynes",
 "Helmut Schmidt", "Milton Friedman", "Paul Bairoch", "Joseph Schumpeter",
 "Robert Lucas", "Franco Modigliani", "Dominique Plihon", "Pierre-Noël Giraud",
 "Charles Kindleberger", "Carmen Reinhart", "Paul Krugman", "John Williamson",
 "Ragnar Nurkse", "Mario Draghi", "Hélène Rey", "Joseph Stiglitz",
 "Paul Volcker", "Robert Mundell",
]

MAJ = {
 "John Hicks":
   "Hicks (1974) distingue l’économie d’endettement, où le financement externe "
   "est dominé par le crédit bancaire et où les marchés restent étroits et "
   "cloisonnés, et l’économie de marchés de capitaux, où l’émission de titres "
   "prend la place centrale. La typologie situe chaque période historique du "
   "financement, de la domination du crédit entre 1945 et les années 1970 au "
   "retour des marchés depuis 1980.",
 "Henri Bourguinat":
   "Bourguinat (1987) résume la globalisation financière par les « 3D » — "
   "désintermédiation, déréglementation, décloisonnement — et distingue trois "
   "stades de la finance internationale : économie d’endettement, économie de "
   "marchés financiers, puis économie de spéculation.",
 "Robert Lucas":
   "Le paradoxe de Lucas (1990) constate que les capitaux des pays riches se "
   "dirigent vers les pays pauvres bien moins massivement que ne le prévoit le "
   "modèle des rendements marginaux décroissants : liquidité des marchés, "
   "rendement corrigé du risque et externalités liées au capital humain "
   "l’expliquent.",
 "Franco Modigliani":
   "Appliquée aux nations, la théorie du cycle de vie d’Ando et Modigliani "
   "suggère qu’une population en phase d’accumulation dégage une épargne élevée "
   "et place à l’étranger. Les excédents durables du Japon, de l’Allemagne et de "
   "la Corée du Sud malgré le vieillissement en montrent les limites.",
 "Dominique Plihon":
   "Dans Les capitalismes contemporains (2025), Plihon analyse le passage du "
   "capitalisme fordiste au capitalisme actionnarial : les investisseurs "
   "institutionnels détiennent plus de 50 % des actions en France et aux "
   "États-Unis, et leur concentration transforme la gouvernance, le partage de "
   "la valeur ajoutée et l’horizon des décisions d’entreprise.",
 "Pierre-Noël Giraud":
   "Le Commerce des promesses rappelle que la valeur d’un actif financier dépend "
   "des revenus futurs attendus : un changement d’anticipations la modifie "
   "rapidement, et le crédit amplifie cette variation lorsqu’il finance des "
   "positions supérieures aux fonds propres.",
 "Charles Kindleberger":
   "Le monde en dépression, 1929-1939 (1973) présente la stabilité commerciale, "
   "monétaire et financière comme un bien public mondial et énumère les cinq "
   "fonctions de l’hégémon, dont le rôle de prêteur en dernier ressort lors des "
   "crises.",
 "Paul Krugman":
   "Krugman fournit deux des trois modèles de crises de change : la première "
   "génération (1979), où des déséquilibres persistants rendent la parité "
   "indéfendable, et la troisième (1998), où la fragilité des bilans en devises "
   "transforme la chute de la monnaie en crise bancaire et souveraine.",
 "John Williamson":
   "Williamson forge en 1989 l’expression « consensus de Washington » pour "
   "désigner les recommandations formulées à propos de l’Amérique latine : "
   "ouverture commerciale, privatisations, libéralisation financière, discipline "
   "budgétaire et réorientation des dépenses publiques.",
 "Hélène Rey":
   "Rey (2015) montre que le trilemme de Mundell devient un dilemme : avec la "
   "mobilité des capitaux, le cycle financier mondial transmet les variations des "
   "taux étrangers au crédit domestique, ce qui limite l’autonomie monétaire y "
   "compris en changes flottants.",
 "Joseph Schumpeter":
   "Pour Schumpeter, le crédit donne à l’entrepreneur les moyens d’introduire de "
   "nouvelles combinaisons productives : la monnaie agit donc sur la production "
   "et la croissance. L’argument éclaire la difficulté des start-up à se financer "
   "auprès de banques tenues par des règles prudentielles.",
 "Ragnar Nurkse":
   "Le cercle vicieux de la pauvreté — faibles revenus, faible épargne, "
   "investissement insuffisant, faibles gains de productivité — explique pourquoi "
   "le développement d’un financement en monnaie nationale, qui supprimerait le "
   "risque de change, reste limité dans les économies les plus fragiles.",
}
