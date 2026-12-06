# -*- coding: utf-8 -*-
"""Banque de quiz du chapitre 8 de deuxième année (ch. 28) — seconde moitié.

Sous-parties c28-07 à c28-14 : de l'encadrement national à l'ouverture, les
3D et les avantages attendus, acteurs internationaux et finance de l'ombre,
autorégulation par les prix, déséquilibres extérieurs et sudden stop, les
trois générations de crises, la stabilité hégémonique et le filet de sécurité
financière mondial.
"""
from q_base import lot, trouver

L = lot(28)
T = lambda m, sp=None, d=0: trouver(28, m, depuis=d, sp=sp)

# ============================================================ c28-07

L.qcm('c28-07', 'comprendre', T('En changes fixes, une baisse des taux domestiques', 'c28-07'),
 "Pourquoi le contrôle des capitaux était-il nécessaire sous Bretton Woods ?",
 ["Parce qu’il permettait de maintenir des taux de change flottants",
  "Parce qu’en changes fixes il réduit la pression sur la monnaie et laisse à "
  "la banque centrale davantage de latitude pour fixer ses taux selon la "
  "situation intérieure",
  "Parce qu’il empêchait les entreprises d’investir à l’étranger",
  "Parce qu’il garantissait la convertibilité du dollar en or"],
 1,
 "C’est une application directe du triangle d’incompatibilité de Mundell : avec "
 "des changes fixes, une baisse des taux domestiques peut inciter les "
 "investisseurs à placer leurs fonds à l’étranger ; si ces sorties exercent une "
 "pression sur la monnaie, la banque centrale doit défendre la parité. Le "
 "contrôle des capitaux lève cette contrainte et rend compatible change fixe et "
 "autonomie monétaire. Les crises de l’entre-deux-guerres avaient d’ailleurs "
 "montré à quel point des sorties rapides de capitaux peuvent déstabiliser une "
 "monnaie et fragiliser les banques.",
 ["Bretton Woods repose sur des changes fixes, pas flottants.",
  "L’objectif n’est pas d’empêcher l’investissement productif à l’étranger.",
  "La convertibilité-or relève de l’engagement américain, non du contrôle des capitaux."])

L.qcm('c28-07', 'appliquer', T('pres de 90', 'c28-07'),
 "Quel ordre de grandeur le financement bancaire représente-t-il dans les "
 "besoins de financement en France autour de 1980 ?",
 ["Près de 50 %", "Près de 70 %", "Près de 90 %", "Près de 30 %"],
 2,
 "Le financement bancaire représente près de 90 % des besoins de financement "
 "dans cet ordre de grandeur historique, ce qui illustre la place centrale du "
 "crédit dans l’économie d’endettement. Celle-ci se caractérise par trois "
 "éléments : la prépondérance du financement intermédié, des marchés de capitaux "
 "étroits et cloisonnés, et une épargne surtout liquide et à court terme. La "
 "domination du crédit se situe surtout entre 1945 et les années 1970, les "
 "marchés occupant déjà une place importante avant 1930 et revenant au premier "
 "plan à partir des années 1980.",
 ["50 % sous-estime fortement le poids du crédit à cette période.",
  "70 % reste inférieur à l’ordre de grandeur retenu.",
  "30 % correspondrait à une économie de marchés de capitaux."])

L.qcm('c28-07', 'connaitre', T('ne se fait pas a la corbeille', 'c28-07'),
 "À quoi renvoie la formule de De Gaulle « La politique de la France ne se fait "
 "pas à la corbeille » ?",
 ["À la volonté des pouvoirs publics de conserver la maîtrise des grandes "
  "orientations économiques, la corbeille désignant la Bourse",
  "Au refus du contrôle des changes",
  "À la critique de la spécialisation bancaire",
  "À la dénonciation du privilège exorbitant du dollar"],
 0,
 "La corbeille désigne la Bourse : la formule exprime la volonté de l’État de "
 "garder la main sur les grandes orientations économiques plutôt que de les "
 "laisser aux marchés. Elle s’inscrit dans un ensemble cohérent : l’État oriente "
 "le crédit vers les activités jugées prioritaires, les banques sont "
 "spécialisées — banques de dépôt d’un côté, banques d’affaires de l’autre — et "
 "la concurrence entre elles reste limitée. Cette configuration donne à l’État "
 "des moyens d’action sur l’investissement et la politique industrielle.",
 ["Le contrôle des changes fait au contraire partie du dispositif de l’époque.",
  "La spécialisation bancaire est un trait de l’organisation, non sa critique.",
  "Le privilège exorbitant est dénoncé par Giscard d’Estaing, sur un autre sujet."])

L.assoc('c28-07', 'connaitre', T('Banque de depot', 'c28-07'),
 "Associez chaque type d’établissement à ses activités dominantes dans le "
 "système bancaire spécialisé de l’après-guerre.",
 [["Banque de dépôt ou banque commerciale", "dépôts, paiements et crédits"],
  ["Banque d’affaires ou d’investissement",
   "opérations sur titres, participations et financement de marché"],
  ["Banque universelle",
   "un même groupe combine dépôts, crédit, opérations de marché et gestion "
   "d’actifs"]],
 "La spécialisation caractérise l’économie d’endettement ; la banque universelle "
 "est au contraire le produit du décloisonnement. Deux repères illustrent ce "
 "rapprochement des activités : la loi bancaire française de 1984 et la levée de "
 "barrières majeures aux États-Unis en 1999.")

L.qcmm('c28-07', 'raisonner', T('reunissent les conditions de l ouverture', 'c28-07'),
 "Quelles conditions réunies dans les années 1970-1980 permettent l’ouverture "
 "financière ?",
 ["Le flottement des monnaies, qui rend l’ouverture compatible avec "
  "l’autonomie monétaire",
  "La lutte contre l’inflation, qui conduit les autorités à encourager les "
  "émissions de titres",
  "L’internationalisation de l’épargne et de l’investissement, avec le "
  "recyclage des pétrodollars, de nouveaux épargnants et l’internationalisation "
  "des grandes entreprises",
  "Le rétablissement du contrôle des changes"],
 [0, 1, 2],
 "Les trois premières conditions sont celles retenues par le cours ; la "
 "quatrième est l’inverse de ce qui se produit. Le flottement résout le triangle "
 "de Mundell en permettant de libéraliser les capitaux tout en gardant une marge "
 "de manœuvre sur les taux directeurs. La lutte contre l’inflation après les "
 "chocs pétroliers pousse à mobiliser l’épargne existante plutôt que le crédit, "
 "dont l’expansion s’accompagne de création monétaire. Enfin, les épargnants, "
 "les banques et les entreprises cherchent à opérer au-delà de leur marché "
 "national, ce qui incite les États à libéraliser les transactions du compte "
 "financier.",
 ["Exact : le flottement lève la contrainte du triangle de Mundell.",
  "Exact : les autorités encouragent les émissions de titres.",
  "Exact : les trois facteurs d’internationalisation sont cités par le cours.",
  "Faux : les contrôles de change sont au contraire allégés."])

# ============================================================ c28-08

L.assoc('c28-08', 'connaitre', T('DesintermediationRecul relatif', 'c28-08'),
 "Associez chacun des « 3D » d’Henri Bourguinat (1987) à sa définition.",
 [["Désintermédiation",
   "recul relatif du crédit bancaire au profit du financement par émission de "
   "titres"],
  ["Déréglementation",
   "levée de contraintes administratives et réorganisation de la supervision "
   "prudentielle"],
  ["Décloisonnement",
   "connexion des compartiments nationaux et ouverture des marchés aux "
   "opérateurs étrangers"]],
 "Les trois transformations sont distinctes mais se renforcent : la "
 "déréglementation rend possible la désintermédiation, et le décloisonnement "
 "relie les marchés ainsi libérés. Leur combinaison permet aux capitaux de "
 "circuler entre des agents et des places autrefois séparés, rapprochant le "
 "fonctionnement des marchés de celui d’un marché unique.")

L.vf('c28-08', 'raisonner', T('La finance directe designe ici un financement', 'c28-08'),
 "La désintermédiation signifie que les banques disparaissent du financement de "
 "l’économie.",
 False,
 "Le cours prend soin de corriger ce contresens. La finance directe désigne un "
 "financement par émission de titres, mais des intermédiaires peuvent toujours "
 "participer à l’émission, acheter les titres ou les gérer pour leurs clients. "
 "Deux évolutions accompagnent d’ailleurs la progression du financement direct : "
 "les investisseurs institutionnels placent l’épargne collectée auprès des "
 "ménages et des entreprises, et les banques conseillent les émetteurs, "
 "distribuent des titres et effectuent des placements pour leurs clients ou pour "
 "leur propre compte. Le rôle des banques se transforme, il ne s’efface pas.",
 "Les intermédiaires participent à l’émission, achètent et gèrent les titres.")

L.qcm('c28-08', 'appliquer', T('environ 80 % des pays industrialises', 'c28-08'),
 "Selon le FMI, comment évolue la part des pays industrialisés restreignant les "
 "transactions financières avec l’étranger ?",
 ["D’environ 20 % dans les années 1970 à environ 80 % dans les années 1990",
  "D’environ 80 % dans les années 1970 à environ 20 % dans les années 1990",
  "D’environ 50 % à environ 30 %",
  "Elle reste stable autour de 50 %"],
 1,
 "Environ 80 % des pays industrialisés restreignent ces transactions dans les "
 "années 1970, contre environ 20 % dans les années 1990. Dans les années 2000, "
 "l’ouverture est largement généralisée dans les économies avancées, avec des "
 "restrictions qui varient encore selon les pays. Cette évolution est l’un des "
 "deux volets de la déréglementation, l’autre étant interne : recul des "
 "dispositifs de bonification des taux et réorientation de la supervision vers "
 "des règles prudentielles destinées à limiter les risques pour les institutions "
 "et le système financier.",
 ["Les deux décennies sont inversées.",
  "Ces ordres de grandeur ne correspondent pas à la série du FMI.",
  "La part a au contraire fortement diminué."])

L.qcm('c28-08', 'connaitre', T('Eugene Fama', 'c28-08'),
 "Qu’affirme l’efficience informationnelle au sens d’Eugene Fama ?",
 ["Que les marchés allouent le capital vers les pays où il est le plus rare",
  "Que sur un marché informationnellement efficient, les prix des actifs "
  "intègrent l’information disponible, selon l’ensemble d’informations retenu",
  "Que la diversification supprime tout risque de perte",
  "Que les prix des actifs reflètent uniquement les bénéfices passés"],
 1,
 "L’efficience informationnelle est l’un des avantages attendus des marchés : "
 "ils fournissent de l’information permettant de départager les projets. Le "
 "cours la présente avec la précaution d’usage — « selon l’ensemble "
 "d’informations retenu » — puisque l’efficience se décline en plusieurs degrés. "
 "L’autre avantage est la diversification : la combinaison d’actifs "
 "imparfaitement corrélés limite l’exposition à une entreprise, un secteur ou un "
 "pays particulier, et les épargnants choisissent des placements adaptés à leur "
 "horizon et à leur aversion au risque.",
 ["C’est la prédiction néoclassique sur l’allocation internationale du capital.",
  "La diversification limite l’exposition, elle ne supprime pas le risque.",
  "L’efficience porte sur l’information disponible, pas seulement passée."])

L.qcm('c28-08', 'appliquer', T('Dette detenue par des non-residents', 'c28-08'),
 "Quel ordre de grandeur le cours retient-il pour la part de la dette publique "
 "française détenue par des non-résidents ?",
 ["13 %", "25 %", "30 %", "55 %"],
 3,
 "Le cours retient 55 % pour la France, contre une moyenne de référence de 30 %, "
 "25 % pour les États-Unis et 13 % pour le Japon, en précisant que les parts "
 "dépendent de l’année et du périmètre retenus et que certains détenteurs "
 "étrangers réduisent leurs positions en dette américaine. L’ouverture des "
 "marchés élargit la base des créanciers, notamment aux fonds de pension et aux "
 "fonds souverains, mais expose davantage l’État aux réactions des marchés : "
 "c’est le double visage de la discipline attendue, budgétaire et monétaire.",
 ["13 % est le chiffre japonais, l’épargne domestique y finançant l’essentiel de "
  "la dette publique.",
  "25 % est le chiffre américain, plus faible que celui de la France malgré "
  "l’attractivité du dollar.",
  "30 % est la moyenne de référence citée par le cours, et non le cas français."])

L.qcm('c28-08', 'appliquer', T('Coree du Sud dispose d une epargne domestique faible', 'c28-08'),
 "Quelle est la situation de la Corée du Sud dans les années 1960 selon le "
 "cours ?",
 ["Une épargne domestique supérieure à 20 % du PIB et aucun emprunt extérieur",
  "Une épargne domestique inférieure à 10 % du PIB et des emprunts extérieurs "
  "annuels de l’ordre de 10 % du PIB",
  "Une position de créancier net dès cette décennie",
  "Un excédent courant proche de 6 % du PIB"],
 1,
 "Le cas coréen illustre le raisonnement néoclassique sur les rendements "
 "marginaux décroissants : une épargne domestique faible, inférieure à 10 % du "
 "PIB, et des emprunts extérieurs annuels de l’ordre de 10 % du PIB ont permis "
 "de financer une partie du développement. Une croissance rapide du PIB peut "
 "faire diminuer le ratio dette/PIB, mais l’endettement en devises reste exposé "
 "à une dépréciation de la monnaie nationale. L’excédent courant de 6 % du PIB "
 "correspond à la Corée contemporaine, après son passage en position de "
 "créancier.",
 ["L’épargne domestique coréenne était au contraire faible.",
  "Le passage en position de créancier est bien postérieur.",
  "Cet excédent correspond à la Corée d’aujourd’hui, pas aux années 1960."])

L.qcmm('c28-08', 'raisonner', T('Trois explications', 'c28-08'),
 "Quelles explications le cours avance-t-il au paradoxe de Lucas ?",
 ["La profondeur et la liquidité des marchés, les États-Unis offrant un grand "
  "volume d’actifs liquides",
  "Le rendement corrigé du risque, un taux élevé pouvant seulement compenser un "
  "risque de défaut, de change ou une fragilité institutionnelle",
  "Le capital humain et les externalités positives, qui rendent le capital "
  "physique plus productif là où des ressources sont déjà accumulées",
  "L’interdiction faite aux investisseurs d’acquérir des actifs émergents"],
 [0, 1, 2],
 "Robert Lucas (1990) demande pourquoi les capitaux des pays riches se dirigent "
 "vers les pays pauvres moins massivement que ne le prévoit la théorie. Les "
 "trois explications retenues sont la profondeur des marchés, le rendement "
 "corrigé du risque et les complémentarités du capital humain, qui peuvent "
 "contrebalancer les rendements décroissants du capital physique dans une "
 "logique de croissance endogène. La quatrième proposition est fausse : aucune "
 "interdiction générale n’existe. La conclusion est que la rareté du capital ne "
 "suffit pas à attirer les investisseurs.",
 ["Exact : les marchés profonds absorbent mieux l’épargne mondiale.",
  "Exact : une fois le risque pris en compte, l’avantage peut s’effacer.",
  "Exact : les complémentarités peuvent compenser les rendements décroissants.",
  "Faux : aucune interdiction de ce type n’est mentionnée."])

L.courte('c28-08', 'raisonner', T('rarete du capital ne suffit pas', 'c28-08'),
 "Les avantages attendus de la globalisation financière se sont-ils réalisés ?",
 "Partiellement. Les systèmes financiers permettent effectivement d’investir "
 "au-delà de l’épargne propre, ce qu’illustre la deuxième révolution "
 "industrielle, et les marchés fournissent de l’information — efficience "
 "informationnelle au sens de Fama — ainsi que des possibilités de "
 "diversification par combinaison d’actifs imparfaitement corrélés. Les États "
 "accèdent à une base de créanciers élargie : 55 % de la dette française est "
 "détenue par des non-résidents. Mais la promesse d’allocation internationale du "
 "capital vers les économies où il est rare n’est pas tenue : le paradoxe de "
 "Lucas montre que les flux Nord-Nord restent importants et que certains "
 "émergents excédentaires placent leur épargne dans les pays avancés. La rareté "
 "du capital ne suffit pas à attirer les investisseurs : la qualité des "
 "institutions, la liquidité des marchés et la productivité atteignable comptent "
 "autant.",
 [(["epargne propre", "au-dela", "investir", "revolution industrielle"], "l’élargissement du financement"),
  (["fama", "information", "diversification", "efficience"], "information et diversification"),
  (["creancier", "55", "non-resident", "etat"], "l’élargissement de la base des créanciers"),
  (["lucas", "nord", "paradoxe", "institution"], "le démenti de l’allocation attendue")],
 "C’est la transition centrale du chapitre : les avantages microéconomiques — "
 "accès au financement, information, diversification — sont réels, mais la "
 "promesse macroéconomique d’une meilleure allocation mondiale de l’épargne "
 "n’est pas vérifiée. Cette asymétrie prépare l’analyse de l’instabilité, qui "
 "montre que les mêmes mécanismes produisent les deux effets.")

# ============================================================ c28-09

L.qcm('c28-09', 'appliquer', T('Dominique Plihon', 'c28-09'),
 "Quelle part des actions les investisseurs institutionnels détiennent-ils en "
 "France et aux États-Unis, selon Dominique Plihon ?",
 ["Plus de 50 %", "Environ 20 %", "Environ un tiers", "Plus de 80 %"],
 0,
 "Dans Les capitalismes contemporains (2025), Dominique Plihon établit que les "
 "investisseurs institutionnels détiennent plus de 50 % des actions en France et "
 "aux États-Unis, et qu’environ un tiers des sociétés du CAC 40 sont détenues "
 "majoritairement par des investisseurs étrangers — il cite TotalEnergies et BNP "
 "Paribas. Les principaux acteurs sont les fonds de pension, qui gèrent "
 "l’épargne-retraite dans les systèmes par capitalisation, les compagnies "
 "d’assurance, qui placent leurs primes, et les sociétés de gestion.",
 ["20 % sous-estime nettement la concentration de l’actionnariat.",
  "Un tiers est la part des sociétés du CAC 40 à actionnariat étranger majoritaire.",
  "80 % surestime la part détenue par les institutionnels."])

L.assoc('c28-09', 'comprendre', T('DimensionCapitalisme fordiste', 'c28-09'),
 "Associez chaque caractéristique à la configuration du capitalisme qui lui "
 "correspond chez Plihon.",
 [["Compromis salarial et partage des gains de productivité",
   "capitalisme fordiste"],
  ["Individualisation des salaires, flexibilité et poids accru des actionnaires",
   "capitalisme financier"],
  ["Crédit bancaire et financement administré", "capitalisme fordiste"],
  ["Marchés libéralisés et mondialisés", "capitalisme financier"],
  ["État-providence et politiques macroéconomiques coordonnées",
   "capitalisme fordiste"]],
 "Plihon relie la concentration de l’actionnariat au passage du capitalisme "
 "fordiste au capitalisme actionnarial, selon quatre dimensions : le rapport "
 "capital-travail, la place de l’État, le système financier et l’insertion "
 "internationale. La correspondance est systématique : un financement dominé par "
 "les banques va de pair avec le compromis salarial, tandis que des marchés "
 "mondialisés accompagnent le pouvoir accru des actionnaires.")

L.qcmm('c28-09', 'comprendre', T('Trois principes de gouvernance', 'c28-09'),
 "Quels principes de gouvernance Plihon associe-t-il au capitalisme "
 "actionnarial ?",
 ["La transparence, avec des droits d’information et de contrôle renforcés pour "
  "les actionnaires",
  "La pression des OPA, l’affaiblissement des protections accroissant la "
  "possibilité d’un rachat suivi d’un changement de direction",
  "La rémunération indexée sur le cours, par actions et stock-options",
  "La cogestion avec les représentants des salariés"],
 [0, 1, 2],
 "Les trois premiers principes sont ceux relevés par Plihon ; la cogestion "
 "relève d’un autre modèle de gouvernance et n’est pas mentionnée. La limite "
 "principale de ce dispositif est le court-termisme : Plihon mobilise les "
 "affaires Enron et WorldCom, ainsi que Vivendi Universal et France Télécom, "
 "pour en discuter les effets. Le mécanisme de la rémunération en actions est "
 "d’ailleurs ambivalent : il aligne les intérêts des dirigeants sur ceux des "
 "actionnaires, mais incite à soutenir le cours à court terme.",
 ["Exact : la transparence renforce le contrôle actionnarial.",
  "Exact : la menace d’OPA discipline les dirigeants.",
  "Exact : actions et stock-options alignent les intérêts.",
  "Faux : la cogestion n’appartient pas à ce modèle."])

L.qcm('c28-09', 'connaitre', T('Too big to fail', 'c28-09'),
 "Qu’est-ce qu’un établissement « too big to fail » ?",
 ["Un établissement dont les fonds propres dépassent les exigences "
  "prudentielles",
  "Un établissement dont la défaillance menace le fonctionnement du système "
  "financier en raison de sa taille, de ses interconnexions ou de la difficulté "
  "à remplacer ses services",
  "Un établissement détenu majoritairement par l’État",
  "Un établissement présent dans plus de dix pays"],
 1,
 "La concentration bancaire donne accès à davantage de marchés — s’implanter "
 "dans plusieurs pays, proposer davantage de produits, répartir les risques, "
 "financer de grandes opérations internationales — mais elle augmente les "
 "conséquences possibles d’une défaillance. La protection implicite qui en "
 "résulte engendre un aléa moral : un agent peut modifier son comportement après "
 "la mise en place d’une protection lorsque ses actions sont imparfaitement "
 "observables et qu’il ne supporte qu’une partie des conséquences de ses "
 "décisions.",
 ["Le niveau de fonds propres n’est pas le critère retenu.",
  "La propriété publique n’entre pas dans la définition.",
  "Le nombre de pays n’est pas un seuil pertinent en soi."])

L.assoc('c28-09', 'comprendre', T('Vehicule d investissement detenu ou controle', 'c28-09'),
 "Associez chaque logique de fonds souverain à son objectif et à son exemple.",
 [["Logique patrimoniale",
   "transformer une recette présente en revenus futurs, comme le fonds "
   "souverain norvégien"],
  ["Logique stratégique",
   "diversifier l’économie, sécuriser des capacités ou acquérir des "
   "compétences, comme les investissements chinois à vocation stratégique"],
  ["Alimentation d’un fonds souverain",
   "rentes de matières premières, excédents extérieurs durables ou réserves "
   "accumulées"]],
 "Le cours retient des ordres de grandeur frappants : environ 179 fonds et plus "
 "de 16 000 milliards de dollars d’actifs ; sur une vingtaine d’années, leur "
 "nombre aurait été multiplié par environ sept et leurs actifs par plus de cinq ; "
 "parmi les 2 000 plus grandes entreprises mondiales, la part des entreprises à "
 "participation publique dominante serait passée d’environ 10 % à 20 %. "
 "L’intelligence artificielle, innovation à usage général, attire "
 "particulièrement ces capitaux.")

L.assoc('c28-09', 'connaitre', T('InstrumentPrincipeProduits derives', 'c28-09'),
 "Associez chaque instrument mobilisé par les hedge funds à son principe.",
 [["Produits dérivés",
   "contrats dont la valeur dépend d’un sous-jacent, devise, taux ou action"],
  ["Vente à découvert",
   "position qui peut dégager un gain si le prix baisse et une perte s’il monte"],
  ["Effet de levier",
   "utilisation de l’emprunt ou de certains instruments pour obtenir une "
   "exposition supérieure au capital engagé"]],
 "Le hedge fund est un fonds d’investissement destiné principalement à des "
 "investisseurs institutionnels et à des clients fortunés. Le cours relève "
 "environ 30 000 hedge funds fin 2022, dont plus de 65 % aux États-Unis, plus de "
 "5 000 milliards de dollars d’actifs fin 2024 et une performance moyenne "
 "d’environ 10 % en 2024 — moyenne observée pour cette seule année.")

L.qcm('c28-09', 'appliquer', T('256 800 milliards', 'c28-09'),
 "Quelle part des actifs financiers mondiaux l’intermédiation financière non "
 "bancaire représente-t-elle en 2024, au sens large ?",
 ["Environ 20 %", "Environ 34 %", "Environ 51 %", "Environ 75 %"],
 2,
 "En 2024, l’IFNB au sens large représente 256 800 milliards de dollars sur "
 "503 700 milliards d’actifs financiers, soit environ 51 % du total, les "
 "« autres intermédiaires financiers » comptant pour 169 400 milliards. Le "
 "périmètre large inclut les assureurs et les fonds de pension. L’IFNB désigne "
 "l’ensemble des activités de collecte, de placement et d’octroi de financements "
 "exercées par des acteurs extérieurs au système bancaire traditionnel ; la "
 "notion est associée à l’ancienne appellation shadow banking.",
 ["20 % sous-estime très largement le poids de l’IFNB.",
  "34 % ne correspond pas aux chiffres du cours.",
  "75 % surestime la part de l’IFNB dans les actifs financiers."])

L.qcmm('c28-09', 'raisonner', T('transformation de maturite', 'c28-09'),
 "Quels mécanismes amplifient les risques portés par l’intermédiation non "
 "bancaire ?",
 ["La transformation de maturité",
  "La transformation de liquidité",
  "L’effet de levier",
  "La soumission aux règles de Bâle"],
 [0, 1, 2],
 "Les trois premiers mécanismes ont aggravé la crise de 2008. La quatrième "
 "proposition est fausse et constitue précisément le problème : les règles de "
 "Bâle visent les banques, tandis que les intermédiaires non bancaires relèvent "
 "de cadres différents selon leurs activités et leur juridiction. Or une "
 "opération peut avoir lieu hors du système bancaire traditionnel tout en "
 "exposant des banques qui prêtent au fonds, détiennent ses titres ou lui "
 "vendent des dérivés — le cours cite un ordre de grandeur indicatif d’environ "
 "20 % pour les expositions bancaires considérées.",
 ["Exact : financer du long avec du court crée une vulnérabilité.",
  "Exact : la transformation de liquidité expose à un retrait massif.",
  "Exact : le levier amplifie pertes comme gains.",
  "Faux : Bâle vise les banques, pas les intermédiaires non bancaires."])

L.assoc('c28-09', 'comprendre', T('StadeMecanisme dominant', 'c28-09'),
 "Associez chacun des trois stades de la finance internationale distingués par "
 "Bourguinat à son mécanisme dominant.",
 [["Économie internationale d’endettement",
   "les grandes banques prêtent au-delà des frontières et recyclent les "
   "excédents, comme avec les pétrodollars et la crise mexicaine de 1982"],
  ["Économie internationale de marchés financiers",
   "entreprises et États émettent des titres achetés par des investisseurs "
   "internationaux"],
  ["Économie internationale de spéculation",
   "les opérateurs prennent position sur les prix futurs, parfois en "
   "s’endettant, par le levier et les dérivés"]],
 "La typologie prolonge les « 3D » en montrant que la globalisation financière "
 "a connu trois régimes successifs. Pierre-Noël Giraud, dans Le Commerce des "
 "promesses, en donne la clé : la valeur d’un actif financier dépend des revenus "
 "futurs attendus, de sorte qu’un changement d’anticipations la modifie "
 "rapidement, et le crédit amplifie cette variation lorsqu’il finance des "
 "positions supérieures aux fonds propres disponibles.")

L.courte('c28-09', 'raisonner', T('perte initialement concentree dans un fonds', 'c28-09'),
 "Pourquoi l’intermédiation financière non bancaire crée-t-elle un risque "
 "systémique ?",
 "Le risque tient à la combinaison de trois éléments. Le levier d’abord, qui "
 "permet une exposition supérieure au capital engagé et amplifie donc les "
 "pertes. Le financement à court terme ensuite, par transformation de maturité "
 "et de liquidité : un intermédiaire qui finance des actifs longs ou peu "
 "liquides avec des ressources courtes doit vendre dans l’urgence en cas de "
 "retrait. Les interconnexions enfin : une opération réalisée hors du système "
 "bancaire traditionnel expose malgré tout les banques qui prêtent au fonds, "
 "détiennent ses titres ou lui vendent des dérivés. Une perte initialement "
 "concentrée dans un fonds peut donc fragiliser ses créanciers et ses "
 "contreparties. La difficulté est aggravée par l’asymétrie réglementaire : les "
 "règles de Bâle visent les banques, alors que l’IFNB représente environ 51 % "
 "des actifs financiers mondiaux.",
 [(["levier", "exposition", "fonds propres"], "le rôle du levier"),
  (["court terme", "maturite", "liquidite", "transformation"], "la transformation de maturité et de liquidité"),
  (["interconnexion", "contrepartie", "banque", "derive"], "les interconnexions avec les banques"),
  (["bale", "reglement", "51", "perimetre"], "l’asymétrie réglementaire")],
 "C’est l’argument le plus actuel sur la stabilité financière : la régulation "
 "post-2008 a renforcé les banques, mais l’activité s’est déplacée vers des "
 "acteurs moins encadrés. L’idée à retenir est que réguler un périmètre déplace "
 "le risque plus qu’il ne le réduit, ce qui plaide pour une supervision par "
 "activité et non par statut.")

# ============================================================ c28-10

L.assoc('c28-10', 'comprendre', T('PrixAjustement attendu', 'c28-10'),
 "Associez chaque prix à l’ajustement que l’approche libérale en attend.",
 [["Taux de change, en régime flottant",
   "une dépréciation peut améliorer la compétitivité-prix et contribuer au "
   "redressement du compte courant"],
  ["Taux d’intérêt",
   "une variation des rendements modifie l’attractivité des placements et le "
   "coût de l’emprunt, ce qui agit sur les flux financiers"],
  ["Réserve attachée à l’effet du change",
   "il dépend de la réaction des volumes exportés et importés"],
  ["Réserve attachée à l’effet du taux d’intérêt",
   "il dépend de la confiance des investisseurs et de la capacité du débiteur à "
   "supporter une charge plus élevée"]],
 "Le cours assortit aussitôt ces mécanismes de deux réserves décisives : l’effet "
 "du change dépend de la réaction des volumes exportés et importés, et l’effet "
 "du taux d’intérêt dépend de la confiance des investisseurs et de la capacité "
 "du débiteur à supporter une charge plus élevée. Parce que ces ajustements "
 "peuvent être lents ou insuffisants, des déficits et des excédents courants "
 "persistent.")

L.vf('c28-10', 'raisonner', T('capitaux etrangers peuvent financer un deficit', 'c28-10'),
 "La mobilité des capitaux permet à un déficit courant de durer plusieurs années "
 "avant un ajustement brutal.",
 True,
 "C’est le paradoxe central de la partie : la globalisation financière, censée "
 "faciliter l’ajustement des économies, permet au contraire à certains "
 "déséquilibres de durer. Les capitaux étrangers peuvent financer un déficit "
 "pendant plusieurs années, puis se retirer brutalement. Le risque est "
 "particulièrement élevé lorsque les dettes sont libellées en devises, car la "
 "dépréciation qui accompagne le reflux alourdit mécaniquement leur coût en "
 "monnaie nationale.",
 "Financement durable puis retrait brutal, surtout avec des dettes en devises.")

L.qcm('c28-10', 'comprendre', T('Rappel : CC = S', 'c28-10'),
 "Que signifie l’identité CC = S − I dans le cadre simplifié ?",
 ["Le solde courant est égal à l’écart entre épargne nationale et "
  "investissement",
  "Le solde courant est égal à l’écart entre exportations et importations de "
  "biens uniquement",
  "L’épargne est toujours égale à l’investissement en économie ouverte",
  "Le solde courant dépend uniquement du solde public"],
 0,
 "Dans le cadre simplifié, le solde courant correspond à l’écart entre l’épargne "
 "nationale et l’investissement : un pays qui investit plus qu’il n’épargne doit "
 "emprunter au reste du monde. L’identité se décompose ensuite en soldes "
 "sectoriels : X − M = (S − I) + (T − G), c’est-à-dire que la capacité ou le "
 "besoin de financement de la nation est la somme de celui des agents privés et "
 "de celui des administrations publiques. Pour analyser le compte courant "
 "complet, il faut ajouter au solde des biens et services les revenus primaires "
 "et secondaires nets reçus du reste du monde.",
 ["Le compte courant comprend aussi les services et les revenus.",
  "L’égalité S = I ne vaut qu’en économie fermée.",
  "Le solde privé intervient autant que le solde public."])

# ============================================================ c28-11

L.assoc('c28-11', 'appliquer', T('ConfigurationMecanismeExemple', 'c28-11'),
 "Associez chaque configuration de soldes sectoriels à l’exemple que le cours "
 "lui attribue.",
 [["Déficit privé et déficit public qui s’additionnent", "États-Unis"],
  ["Excédent privé supérieur au déficit public, laissant un excédent à placer "
   "à l’étranger", "Chine, Allemagne ou Danemark selon la période"],
  ["Excédent privé proche du déficit public, les deux soldes se compensant",
   "France, avec un déficit courant inférieur à 1 % du PIB"]],
 "L’enseignement principal de la décomposition est contre-intuitif : un déficit "
 "public peut parfaitement coexister avec un excédent courant, dès lors que la "
 "capacité de financement des agents privés dépasse le besoin de financement des "
 "administrations publiques. Affirmer qu’un déficit public entraîne un déficit "
 "courant est donc une erreur de raisonnement courante.")

L.assoc('c28-11', 'comprendre', T('Origine du deficitMecanisme', 'c28-11'),
 "Associez chaque origine possible d’un déficit courant à son mécanisme.",
 [["Faible compétitivité",
   "difficultés de prix, de qualité ou de gamme conduisant à des exportations "
   "insuffisantes"],
  ["Dépendance aux importations",
   "importations difficilement substituables, par exemple d’énergie, dont la "
   "facture augmente avec les prix mondiaux"],
  ["Revenus du capital versés à l’étranger",
   "intérêts et dividendes versés aux non-résidents supérieurs aux revenus "
   "reçus"],
  ["Investissement dynamique",
   "investissement productif supérieur à l’épargne disponible, créant un besoin "
   "de financement extérieur"]],
 "Le signe du solde courant ne suffit pas à établir un diagnostic : un déficit "
 "peut refléter une fragilité ou au contraire un effort d’investissement. La "
 "soutenabilité dépend alors des revenus futurs générés par l’investissement et "
 "des conditions d’emprunt, en particulier de la maturité et de la devise de la "
 "dette.")

L.vf('c28-11', 'raisonner', T('Le Japon, l Allemagne et la Coree du Sud peuvent rester', 'c28-11'),
 "La théorie du cycle de vie d’Ando et Modigliani suffit à prédire le signe du "
 "solde courant d’un pays vieillissant.",
 False,
 "Le cours signale explicitement la limite du raisonnement : le Japon, "
 "l’Allemagne et la Corée du Sud peuvent rester excédentaires malgré le "
 "vieillissement de leur population, le cas coréen étant illustré par un "
 "excédent courant de l’ordre de 6 % du PIB. À l’échelle d’un pays, le résultat "
 "dépend du stade du vieillissement, de la proportion d’actifs et de retraités, "
 "du système de retraite, de l’épargne de précaution et du niveau "
 "d’investissement. La démographie est un déterminant parmi d’autres, non un "
 "prédicteur suffisant.",
 "Système de retraite, épargne de précaution et investissement interviennent aussi.")

L.qcmm('c28-11', 'raisonner', T('Lecture preoccupante', 'c28-11'),
 "Dans quels cas un excédent courant peut-il révéler un déséquilibre interne ?",
 ["Lorsque la demande intérieure est insuffisante",
  "Lorsque l’investissement public est limité par des règles budgétaires "
  "contraignantes",
  "Lorsqu’il repose sur une rente ou un secteur exportateur dominant, créant "
  "une dépendance aux prix mondiaux",
  "Lorsqu’il résulte de la compétitivité des entreprises et permet d’accumuler "
  "des actifs à l’étranger"],
 [0, 1, 2],
 "Les trois premières situations relèvent de la lecture préoccupante : "
 "l’Allemagne illustre le débat sur le frein à l’endettement et le financement "
 "de l’investissement. La quatrième relève au contraire de la lecture favorable : "
 "un excédent qui traduit la compétitivité des entreprises et une capacité à "
 "accumuler des actifs à l’étranger est un signe de force. Le diagnostic dépend "
 "donc de l’origine du solde, de l’usage des capitaux et des conditions de "
 "financement.",
 ["Exact : un excédent peut traduire une demande intérieure comprimée.",
  "Exact : des règles budgétaires peuvent brider l’investissement public.",
  "Exact : une rente expose aux prix mondiaux.",
  "Faux : c’est la lecture favorable de l’excédent."])

L.qcm('c28-11', 'appliquer', T('External Sector Report', 'c28-11'),
 "Comment le FMI distingue-t-il un déséquilibre excessif d’un déséquilibre "
 "compatible avec les fondamentaux ?",
 ["En comparant le solde courant au solde de l’année précédente",
  "En comparant le solde courant corrigé des effets conjoncturels à une norme "
  "estimée à partir des fondamentaux",
  "En appliquant un seuil uniforme de 3 % du PIB",
  "En comparant la position extérieure nette au ratio de dette publique"],
 1,
 "Le FMI estime une norme de solde courant à partir des fondamentaux de "
 "l’économie — démographie, niveau de développement, caractéristiques de "
 "l’épargne et de l’investissement — en tenant compte des politiques économiques "
 "jugées souhaitables, puis corrige le solde observé des effets conjoncturels "
 "avant de le comparer à cette norme. L’External Sector Report 2026 classe ainsi "
 "la France et la zone euro comme globalement conformes, l’Allemagne, la Chine, "
 "Singapour, la Corée du Sud et le Japon comme plus forts que leurs "
 "fondamentaux, et les États-Unis, le Royaume-Uni et le Canada comme plus "
 "faibles.",
 ["La comparaison intertemporelle ne dit rien sur la compatibilité aux fondamentaux.",
  "Aucun seuil uniforme n’est utilisé : la norme est propre à chaque pays.",
  "La PEN est un stock, qui ne sert pas de norme au solde courant."])

L.qcm('c28-11', 'connaitre', T('Position exterieure nette', 'c28-11'),
 "Qu’est-ce que la position extérieure nette ?",
 ["Le solde des flux d’opérations entre résidents et non-résidents sur une "
  "période",
  "La valeur nette du stock d’actifs et de passifs extérieurs à une date donnée, "
  "soit les avoirs des résidents à l’étranger moins leurs engagements envers "
  "les non-résidents",
  "Le solde courant cumulé depuis l’origine, hors effets de valorisation",
  "Le montant des réserves de change détenues par la banque centrale"],
 1,
 "La PEN est un stock, là où la balance des paiements mesure des flux. Elle ne "
 "se réduit pas au cumul des soldes courants, car elle varie aussi sous l’effet "
 "de la valorisation : une hausse du prix des titres ou un mouvement de change "
 "modifie la valeur des actifs et passifs déjà détenus. Le cours donne l’exemple "
 "français : une PEN d’environ −27 % du PIB en 2024, puis −30 % en 2025.",
 ["C’est la balance des paiements, qui mesure des flux.",
  "Le cumul des soldes ignore précisément les effets de valorisation.",
  "Les réserves ne sont qu’une composante des avoirs extérieurs."])

L.qcm('c28-11', 'appliquer', T('voisin de', 'c28-11'),
 "Jusqu’à quel ordre de grandeur la position extérieure nette américaine s’est-"
 "elle dégradée ?",
 ["Environ −30 % du PIB", "Environ −50 % du PIB", "Environ −90 % du PIB",
  "Elle reste positive"],
 2,
 "Malgré le privilège financier lié au dollar, la PEN américaine s’est dégradée "
 "jusqu’à un ordre de grandeur voisin de −90 % du PIB. Ce privilège est réel : "
 "les États-Unis émettent des obligations du Trésor recherchées pour leur "
 "liquidité et leur sécurité perçue, tandis que leurs résidents détiennent des "
 "actions et des IDE à l’étranger dont la rémunération moyenne peut être plus "
 "élevée — avantage estimé par Kenneth Rogoff entre 0,5 et 1 % du PIB. Mais une "
 "moindre demande officielle de titres en dollars et des primes de risque plus "
 "élevées pourraient renchérir ce financement et réduire cet avantage.",
 ["−30 % correspond à l’ordre de grandeur français en 2025.",
  "−50 % reste en deçà de la dégradation constatée.",
  "La PEN américaine est durablement négative."])

L.qcm('c28-11', 'connaitre', T('Sudden stop', 'c28-11'),
 "Qu’est-ce qu’un sudden stop ?",
 ["Une chute brutale des entrées de capitaux étrangers, pouvant s’accompagner "
  "d’une fuite des fonds déjà placés",
  "Une suspension des paiements sur la dette extérieure décidée par un État",
  "Un arrêt des interventions de la banque centrale sur le marché des changes",
  "Une fermeture temporaire des marchés boursiers"],
 0,
 "Le mécanisme diffère selon le régime de change. En changes fixes, le reflux "
 "exerce une pression à la baisse sur la monnaie, oblige à vendre des réserves "
 "pour maintenir la parité, puis conduit à une dévaluation ou à l’abandon de "
 "l’ancrage si la défense devient trop coûteuse. En changes flottants, la "
 "dépréciation renchérit en monnaie nationale les dettes en devises, fragilise "
 "les bilans et peut affaiblir la confiance. Dans les deux cas, l’effet est "
 "récessif. Si le change est maintenu, une baisse des prix ou des coûts "
 "intérieurs peut être recherchée : c’est la dévaluation interne.",
 ["C’est un défaut souverain, conséquence possible mais notion distincte.",
  "L’arrêt des interventions n’est pas la définition du sudden stop.",
  "La fermeture des marchés est une mesure administrative, non un reflux de capitaux."])

L.qcmm('c28-11', 'raisonner', T('inegalement exposes', 'c28-11'),
 "Pourquoi les économies émergentes sont-elles plus exposées à un sudden stop "
 "que les économies avancées ?",
 ["Leur monnaie est moins utilisée internationalement et elles recourent plus "
  "fréquemment à la dette en devises",
  "Elles sont plus vulnérables à une remontée des taux étrangers, à une rumeur "
  "ou à un doute sur les institutions",
  "Une dépréciation alourdit leur dette en devises en monnaie nationale et peut "
  "provoquer des sorties supplémentaires",
  "Elles ne reçoivent aucun investissement direct étranger"],
 [0, 1, 2],
 "Les trois premiers facteurs sont ceux du tableau comparatif. La quatrième "
 "proposition est fausse : les émergents reçoivent des IDE, et les économies "
 "avancées en attirent aussi, notamment par le marché intérieur, la "
 "réindustrialisation ou le tariff jumping, qui consiste à produire sur place "
 "pour éviter des droits de douane. Le cours précise que le dollar représente un "
 "ordre de grandeur d’environ 60 % des prêts internationaux, selon le périmètre "
 "retenu, et que le risque est maximal lorsque les débiteurs gagnent leurs "
 "revenus en monnaie nationale et doivent rembourser en dollars.",
 ["Exact : l’usage international limité impose la dette en devises.",
  "Exact : la sensibilité aux taux étrangers et à la confiance est accrue.",
  "Exact : c’est le cercle vicieux dépréciation-dette-sorties.",
  "Faux : les émergents reçoivent bien des IDE."])

L.assoc('c28-11', 'raisonner', T('regimes de croissance desequilibres', 'c28-11'),
 "Associez chaque zone à l’origine de son déséquilibre selon l’analyse des "
 "nouveaux déséquilibres mondiaux.",
 [["États-Unis",
   "épargne privée insuffisante au regard d’un investissement dynamique et "
   "déficit public d’au moins 6 % du PIB"],
  ["Union européenne",
   "épargne disponible mais investissement insuffisant, le rapport Draghi "
   "chiffrant l’effort supplémentaire jusqu’à 800 milliards d’euros par an"],
  ["Chine",
   "épargne nationale de l’ordre de 45 % du PIB, consommation contenue et "
   "investissement très élevé dans certains secteurs"]],
 "Chaque configuration porte son risque propre : correction des valorisations "
 "technologiques et hausse du coût de la dette aux États-Unis ; croissance atone "
 "et décrochage technologique en Europe ; surcapacités, pressions "
 "déflationnistes et dépendance aux débouchés extérieurs en Chine. Le cours "
 "prévient d’une confusion de périmètres : les 45 % chinois portent sur "
 "l’épargne nationale, les 17 % français sur l’épargne des ménages rapportée à "
 "leur revenu disponible.")

L.assoc('c28-11', 'raisonner', T('Recyclage des petrodollars', 'c28-11'),
 "Associez chaque épisode historique au mécanisme par lequel un déséquilibre "
 "s’est corrigé par une crise financière.",
 [["Europe, fin des années 1920",
   "capitaux américains vers l’Europe, puis resserrement de la Fed à partir de "
   "1928 et retour des capitaux aux États-Unis"],
  ["Amérique latine, début des années 1980",
   "recyclage des pétrodollars, hausse des taux sous Volcker et refinancement "
   "impossible, crise mexicaine de 1982"],
  ["Japon, années 1980-1990",
   "accords du Plaza, appréciation du yen, baisse des taux japonais, bulle "
   "immobilière et boursière puis éclatement"],
  ["États-Unis, années 2000",
   "éclatement de la bulle Internet, poursuite des entrées de capitaux, "
   "endettement privé et crédit immobilier, puis crise des subprimes"]],
 "La série montre une régularité : un afflux de capitaux finance un "
 "déséquilibre, un changement de politique monétaire ou d’anticipations "
 "interrompt l’afflux, et l’ajustement se fait par la crise. C’est l’argument "
 "qui justifie des politiques de rééquilibrage graduelles et coordonnées plutôt "
 "qu’un ajustement imposé par la finance.")

L.courte('c28-11', 'raisonner', T('La nouveaute des desequilibres mondiaux', 'c28-11'),
 "En quoi les nouveaux déséquilibres mondiaux diffèrent-ils de ceux des années "
 "2000 ?",
 "La nouveauté ne tient pas à leur ampleur mais à leur mode de financement. "
 "Dans les années 2000, les déficits américains étaient largement financés par "
 "des banques centrales accumulant des titres sûrs pour constituer leurs "
 "réserves, et par des investisseurs de long terme adossant des engagements "
 "futurs. Aujourd’hui, le poids des flux privés et des intermédiaires financiers "
 "non bancaires s’est accru : dans les économies émergentes, ces intermédiaires "
 "réalisent environ 80 % des entrées de capitaux de portefeuille dans le "
 "périmètre considéré, et les achats étrangers aux États-Unis se portent aussi "
 "sur les actions, dont les prix réagissent fortement aux anticipations de "
 "bénéfices et au risque — les non-résidents détiennent environ 20 % des actions "
 "américaines. Cette composition rend les flux plus sensibles aux valorisations "
 "et à l’appétit pour le risque, donc leur retournement plus rapide.",
 [(["banque centrale", "reserve", "long terme", "titres surs"], "l’ancien mode de financement"),
  (["prive", "ifnb", "non bancaire", "80"], "le poids des flux privés"),
  (["action", "20", "valorisation", "benefice"], "la sensibilité aux valorisations"),
  (["retournement", "brutal", "ajustement", "rapide"], "le risque d’ajustement brutal")],
 "C’est l’argument le plus récent du chapitre et il est très discriminant : il "
 "permet de ne pas se contenter de constater la réouverture des déséquilibres, "
 "mais d’expliquer pourquoi ils sont plus dangereux qu’avant 2008 à montant "
 "comparable. On peut le relier directement au risque systémique de "
 "l’intermédiation non bancaire.")

# ============================================================ c28-12

L.assoc('c28-12', 'connaitre', T('Forme de criseManifestation', 'c28-12'),
 "Associez chaque forme de crise financière à sa manifestation ou à son repère "
 "statistique.",
 [["Krach boursier",
   "chute rapide du prix des titres, une baisse de l’ordre de 20 % servant de "
   "repère"],
  ["Crise bancaire",
   "problème de liquidité si les banques ne peuvent faire face aux retraits, de "
   "solvabilité si les pertes absorbent les fonds propres"],
  ["Crise de change",
   "dépréciation ou dévaluation brutale, le seuil statistique retenu étant une "
   "baisse annuelle supérieure à 15 %"],
  ["Crise de dette souveraine",
   "difficultés graves de refinancement, défaut de paiement ou restructuration"]],
 "Carmen Reinhart et Kenneth Rogoff, dans This Time Is Different: Eight "
 "Centuries of Financial Folly (2009), montrent que l’idée selon laquelle "
 "« cette fois, c’est différent » conduit à sous-estimer des fragilités déjà "
 "observées. La montée du levier, du crédit ou de l’endettement extérieur "
 "signale une vulnérabilité, même si la date du retournement reste incertaine. "
 "Leur graphique rapproche d’ailleurs la mobilité internationale des capitaux de "
 "la fréquence des crises bancaires.")

L.assoc('c28-12', 'comprendre', T('Residents', 'c28-12'),
 "Associez chaque type de créancier d’un État à son avantage ou à son risque.",
 [["Résidents",
   "financement souvent plus stable et mieux informé, mais volume limité par "
   "l’épargne domestique"],
  ["Non-résidents privés",
   "accès à des montants plus élevés, stabilité dépendant du profil et de "
   "l’horizon du créancier"],
  ["Créanciers publics étrangers ou internationaux",
   "prêts bilatéraux, banques de développement ou soutien du FMI, pouvant être "
   "assortis de conditions"]],
 "Le cours insiste sur une distinction souvent confondue : la résidence des "
 "créanciers et la devise de la dette sont deux questions différentes. Un État "
 "peut emprunter auprès d’un non-résident dans sa propre monnaie — la dette "
 "grecque détenue à l’étranger était libellée en euros. Le vrai danger apparaît "
 "lorsque l’État emprunte en devise étrangère, car une baisse de sa monnaie "
 "augmente alors le coût de remboursement en monnaie nationale.")

L.assoc('c28-12', 'connaitre', T('investment grade', 'c28-12'),
 "Associez chaque échelon de notation financière à sa signification sur "
 "l’échelle de référence.",
 [["AAA", "catégorie la plus élevée"],
  ["BBB−", "dernier échelon de la catégorie investment grade"],
  ["BB+ et au-dessous", "catégorie spéculative"],
  ["D", "défaut selon la convention de l’échelle utilisée"]],
 "Le franchissement de la frontière entre investment grade et catégorie "
 "spéculative a des effets concrets, car certains investisseurs institutionnels "
 "ne peuvent détenir que des titres de la première catégorie. La dégradation "
 "accroît donc la prime de risque et renchérit le refinancement, ce qui peut "
 "précipiter la difficulté que la notation anticipait.")

L.qcm('c28-12', 'appliquer', T('250 episodes', 'c28-12'),
 "Combien d’épisodes de défaut souverain le cours recense-t-il au XXe siècle, et "
 "pour quelle perte moyenne des créanciers ?",
 ["Environ 130 épisodes et une perte moyenne de 20 %",
  "Environ 250 épisodes et une perte moyenne de l’ordre de 40 %",
  "Environ 250 épisodes et une perte moyenne de 70 %",
  "Environ 500 épisodes et une perte moyenne de 40 %"],
 1,
 "Le cours recense environ 250 épisodes de défaut souverain au XXe siècle, avec "
 "une perte moyenne de l’ordre de 40 % pour les créanciers sur les épisodes "
 "considérés. La restructuration grecque de 2012, portant sur les titres détenus "
 "par les créanciers privés, constitue l’une des plus importantes par les "
 "montants concernés. Le chiffre de 131 défauts depuis 1900 correspond à une "
 "autre étude, celle de Farah-Yacoub, Graf von Luckner, Ramalho et Reinhart "
 "(2022), qui porte sur le coût de croissance du défaut.",
 ["131 est l’échantillon de l’étude sur le coût du défaut, depuis 1900.",
  "70 % correspond à la part des recettes publiques absorbée par les intérêts au Sri Lanka.",
  "500 épisodes surestime le recensement du cours."])

L.qcm('c28-12', 'connaitre', T('Consensus de Washington', 'c28-12'),
 "À quoi renvoie l’expression « Consensus de Washington » ?",
 ["À un traité signé en 1989 entre les États latino-américains et le FMI",
  "À un ensemble de recommandations élaborées par John Williamson en 1989 à "
  "propos de l’Amérique latine, et par extension à l’orientation des programmes "
  "de libéralisation et d’ajustement de cette période",
  "Aux accords de restructuration de la dette grecque",
  "À la doctrine des contrôles de capitaux préventifs du FMI"],
 1,
 "Le terme est forgé par John Williamson en 1989 pour désigner un ensemble de "
 "recommandations élaborées à propos de l’Amérique latine ; il sert aussi, dans "
 "un sens plus large, à désigner l’orientation des programmes de libéralisation "
 "et d’ajustement de cette période. Certains programmes ont promu une ouverture "
 "financière plus étendue et une plus grande flexibilité du change, mesures qui "
 "relèvent de la vague de libéralisation au sens large. La stabilisation et "
 "l’ouverture rendent ensuite plusieurs économies plus attractives, et le type "
 "de financement reçu détermine leur exposition à un retournement.",
 ["Ce n’est pas un traité mais une liste de recommandations.",
  "La restructuration grecque est bien postérieure et sans rapport.",
  "La doctrine des contrôles ciblés est au contraire bien plus récente."])

L.qcm('c28-12', 'comprendre', T('effet boule de neige', 'c28-12'),
 "Dans quelles conditions l’effet boule de neige fait-il croître le ratio "
 "dette/PIB ?",
 ["Lorsque le solde primaire est excédentaire",
  "Lorsque, à solde primaire nul, le taux d’intérêt effectif sur la dette "
  "dépasse durablement la croissance du PIB",
  "Lorsque l’inflation dépasse le taux d’intérêt nominal",
  "Lorsque la dette est libellée en monnaie nationale"],
 1,
 "À solde primaire nul, si le taux d’intérêt effectif sur la dette dépasse "
 "durablement la croissance du PIB, le ratio dette/PIB tend à augmenter : la "
 "charge d’intérêt croît plus vite que la base qui la supporte. Le cours précise "
 "la règle de comparaison : taux d’intérêt nominal contre croissance nominale, "
 "ou taux d’intérêt réel contre croissance réelle. Il ne faut pas mélanger les "
 "deux conventions.",
 ["Un excédent primaire réduit au contraire le ratio.",
  "Une inflation supérieure au taux nominal joue dans le sens inverse.",
  "La devise de la dette modifie le risque de change, pas l’effet boule de neige."])

L.assoc('c28-12', 'raisonner', T('Les trois generations de crises', 'c28-12'),
 "Associez chaque génération de crise de change à sa question décisive et à son "
 "exemple.",
 [["Première génération, Krugman 1979",
   "les fondamentaux et les réserves permettent-ils encore de défendre la "
   "parité ? Mexique 1994-1995"],
  ["Deuxième génération, Obstfeld 1994",
   "les autorités accepteront-elles le coût économique de la défense de la "
   "parité ? SME et livre sterling 1992"],
  ["Troisième génération, Krugman 1998",
   "banques et entreprises peuvent-elles supporter une chute de la monnaie "
   "alors qu’elles sont endettées en devises ? Thaïlande 1997-1998"]],
 "Les trois modèles ne se contredisent pas : ils décrivent trois points de "
 "départ possibles. Le premier part des déséquilibres, le deuxième des "
 "anticipations, le troisième des bilans. Savoir les distinguer permet de "
 "qualifier précisément un épisode plutôt que de parler vaguement d’« attaque "
 "spéculative ».")

L.qcm('c28-12', 'appliquer', T('30,9', 'c28-12'),
 "De combien la formation brute de capital recule-t-elle au Mexique en 1995, "
 "selon la Banque du Mexique ?",
 ["De 12,4 %", "De 30,9 %", "De 60 %", "De 17 %"],
 1,
 "La formation brute de capital recule de 30,9 % en 1995. Le mécanisme est "
 "instructif : à court terme, la dévaluation renchérit les importations alors "
 "que les volumes exportés mettent du temps à s’ajuster, la hausse des prix "
 "intérieurs érode ensuite une partie du gain de compétitivité-prix, et le "
 "retrait des financements extérieurs, la hausse des taux et l’incertitude "
 "freinent l’investissement. La baisse du peso est de l’ordre de 60 % selon la "
 "période et le mode de mesure, et un soutien international permet d’éviter un "
 "défaut souverain comparable à celui de l’Argentine en 2001.",
 ["12,4 % ne correspond à aucune donnée du cours.",
  "60 % est l’ordre de grandeur de la baisse du peso.",
  "17 % est l’écart de production dix ans après un défaut souverain."])

L.qcm('c28-12', 'connaitre', T('Currency board', 'c28-12'),
 "Qu’est-ce qu’un currency board ?",
 ["Un régime de change flottant administré par la banque centrale",
  "Un régime dans lequel la monnaie nationale est convertible à une parité fixe "
  "et où l’émission de monnaie centrale est étroitement liée aux réserves en "
  "devise",
  "Un accord d’échange temporaire de monnaies entre banques centrales",
  "Un mécanisme de contrôle des entrées de capitaux"],
 1,
 "Le currency board est le régime de l’Argentine jusqu’en 2001-2002. Son "
 "abandon illustre une crise de première génération : la dévaluation initiale "
 "est de l’ordre de 30 à 40 % selon la convention de mesure, puis la monnaie "
 "continue de se déprécier ; la crise bancaire, la chute de l’activité et la "
 "montée de la pauvreté se renforcent mutuellement, la pauvreté touchant environ "
 "la moitié de la population au plus fort de la crise.",
 ["Le currency board est au contraire un ancrage rigide.",
  "C’est la définition d’une ligne de swap.",
  "C’est un outil macroprudentiel, sans rapport avec le régime de change."])

L.assoc('c28-12', 'raisonner', T('contagion regionale passe par trois canaux', 'c28-12'),
 "Associez chaque canal de contagion de la crise asiatique à son mécanisme.",
 [["Canal commercial",
   "le baht déprécié rend les exportations thaïlandaises relativement moins "
   "chères et pénalise les concurrents"],
  ["Canal de la confiance",
   "les investisseurs réévaluent le risque de toute la région et se retirent "
   "jusque dans des économies différentes, comme la Corée du Sud"],
  ["Canal financier",
   "les pertes chez une filiale ou une contrepartie fragilisent le bilan du "
   "groupe, qui réduit son crédit ou vend des actifs ailleurs"]],
 "La crise asiatique de 1997-1998 est l’exemple canonique de crise de troisième "
 "génération : banques et entreprises avaient accumulé des dettes à court terme "
 "en devises pour financer des actifs à rendement incertain, notamment dans "
 "l’immobilier. Paul Krugman, dans Pourquoi les crises reviennent, et Joseph "
 "Stiglitz critiquent les ajustements trop centrés sur l’austérité lorsque "
 "l’urgence vient des banques et du manque de liquidités. La Chine et l’Inde, "
 "dont les marchés étaient moins ouverts à certains flux, sont moins exposées.")

L.qcm('c28-12', 'appliquer', T('131 defauts souverains', 'c28-12'),
 "Que montre l’étude de Farah-Yacoub, Graf von Luckner, Ramalho et Reinhart "
 "(2022) sur le coût d’un défaut souverain ?",
 ["Une perte de croissance de 1 point la première année, sans effet durable",
  "Une croissance inférieure de 3,6 points la première année, de 2,4 points la "
  "deuxième, et une production par habitant encore inférieure d’environ 17 % dix "
  "ans après",
  "Un retour à la trajectoire initiale au bout de trois ans",
  "Une perte moyenne de 40 % pour les créanciers"],
 1,
 "L’étude porte sur 131 défauts souverains depuis 1900. La croissance est "
 "inférieure de 3,6 points de pourcentage la première année et de 2,4 points la "
 "deuxième année à celle estimée en l’absence de défaut, et dix ans après la "
 "production par habitant reste inférieure d’environ 17 % à la trajectoire "
 "estimée sans défaut : c’est l’idée de « décennie perdue ». La perte de 40 % "
 "concerne les créanciers, pas la croissance du pays.",
 ["L’effet est bien plus important et bien plus durable.",
  "L’écart persiste au contraire dix ans après.",
  "C’est la perte moyenne des créanciers, autre grandeur."])

L.qcmm('c28-12', 'raisonner', T('Usage des fondsEffet attendu', 'c28-12'),
 "De quoi dépend la soutenabilité d’une dette selon l’usage des fonds ?",
 ["Un investissement productif accroît production et revenus futurs et facilite "
  "le remboursement si le projet est viable",
  "Un surinvestissement engendre des surcapacités et des recettes inférieures "
  "aux prévisions",
  "Une consommation durablement financée à crédit soutient la demande "
  "aujourd’hui mais comprime les dépenses futures si les revenus n’augmentent "
  "pas",
  "Le remboursement est assuré dès lors que la dette est libellée en monnaie "
  "nationale"],
 [0, 1, 2],
 "Les trois premiers cas sont ceux du tableau. La quatrième proposition est "
 "fausse : emprunter en monnaie nationale supprime le risque de change, mais pas "
 "le problème de soutenabilité, qui dépend des revenus futurs. Atif Mian, dans "
 "« Briser le supercycle de la dette » (Finance & Development, mars 2024), "
 "souligne précisément qu’une partie importante de l’épargne abondante des plus "
 "riches et de certains pays excédentaires a financé la consommation à crédit, "
 "avec peu d’effets sur les revenus futurs des débiteurs.",
 ["Exact : l’investissement productif crée la capacité de remboursement.",
  "Exact : le surinvestissement dégrade les recettes attendues.",
  "Exact : la consommation à crédit reporte la contrainte.",
  "Faux : la devise change le risque de change, non la soutenabilité."])

L.qcm('c28-12', 'appliquer', T('Sri Lanka, avril 2022', 'c28-12'),
 "Quelle part des recettes publiques les seuls intérêts de la dette absorbent-"
 "ils au Sri Lanka en 2022, selon la Banque mondiale ?",
 ["Plus de 30 %", "Plus de 50 %", "Plus de 70 %", "Plus de 90 %"],
 2,
 "Les seuls intérêts absorbent plus de 70 % des recettes publiques, ce qui "
 "montre que la soutenabilité de la dette dépend aussi des recettes que l’État "
 "peut mobiliser. L’épuisement des réserves et le poids des échéances conduisent "
 "en avril 2022 à la suspension des paiements sur une partie de la dette "
 "extérieure. Le Ghana suit fin 2022, après une phase d’expansion où la "
 "croissance avait dépassé 10 % en 2010 et 2011 : la hausse du coût du "
 "financement et la dépréciation du cedi conduisent à la suspension des "
 "paiements, puis à un programme du FMI approuvé en mai 2023, le 17ᵉ depuis "
 "l’indépendance.",
 ["30 % sous-estime fortement la contrainte sri-lankaise.",
  "50 % reste inférieur au chiffre retenu.",
  "90 % dépasse l’ordre de grandeur cité."])

L.courte('c28-12', 'raisonner', T('ratio dette/PIB modere peut donc masquer', 'c28-12'),
 "Pourquoi un ratio dette/PIB modéré peut-il masquer une situation "
 "insoutenable ?",
 "Parce que le ratio rapporte un stock de dette à une production, alors que le "
 "remboursement s’effectue à partir de recettes et de devises. Trois facteurs "
 "déterminent la pression réelle sur le budget : le niveau des recettes "
 "publiques mobilisables, le taux auquel l’État se refinance, et la devise de la "
 "dette. Le Sri Lanka l’illustre : les seuls intérêts y absorbent plus de 70 % "
 "des recettes publiques en 2022, bien que le ratio dette/PIB ne soit pas "
 "extrême. L’Afrique subsaharienne présente une dette publique d’environ 63 % du "
 "PIB en 2025 pour un service de la dette d’un ordre de grandeur de 70 "
 "milliards de dollars : ce service absorbe environ 20 % des dépenses publiques "
 "dans près de la moitié des pays, et dans quatre pays sur cinq le paiement des "
 "intérêts dépasse les dépenses de santé ou d’éducation.",
 [(["recette", "devise", "mobilis"], "la capacité de mobiliser des ressources"),
  (["taux", "refinance", "service de la dette"], "le coût du refinancement"),
  (["sri lanka", "70", "interets"], "l’exemple sri-lankais"),
  (["subsaharienne", "63", "sante", "education"], "le poids sur les autres dépenses")],
 "C’est la critique la plus solide des comparaisons internationales de ratios "
 "d’endettement : un même chiffre n’a pas le même sens selon la pression "
 "fiscale, la structure des échéances et la devise. L’argument permet aussi "
 "d’expliquer pourquoi le FMI estime en avril 2022 qu’environ 60 % des 73 pays à "
 "faible revenu de son échantillon sont déjà en surendettement ou à risque "
 "élevé, contre moins de 30 % en 2015.")

# ============================================================ c28-13

L.qcmm('c28-13', 'connaitre', T('Les cinq fonctions de l hegemon', 'c28-13'),
 "Quelles sont les fonctions de la puissance hégémonique selon Charles "
 "Kindleberger ?",
 ["Maintenir un marché relativement ouvert",
  "Fournir des prêts à long terme contracycliques",
  "Veiller à la stabilité des taux de change et favoriser la coordination des "
  "politiques macroéconomiques",
  "Agir en prêteur en dernier ressort lors des crises",
  "Imposer un régime de change unique à l’ensemble des États"],
 [0, 1, 2, 3],
 "Les quatre premières fonctions sont celles énoncées dans Le monde en "
 "dépression, 1929-1939 (1973). La cinquième n’en fait pas partie : l’hégémon "
 "fournit un bien public, il n’impose pas un régime. La stabilité commerciale, "
 "monétaire et financière profite à l’ensemble des économies ; sa fourniture a "
 "un coût qu’une puissance hégémonique peut accepter de supporter parce qu’elle "
 "bénéficie elle-même d’un système international stable. Kindleberger distingue "
 "les fonctions exercées en temps normal — ouverture, coordination — et le rôle "
 "de soutien lorsque les financements se raréfient.",
 ["Exact : l’ouverture des marchés est la première fonction.",
  "Exact : les prêts contracycliques soutiennent l’activité mondiale.",
  "Exact : stabilité des changes et coordination figurent parmi les fonctions.",
  "Exact : le prêteur en dernier ressort intervient en crise.",
  "Faux : aucune imposition d’un régime de change unique n’est mentionnée."])

L.vf('c28-13', 'comprendre', T('vide hegemonique de l entre-deux-guerres', 'c28-13'),
 "Dans l’entre-deux-guerres, le Royaume-Uni ne pouvait plus jouer pleinement le "
 "rôle de prêteur international en dernier ressort.",
 True,
 "La faiblesse relative des réserves d’or britanniques limite la capacité du "
 "Royaume-Uni à fournir des liquidités au reste du monde tout en défendant la "
 "livre : il ne peut assumer simultanément les deux obligations. Après 1945, les "
 "États-Unis assument davantage ce rôle dans le cadre de Bretton Woods, la "
 "crédibilité de leurs institutions, la profondeur de leurs marchés et leur "
 "réseau d’alliances contribuant à faire du dollar une monnaie de réserve. Le "
 "vide hégémonique de l’entre-deux-guerres est donc l’argument central de la "
 "théorie de la stabilité hégémonique.",
 "Réserves d’or insuffisantes pour fournir des liquidités et défendre la livre.")

L.qcm('c28-13', 'comprendre', T('Assureur en dernier ressort', 'c28-13'),
 "Quels deux services distincts la position américaine permet-elle de fournir "
 "au système financier international ?",
 ["L’émission d’actifs refuges par le Trésor et la fourniture de dollars aux "
  "banques centrales par la Fed",
  "L’allocation de DTS et la surveillance des parités",
  "Le financement des infrastructures et l’aide au développement",
  "La fixation du prix de l’or et la gestion des réserves mondiales"],
 0,
 "Le Trésor joue le rôle d’assureur en dernier ressort en émettant des actifs "
 "sûrs : en période de tension, la fuite vers la qualité dirige les capitaux "
 "vers ces titres, ce qui facilite l’emprunt américain — même si l’appréciation "
 "du dollar peut pénaliser les exportateurs — et fournit aux autres pays des "
 "réserves liquides mobilisables quand leurs banques manquent de financement. La "
 "Fed joue le rôle de prêteur en dernier ressort par les lignes de swap, accords "
 "permettant un échange temporaire de monnaies : la Fed fournit des dollars à "
 "une banque centrale partenaire, qui les distribue aux établissements de son "
 "ressort.",
 ["Ces deux fonctions relèvent du FMI, non des États-Unis.",
  "Ce sont les missions des banques de développement.",
  "Le prix de l’or est libre depuis 1971 et aucune autorité ne gère les réserves mondiales."])

L.qcmm('c28-13', 'raisonner', T('crise d hegemonie fragiliserait', 'c28-13'),
 "Quels risques une crise d’hégémonie ferait-elle peser sur la protection "
 "qu’offre le système actuel ?",
 ["Une dévalorisation des titres du Trésor, qui réduirait la valeur des réserves "
  "détenues par les autres pays",
  "Un accès plus sélectif aux lignes de swap, dépendant davantage des alliances "
  "politiques",
  "La disparition du marché des changes",
  "L’interdiction pour les banques centrales de détenir des titres américains"],
 [0, 1],
 "Le cours identifie exactement deux risques. Le premier porte sur la qualité de "
 "l’actif : une dévalorisation des titres du Trésor atteindrait les réserves "
 "constituées avec eux. Le second porte sur l’accès à la liquidité : si l’accès "
 "aux swaps dépend davantage des alliances politiques, certains pays pourraient "
 "manquer de dollars au moment même où le financement privé se retire. Les deux "
 "autres propositions ne figurent pas dans le cours. La stabilité hégémonique "
 "dépend donc de la capacité et de la volonté de la puissance dominante de "
 "fournir actifs sûrs et liquidités quand les marchés privés se replient.",
 ["Exact : la qualité de l’actif de réserve est en jeu.",
  "Exact : la sélectivité des swaps est le second risque identifié.",
  "Faux : le marché des changes n’est pas menacé de disparition.",
  "Faux : aucune interdiction de ce type n’est envisagée."])

# ============================================================ c28-14

L.assoc('c28-14', 'comprendre', T('ProblemeReponseManque temporaire', 'c28-14'),
 "Associez chaque problème de financement extérieur à la réponse appropriée.",
 [["Manque temporaire de devises",
   "mobiliser les réserves ou obtenir des liquidités extérieures"],
  ["Dette insoutenable",
   "négocier un rééchelonnement, une baisse des intérêts ou une décote"],
  ["Fragilité persistante",
   "modifier la structure du financement et les politiques qui ont contribué au "
   "déséquilibre"]],
 "La distinction est essentielle pour éviter l’erreur de diagnostic : apporter "
 "de la liquidité à un pays insolvable ne fait que reporter le problème, et "
 "imposer un ajustement structurel à un pays confronté à un simple manque "
 "temporaire de devises provoque une récession inutile. C’est le reproche "
 "qu’adressent Krugman et Stiglitz à certains programmes de la crise asiatique.")

L.assoc('c28-14', 'connaitre', T('Les quatre niveaux du filet', 'c28-14'),
 "Associez chaque niveau du filet de sécurité financière mondial à son "
 "instrument.",
 [["National", "réserves de change mobilisées pour les paiements extérieurs"],
  ["Bilatéral",
   "prêts entre États et swaps entre banques centrales, comme les lignes de la "
   "Fed ou de la Banque populaire de Chine"],
  ["Régional",
   "accords régionaux de financement : initiative de Chiang Mai, Fonds "
   "monétaire arabe, Mécanisme européen de stabilité"],
  ["Multilatéral mondial",
   "prêts du FMI et allocations de DTS"]],
 "Les instruments se complètent plutôt qu’ils ne se substituent, et l’accès aux "
 "financements varie selon les accords auxquels chaque pays participe — ce qui "
 "explique l’inégalité de protection entre économies. La Banque des règlements "
 "internationaux, créée en 1930, figure parmi les institutions historiques de "
 "coopération entre banques centrales.")

L.qcm('c28-14', 'appliquer', T('Horn et al', 'c28-14'),
 "À combien Horn et al. (2023) estiment-ils les liquidités d’urgence liées aux "
 "swaps chinois entre 2000 et 2021 ?",
 ["Plus de 70 milliards de dollars", "Plus de 170 milliards de dollars",
  "Plus de 350 milliards de dollars", "Plus de 40 milliards de dollars"],
 1,
 "L’estimation est de plus de 170 milliards de dollars de liquidités d’urgence "
 "liées aux swaps chinois, auxquelles s’ajoutent environ 70 milliards de prêts "
 "de sauvetage de banques et entreprises publiques. Les créances publiques "
 "chinoises sur les économies émergentes et en développement atteignent environ "
 "350 milliards de dollars vers 2017 et dépassent celles des membres du Club de "
 "Paris à partir du milieu des années 2010 — le Club de Paris étant le groupe de "
 "créanciers publics bilatéraux qui coordonnent le traitement des dettes des "
 "États emprunteurs.",
 ["70 milliards correspond aux prêts de sauvetage, non aux swaps.",
  "350 milliards est l’encours des créances publiques chinoises vers 2017.",
  "40 milliards est le niveau annuel des prêts de sauvetage en 2021."])

L.vf('c28-14', 'raisonner', T('deux instruments et a deux periodes', 'c28-14'),
 "Les 181 milliards de dollars d’engagements de prêts chinois envers l’Afrique "
 "et les 33 milliards de DTS alloués au continent en 2021 sont deux grandeurs "
 "comparables.",
 False,
 "Le cours met explicitement en garde : le cumul de prêts sur plusieurs années "
 "et les 33 milliards de dollars de DTS alloués à l’Afrique en 2021 "
 "correspondent à deux instruments et à deux périodes différents. Les 181 "
 "milliards recensés par le Global Development Policy Center de l’université de "
 "Boston sont des engagements cumulés entre 2000 et 2024, dont une partie "
 "soutient des infrastructures de transport, d’énergie ou d’extraction ; les 33 "
 "milliards sont une allocation ponctuelle d’actifs de réserve. Confondre encours "
 "et engagements cumulés est une erreur de lecture statistique fréquente.",
 "Engagements cumulés sur 24 ans d’un côté, allocation ponctuelle de l’autre.")

L.qcm('c28-14', 'appliquer', T('456,5 milliards de DTS', 'c28-14'),
 "Comment se répartit l’allocation de DTS de 2021 entre le G7 et le continent "
 "africain ?",
 ["Environ 282 milliards de dollars pour le G7 contre environ 33 milliards pour "
  "l’Afrique",
  "Environ 33 milliards pour le G7 contre environ 282 milliards pour l’Afrique",
  "Une répartition à parts égales entre les deux ensembles",
  "Environ 456 milliards pour le G7 et aucune allocation pour l’Afrique"],
 0,
 "En 2021, le FMI alloue 456,5 milliards de DTS, soit l’équivalent de 650 "
 "milliards de dollars. Le G7 reçoit initialement environ 282 milliards de "
 "dollars, contre environ 33 milliards pour l’ensemble du continent africain. "
 "L’asymétrie découle du mode d’allocation, proportionnel aux quotes-parts : les "
 "DTS sont des actifs de réserve internationaux créés par le FMI et échangeables "
 "contre des monnaies utilisables, mais leur répartition ne reflète pas les "
 "besoins. D’où le mécanisme de recyclage, qui permet de réorienter une partie "
 "des liquidités vers les pays qui en ont le plus besoin.",
 ["Les deux montants sont inversés.",
  "La répartition est très inégale, du fait des quotes-parts.",
  "L’Afrique reçoit bien une allocation, d’environ 33 milliards."])

L.assoc('c28-14', 'appliquer', T('Sri Lanka, mars 2023', 'c28-14'),
 "Associez chaque intervention du FMI à son contenu.",
 [["Sri Lanka, mars 2023",
   "environ 3 milliards de dollars sur 48 mois, stabilisation, réformes "
   "fiscales et traitement de la dette"],
  ["Ghana, mai 2023",
   "environ 3 milliards de dollars sur 36 mois, parallèlement à la "
   "restructuration de la dette"],
  ["Salvador, 2025",
   "accord d’environ 1,4 milliard de dollars, acceptation du bitcoin rendue "
   "volontaire et exposition publique au bitcoin encadrée"]],
 "Les réformes demandées portent typiquement sur l’élargissement de la base "
 "fiscale et le recouvrement des recettes, le renforcement de la supervision "
 "bancaire et de la transparence des comptes publics, la modification des règles "
 "de certains secteurs comme l’énergie, et la mise en place d’un filet de "
 "protection sociale pour les ménages vulnérables. Le cours rappelle la limite "
 "du dispositif : en pleine récession, une hausse rapide des impôts ou une baisse "
 "des dépenses peut comprimer la demande.")

L.qcm('c28-14', 'connaitre', T('Du trilemme au dilemme', 'c28-14'),
 "Que soutient Hélène Rey (2015) en passant « du trilemme au dilemme » ?",
 ["Qu’un pays peut réunir les trois sommets du triangle de Mundell s’il contrôle "
  "les capitaux",
  "Que le choix réel se réduit à deux termes, la liberté des mouvements de "
  "capitaux privant largement les pays d’autonomie monétaire même en changes "
  "flottants",
  "Que les changes flottants garantissent une autonomie monétaire complète",
  "Que la peur du flottement disparaît avec le développement des marchés "
  "obligataires"],
 1,
 "La thèse prolonge l’analyse de la « peur du flottement », cette réticence à "
 "laisser varier librement la monnaie lorsqu’une appréciation risque de "
 "pénaliser les exportateurs et qu’une dépréciation peut alourdir les dettes en "
 "devises. Le tableau du cours montre qu’en changes fixes comme en changes "
 "flottants, les entrées massives et les sorties brutales incitent toutes deux à "
 "intervenir. Lorsque la fragilité vient de dettes courtes en devises, agir sur "
 "les entrées de capitaux peut limiter le risque avant que les créanciers se "
 "retirent.",
 ["Le triangle ne devient pas soluble par le contrôle des capitaux : celui-ci est l’un des renoncements.",
  "C’est précisément ce que la thèse du dilemme conteste.",
  "Le développement obligataire atténue le problème, il ne le supprime pas."])

L.assoc('c28-14', 'comprendre', T('Reserve obligatoire non remuneree', 'c28-14'),
 "Associez chaque outil préventif à son mécanisme et à son exemple.",
 [["Réserve obligatoire non rémunérée",
   "une fraction des capitaux entrants est immobilisée, ce qui réduit le "
   "rendement des placements courts — Chili, Colombie"],
  ["Taxation de certains flux entrants",
   "le coût des placements de portefeuille augmente, ce qui peut freiner les "
   "afflux et l’appréciation — Brésil à partir de 2009"],
  ["Outils macroprudentiels",
   "plafonds sur les dettes en devises ou exigences de liquidité, pour mieux "
   "faire face à un retrait"]],
 "Gita Gopinath (FMI, 2019) soutient que les contrôles ciblés peuvent servir "
 "d’instrument prudentiel lorsque des financements étrangers trop faciles "
 "encouragent l’accumulation de dette. La logique est temporelle : encadrer les "
 "entrées en amont limite l’accumulation de dettes courtes et en devises, donc "
 "le montant à refinancer si les prêteurs se retirent, alors que freiner les "
 "sorties pendant la crise ne fait que gagner du temps sur une dette déjà "
 "contractée.")

L.qcmm('c28-14', 'raisonner', T('L emprunt en monnaie nationale reduit le risque', 'c28-14'),
 "Quels avantages le cours attribue-t-il à l’emprunt public en monnaie "
 "nationale ?",
 ["Une dépréciation n’augmente pas mécaniquement le montant de la dette",
  "Les paiements dépendent moins des réserves de devises",
  "Le développement d’un marché obligataire intérieur augmente les possibilités "
  "de placement et de financement",
  "Le coût de l’emprunt est nécessairement plus faible qu’en devises"],
 [0, 1, 2],
 "Les trois premiers avantages sont réels. La quatrième proposition est fausse : "
 "le cours souligne au contraire que la contribution du financement domestique à "
 "la stabilité dépend de la profondeur du marché intérieur, du coût des emprunts "
 "et de la capacité des banques à supporter leur exposition à l’État. Entre 2000 "
 "et 2024, la dette intérieure prend davantage de place dans le financement des "
 "États représentés, ce qui réduit l’exposition directe au change, mais le coût, "
 "la maturité et la concentration des titres chez certains créanciers restent "
 "déterminants.",
 ["Exact : le risque de change disparaît sur cette dette.",
  "Exact : le service de la dette ne dépend plus des réserves.",
  "Exact : un marché obligataire intérieur profond est un bénéfice collatéral.",
  "Faux : l’emprunt domestique peut être plus coûteux."])

L.courte('c28-14', 'raisonner', T('De la crise de change a sa prevention', 'c28-14'),
 "Comment limiter l’instabilité financière mondiale et ses effets ?",
 "La réponse se décompose en trois temps. Avant la crise, la prévention repose "
 "sur la qualité des investissements financés, la maîtrise des engagements "
 "courts en devises et le développement de financements domestiques "
 "soutenables : réserves obligatoires non rémunérées au Chili et en Colombie, "
 "taxation des flux entrants au Brésil, outils macroprudentiels plafonnant les "
 "dettes en devises — Gita Gopinath y voit un instrument prudentiel légitime. "
 "Pendant la crise, le filet de sécurité mondial apporte de la liquidité à "
 "quatre niveaux : réserves nationales, swaps et prêts bilatéraux, accords "
 "régionaux comme le Mécanisme européen de stabilité, prêts du FMI et "
 "allocations de DTS. Après la crise, une dette insoutenable appelle un "
 "traitement de la dette, rééchelonnement, baisse d’intérêts ou décote, et non "
 "un simple prêt supplémentaire qui reporterait le problème.",
 [(["prevention", "macroprudentiel", "devises", "gopinath", "chili"], "les outils préventifs"),
  (["filet", "reserve", "swap", "regional", "fmi", "dts"], "les quatre niveaux du filet"),
  (["traitement", "reechelonnement", "decote", "insoutenable"], "le traitement de la dette"),
  (["ajustement", "recession", "rythme", "protection"], "la prudence sur le rythme de l’ajustement")],
 "C’est la conclusion du chapitre, et elle est directement réutilisable comme "
 "troisième partie de dissertation. L’idée organisatrice est qu’il faut "
 "distinguer trois problèmes — illiquidité, insolvabilité, vulnérabilité "
 "structurelle — auxquels correspondent trois réponses : la liquidité d’urgence "
 "ne guérit pas l’insolvabilité, et l’ajustement structurel ne répond pas à un "
 "manque temporaire de devises.")
