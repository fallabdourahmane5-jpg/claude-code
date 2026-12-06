# -*- coding: utf-8 -*-
"""Banque de quiz du chapitre 7 de deuxième année (ch. 27) — dernier tiers.

Sous-parties c27-17 à c27-25 : DTS et accords de la Jamaïque, promesses et
démentis du flottement, coopération monétaire, dédollarisation et guerre des
monnaies 2.0, MNBC, dysfonctionnements du SMI, suprématie du dollar,
concurrents possibles et scénarios d'avenir.
"""
from q_base import lot, trouver

L = lot(27)
T = lambda m, sp=None, d=0: trouver(27, m, depuis=d, sp=sp)

# ============================================================ c27-17

L.qcm('c27-17', 'connaitre', T('cree en 1969 les droits de tirage', 'c27-17'),
 "Pourquoi le FMI crée-t-il les droits de tirage spéciaux en 1969 ?",
 ["Pour remplacer l’or comme unité de compte du Fonds",
  "Pour compléter les réserves internationales et limiter la dépendance au "
  "dollar",
  "Pour financer les programmes de développement de la BIRD",
  "Pour sanctionner les pays pratiquant des dévaluations compétitives"],
 1,
 "Les DTS sont créés au moment où les difficultés de Bretton Woods deviennent "
 "manifestes : il s’agit de compléter les réserves internationales sans "
 "dépendre uniquement de l’émission de dollars. Le cours souligne que cette "
 "innovation rappelle le projet de bancor de Keynes, qui envisageait une unité "
 "monétaire internationale indépendante des monnaies nationales. La filiation "
 "intellectuelle est donc directe, même si le DTS reste un complément de "
 "réserves et non une véritable monnaie.",
 ["La démonétisation de l’or relève des accords de la Jamaïque, en 1976.",
  "Le financement du développement est la mission de la BIRD, pas celle des DTS.",
  "Les DTS ne sont pas un instrument de sanction mais un actif de réserve."])

L.qcmm('c27-17', 'comprendre', T('Le mecanisme repose sur quatre principes', 'c27-17'),
 "Sur quels principes repose le fonctionnement des DTS ?",
 ["Le FMI décide d’une allocation globale de DTS, créés ex nihilo",
  "Chaque pays reçoit des DTS proportionnellement à sa quote-part",
  "Un État peut échanger ses DTS contre des devises auprès d’autres États "
  "membres",
  "Les avoirs et utilisations de DTS donnent lieu à des intérêts",
  "Les DTS peuvent servir de moyen de paiement aux entreprises et aux ménages"],
 [0, 1, 2, 3],
 "Création, répartition, conversion et rémunération : ce sont les quatre "
 "principes énoncés par le cours. La cinquième proposition est fausse et "
 "constitue l’erreur la plus fréquente : les DTS ne circulent pas dans "
 "l’économie, ils constituent une créance sur les États membres détenue par les "
 "autorités monétaires. Un pays subissant une pression à la baisse sur sa "
 "monnaie peut convertir ses DTS en devises pour intervenir sur le marché des "
 "changes : c’est leur usage caractéristique.",
 ["Exact : l’allocation globale est décidée par le Fonds.",
  "Exact : la répartition est proportionnelle aux quotes-parts.",
  "Exact : la conversion se fait auprès d’autres États membres.",
  "Exact : un taux du DTS rémunère avoirs et utilisations.",
  "Faux : les DTS ne sont pas accessibles aux agents privés."])

L.ordre('c27-17', 'connaitre', T('1974 : adoption d un panier de monnaies', 'c27-17'),
 "Remettez dans l’ordre les étapes de la définition de la valeur du DTS.",
 ["1969 : création des DTS, valeur initialement liée à l’or et équivalente à un "
  "dollar",
  "1974 : adoption d’un panier de monnaies",
  "1981 : réduction à cinq monnaies — dollar, yen, livre, franc français et "
  "deutschemark",
  "1999 : l’euro remplace le franc et le deutschemark",
  "2016 : intégration du renminbi chinois"],
 "L’évolution du panier traduit la diversification progressive des monnaies "
 "internationales : il comprend aujourd’hui cinq devises — dollar, euro, yen, "
 "livre sterling et renminbi. Le taux d’intérêt du DTS est calculé à partir des "
 "taux à court terme de ces monnaies et sert de référence aux opérations "
 "financières du FMI. L’entrée du yuan en 2016 est une étape symbolique "
 "importante de son internationalisation.")

L.qcm('c27-17', 'appliquer', T('650 milliards de dollars de DTS', 'c27-17'),
 "Lors de l’allocation exceptionnelle de DTS d’août 2021, quelle part revient "
 "aux 136 pays qui en avaient le plus besoin ?",
 ["67 %", "20 %", "13 %", "50 %"],
 1,
 "L’allocation de 650 milliards de dollars se répartit très inégalement : 67 % "
 "aux 32 pays émetteurs de monnaies de réserve, 13 % aux 22 pays disposant déjà "
 "de réserves importantes, et seulement 20 % aux 136 pays qui en avaient le plus "
 "besoin. Le paradoxe est clair : les pays qui disposent déjà des réserves les "
 "plus importantes reçoivent l’essentiel des nouveaux DTS, parce que "
 "l’allocation est proportionnelle aux quotes-parts et non aux besoins effectifs "
 "de liquidité internationale.",
 ["67 % est la part des 32 pays émetteurs de monnaies de réserve.",
  "13 % est la part des 22 pays déjà bien pourvus en réserves.",
  "50 % ne figure pas dans la répartition donnée par le cours."])

L.vf('c27-17', 'comprendre', T('Recyclage des DTS', 'c27-17'),
 "Le G20 s’était fixé un objectif de recyclage de 100 milliards de dollars de "
 "DTS, et cet objectif a été atteint.",
 True,
 "Le recyclage est le mécanisme par lequel les pays disposant de réserves "
 "suffisantes réorientent volontairement une partie de leurs DTS vers les pays "
 "qui en ont davantage besoin. L’objectif de 100 milliards de dollars fixé par "
 "le G20 a été atteint, et la France s’est engagée à recycler 40 % des DTS "
 "qu’elle a reçus, soit environ 10,6 milliards de dollars. Le recyclage est la "
 "réponse apportée au défaut de conception de l’allocation initiale.",
 "Objectif G20 de 100 milliards atteint ; France : 40 % de ses DTS.")

L.qcm('c27-17', 'connaitre', T('comedie bouffonne', 'c27-17'),
 "Qui qualifie les accords de la Jamaïque de « comédie bouffonne » ?",
 ["Milton Friedman", "Robert Triffin", "Robert Mundell", "Jacques Rueff"],
 1,
 "La critique est de Robert Triffin, qui juge les engagements des accords de "
 "1976 trop imprécis. Les accords reconnaissent la liberté des États de choisir "
 "leur régime de change, l’abandon de l’or comme référence centrale et la "
 "possibilité d’un retour ultérieur à des parités stables mais ajustables "
 "fondées sur les DTS. Mais ce retour reste théorique : aucune date n’est fixée, "
 "aucune marge de fluctuation n’est déterminée, il n’est prévu que « lorsque les "
 "conditions le permettront » et exige une majorité de 85 % des droits de vote.",
 ["Friedman est le défenseur des changes flexibles, satisfait du nouveau régime.",
  "Mundell apporte le triangle d’incompatibilité, pas cette formule.",
  "Rueff est l’auteur du « déficit sans pleurs », sur un autre sujet."])

L.qcmm('c27-17', 'raisonner', T('triangle d incompatibilite de Mundell', 'c27-17'),
 "Selon le triangle d’incompatibilité de Mundell, quels objectifs un pays ne "
 "peut-il pas réunir simultanément ?",
 ["Un taux de change fixe",
  "Une libre circulation des capitaux",
  "Une politique monétaire autonome",
  "Un excédent courant durable"],
 [0, 1, 2],
 "Le triangle énonce qu’un pays ne peut atteindre que deux de ces trois "
 "objectifs à la fois. Dans le contexte contemporain, les grandes économies "
 "veulent conserver la liberté des mouvements de capitaux et l’autonomie de "
 "leur politique monétaire : elles renoncent donc au change fixe, ce qui "
 "explique le maintien des changes flottants entre grandes devises. L’excédent "
 "courant n’est pas un sommet du triangle : c’est un solde, pas un objectif de "
 "régime monétaire.",
 ["Exact : le change fixe est l’un des trois sommets.",
  "Exact : la mobilité des capitaux est le deuxième sommet.",
  "Exact : l’autonomie monétaire est le troisième sommet.",
  "Faux : le solde courant n’est pas un sommet du triangle."])

L.courte('c27-17', 'raisonner', T('institutionnalisent la diversite des regimes', 'c27-17'),
 "Pourquoi dit-on que les accords de la Jamaïque ne créent pas un véritable "
 "ordre monétaire international ?",
 "Bretton Woods imposait une règle commune : une parité déclarée, des marges de "
 "± 1 %, une surveillance du FMI et une institution de financement. Les accords "
 "de 1976 font l’inverse : ils reconnaissent la liberté de chaque État de "
 "choisir son régime de change et abandonnent l’or comme référence centrale, "
 "sans fixer de règle de remplacement. Le retour aux parités stables n’est prévu "
 "que « lorsque les conditions le permettront », sans date ni marge, et exige "
 "85 % des droits de vote. Le résultat est un système hybride où coexistent "
 "changes flottants entre grandes devises, unions monétaires régionales comme la "
 "zone euro et régimes fixes ou administrés choisis par des pays émergents. La "
 "Jamaïque institutionnalise donc la diversité plutôt qu’un ordre.",
 [(["liberte", "choix", "regime de change"], "le principe de libre choix"),
  (["or", "abandon", "demonetisation"], "l’abandon de la référence métallique"),
  (["imprecis", "aucune date", "85", "hypothetique"], "le caractère non contraignant"),
  (["hybride", "coexistence", "diversite", "zone euro"], "la juxtaposition de régimes")],
 "Cet argument sert à nuancer toute dissertation sur la régulation du SMI : "
 "depuis 1976, il n’existe plus de système monétaire international au sens "
 "strict, mais un ensemble de choix nationaux coordonnés de façon ponctuelle. "
 "On peut le relier au triangle de Mundell, qui explique pourquoi ce non-régime "
 "est rationnel du point de vue de chaque grande puissance.")

# ============================================================ c27-18

L.qcm('c27-18', 'connaitre', T('defenseur des changes flexibles', 'c27-18'),
 "Quel économiste défend l’idée que le marché des changes permet une meilleure "
 "adaptation des taux de change aux fondamentaux ?",
 ["John Maynard Keynes", "Milton Friedman", "Robert Triffin", "Michel Aglietta"],
 1,
 "Milton Friedman est le principal défenseur des changes flexibles. Les "
 "partisans du flottement avancent quatre arguments : le marché détermine le "
 "taux de change d’équilibre, la spéculation est stabilisatrice, les "
 "déséquilibres extérieurs se résorbent automatiquement, et le flottement "
 "préserve l’autonomie monétaire en évitant la transmission des politiques "
 "monétaires étrangères. Ces quatre promesses seront toutes démenties par "
 "l’expérience postérieure à 1973.",
 ["Keynes défend au contraire un ajustement organisé par une institution internationale.",
  "Triffin critique les accords de la Jamaïque et plaide pour plus de coordination.",
  "Aglietta analyse l’« orgie d’endettement » qui accompagne le flottement."])

L.assoc('c27-18', 'comprendre', T('Surevaluation : le taux de change est trop eleve', 'c27-18'),
 "Associez chaque situation de change fixe à sa définition.",
 [["Surévaluation",
   "le taux de change est trop élevé par rapport à la compétitivité réelle"],
  ["Sous-évaluation",
   "le taux est maintenu artificiellement bas pour favoriser les exportations"],
  ["Régime flottant",
   "le taux de change est déterminé par l’offre et la demande de devises"]],
 "L’argument des flexibilistes part de ce constat : en change fixe, les "
 "autorités peuvent choisir une parité inadaptée aux fondamentaux, dans un sens "
 "ou dans l’autre. Le flottement est censé supprimer ce risque d’erreur "
 "administrative en confiant la détermination du taux au marché. Encore faut-il "
 "que le marché corrige les écarts à l’équilibre : c’est le rôle que Friedman "
 "attribue à la spéculation.")

L.qcmm('c27-18', 'comprendre', T('quatre avantages theoriques du flottement', 'c27-18'),
 "Quels sont les avantages théoriques attribués aux changes flottants ?",
 ["La détermination du taux de change d’équilibre par le marché",
  "Une spéculation stabilisatrice",
  "L’ajustement automatique des balances des paiements",
  "L’autonomie monétaire et une moindre contagion des politiques économiques",
  "La suppression des crises bancaires"],
 [0, 1, 2, 3],
 "Les quatre premiers avantages sont ceux énumérés par le cours. La suppression "
 "des crises bancaires n’a jamais été promise par les flexibilistes, et "
 "l’expérience montre au contraire que le flottement s’accompagne d’une "
 "intensification des mouvements de capitaux et d’un retour des crises "
 "financières : Michel Aglietta et Virginie Coudert parlent d’une période "
 "d’« orgie d’endettement » dans Le dollar et le système monétaire "
 "international (2014).",
 ["Exact : c’est le premier argument flexibiliste.",
  "Exact : pour Friedman, les spéculateurs corrigent les écarts à l’équilibre.",
  "Exact : le taux de change doit jouer le rôle de variable d’ajustement.",
  "Exact : le flottement doit libérer la politique monétaire de la défense d’une parité.",
  "Faux : aucun des quatre arguments ne porte sur les crises bancaires."])

L.assoc('c27-18', 'raisonner', T('Arguments flexibilistesRealite observee', 'c27-18'),
 "Associez chaque argument flexibiliste au démenti que l’expérience lui apporte "
 "depuis 1973.",
 [["Le marché détermine le taux de change d’équilibre",
   "les taux de change connaissent d’amples fluctuations"],
  ["La spéculation est stabilisatrice",
   "les comportements mimétiques peuvent amplifier les variations"],
  ["Les balances des paiements s’équilibrent automatiquement",
   "les déficits et excédents structurels persistent"],
  ["Les politiques monétaires gagnent en autonomie",
   "les mouvements de capitaux transmettent les chocs internationaux"]],
 "Le tableau de confrontation est l’outil le plus efficace pour traiter un sujet "
 "sur les changes flottants : il structure à lui seul une partie entière. Les "
 "déséquilibres persistants sont documentés — déficits récurrents des "
 "États-Unis, excédents durables de l’Allemagne, du Japon et de la Chine — et "
 "le choc Volcker de 1979-1982 illustre la transmission internationale des "
 "décisions monétaires américaines.")

L.vf('c27-18', 'raisonner', T('cercle vicieux de la monnaie faible', 'c27-18'),
 "Une spéculation déstabilisatrice peut enfermer une monnaie dans un cercle "
 "vicieux au lieu de la ramener vers sa valeur d’équilibre.",
 True,
 "La spéculation ne ramène pas toujours les monnaies vers leur valeur "
 "d’équilibre : les comportements mimétiques peuvent amplifier les "
 "fluctuations. Le cours décrit le cercle vicieux de la monnaie faible, et "
 "symétriquement une monnaie forte peut continuer à s’apprécier sous l’effet "
 "d’entrées de capitaux, même lorsqu’elle paraît déjà surévaluée. Lorsque la "
 "spéculation accentue les variations, le taux de change ne joue plus son rôle "
 "de mécanisme correcteur et les déséquilibres extérieurs peuvent persister, "
 "voire s’aggraver.",
 "Comportements mimétiques et amplification des fluctuations.")

L.qcm('c27-18', 'comprendre', T('orgie d endettement', 'c27-18'),
 "Quels auteurs décrivent la période ouverte par le flottement comme une "
 "« orgie d’endettement » ?",
 ["Carmen Reinhart et Guillermo Calvo",
  "Michel Aglietta et Virginie Coudert",
  "Olivier Gourinchas et Hélène Rey",
  "Christian de Boissieu et Philippe Schwartz"],
 1,
 "La formule est de Michel Aglietta et Virginie Coudert, dans Le dollar et le "
 "système monétaire international (2014). Elle désigne l’intensification des "
 "mouvements internationaux de capitaux et le développement de la finance "
 "mondialisée qui accompagnent les changes flottants, et qui rouvrent l’ère des "
 "crises financières. Les pays émergents sont les plus exposés : endettés en "
 "devises, ils voient le poids de leur dette s’alourdir quand leur monnaie se "
 "déprécie, et subissent des sorties massives de capitaux quand les taux "
 "américains montent.",
 ["Reinhart et Calvo développent la notion de « peur du flottement ».",
  "Gourinchas et Rey formulent le nouveau dilemme de Triffin.",
  "Boissieu et Schwartz distinguent trois formes de guerre des monnaies."])

L.courte('c27-18', 'raisonner', T('moins comme un ordre monetaire coordonne', 'c27-18'),
 "Le passage aux changes flottants a-t-il corrigé les déséquilibres de Bretton "
 "Woods ?",
 "Non, il les a déplacés. Le flottement devait assurer la détermination du taux "
 "d’équilibre par le marché, une spéculation stabilisatrice, un rééquilibrage "
 "automatique des balances et une autonomie monétaire retrouvée. L’expérience "
 "démontre l’inverse sur chacun des quatre points : les taux connaissent "
 "d’amples fluctuations parfois déconnectées des fondamentaux, les "
 "comportements mimétiques amplifient les écarts, les déficits américains et les "
 "excédents allemands, japonais et chinois deviennent structurels, et la "
 "mobilité des capitaux transmet les chocs monétaires plus fortement qu’avant. "
 "Le choc Volcker en est l’illustration. Le SMI contemporain apparaît donc moins "
 "comme un ordre monétaire coordonné que comme une juxtaposition de régimes de "
 "change exposés à des instabilités récurrentes.",
 [(["fluctuation", "instabilite", "volatil"], "l’instabilité des changes"),
  (["mimetique", "destabilisatrice", "speculation"], "la spéculation déstabilisatrice"),
  (["structurel", "deficit", "excedent", "persist"], "la persistance des déséquilibres"),
  (["capitaux", "transmission", "volcker", "interdependance"], "l’interdépendance accrue")],
 "C’est la conclusion attendue de toute dissertation sur le flottement : il "
 "fournit une réponse au triangle de Mundell, en permettant de combiner mobilité "
 "des capitaux et autonomie monétaire, mais il n’a tenu aucune de ses promesses "
 "d’autorégulation. La leçon est que la flexibilité d’un prix ne garantit pas "
 "l’équilibre quand ce prix est aussi un actif financier.")

# ============================================================ c27-19

L.qcm('c27-19', 'connaitre', T('accords du Plaza', 'c27-19'),
 "Quel est l’objectif des accords du Plaza de 1985 ?",
 ["Stabiliser le dollar après sa forte baisse",
  "Coordonner les interventions du G5 pour faire déprécier un dollar jugé "
  "excessivement fort",
  "Créer une unité de compte européenne indépendante du dollar",
  "Soutenir l’euro lors de ses premières années"],
 1,
 "Les cinq grandes puissances du G5 coordonnent en 1985 leurs interventions pour "
 "provoquer une dépréciation du dollar, jugé excessivement fort après la "
 "politique restrictive de Paul Volcker. La coopération réussit à inverser la "
 "tendance, mais la baisse devient à son tour suffisamment importante pour "
 "justifier une nouvelle intervention : ce sont les accords du Louvre de 1987, "
 "qui cherchent cette fois à freiner la dépréciation. Une intervention en faveur "
 "de l’euro suivra la même logique en 2000.",
 ["C’est l’objet des accords du Louvre, deux ans plus tard.",
  "L’ECU est créé dans le cadre du SME, en 1979.",
  "L’intervention en faveur de l’euro a lieu en 2000."])

L.qcm('c27-19', 'connaitre', T('serpent monetaire europeen', 'c27-19'),
 "Quelles sont les deux contraintes du serpent monétaire européen créé par les "
 "accords de Bâle en 1972 ?",
 ["Un tunnel de ± 1 % et un serpent de ± 2,25 %",
  "Un tunnel de ± 2,25 % autour de la parité avec le dollar et un écart maximal "
  "de 2,25 % entre deux monnaies européennes",
  "Un ancrage sur l’ECU et des marges de ± 15 %",
  "Un ancrage sur le mark et un écart maximal de 6 %"],
 1,
 "Le tunnel correspond aux limites de fluctuation des monnaies vis-à-vis du "
 "dollar, soit ± 2,25 % autour de leur parité. Le serpent impose une marge plus "
 "étroite entre monnaies européennes : l’écart maximal entre deux d’entre elles "
 "est limité à 2,25 %, soit une bande de ± 1,125 % autour d’un cours central "
 "théorique commun. L’échec du dispositif montre qu’une simple limitation des "
 "fluctuations ne suffit pas lorsque les économies européennes divergent.",
 ["Les deux chiffres sont inversés : le tunnel est la contrainte large.",
  "L’ECU apparaît avec le SME en 1979, pas avec le serpent.",
  "Le serpent n’ancre pas les monnaies sur le mark de façon formelle."])

L.qcm('c27-19', 'comprendre', T('ECU', 'c27-19'),
 "Qu’apporte le Système monétaire européen de 1979 par rapport au serpent ?",
 ["Il élargit les marges de fluctuation à ± 15 %",
  "Il remplace la référence au dollar par l’ECU, panier de monnaies européennes, "
  "avec des marges généralement de ± 2,25 % autour des cours pivots bilatéraux",
  "Il supprime toute marge de fluctuation entre monnaies européennes",
  "Il instaure immédiatement une monnaie unique"],
 1,
 "Le SME substitue à l’ancrage sur le dollar une référence proprement "
 "européenne, l’European Currency Unit, et organise des cours pivots "
 "bilatéraux avec des marges généralement de ± 2,25 %, avec certaines "
 "exceptions. L’objectif est de stabiliser les changes pour favoriser les "
 "échanges et l’intégration européenne. Mais le système révèle une asymétrie en "
 "faveur du mark : l’Allemagne représente près de 30 % du PIB communautaire au "
 "début des années 1980, son inflation est plus faible et le mark attire les "
 "capitaux.",
 ["L’élargissement à ± 15 % est postérieur, après la crise de 1992-1993.",
  "Les marges sont réduites, pas supprimées.",
  "La monnaie unique n’arrive qu’avec l’Union économique et monétaire."])

L.vf('c27-19', 'raisonner', T('experience illustre le triangle d incompatibilite', 'c27-19'),
 "L’expérience française de 1981-1983 illustre le triangle d’incompatibilité de "
 "Mundell.",
 True,
 "Dans le cadre du SME, la France ne pouvait pas mener simultanément une "
 "politique monétaire et budgétaire autonome, maintenir la parité du franc et "
 "laisser circuler les capitaux. Le triangle de Mundell impose de renoncer à "
 "l’un des trois objectifs. Le cours souligne que ces contraintes deviennent "
 "encore plus fortes avec la libéralisation financière : les capitaux peuvent "
 "désormais se déplacer rapidement et attaquer les monnaies dont la parité "
 "paraît difficile à défendre, comme le montre la crise du SME de 1992-1993.",
 "Changes fixes, libre circulation des capitaux et autonomie monétaire.")

L.qcm('c27-19', 'connaitre', T('peur du flottement', 'c27-19'),
 "Quels auteurs développent la notion de « peur du flottement » (fear of "
 "floating) ?",
 ["Carmen Reinhart et Guillermo Calvo",
  "Jim O’Neill et Angus Maddison",
  "Michel Aglietta et André Orléan",
  "Hélène Rey et Ludovic Subran"],
 0,
 "Carmen Reinhart et Guillermo Calvo observent que de nombreux pays en "
 "développement hésitent à laisser flotter librement leur monnaie, en raison de "
 "l’instabilité et de l’endettement en devises qui en résulteraient. Certains "
 "choisissent donc la dollarisation, sous deux formes : exclusive, lorsque le "
 "dollar remplace la monnaie nationale comme en Équateur depuis 2000, ou non "
 "exclusive, lorsqu’il circule largement aux côtés de la monnaie nationale "
 "comme au Cambodge.",
 ["O’Neill forge l’acronyme BRIC ; Maddison fournit les données historiques longues.",
  "Aglietta et Orléan analysent les trois formes de confiance monétaire.",
  "Rey et Subran plaident pour le renforcement du rôle international de l’euro."])

L.qcm('c27-19', 'appliquer', T('54,7', 'c27-19'),
 "Selon Angus Maddison, quelle part du PIB mondial représentaient en 1820 les "
 "économies aujourd’hui regroupées sous l’acronyme BRIC ?",
 ["19,5 %", "32,1 %", "41,5 %", "54,7 %"],
 3,
 "Maddison, dans L’économie mondiale : une perspective millénaire (2001), "
 "établit que ces économies représentaient 54,7 % du PIB mondial en 1820 et "
 "seulement 19,5 % en 1973. La remontée récente est documentée par un autre "
 "ordre de grandeur : la part des BRICS historiques dans le PIB mondial en PPA "
 "passe de 20 % en 2003 à 32,1 % en 2023, tandis que celle du G7 passe de 41,5 % "
 "à 29,9 %. Les deux séries se complètent : le rattrapage contemporain est aussi "
 "un retour.",
 ["19,5 % est le point bas de 1973.",
  "32,1 % est la part des BRICS dans le PIB mondial en PPA en 2023.",
  "41,5 % est la part du G7 en 2003."])

L.qcmm('c27-19', 'raisonner', T('Le poids commercial de la Chine ne suffit pas', 'c27-19'),
 "Pourquoi le poids commercial de la Chine ne suffit-il pas à faire du yuan une "
 "monnaie internationale dominante ?",
 ["Parce que la Chine maintient des contrôles sur les mouvements de capitaux",
  "Parce que la confiance des investisseurs dépend aussi de la sécurité "
  "juridique et de la transparence",
  "Parce que la profondeur des marchés financiers chinois reste insuffisante",
  "Parce que le yuan n’est pas accepté dans les échanges commerciaux "
  "internationaux"],
 [0, 1, 2],
 "Le cours est explicite : le poids commercial ne suffit pas, car les contrôles "
 "de capitaux, la confiance des investisseurs et la profondeur des marchés "
 "financiers comptent également. La quatrième proposition est factuellement "
 "fausse : l’usage du yuan progresse dans les paiements, fortement avec la "
 "Russie après 2022, et la Chine développe des infrastructures dédiées — BAII, "
 "Nouvelle banque de développement, accords de swap, CIPS, BRICS Pay. "
 "L’obstacle n’est pas l’acceptation commerciale mais la convertibilité et la "
 "finance.",
 ["Exact : la convertibilité incomplète est l’obstacle principal.",
  "Exact : la confiance institutionnelle est une condition à part entière.",
  "Exact : les marchés chinois restent moins profonds et moins ouverts.",
  "Faux : l’usage commercial du yuan progresse au contraire rapidement."])

L.courte('c27-19', 'raisonner', T('la stabilite des changes demeure un bien collectif', 'c27-19'),
 "Pourquoi peut-on dire que le flottement n’a pas supprimé la coopération "
 "monétaire ?",
 "Le flottement supprime l’obligation de défendre une parité, mais pas "
 "l’intérêt commun à des changes stables. Les faits le montrent à trois "
 "niveaux. Les interventions coordonnées, d’abord : le G5 fait déprécier le "
 "dollar au Plaza en 1985, puis freine sa baisse au Louvre en 1987, et une "
 "intervention soutient l’euro en 2000. Les constructions régionales, ensuite : "
 "serpent monétaire en 1972, SME en 1979, puis union monétaire après les crises "
 "de 1992-1993, l’Europe répondant à l’instabilité par l’intégration. Les "
 "stratégies collectives de réduction de dépendance, enfin, avec les "
 "infrastructures financières des BRICS. La stabilité des changes demeure donc "
 "un bien collectif international, même si la coopération y est devenue "
 "ponctuelle et non plus institutionnelle.",
 [(["plaza", "louvre", "g5", "intervention"], "les interventions coordonnées"),
  (["serpent", "sme", "ecu", "union monetaire"], "l’intégration monétaire régionale"),
  (["brics", "swap", "cips", "dedollar"], "les stratégies collectives contemporaines"),
  (["bien collectif", "cooperation", "ponctuel"], "la nature du bien en jeu")],
 "L’argument évite le contresens qui consiste à opposer mécaniquement changes "
 "fixes et coopération d’un côté, flottement et chacun pour soi de l’autre. "
 "Depuis 1976, la coopération n’a pas disparu : elle a changé de forme, passant "
 "de la règle permanente à l’intervention discrétionnaire, ce qui la rend plus "
 "souple mais moins prévisible.")

# ============================================================ c27-20

L.assoc('c27-20', 'connaitre', T('La nouvelle guerre des monnaies', 'c27-20'),
 "Associez chaque forme de rivalité monétaire distinguée par Christian de "
 "Boissieu et Philippe Schwartz à sa description.",
 [["La guerre traditionnelle des changes",
   "dépréciations ou dévaluations compétitives"],
  ["La guerre par les politiques monétaires",
   "effets internationaux des décisions des banques centrales"],
  ["La guerre des monnaies 2.0",
   "concurrence entre monnaies privées numériques et monnaies publiques"]],
 "La typologie, issue de La nouvelle guerre des monnaies (2025), structure "
 "toute la fin du chapitre. Elle permet de montrer que la rivalité monétaire "
 "n’a pas disparu avec les changes flottants : elle s’est déplacée du taux de "
 "change vers la politique monétaire, puis vers les infrastructures de paiement "
 "et les monnaies numériques.")

L.qcm('c27-20', 'connaitre', T('Guido Mantega', 'c27-20'),
 "Qui dénonce en 2010 une nouvelle « guerre des monnaies » provoquée par les "
 "politiques monétaires américaines ?",
 ["Le ministre brésilien des Finances Guido Mantega",
  "Le président de la Fed Paul Volcker",
  "Le secrétaire au Trésor John Connally",
  "Le gouverneur de la Banque d’Angleterre Mark Carney"],
 0,
 "Après 2008, la Fed abaisse ses taux jusqu’à des niveaux proches de zéro puis "
 "met en œuvre le quantitative easing, c’est-à-dire des achats massifs de "
 "titres destinés à augmenter la liquidité et à réduire les taux longs. Ces "
 "politiques favorisent les entrées de capitaux dans les émergents et "
 "l’appréciation de leurs monnaies : le ministre brésilien Guido Mantega dénonce "
 "en 2010 une guerre des monnaies, car l’appréciation du réal pénalise les "
 "exportateurs brésiliens.",
 ["Volcker est associé au resserrement de 1979-1982.",
  "Connally est l’auteur de « notre monnaie, votre problème », en 1971.",
  "Carney propose en 2019 une monnaie hégémonique synthétique."])

L.vf('c27-20', 'comprendre', T('quantitative tightening', 'c27-20'),
 "Depuis 2022, le resserrement monétaire américain produit sur les émergents des "
 "effets inverses de ceux du quantitative easing.",
 True,
 "Face au retour de l’inflation, la Fed relève ses taux et engage un "
 "quantitative tightening, c’est-à-dire une réduction de son bilan, notamment "
 "par le non-renouvellement de certains titres arrivant à échéance. Là où les "
 "politiques expansionnistes avaient provoqué des entrées de capitaux et des "
 "appréciations de monnaies émergentes, le resserrement provoque le mouvement "
 "inverse, tout aussi déstabilisateur : sorties de capitaux, dépréciations et "
 "alourdissement des dettes libellées en dollars. L’asymétrie des effets "
 "internationaux est donc constante, quel que soit le sens de la politique.",
 "QE après 2008, QT à partir de 2022 : effets internationaux symétriquement inverses.")

L.qcmm('c27-20', 'raisonner', T('Le Bitcoin remplit imparfaitement ces fonctions', 'c27-20'),
 "Pourquoi le Bitcoin ne remplit-il qu’imparfaitement les fonctions de la "
 "monnaie ?",
 ["Sa forte volatilité en fait surtout un actif spéculatif",
  "Il ne constitue pas une réserve de valeur fiable à court terme",
  "Son plafonnement à 21 millions d’unités contribue à sa rareté sans garantir "
  "la stabilité de son prix",
  "Il est interdit dans l’ensemble des pays du G7"],
 [0, 1, 2],
 "Une monnaie doit remplir trois fonctions : intermédiaire des échanges, unité "
 "de compte et réserve de valeur. La volatilité du Bitcoin l’empêche de les "
 "assurer durablement, et la limite de 21 millions d’unités crée de la rareté "
 "sans produire de stabilité. La quatrième proposition est fausse : "
 "l’encadrement diffère selon les juridictions — règlement MiCA dans l’Union "
 "européenne, loi GENIUS aux États-Unis — mais il n’existe pas d’interdiction "
 "généralisée dans le G7.",
 ["Exact : la volatilité en fait un actif spéculatif plus qu’une monnaie.",
  "Exact : la fonction de réserve de valeur est mal assurée.",
  "Exact : la rareté programmée ne produit pas la stabilité.",
  "Faux : les cryptoactifs sont encadrés, non interdits, dans ces pays."])

L.assoc('c27-20', 'comprendre', T('Confiance methodique', 'c27-20'),
 "Associez chaque forme de confiance monétaire identifiée par Michel Aglietta et "
 "André Orléan à sa définition.",
 [["Confiance méthodique",
   "la monnaie est acceptée parce que chacun anticipe que les autres "
   "l’accepteront"],
  ["Confiance hiérarchique",
   "une institution garantit et stabilise le système monétaire"],
  ["Confiance éthique",
   "la monnaie repose sur des valeurs et une légitimité collectivement "
   "reconnues"]],
 "La typologie de La monnaie, entre violence et confiance (2002) est "
 "particulièrement utile pour analyser les cryptoactifs : ils peuvent engendrer "
 "une confiance méthodique, par effet de réseau, mais ils sont dépourvus de "
 "confiance hiérarchique, faute d’institution garante, ce qui explique la "
 "fragilité de leur statut monétaire et le rôle des stablecoins comme tentative "
 "de substitution d’un ancrage privé à une garantie publique.")

L.qcm('c27-20', 'connaitre', T('Stablecoin', 'c27-20'),
 "Qu’est-ce qu’un stablecoin ?",
 ["Une monnaie numérique émise par une banque centrale",
  "Un cryptoactif conçu pour maintenir une valeur stable par rapport à un actif "
  "de référence, généralement une devise",
  "Un jeton représentant un droit sur un actif réel",
  "Un dépôt bancaire garanti par un fonds de garantie public"],
 1,
 "Les stablecoins cherchent à dépasser la volatilité des cryptoactifs "
 "classiques en s’adossant à un actif de référence. Les deux principaux — USDT "
 "émis par Tether et USDC émis par Circle — sont adossés au dollar. Leur "
 "stabilité dépend de la qualité des réserves, de la liquidité des actifs et de "
 "la confiance dans l’émetteur. Ils promettent des transactions "
 "transfrontalières plus rapides et moins coûteuses, le développement des "
 "paiements sur blockchain et la réduction du coût des transferts des diasporas.",
 ["Une monnaie numérique de banque centrale est une MNBC, pas un stablecoin.",
  "Un jeton représentant un droit sur un actif relève de la tokenisation.",
  "Les stablecoins ne bénéficient d’aucune garantie publique équivalente à celle des dépôts."])

L.qcm('c27-20', 'comprendre', T('Cryptomercantilisme', 'c27-20'),
 "Quelle stratégie Éric Monnet désigne-t-il par le terme de "
 "« cryptomercantilisme » ?",
 ["Le remplacement du dollar par un panier de cryptoactifs",
  "L’interdiction des stablecoins au nom de la souveraineté monétaire",
  "Une stratégie combinant innovation financière privée et préservation de "
  "l’hégémonie monétaire américaine",
  "La création d’une monnaie numérique commune aux BRICS"],
 2,
 "Dans « Cryptomercantilisme : la doctrine économique de Trump » (Le Grand "
 "Continent, mars 2025), Éric Monnet montre que le développement des "
 "stablecoins en dollars permettrait aux États-Unis de poursuivre deux "
 "objectifs complémentaires : maintenir le dollar comme principale monnaie de "
 "réserve internationale, et faire des cryptoactifs un nouveau vecteur de "
 "puissance financière américaine. Scott Bessent défend explicitement cette "
 "stratégie en 2025, et la loi GENIUS établit un cadre fédéral pour les "
 "stablecoins de paiement.",
 ["Il ne s’agit pas de remplacer le dollar mais de le prolonger.",
  "La doctrine décrite encourage au contraire le développement privé des stablecoins.",
  "Les initiatives des BRICS, comme BRICS Pay, relèvent d’une autre logique."])

L.courte('c27-20', 'raisonner', T('nouvel instrument de puissance du dollar', 'c27-20'),
 "En quoi les stablecoins peuvent-ils devenir un instrument de puissance "
 "monétaire américaine ?",
 "Les stablecoins dominants, USDT et USDC, sont adossés au dollar : leur "
 "diffusion revient donc à étendre l’usage du dollar dans les paiements "
 "numériques mondiaux, ce qui constitue une nouvelle forme de dollarisation. "
 "Leurs émetteurs doivent par ailleurs détenir des réserves en actifs "
 "américains, ce qui soutient la demande de dette du Trésor et prolonge le "
 "privilège monétaire des États-Unis. Le cours souligne l’opposition qui en "
 "résulte : les banques centrales peuvent réduire la part du dollar dans leurs "
 "réserves officielles pendant que les émetteurs privés de stablecoins "
 "accroissent leurs avoirs en dollars. Une dédollarisation officielle peut donc "
 "coexister avec une dollarisation privée des nouveaux instruments. Les risques "
 "demeurent cependant : crises de liquidité, faillites d’émetteurs, "
 "cybersécurité, absence de garantie publique et fragilisation de la "
 "souveraineté monétaire d’autres États.",
 [(["adosse", "usdt", "usdc", "dollar"], "l’adossement au dollar"),
  (["reserves", "tresor", "dette americaine"], "le soutien à la dette américaine"),
  (["dedollarisation", "officielle", "privee", "opposition"], "la coexistence des deux mouvements"),
  (["risque", "liquidite", "faillite", "souverainete"], "les risques associés")],
 "C’est l’argument le plus actuel du chapitre, et le plus discriminant en "
 "dissertation : il montre que l’innovation monétaire n’est pas neutre "
 "géopolitiquement. On peut l’opposer directement à la réponse européenne, qui "
 "consiste à défendre la monnaie publique par le règlement MiCA et le projet "
 "d’euro numérique plutôt qu’à encourager l’innovation privée.")

# ============================================================ c27-21

L.qcm('c27-21', 'connaitre', T('reponse publique a la progression des cryptomonnaies', 'c27-21'),
 "Qu’est-ce qu’une monnaie numérique de banque centrale ?",
 ["Un cryptoactif adossé à une devise par un émetteur privé",
  "Une forme numérique de monnaie émise par une banque centrale et constituant "
  "une créance sur celle-ci",
  "Un jeton représentant un droit sur un actif financier",
  "Un dépôt à vue rémunéré auprès d’une banque commerciale"],
 1,
 "La MNBC est une créance sur la banque centrale, ce qui la distingue "
 "radicalement des stablecoins privés. Elle existe sous deux formes : de détail, "
 "accessible au public pour les paiements, et de gros, réservée aux institutions "
 "financières pour les règlements interbancaires et les transactions tokenisées. "
 "Le projet mBridge, impliquant notamment la Chine, Hong Kong, la Thaïlande et "
 "les Émirats arabes unis, et le projet d’euro numérique en sont les deux "
 "illustrations retenues par le cours.",
 ["C’est la définition d’un stablecoin, émis par un acteur privé.",
  "Cette description correspond à la tokenisation d’actifs.",
  "Une MNBC n’est pas un dépôt bancaire commercial."])

L.qcmm('c27-21', 'comprendre', T('trois objectifs strategiques', 'c27-21'),
 "Quels objectifs la BCE poursuit-elle avec le projet d’euro numérique ?",
 ["Préserver l’accès des agents non financiers à une monnaie publique sûre",
  "Permettre le règlement des transactions dans une finance tokenisée",
  "Renforcer la souveraineté monétaire et l’autonomie stratégique européennes",
  "Rémunérer l’épargne des ménages à un taux supérieur à celui des dépôts "
  "bancaires"],
 [0, 1, 2],
 "Les trois premiers objectifs sont ceux énoncés par le cours. Le quatrième est "
 "explicitement exclu : du fait des résistances bancaires, le projet prévoit une "
 "distribution par des intermédiaires, un plafond de détention envisagé autour "
 "de 3 000 €, et l’absence de rémunération. L’euro numérique n’est donc conçu ni "
 "comme un instrument de placement rémunéré, ni comme un nouveau canal majeur de "
 "relance monétaire.",
 ["Exact : maintenir un lien direct entre la banque centrale et le public.",
  "Exact : fournir un moyen de règlement adapté aux actifs tokenisés.",
  "Exact : réduire la dépendance aux infrastructures de paiement étrangères.",
  "Faux : l’euro numérique ne serait pas rémunéré."])

L.qcm('c27-21', 'appliquer', T('Tether et Circle', 'c27-21'),
 "Quelle part du marché des stablecoins les deux principaux acteurs, Tether et "
 "Circle, représentent-ils environ ?",
 ["Environ 50 %", "Environ 70 %", "Environ 90 %", "Environ 30 %"],
 2,
 "La concentration du marché autour de deux acteurs, à hauteur d’environ 90 %, "
 "est l’un des arguments de la BCE. Elle peut favoriser des situations "
 "oligopolistiques, la formation de rentes dans les services de paiement et une "
 "dépendance des utilisateurs à quelques entreprises privées. Le risque est "
 "renforcé par les externalités de réseau : plus une monnaie ou un système de "
 "paiement est utilisé, plus il devient attractif, ce qui tend à verrouiller la "
 "position acquise.",
 ["50 % sous-estime la concentration décrite par le cours.",
  "70 % reste inférieur à la part citée.",
  "30 % contredirait l’argument de la concentration oligopolistique."])

L.qcm('c27-21', 'comprendre', T('yuan numerique', 'c27-21'),
 "À quelles deux logiques répond le développement du yuan numérique ?",
 ["Une logique monétaire et une logique politique de contrôle et de traçabilité",
  "Une logique commerciale et une logique d’aide au développement",
  "Une logique prudentielle et une logique de concurrence bancaire",
  "Une logique budgétaire et une logique de lutte contre la fraude fiscale"],
 0,
 "La logique monétaire consiste à proposer une alternative publique aux "
 "cryptomonnaies privées et à renforcer l’utilisation du renminbi. La logique "
 "politique consiste à conserver le contrôle de la circulation monétaire et à "
 "permettre une traçabilité accrue des transactions : le yuan numérique peut "
 "donc renforcer les capacités de surveillance des autorités chinoises. La "
 "chronologie retenue est 2019 pour le développement avancé du projet, 2022 pour "
 "les expérimentations lors des Jeux olympiques de Pékin, et une extension de la "
 "diffusion à partir de 2023.",
 ["L’aide au développement n’est pas la finalité du projet.",
  "La concurrence bancaire n’est pas la logique mise en avant par le cours.",
  "La lutte contre la fraude est au mieux une conséquence de la traçabilité, pas une logique directrice."])

L.vf('c27-21', 'raisonner', T('les credits creent les depots', 'c27-21'),
 "L’argument bancaire selon lequel l’euro numérique assécherait le crédit "
 "repose sur une conception traditionnelle du multiplicateur de crédit.",
 True,
 "Les banques commerciales craignent qu’une MNBC accessible aux particuliers "
 "entraîne une transformation de leurs dépôts, et soutiennent que la "
 "distribution de crédits en serait réduite. Cet argument suppose que les dépôts "
 "préexistants conditionnent le crédit. Or, dans les économies monétaires "
 "modernes, on retient généralement que les crédits créent les dépôts, sous "
 "réserve des contraintes de rentabilité, de réglementation et de liquidité. "
 "L’enjeu réel est celui des profits : les dépôts à vue, souvent peu ou pas "
 "rémunérés, constituent une ressource avantageuse dont la conversion en MNBC "
 "réduirait les revenus bancaires.",
 "Dans les économies modernes, les crédits créent les dépôts.")

L.qcm('c27-21', 'connaitre', T('monnaie hegemonique synthetique', 'c27-21'),
 "Qui envisage en 2019 une « monnaie hégémonique synthétique » fondée sur un "
 "panier de monnaies numériques ?",
 ["Mark Carney", "Kenneth Rogoff", "Jacques Mistral", "Jean-François Ponsot"],
 0,
 "La proposition est de Mark Carney. Elle pourrait constituer une alternative à "
 "la domination du dollar, avec des transactions internationales plus rapides, "
 "des coûts de règlement réduits, une diminution de certains risques liés aux "
 "délais de paiement et une moindre dépendance à une seule devise nationale. "
 "Elle peut être rapprochée de l’idée de DTS numériques. Le cours ajoute une "
 "mise en garde : un panier de MNBC ne supprimerait pas automatiquement le "
 "risque de change ; il réduirait surtout les délais, certains coûts et les "
 "risques de règlement.",
 ["Rogoff est l’auteur d’Our Dollar, Your Problem (2025).",
  "Mistral propose une périodisation historique du SMI.",
  "Ponsot envisage un polycentrisme monétaire."])

L.courte('c27-21', 'raisonner', T('reduire sa dependance a Visa et Mastercard', 'c27-21'),
 "Pourquoi l’euro numérique est-il présenté comme un instrument de souveraineté "
 "et non seulement comme une innovation technique ?",
 "L’Europe dépend largement d’infrastructures de paiement dominées par des "
 "entreprises américaines — Visa, Mastercard, American Express — ce qui "
 "constitue une vulnérabilité géopolitique. Le cours en donne un exemple : en "
 "août 2025, des sanctions américaines visant des juges de la Cour pénale "
 "internationale ont restreint leur accès à des services de paiement "
 "américains, montrant qu’une infrastructure de paiement peut devenir un "
 "instrument de pression politique. L’euro numérique permettrait de réduire "
 "cette dépendance, d’offrir une solution européenne de règlement, de renforcer "
 "la résilience face aux sanctions étrangères et de limiter la domination des "
 "stablecoins adossés au dollar. Pour l’Europe, réduire sa dépendance à Visa et "
 "Mastercard peut ainsi être aussi important que réduire sa dépendance au "
 "dollar.",
 [(["visa", "mastercard", "infrastructure", "paiement"], "la dépendance aux réseaux étrangers"),
  (["sanction", "cour penale", "pression", "acces"], "l’exemple de l’instrumentalisation"),
  (["resilience", "souverainete", "autonomie"], "l’objectif de souveraineté"),
  (["stablecoin", "dollar", "domination"], "la concurrence des stablecoins en dollars")],
 "L’argument déplace utilement le débat : la question monétaire contemporaine ne "
 "porte pas seulement sur la devise de facturation, mais sur les tuyaux par "
 "lesquels circule l’argent. C’est ce qui donne tout son sens à l’expression "
 "« guerre des monnaies 2.0 », qui est autant une compétition technologique et "
 "institutionnelle qu’une rivalité entre devises.")

# ============================================================ c27-22

L.qcmm('c27-22', 'connaitre', T('Un bon systeme monetaire international doit remplir', 'c27-22'),
 "Quelles fonctions un bon système monétaire international doit-il remplir ?",
 ["Fournir des liquidités internationales pour financer et régler les échanges",
  "Favoriser l’ajustement des balances des paiements",
  "Assurer une stabilité monétaire et financière",
  "Favoriser la coopération internationale et éviter les guerres monétaires",
  "Garantir un taux de croissance mondial minimal"],
 [0, 1, 2, 3],
 "Les quatre premières fonctions sont celles retenues par le cours, et le SMI "
 "actuel présente des limites dans chacune d’elles : persistance des crises de "
 "balance des paiements, domination du dollar, gouvernance contestée du FMI, "
 "volatilité des capitaux, diversité des régimes de change et suraccumulation "
 "des réserves. La cinquième proposition n’a jamais été une fonction d’un SMI : "
 "la croissance dépend de déterminants réels, que l’organisation monétaire peut "
 "faciliter mais non garantir.",
 ["Exact : c’est la fonction de liquidité.",
  "Exact : c’est la fonction d’ajustement.",
  "Exact : c’est la fonction de stabilité.",
  "Exact : c’est la fonction de coopération.",
  "Faux : aucun SMI n’a pour fonction de garantir un taux de croissance."])

L.qcm('c27-22', 'appliquer', T('14 a 15', 'c27-22'),
 "Quelle part des importations mondiales les États-Unis représentent-ils "
 "environ ?",
 ["Environ 5 à 6 %", "Environ 14 à 15 %", "Environ 25 à 26 %", "Environ 35 %"],
 1,
 "Le chiffre est essentiel pour saisir la contradiction du SMI contemporain : "
 "les États-Unis pèsent environ 14 à 15 % des importations mondiales, mais le "
 "dollar intervient dans 88 % des opérations de change et représente plus de "
 "58 % des réserves. La domination monétaire paraît donc disproportionnée par "
 "rapport au poids économique. Les autres canaux de diffusion sont les IDE "
 "sortants et l’émission de titres en dollars, les bons du Trésor jouant un rôle "
 "central comme actifs proches de la quasi-monnaie pour les investisseurs "
 "internationaux.",
 ["5 à 6 % sous-estime largement le poids commercial américain.",
  "25 à 26 % surestime la part américaine dans les importations mondiales.",
  "35 % correspondrait à un poids qui n’a jamais été atteint."])

L.qcm('c27-22', 'connaitre', T('paradoxe de Lucas', 'c27-22'),
 "Que met en évidence le paradoxe de Lucas (1990) ?",
 ["Les capitaux circulent des pays pauvres vers les pays riches, contrairement "
  "à ce que prédit le modèle néoclassique simple",
  "Les pays riches investissent massivement dans les économies à faible coût du "
  "travail",
  "Les flux de capitaux suivent exactement la structure démographique des "
  "économies",
  "La hausse des taux américains provoque des sorties de capitaux des émergents"],
 0,
 "Selon la théorie néoclassique, les capitaux devraient circuler des pays riches "
 "vers les pays pauvres, où le rendement du capital est théoriquement plus "
 "élevé. Or les pays riches, notamment les États-Unis, attirent une part "
 "considérable de l’épargne mondiale : placement des pétrodollars dans les "
 "actifs américains, achats de bons du Trésor par les banques centrales des pays "
 "excédentaires, accumulation de réserves chinoises placées pour partie aux "
 "États-Unis. Les économies émergentes financent donc les déficits des pays "
 "avancés.",
 ["C’est la prédiction néoclassique, précisément démentie par les faits.",
  "L’approche démographique d’Ando et Modigliani est une analyse distincte.",
  "Cet effet existe, mais il relève de la volatilité des capitaux, pas du paradoxe de Lucas."])

L.vf('c27-22', 'raisonner', T('mesallocation internationale du capital', 'c27-22'),
 "L’approche démographique d’Ando et Modigliani est confirmée par les soldes "
 "courants observés aujourd’hui.",
 False,
 "La théorie du cycle de vie voudrait que les économies à population active "
 "jeune et épargnante accumulent des actifs extérieurs pour préparer le "
 "vieillissement, et que les économies très vieillissantes mobilisent "
 "progressivement leurs avoirs. Or les observations contredisent cette logique : "
 "les États-Unis, relativement moins vieillissants, enregistrent des déficits "
 "extérieurs, tandis que le Japon, la Corée du Sud et l’Allemagne, davantage "
 "touchés par le vieillissement, dégagent des excédents. Cela révèle une "
 "mésallocation internationale du capital au regard des caractéristiques "
 "démographiques, que le FMI intègre dans son analyse de la soutenabilité des "
 "déséquilibres.",
 "États-Unis déficitaires malgré une démographie plus favorable ; Japon et Allemagne excédentaires.")

L.qcm('c27-22', 'appliquer', T('deficit courant d environ 4', 'c27-22'),
 "Quels ordres de grandeur le cours retient-il pour les soldes courants de 2025 ?",
 ["Un déficit américain de 2 % du PIB et un excédent chinois de 2 %",
  "Un déficit américain d’environ 4 % du PIB et un excédent chinois proche de "
  "4 %",
  "Un excédent américain de 1 % du PIB et un déficit chinois de 3 %",
  "Un équilibre courant dans les deux pays"],
 1,
 "Les États-Unis enregistrent en 2025 un déficit courant d’environ 4 % du PIB, "
 "contre environ 2 % en 2019, et la Chine un excédent proche de 4 % du PIB. Ces "
 "déséquilibres révèlent une circulation internationale des capitaux qui ne "
 "correspond pas toujours aux besoins théoriques de financement des économies, "
 "ce que deux analyses éclairent : le paradoxe de Lucas et l’approche "
 "démographique du cycle de vie.",
 ["2 % est le niveau du déficit américain en 2019, non en 2025.",
  "Les signes sont inversés : ce sont les États-Unis qui sont déficitaires.",
  "Les soldes sont au contraire durablement déséquilibrés."])

L.courte('c27-22', 'raisonner', T('fragmentation monetaire affaiblit la cooperation', 'c27-22'),
 "Pourquoi la fragmentation monétaire affaiblit-elle la coopération "
 "internationale ?",
 "Le SMI actuel juxtapose des changes flottants, des changes fixes, des régimes "
 "intermédiaires et des régimes officiellement déclarés mais imparfaitement "
 "respectés. Cette diversité complique la coordination, puisqu’il n’existe ni "
 "règle commune ni référence partagée à laquelle rapporter les engagements de "
 "chacun. S’y ajoutent les tensions géopolitiques, qui encouragent les États à "
 "développer des solutions monétaires alternatives : infrastructures de "
 "paiement propres, accords de swap bilatéraux, réserves en or ou en devises non "
 "traditionnelles. La mondialisation monétaire connaît ainsi des dynamiques de "
 "fragmentation comparables à celles observées dans la mondialisation "
 "commerciale. Le système assure donc la circulation des liquidités, mais peine "
 "à corriger les déséquilibres extérieurs et à organiser une coopération "
 "stable.",
 [(["diversite", "regime de change", "flottant", "fixe"], "l’hétérogénéité des régimes"),
  (["geopolitique", "tension", "alternative", "sanction"], "le rôle des tensions géopolitiques"),
  (["fragmentation", "commerciale", "bloc"], "le parallèle avec la fragmentation commerciale"),
  (["desequilibre", "cooperation", "coordination"], "la conséquence sur la coordination")],
 "L’argument fait le lien entre le chapitre monétaire et les chapitres sur la "
 "mondialisation commerciale : la fragmentation est le phénomène commun. Il "
 "permet aussi de nuancer les scénarios de dédollarisation, en montrant qu’un "
 "monde moins centré sur le dollar ne serait pas nécessairement un monde plus "
 "coopératif.")

# ============================================================ c27-23

L.qcm('c27-23', 'appliquer', T('88', 'c27-23'),
 "Quelle est la part du dollar dans les opérations de change mondiales ?",
 ["45,4 %", "58,5 %", "65,5 %", "88 %"],
 3,
 "Le dollar intervient dans 88 % des opérations de change. Les autres chiffres "
 "clés sont : 58,5 % des réserves de change mondiales en 2022, 65,5 % des "
 "émissions de dettes internationales, 52 % des prêts internationaux et 45,4 % "
 "des paiements SWIFT. Une mise en garde méthodologique accompagne le chiffre de "
 "88 % : les statistiques du marché des changes comptent les deux monnaies de "
 "chaque transaction, le total atteint donc 200 %, et 88 % signifie que le "
 "dollar intervient dans 88 % des opérations, non qu’il représente 88 % d’un "
 "total de 100 %.",
 ["45,4 % est la part des paiements internationaux SWIFT en dollars.",
  "58,5 % est la part du dollar dans les réserves de change en 2022.",
  "65,5 % est la part des émissions de dettes internationales en dollars."])

L.qcmm('c27-23', 'comprendre', T('Trois facteurs expliquent la suprematie durable', 'c27-23'),
 "Quels facteurs expliquent la suprématie durable du dollar selon l’analyse de "
 "Camille Grekou reprise par le cours ?",
 ["Les externalités de réseau, qui rendent la monnaie d’autant plus utile "
  "qu’elle est utilisée",
  "La liquidité, la profondeur et la diversité des marchés financiers "
  "américains",
  "L’absence de concurrent crédible, le yuan et l’euro souffrant chacun de "
  "limites propres",
  "Un accord international qui impose le dollar comme monnaie de référence"],
 [0, 1, 2],
 "Depuis la fin de Bretton Woods, aucun accord international n’impose au dollar "
 "d’être la monnaie de référence : sa domination est de fait, non de droit. "
 "C’est pourquoi la quatrième proposition est fausse. Les trois autres "
 "constituent un processus cumulatif : l’usage engendre l’usage, la profondeur "
 "des marchés attire l’épargne mondiale, et aucune autre devise ne réunit "
 "simultanément ces avantages. Certaines analyses parlent de « Bretton Woods "
 "II » pour désigner cette persistance de l’hégémonie, sans qu’il s’agisse d’un "
 "retour au système de 1944.",
 ["Exact : la monnaie internationale est un bien de réseau.",
  "Exact : les bons du Trésor offrent une masse d’actifs réputés sûrs.",
  "Exact : yuan et euro souffrent de limites spécifiques.",
  "Faux : aucun accord n’impose le dollar depuis 1973."])

L.qcm('c27-23', 'connaitre', T('Profondeur d un marche financier', 'c27-23'),
 "Qu’appelle-t-on la profondeur d’un marché financier ?",
 ["La capacité d’un marché à absorber des transactions de grande ampleur sans "
  "provoquer de fortes variations de prix",
  "La rapidité avec laquelle un actif peut être acheté ou vendu",
  "La diversité des actifs disponibles, des plus sûrs aux plus risqués",
  "Le niveau de capitalisation rapporté au PIB"],
 0,
 "Le cours distingue soigneusement trois qualités des marchés américains : la "
 "liquidité, c’est-à-dire la possibilité d’acheter ou de vendre rapidement ; la "
 "profondeur, c’est-à-dire la capacité d’absorber de très importants volumes "
 "sans fortes variations de prix ; et la diversité de la gamme d’actifs "
 "proposés. Confondre liquidité et profondeur est une imprécision fréquente, "
 "alors que c’est la profondeur qui explique la capacité du marché américain à "
 "accueillir l’épargne mondiale.",
 ["C’est la définition de la liquidité.",
  "C’est la diversification, troisième qualité distincte.",
  "La capitalisation rapportée au PIB est un indicateur de taille, pas de profondeur."])

L.qcm('c27-23', 'comprendre', T('nouveau dilemme de Triffin', 'c27-23'),
 "En quoi le nouveau dilemme de Triffin, formulé par Gourinchas et Rey, diffère-"
 "t-il du dilemme de 1960 ?",
 ["Il porte sur la convertibilité du dollar en or, désormais suspendue",
  "Il porte sur la fourniture d’actifs sûrs, notamment les bons du Trésor, et "
  "sur la soutenabilité de la dette américaine",
  "Il porte sur le risque de change supporté par les pays émergents",
  "Il porte sur la concurrence entre le dollar et le yuan"],
 1,
 "La disparition de la convertibilité en or a supprimé la contrainte propre à "
 "Bretton Woods, mais pas la contradiction entre les besoins financiers mondiaux "
 "et la stabilité de la monnaie dominante. Celle-ci prend désormais la forme "
 "d’une demande croissante d’actifs sûrs américains : en période d’incertitude, "
 "les investisseurs recherchent des valeurs refuges, ce qui finance la dette "
 "américaine, mais l’accumulation de cette dette pourrait à terme fragiliser la "
 "confiance. Le cours retient une dette publique proche de 120 % du PIB, avec "
 "une trajectoire pouvant atteindre environ 170 % à l’horizon 2055.",
 ["C’est précisément la forme ancienne du dilemme, celle de 1960.",
  "Le risque de change des émergents est un autre problème du SMI.",
  "La concurrence entre devises relève des scénarios d’avenir, pas du dilemme."])

L.assoc('c27-23', 'raisonner', T('Scenario 1', 'c27-23'),
 "Associez chacun des trois scénarios du nouveau dilemme de Triffin à sa "
 "conséquence principale.",
 [["Le dollar reste une valeur refuge",
   "financement facile des déficits américains, risque d’appréciation du dollar "
   "et difficultés pour les économies endettées en dollars"],
  ["Les stablecoins renforcent la demande privée de dollars",
   "dédollarisation des réserves officielles compensée par une dollarisation "
   "des nouveaux instruments privés"],
  ["Une crise de confiance dans la dette américaine",
   "les déficits jumeaux fragilisent la position financière et les investisseurs "
   "doutent de la soutenabilité"]],
 "Les trois scénarios ne s’excluent pas totalement : le deuxième peut prolonger "
 "le premier, et le troisième suppose que ni l’un ni l’autre ne suffise à "
 "soutenir indéfiniment la confiance. L’intérêt du raisonnement est de montrer "
 "que la demande mondiale d’actifs sûrs est à la fois le soutien actuel de "
 "l’hégémonie du dollar et son facteur possible de fragilisation.")

L.vf('c27-23', 'comprendre', T('Bretton Woods II', 'c27-23'),
 "L’expression « Bretton Woods II » désigne un retour effectif au système de "
 "changes fixes de 1944.",
 False,
 "L’expression souligne seulement la persistance de l’hégémonie du dollar après "
 "1971, et non un retour au système de Bretton Woods. Depuis la fin de ce "
 "système, aucun accord international n’impose au dollar d’être la monnaie de "
 "référence : il le reste de fait, parce qu’il continue de remplir les trois "
 "fonctions monétaires à l’échelle internationale — facturation, paiements et "
 "opérations de change ; monnaie d’ancrage et de référence ; réserves "
 "officielles, dette internationale et actifs sûrs.",
 "Persistance de l’hégémonie du dollar, sans retour aux changes fixes.")

L.courte('c27-23', 'raisonner', T('pourrait demain en devenir le facteur de fragilisation', 'c27-23'),
 "Pourquoi la domination du dollar est-elle à la fois une force et une "
 "vulnérabilité pour les États-Unis ?",
 "C’est une force parce qu’elle procure un privilège exorbitant : les "
 "États-Unis empruntent dans leur propre monnaie, à des taux abaissés par la "
 "demande mondiale d’actifs sûrs, et bénéficient d’effets de valorisation "
 "favorables sur leur position extérieure. Elle repose sur un processus "
 "cumulatif — externalités de réseau, profondeur des marchés, absence de "
 "substitut crédible — qui la rend résiliente malgré le recul relatif de leur "
 "poids économique. Mais c’est aussi une vulnérabilité, car elle réduit les "
 "contraintes pesant sur la politique budgétaire : la dette publique approche "
 "120 % du PIB et pourrait atteindre 170 % en 2055. Si les investisseurs "
 "doutaient de sa soutenabilité, la crise porterait précisément sur les actifs "
 "qui fondent l’hégémonie, les bons du Trésor, dont le rôle est central dans les "
 "réserves internationales et le fonctionnement des marchés.",
 [(["privilege", "emprunt", "taux", "valorisation"], "les avantages de l’émetteur"),
  (["reseau", "profondeur", "substitut", "cumulatif"], "les facteurs de résilience"),
  (["dette", "120", "170", "budgetaire"], "la trajectoire d’endettement"),
  (["confiance", "bons du tresor", "refuge", "crise"], "le canal de la crise possible")],
 "C’est le cœur du nouveau dilemme de Triffin : ce qui soutient l’hégémonie "
 "aujourd’hui peut la détruire demain. L’argument permet de conclure une "
 "dissertation sans trancher artificiellement, en montrant que la question n’est "
 "pas de savoir si une autre monnaie peut remplacer le dollar, mais si les "
 "États-Unis sauront préserver la qualité de l’actif sur lequel repose leur "
 "privilège.")

# ============================================================ c27-24

L.qcm('c27-24', 'appliquer', T('d environ 70', 'c27-24'),
 "Comment a évolué la part du dollar dans les réserves officielles depuis le "
 "début des années 2000 ?",
 ["Elle est passée d’environ 70 % à un niveau proche de 60 %",
  "Elle est passée d’environ 90 % à 70 %",
  "Elle est restée stable autour de 70 %",
  "Elle est passée d’environ 60 % à 40 %"],
 0,
 "La baisse est réelle mais limitée, et elle ne profite pas principalement à "
 "l’euro, dont la part reste autour de 20 %. Elle s’accompagne de la progression "
 "de devises dites non traditionnelles : dollar canadien, dollar australien, "
 "renminbi chinois et autres monnaies de réserve de moindre importance. Il "
 "s’agit donc davantage d’une diversification des réserves que d’un remplacement "
 "du dollar par une nouvelle devise dominante.",
 ["90 % n’a jamais été la part du dollar sur la période considérée.",
  "La part a bien diminué, d’une dizaine de points.",
  "La baisse décrite est plus modérée que cela."])

L.qcm('c27-24', 'appliquer', T('2 300 tonnes', 'c27-24'),
 "De quel ordre de grandeur les réserves officielles d’or de la Chine ont-elles "
 "progressé selon le cours ?",
 ["D’environ 500 à 1 000 tonnes",
  "D’environ 1 000 à près de 2 300 tonnes",
  "D’environ 2 300 à 4 000 tonnes",
  "D’environ 100 à 600 tonnes"],
 1,
 "Les banques centrales, particulièrement celles de certaines économies "
 "émergentes, augmentent leurs réserves d’or : la Chine passe d’environ 1 000 "
 "tonnes à près de 2 300 tonnes, et la Russie renforce les siennes notamment à "
 "partir de 2014, dans une stratégie de réduction de sa vulnérabilité aux "
 "sanctions financières. L’or reste attractif par sa rareté, sa durabilité, la "
 "confiance qu’il inspire et l’absence de risque de contrepartie lorsqu’il est "
 "détenu physiquement — il ne constitue pas la dette d’un autre agent.",
 ["Ces niveaux sont inférieurs à ceux indiqués par le cours.",
  "2 300 tonnes est le point d’arrivée, pas le point de départ.",
  "Ces ordres de grandeur ne correspondent pas aux réserves chinoises."])

L.qcmm('c27-24', 'comprendre', T('Elle doit satisfaire plusieurs criteres', 'c27-24'),
 "Quelles conditions une devise doit-elle réunir pour devenir une monnaie "
 "internationale ?",
 ["Une économie émettrice de taille suffisante et un poids important dans le "
  "commerce international",
  "Des marchés financiers profonds et liquides capables d’accueillir l’épargne "
  "mondiale",
  "La convertibilité de la monnaie et l’ouverture des marchés de capitaux",
  "La stabilité macroéconomique et institutionnelle, ainsi qu’un usage comme "
  "monnaie d’ancrage",
  "Un excédent courant permanent du pays émetteur"],
 [0, 1, 2, 3],
 "Les quatre premières propositions reprennent les critères énumérés par le "
 "cours. La cinquième est fausse, et même contre-intuitive : l’émetteur de la "
 "monnaie internationale est le plus souvent déficitaire, puisque c’est par son "
 "déficit qu’il alimente le monde en liquidités — c’est précisément la logique "
 "du dilemme de Triffin. Une devise ne devient donc pas internationale "
 "uniquement parce que son pays émetteur est une grande puissance économique.",
 ["Exact : taille et poids commercial sont les deux premiers critères.",
  "Exact : la profondeur financière est décisive.",
  "Exact : la convertibilité conditionne la détention par les non-résidents.",
  "Exact : la stabilité et l’usage comme ancrage figurent parmi les critères.",
  "Faux : l’émetteur est généralement déficitaire, c’est ainsi qu’il diffuse sa monnaie."])

L.qcm('c27-24', 'appliquer', T('72', 'c27-24'),
 "Quelle part du financement des entreprises non financières chinoises "
 "provenait de prêts bancaires en 2019 ?",
 ["Environ 42 %", "Environ 55 %", "Environ 72 %", "Environ 90 %"],
 2,
 "Environ 72 % du financement des entreprises non financières chinoises "
 "provenait de prêts bancaires en 2019, alors que les entreprises américaines "
 "recourent beaucoup plus largement aux marchés financiers. Cette forte "
 "intermédiation permet aux autorités chinoises de conserver une influence "
 "importante sur l’allocation du crédit, mais elle limite la profondeur des "
 "marchés de capitaux, condition nécessaire à l’internationalisation du yuan. "
 "L’intégration du renminbi au panier des DTS en 2016 reste une étape "
 "symbolique.",
 ["42 % correspondrait à une économie largement désintermédiée.",
  "55 % sous-estime le poids du crédit bancaire en Chine.",
  "90 % surestime la part citée par le cours."])

L.qcm('c27-24', 'appliquer', T('89', 'c27-24'),
 "Quel écart le cours relève-t-il entre l’Europe et les États-Unis en matière "
 "d’actifs souverains sûrs ?",
 ["Environ 37 % du PIB en Europe contre environ 89 % aux États-Unis",
  "Environ 60 % du PIB en Europe contre environ 90 % aux États-Unis",
  "Environ 37 % du PIB aux États-Unis contre environ 89 % en Europe",
  "Un niveau comparable, proche de 50 % dans les deux cas"],
 0,
 "Le déficit européen d’actifs sûrs est le principal obstacle à "
 "l’internationalisation de l’euro : environ 37 % du PIB d’actifs souverains "
 "nationaux sûrs en Europe, contre environ 89 % aux États-Unis. La zone euro ne "
 "dispose pas d’un marché unique de dette souveraine : chaque État émet ses "
 "propres titres — Bunds, OAT, BTP, obligations espagnoles — qui ne présentent "
 "pas le même niveau de risque, ce que traduisent les spreads souverains. Le "
 "développement d’une dette européenne commune pourrait accroître cette offre.",
 ["Les ordres de grandeur sont erronés pour les deux zones.",
  "Les chiffres sont inversés entre l’Europe et les États-Unis.",
  "L’écart est au contraire très important."])

L.qcm('c27-24', 'connaitre', T('Spread souverain', 'c27-24'),
 "Qu’est-ce qu’un spread souverain dans la zone euro ?",
 ["L’écart entre le taux directeur de la BCE et le taux des obligations d’État",
  "L’écart entre le rendement d’une obligation souveraine et celui d’une "
  "obligation de référence, généralement le Bund allemand à dix ans",
  "L’écart entre le taux d’inflation d’un État et la cible de la BCE",
  "L’écart entre le rendement nominal et le rendement réel d’une obligation"],
 1,
 "Le spread mesure l’écart de rendement par rapport à une référence, "
 "généralement le Bund allemand à dix ans. Son existence reflète la "
 "fragmentation financière de la zone euro et les différences de risque perçu "
 "entre États : la zone ne dispose donc pas d’un volume suffisamment important "
 "et homogène d’actifs sûrs, contrairement aux États-Unis dont les bons du "
 "Trésor constituent une classe d’actifs unique et profonde.",
 ["L’écart avec le taux directeur mesure autre chose que le risque souverain.",
  "L’écart d’inflation n’est pas un spread de rendement.",
  "L’écart nominal-réel correspond à l’inflation anticipée, non à un spread souverain."])

L.courte('c27-24', 'raisonner', T('Our euro, your solution', 'c27-24'),
 "Que faudrait-il pour que l’euro devienne un véritable concurrent du dollar ?",
 "L’euro possède déjà les attributs d’une grande monnaie internationale : "
 "convertibilité complète, zone économique importante, poids élevé dans le "
 "commerce, banque centrale crédible, usage international développé. Deux "
 "obstacles le freinent. La fragmentation financière, d’abord : faute de marché "
 "unique de dette souveraine, l’offre d’actifs sûrs n’atteint qu’environ 37 % du "
 "PIB contre 89 % aux États-Unis, et les spreads traduisent des risques perçus "
 "différents. La confiance dans la pérennité de la zone, ensuite : l’absence "
 "d’union budgétaire pleinement fédérale et l’impossibilité pour un État de "
 "dévaluer entretiennent un risque de crise. La solution avancée est "
 "l’approfondissement de l’intégration financière et l’émission d’eurobonds, "
 "dans la ligne du plan de relance post-Covid, que certains États frugaux "
 "refusent toutefois d’étendre. Hélène Rey et Ludovic Subran plaident en ce sens "
 "dans leur note du CAE de mars 2026.",
 [(["convertibilite", "atout", "credible", "deuxieme monnaie"], "les atouts existants"),
  (["fragmentation", "37", "89", "spread", "actifs surs"], "le déficit d’actifs sûrs"),
  (["budgetaire", "perennite", "zone monetaire optimale", "devaluer"], "la fragilité institutionnelle"),
  (["eurobond", "dette commune", "integration", "frugaux"], "la solution de la dette commune")],
 "Le renversement de formule du CAE — « Our euro, your solution » répondant à "
 "« Our dollar, your problem » — fournit une conclusion efficace : "
 "l’internationalisation de l’euro n’est pas qu’un enjeu de prestige, elle "
 "permettrait aux Européens de capter une part du privilège exorbitant, que "
 "Rogoff évalue à 0,5 à 1 % du PIB américain par an.")

# ============================================================ c27-25

L.qcm('c27-25', 'connaitre', T('Polycentrisme monetaire', 'c27-25'),
 "Qu’appelle-t-on polycentrisme monétaire ?",
 ["Un système dans lequel une monnaie supranationale remplace les devises "
  "nationales",
  "Une organisation du SMI autour de plusieurs pôles monétaires, sans qu’une "
  "seule devise exerce toutes les fonctions internationales de façon "
  "incontestée",
  "Un régime où chaque pays adopte le change flottant",
  "Un système dans lequel l’or redevient la référence centrale"],
 1,
 "Le scénario est développé par Jean-François Ponsot dans « Les pays du Sud "
 "entre dollarisation et dédollarisation » (L’Économie politique, mai 2024). Le "
 "dollar y demeure important mais sa domination recule, l’euro consolide son "
 "rôle, le yuan progresse dans les échanges des émergents, des monnaies "
 "secondaires gagnent en importance et les systèmes de paiement se diversifient. "
 "Il ne s’agit pas d’un remplacement du dollar, mais d’une répartition plus "
 "large des fonctions monétaires internationales — avec le risque d’une "
 "fragmentation des échanges et d’une concurrence accrue entre blocs.",
 ["C’est le projet de bancor ou la monnaie synthétique de Carney, pas le polycentrisme.",
  "La généralisation du flottement est déjà acquise depuis 1973.",
  "Aucun des trois scénarios ne prévoit un retour de l’or comme référence centrale."])

L.qcm('c27-25', 'connaitre', T('Guerre et paix entre les monnaies', 'c27-25'),
 "Quel auteur défend l’idée que l’euro peut devenir un pilier majeur d’un SMI "
 "multipolaire ?",
 ["Jean-François Ponsot", "Jacques Mistral", "Kenneth Rogoff", "Mark Carney"],
 1,
 "Jacques Mistral, dans Guerre et paix entre les monnaies (2021), souligne la "
 "capacité de l’intégration européenne à construire une coopération monétaire "
 "durable : malgré les crises traversées, la monnaie unique a conservé sa place "
 "dans le SMI. Pour qu’elle devienne un pôle essentiel, il faudrait une plus "
 "grande intégration financière, le développement d’actifs sûrs communs, une "
 "capacité européenne accrue de financement et une consolidation politique de la "
 "zone euro.",
 ["Ponsot développe le scénario du polycentrisme monétaire.",
  "Rogoff envisage le maintien de l’hégémonie du dollar et ses fragilités.",
  "Carney propose une monnaie hégémonique synthétique."])

L.qcm('c27-25', 'appliquer', T('0,5 a 1', 'c27-25'),
 "À combien Kenneth Rogoff évalue-t-il l’avantage financier procuré aux "
 "États-Unis par l’émission de la monnaie internationale ?",
 ["Environ 0,1 % du PIB par an",
  "Environ 0,5 à 1 % du PIB par an",
  "Environ 2 à 3 % du PIB par an",
  "Environ 5 % du PIB par an"],
 1,
 "Dans Our Dollar, Your Problem (2025), Rogoff évalue ce privilège à environ "
 "0,5 à 1 % du PIB américain par an. L’avantage provient de deux sources : les "
 "États-Unis empruntent à des conditions relativement favorables, et détiennent "
 "à l’étranger des actifs dont les rendements sont potentiellement supérieurs à "
 "ceux qu’ils versent sur leurs engagements. L’internationalisation de l’euro "
 "pourrait permettre aux Européens de bénéficier d’une partie de ces avantages.",
 ["0,1 % sous-estime nettement l’évaluation de Rogoff.",
  "2 à 3 % surestime l’ordre de grandeur retenu.",
  "5 % du PIB serait hors de proportion avec les estimations disponibles."])

L.qcmm('c27-25', 'comprendre', T('trois risques majeurs', 'c27-25'),
 "Quels risques menacent le maintien de l’hégémonie du dollar dans le troisième "
 "scénario ?",
 ["L’insoutenabilité de la dette publique américaine",
  "L’affaiblissement de l’indépendance de la Fed et le risque de dominance "
  "budgétaire",
  "La remise en cause du rôle d’assureur international des États-Unis",
  "L’interdiction des stablecoins adossés au dollar"],
 [0, 1, 2],
 "Les trois premiers risques sont ceux énumérés par le cours. Le quatrième est "
 "faux : la loi GENIUS organise au contraire le développement des stablecoins de "
 "paiement, et ceux-ci sont présentés comme un soutien possible à l’hégémonie du "
 "dollar. Le risque d’assureur international est le plus technique : la Fed "
 "fournit des dollars aux autres banques centrales par des lignes de swap, mais "
 "leur accès peut être sélectif, ce qui pose la question de la coopération dans "
 "un contexte de rivalités géopolitiques.",
 ["Exact : le privilège réduit les contraintes sur la politique budgétaire.",
  "Exact : la dominance budgétaire menacerait la crédibilité monétaire.",
  "Exact : la sélectivité des lignes de swap fragilise ce rôle.",
  "Faux : les États-Unis encouragent au contraire les stablecoins en dollars."])

L.qcm('c27-25', 'connaitre', T('Ligne de swap entre banques centrales', 'c27-25'),
 "Qu’est-ce qu’une ligne de swap entre banques centrales ?",
 ["Un prêt du FMI accordé en DTS à un pays membre",
  "Un accord permettant à deux banques centrales d’échanger temporairement des "
  "monnaies afin de fournir des liquidités aux établissements financiers de leur "
  "juridiction",
  "Un échange de réserves d’or entre États",
  "Un contrat de couverture du risque de change conclu entre banques "
  "commerciales"],
 1,
 "Les lignes de swap permettent de répondre aux pénuries de dollars et de "
 "limiter les tensions financières : c’est par elles que la Fed exerce son rôle "
 "d’assureur international du système. Mais leur accès peut être sélectif, ce "
 "qui pose la question de la coopération monétaire dans un contexte de "
 "rivalités géopolitiques. Si les investisseurs cessaient de considérer les bons "
 "du Trésor comme la principale valeur refuge et se tournaient vers l’or ou "
 "d’autres actifs, la fonction stabilisatrice internationale du dollar en serait "
 "fragilisée.",
 ["Un prêt du FMI relève d’un mécanisme institutionnel distinct.",
  "Il ne s’agit pas d’un échange d’or mais de monnaies.",
  "Les swaps de change privés entre banques commerciales sont un autre instrument."])

L.vf('c27-25', 'comprendre', T('Dominance budgetaire', 'c27-25'),
 "La dominance budgétaire désigne une situation dans laquelle les contraintes de "
 "financement public influencent fortement la conduite de la politique "
 "monétaire.",
 True,
 "La définition est exacte, et le risque qu’elle décrit est de compromettre "
 "l’objectif de stabilité des prix. L’indépendance de la banque centrale est un "
 "élément important de la crédibilité d’une monnaie internationale, car elle "
 "limite le risque que la politique monétaire soit utilisée pour financer les "
 "besoins budgétaires de l’État. Le cours note que des pressions politiques "
 "s’exercent sur la Fed et suscitent des inquiétudes : si les investisseurs "
 "anticipaient que la banque centrale privilégie durablement le financement de "
 "la dette, la confiance dans le dollar pourrait être affaiblie.",
 "Risque de compromettre l’objectif de stabilité des prix.")

L.assoc('c27-25', 'raisonner', T('Jacques Mistral propose une periodisation', 'c27-25'),
 "Associez chaque période de la grille de Jacques Mistral à son organisation "
 "monétaire.",
 [["1840-1870", "bimétallisme et capitaux limités"],
  ["1870-1914", "étalon-or et mobilité des capitaux"],
  ["1944-1979", "Bretton Woods et changes fixes"],
  ["1979-2009", "changes flexibles et forte mobilité des capitaux"],
  ["2009-2039", "incertitude entre coopération et guerre des monnaies"]],
 "La périodisation relie quatre dimensions : l’ouverture de l’économie "
 "mondiale, la nature du capitalisme, l’organisation des puissances et les "
 "régimes monétaires. Elle montre que les transformations monétaires ne sont "
 "jamais indépendantes des rapports de puissance : la période 1914-1944, marquée "
 "par les rivalités internationales et le désordre économique, correspond ainsi "
 "à l’instabilité monétaire.")

L.courte('c27-25', 'raisonner', T('economie mondiale devient multipolaire', 'c27-25'),
 "Quelle contradiction majeure caractérise le système monétaire international "
 "contemporain, et quelles issues peut-on envisager ?",
 "La contradiction est que l’économie mondiale devient multipolaire alors que "
 "son organisation monétaire reste largement centrée sur le dollar. Elle "
 "engendre quatre difficultés : une domination monétaire disproportionnée au "
 "regard du poids économique américain ; des déséquilibres courants persistants, "
 "avec une circulation des capitaux qui ne correspond pas aux besoins de "
 "financement ; des stratégies de dédollarisation qui accentuent les risques de "
 "fragmentation ; et une accumulation de dette américaine qui pose le nouveau "
 "dilemme de Triffin. Trois issues restent ouvertes : un polycentrisme "
 "monétaire à la Ponsot, une montée en puissance de l’euro à la Mistral, ou le "
 "maintien de l’hégémonie du dollar à la Rogoff, éventuellement prolongé par les "
 "stablecoins. Aucune ne s’impose, car l’avenir dépend moins de la concurrence "
 "entre devises que de la capacité des puissances à fournir des actifs sûrs, à "
 "préserver la confiance dans leurs institutions et à organiser une coopération "
 "compatible avec la multipolarisation.",
 [(["multipolaire", "dollar", "centre", "disproportion"], "la contradiction centrale"),
  (["desequilibre", "courant", "capitaux"], "la persistance des déséquilibres"),
  (["dedollarisation", "fragmentation", "triffin", "dette"], "les risques identifiés"),
  (["polycentrisme", "euro", "hegemonie", "scenario"], "les trois scénarios"),
  (["actifs surs", "confiance", "institution", "cooperation"], "la condition déterminante")],
 "C’est la conclusion générale du chapitre, et elle est directement réutilisable "
 "comme plan de dissertation : un constat de contradiction, quatre "
 "dysfonctionnements, trois scénarios, une condition commune. La formulation "
 "finale est la plus importante : ce n’est pas la devise qui fait le système, "
 "c’est la capacité à produire des actifs sûrs et de la confiance "
 "institutionnelle.")
