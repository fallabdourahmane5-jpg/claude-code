# -*- coding: utf-8 -*-
"""Deuxième année — chapitre 8 (ch. 28), première partie.

Circuits de financement et soldes sectoriels, modes de financement des
entreprises, actions et obligations, typologie de Hicks, financement de
l'innovation et de la transition, compartiments du marché des capitaux.
"""
from fc_base import lot, c

L = lot(28)

# -------------------------------------------------- circuits et soldes

c('Qu’est-ce qu’un système financier ?',
  'L’ensemble des institutions, marchés et règles qui organisent le financement des agents économiques.',
  x='Il rend possible le financement de l’investissement, les capitaux allant vers les projets jugés assez rentables compte tenu de leur risque et de leur durée.',
  t='def', b=12)

c('Qu’appelle-t-on une opération de financement ?',
  'L’opération par laquelle un agent se procure les ressources nécessaires pour couvrir un besoin, par exemple pour réaliser un investissement.',
  x='Deux circuits principaux permettent de la réaliser : la finance directe et la finance intermédiée.',
  t='def', b=13)

c('Qu’est-ce qui distingue la finance directe de la finance indirecte ?',
  'Dans la première, l’agent lève des fonds en émettant des titres sur un marché ; dans la seconde, une institution financière s’interpose entre les agents.',
  x='Une entreprise émet des actions ou des obligations dans un cas, une banque lui accorde un crédit dans l’autre et porte la créance.',
  t='dist', b=15)

c('Comment le cours définit-il le système financier international ?',
  'Comme l’ensemble des systèmes nationaux et des règles qui organisent leurs relations.',
  x='Il faut le distinguer de la globalisation financière, qui désigne le processus d’intégration de ces marchés en un marché mondial.',
  t='def', b=18)
c('Que mesure la formation brute de capital fixe ?',
  'L’investissement en actifs fixes, par exemple en bâtiments ou en équipements.',
  x='La comparer à l’épargne d’un agent donne sa capacité ou son besoin de financement sur la période.',
  t='def', b=28)

c('Quelle différence entre le besoin de financement et le montant de dette restant à rembourser ?',
  'Le premier est un flux, mesuré sur une période en comparant épargne et investissement ; le second est un stock, constaté à une date.',
  x='Confondre les deux conduit à juger de la situation d’un agent sans distinguer son effort annuel de son passif accumulé.',
  t='dist', b=33)

c('Quel est le secteur institutionnel qui dégage la principale capacité de financement en France ?',
  'Les ménages ; les administrations publiques présentent à l’inverse un besoin persistant, lié au déficit public.',
  x='Les sociétés non financières et financières ont une situation variable selon les périodes.',
  t='fait', b=35)

c('Comment le taux d’épargne des ménages français évolue-t-il autour de la crise sanitaire ?',
  'De 14 à 15 % du revenu disponible brut avant la crise, à plus de 20 % pendant, puis à l’ordre de 17 % après la réouverture.',
  x='Ce niveau durablement élevé donne tout son sens à la question du fléchage de l’épargne.',
  t='fait', b=37)

c('Quelles tendances le cours relève-t-il sur les soldes sectoriels français ?',
  'Une hausse de la capacité des ménages d’environ 3,4 points de PIB et une dégradation du solde des administrations publiques d’environ 2,8 points.',
  x='En additionnant les soldes des secteurs résidents, on obtient la position financière de la nation vis-à-vis de l’extérieur.',
  t='fait', b=54)

c('Comment s’écrit l’identité de la balance des paiements ?',
  'Solde courant + solde du compte de capital − solde du compte financier + erreurs et omissions = 0.',
  x='Le haut de la balance regroupe compte courant et compte de capital, le bas correspond au compte financier.',
  t='form', b=53)

c('Que traduit un déficit courant dans le cadre simplifié retenu par le cours ?',
  'Un investissement national supérieur à l’épargne nationale, le besoin net qui en résulte étant couvert par le système financier international.',
  x='La France en 2019 présente ainsi un déficit courant, un léger excédent du compte de capital et une hausse de ses engagements nets.',
  t='mec', b=56)

# ---------------------------------------- financement des entreprises

c('Qu’est-ce que l’autofinancement ?',
  'Le financement d’un investissement par les ressources dégagées et conservées par l’entreprise.',
  x='À la création d’une activité, cette ressource interne prend la forme d’un apport du fondateur.',
  t='def', b=62)

c('Quels avantages l’autofinancement procure-t-il à une entreprise ?',
  'Il évite les intérêts et les échéances d’une nouvelle dette, et préserve le contrôle des propriétaires en place.',
  x='Sa limite est décisive : un projet rentable peut rester hors de portée faute de ressources internes suffisantes.',
  t='mec', b=65)

c('Que soutient la tradition classique sur la relation entre épargne et investissement ?',
  'Que l’épargne précède l’investissement, le taux d’intérêt rapprochant les projets des uns et des autres avant leur réalisation.',
  x='L’ajustement est donc ex ante, c’est-à-dire antérieur à la dépense.',
  t='aut', b=77)

c('Que signifie la loi des débouchés chez Jean-Baptiste Say ?',
  'Que la production distribue des revenus permettant d’acheter les biens produits.',
  x='Si l’épargne est remise en circulation et finance l’investissement, elle ne constitue pas une fuite durable du circuit économique.',
  t='aut', b=78)

c('En quoi la position classique suppose-t-elle la neutralité de la monnaie ?',
  'La monnaie y joue surtout le rôle de véhicule des échanges : elle n’affecte pas les grandeurs réelles de l’économie.',
  x='C’est précisément ce que contesteront Keynes et Schumpeter, pour qui le crédit agit sur la production.',
  t='mec', b=79)

c('Que soutient Helmut Schmidt au début des années 1970 sur le rôle des profits ?',
  'Qu’une partie des bénéfices conservés accroît l’épargne brute des entreprises, leur permet de financer davantage de projets et peut soutenir l’emploi.',
  x='La hausse des coûts comprimait alors leurs marges : le raisonnement illustre la logique classique partant de l’épargne disponible.',
  t='aut', b=81)

c('Comment Keynes renverse-t-il la causalité entre épargne et investissement ?',
  'Il part de la dépense initiale : l’investissement engendre, par l’effet multiplicateur sur le revenu, l’épargne correspondante ex post.',
  x='Dans le modèle simple en économie fermée, l’égalité est réalisée après la dépense et ses effets sur le revenu.',
  t='aut', b=88)

c('Que devient la monnaie scripturale lors du remboursement du principal d’un crédit ?',
  'Elle est détruite, symétriquement à sa création lors de l’octroi du prêt.',
  x='La création monétaire par le crédit n’est donc pas cumulative par construction.',
  t='mec', b=89)
c('Pourquoi des taux d’intérêt faibles rendent-ils davantage de projets finançables ?',
  'Parce qu’en abaissant le coût du crédit, ils rendent profitables des investissements dont la rentabilité attendue était insuffisante.',
  x='Lorsqu’ils durent, ils peuvent aussi encourager des investissements fragiles et accroître l’endettement.',
  t='mec', b=108)

c('Qu’est-ce qu’une entreprise zombie, et quel exemple le cours en donne-t-il ?',
  'Une firme peu productive maintenue en activité par des conditions de financement durablement favorables ; le Japon en fournit l’illustration.',
  x='Le phénomène est associé à une économie marquée par la faible croissance et les pressions déflationnistes.',
  t='def', b=113)

c('Comment Friedman relie-t-il expansion monétaire et niveau des prix ?',
  'Si la vitesse de circulation est stable et que la masse monétaire croît durablement plus vite que la production réelle, le niveau général des prix tend à augmenter.',
  x='C’est le deuxième des trois risques associés à des taux durablement faibles, avec les entreprises zombies et le surendettement.',
  t='aut', b=121)

# ------------------------------------------------ actions et obligations

c('Qu’est-ce qu’une action ?',
  'Un titre de propriété représentant une fraction du capital d’une entreprise, pouvant donner droit à des dividendes et, selon le titre, à un droit de vote.',
  x='Elle constitue un financement externe en fonds propres, sans échéance ni obligation de remboursement.',
  t='def', b=133)

c('Qu’est-ce que la dilution lors d’une augmentation de capital ?',
  'La diminution de la part du capital détenue par les actionnaires existants qui ne souscrivent pas à l’opération.',
  x='Elle réduit donc leur poids dans les décisions et leurs droits sur les bénéfices futurs.',
  t='def', b=137)

c('Qu’appelle-t-on la pression actionnariale ?',
  'Le fait que les dirigeants puissent privilégier les objectifs de rentabilité financière sous l’influence des apporteurs de fonds propres.',
  x='La rémunération en actions cherche justement à rapprocher leurs intérêts de ceux des détenteurs du capital.',
  t='def', b=138)

c('Comment une bulle spéculative se forme-t-elle sur le marché des actions ?',
  'Les anticipations de profits futurs deviennent excessivement optimistes et poussent le cours à des niveaux difficiles à justifier.',
  x='C’est le troisième risque du financement par fonds propres, avec la dilution et la pression des apporteurs de capitaux.',
  t='mec', b=139)

c('Que mesure le ROE, et comment se calcule-t-il ?',
  'La rentabilité comptable des fonds propres : le résultat net rapporté aux capitaux propres, exprimé en pourcentage.',
  x='Il se distingue du TSR, qui mesure le rendement obtenu par l’actionnaire sur le marché en intégrant la variation du cours et les dividendes.',
  t='form', b=140)

c('Qu’est-ce qu’une obligation ?',
  'Un titre de créance émis par une entreprise ou une entité publique pour emprunter sur le marché.',
  x='Elle préserve la répartition du capital, au prix d’une charge d’intérêt et d’une obligation de remboursement.',
  t='def', b=143)

c('Quelles deux distinctions permettent de classer les modes de financement ?',
  'Interne ou externe selon l’origine des fonds, puis fonds propres ou dette selon la nature des ressources obtenues.',
  x='L’autofinancement est interne ; l’action est externe en capitaux propres ; obligation et crédit bancaire sont externes par dette.',
  t='dist', b=147)

c('Comment le cours définit-il l’effet d’éviction ?',
  'La réduction de certains investissements lorsque la hausse des besoins de financement d’autres agents renchérit l’accès aux capitaux.',
  x='Son ampleur dépend de la conjoncture et de la capacité de l’offre de financement à augmenter.',
  t='def', b=165)

c('Comment les nouveaux classiques et les keynésiens s’opposent-ils sur l’éviction ?',
  'Les premiers insistent sur la concurrence entre emprunt public et investissement privé ; pour les seconds, en sous-emploi, la dépense publique peut stimuler la demande et l’investissement.',
  x='Le désaccord porte donc sur l’élasticité de l’offre de financement et sur le régime conjoncturel.',
  t='dist', b=161)

# -------------------------------------------------------------- Hicks

c('Quelles deux configurations financières John Hicks distingue-t-il en 1974 ?',
  'L’économie d’endettement, où le financement externe est dominé par le crédit bancaire, et l’économie de marchés des capitaux, dominée par l’émission de titres.',
  x='La typologie repose aussi sur l’intégration des marchés, la nature de l’épargne et le rôle des investisseurs institutionnels.',
  t='aut', b=170)

c('Quelle précaution le cours attache-t-il à la typologie de Hicks ?',
  'Une économie réelle combine toujours les deux formes : la classification indique seulement laquelle prédomine.',
  x='Elle reste donc utilisable pour caractériser aussi bien l’après-guerre que le retour des marchés depuis les années 1980.',
  t='dist', b=171)

c('Quelle est la place des marchés financiers jusqu’aux années 1930 ?',
  'Elle est privilégiée : la première mondialisation s’accompagne de placements et d’emprunts internationaux développés.',
  x='La bancarisation des ménages reste faible, et stabilité monétaire, poids des patrimoines et transmission aux héritiers favorisent l’épargne.',
  t='fait', b=176)

c('Qu’est-ce qui caractérise l’économie d’endettement de 1945 aux années 1970 ?',
  'Des contrôles sur les mouvements de capitaux, un refinancement bancaire souple avec des taux souvent faibles, et un crédit orienté vers les secteurs prioritaires.',
  x='Cette configuration donne à l’État des moyens d’action sur l’investissement et la politique industrielle.',
  t='mec', b=184)

c('Quelle boucle relie inflation et économie d’endettement après 1945 ?',
  'L’inflation encourage les placements courts, la faiblesse de l’épargne longue renforce le recours aux banques, et un refinancement souple favorise une expansion du crédit qui entretient l’inflation.',
  x='La sortie de cette configuration vient de la lutte contre l’inflation, qui rend les placements financiers plus attractifs.',
  t='mec', b=192)

c('Quel niveau l’inflation atteint-elle dans plusieurs économies avancées à la veille des chocs pétroliers ?',
  'De l’ordre de 6 à 8 %.',
  x='La forte demande se heurte aux capacités de production, et les chocs aggravent ensuite les tensions en augmentant les coûts.',
  t='fait', b=191)

c('Pourquoi la globalisation financière des années 1980 constitue-t-elle un retour ?',
  'Parce que les marchés occupaient déjà une place centrale avant 1930 : la période 1945-1970 fait figure de parenthèse.',
  x='Ce qui est nouveau n’est donc pas la place des marchés, mais le degré d’intégration internationale qu’ils atteignent.',
  t='mec', b=200)

# ------------------------------------- innovation et transition écologique

c('Quelles deux difficultés communes le financement de l’innovation et celui de la transition rencontrent-ils ?',
  'Des montants élevés, qui créent un décalage avec les ressources mobilisées, et des externalités, une partie des bénéfices revenant à la collectivité sans rémunération par le marché.',
  x='Ces deux traits expliquent qu’une épargne abondante ne se dirige pas spontanément vers ces emplois.',
  t='mec', b=204)

c('Quel rôle Joseph Schumpeter attribue-t-il au crédit ?',
  'Il donne à l’entrepreneur les moyens d’introduire de nouvelles combinaisons productives : la monnaie agit ainsi sur la production et la croissance.',
  x='La thèse s’oppose directement à la neutralité monétaire du raisonnement classique.',
  t='aut', b=210)

c('Pourquoi les banques sont-elles prudentes face aux projets innovants ?',
  'Les start-up ont peu de revenus établis et de garanties, les innovations radicales mettent des années à rendre, et le prêteur supporte le risque de défaut sous contrainte prudentielle.',
  x='Le financement par fonds propres doit donc compléter le crédit, de l’amorçage jusqu’à une éventuelle cotation.',
  t='mec', b=212)

c('Quel écart le cours relève-t-il sur les introductions en Bourse en 2025 ?',
  '374 aux États-Unis contre 55 dans l’Union européenne.',
  x='Les montants cumulés investis en capital-risque y sont 13 fois plus élevés en 2014-2018, puis 11 fois en 2019-2023.',
  t='fait', b=223)

c('Que signifie un ratio cours sur bénéfice élevé pour un indice boursier ?',
  'Que l’investisseur paie davantage pour une unité de bénéfice actuel.',
  x='Cela peut refléter des anticipations de croissance, la composition sectorielle de l’indice ou la perception du risque.',
  t='mec', b=226)

c('Quels besoins de financement la transition écologique représente-t-elle selon le périmètre retenu ?',
  'De 2 à 3 % du PIB pour la décarbonation et la transition énergétique, de 3 à 4 % en y ajoutant la protection de la biodiversité.',
  x='À l’échelle mondiale, cela représente environ 2 500 milliards de dollars supplémentaires par an.',
  t='fait', b=234)

c('Quels montants supplémentaires annuels la transition exige-t-elle en Europe et en France ?',
  'Plus de 600 milliards d’euros par an jusqu’en 2030 dans l’Union, et 70 à 100 milliards en France selon le rapport Pisani-Ferry et Mahfouz.',
  x='Face à ces besoins, un partage à parts égales entre acteurs privés et publics représenterait environ 2 points de PIB pour chacun.',
  t='fait', b=242)

c('Qu’obtient-on en échange des investissements de la transition écologique ?',
  'Des dégâts évités, donc des pertes de production et de revenus moins importantes à l’avenir.',
  x='Les estimations de pertes de PIB en l’absence d’action vont de 4 à 30 % à l’horizon 2050 selon les scénarios.',
  t='mec', b=236)

c('Quelles contraintes la mobilisation de l’épargne privée pour la transition rencontre-t-elle ?',
  'Il faut orienter une épargne largement liquide vers des placements de long terme, accepter une liquidité plus faible ou un risque plus élevé, et résister à la concurrence d’autres emplois.',
  x='L’intelligence artificielle et les produits destinés à financer la défense captent une part de l’épargne internationale.',
  t='mec', b=245)

c('Quelles difficultés chaque levier de financement public rencontre-t-il ?',
  'L’impôt butte sur le consentement et le principe de non-affectation, le déficit sur la charge d’intérêt, et l’emprunt commun européen sur le débat relatif aux dettes existantes.',
  x='L’épisode des Gilets jaunes illustre la première difficulté, et les marges de manœuvre diffèrent fortement entre pays.',
  t='mec', b=250)

c('Entre quels types de flux la réorientation du financement de la transition peut-elle s’opérer ?',
  'Entre postes de dépenses publiques, entre pays au nom de l’injustice climatique, et entre activités brunes et activités vertes.',
  x='En France, les retraites représentent environ 14 % du PIB et la santé environ 10 % : ces postes pèsent lourd dans les arbitrages.',
  t='mec', b=255)

c('Comment ont évolué les financements climatiques internationaux selon l’OCDE ?',
  'De 58,5 milliards de dollars en 2016 à 115,9 milliards en 2022, dont 41 milliards de public bilatéral et 50,6 milliards de public multilatéral.',
  x='S’y ajoutent 21,9 milliards de capitaux privés mobilisés et 2,4 milliards de crédits à l’exportation.',
  t='fait', b=265)

c('Quelle précaution de lecture le cours applique-t-il aux engagements climatiques internationaux ?',
  'Il faut distinguer les objectifs annoncés, les engagements pris et les sommes effectivement versées.',
  x='Un décalage entre ces étapes peut retarder le financement de l’adaptation dans les pays aux ressources limitées.',
  t='dist', b=266)

c('Quelle part des investissements verts serait peu ou pas rentable pour un financeur privé ?',
  'Environ deux tiers de ceux étudiés, selon Jézabel Couppey-Soubeyran.',
  x='Le rendement social dépasse donc le rendement privé, ce qui justifie l’intervention publique.',
  t='fait', b=273)

c('Qu’est-ce que la finance verte ?',
  'L’ensemble des opérations financières et des initiatives de régulation qui soutiennent des objectifs environnementaux, notamment la transition énergétique.',
  x='L’obligation verte en est l’instrument le plus connu : un titre de dette dont les fonds sont affectés à des projets à bénéfice environnemental.',
  t='def', b=275)

c('Quel montant atteint la première obligation souveraine verte française, et en quelle année ?',
  'Environ 7 milliards d’euros, émis en 2017.',
  x='La France représente 14 % des montants mondiaux d’obligations vertes au premier semestre 2019, Engie étant alors le premier émetteur privé mondial.',
  t='fait', b=277)

# -------------------------------- compartiments du marché des capitaux

c('Quels compartiments composent le marché monétaire ?',
  'Le marché interbancaire, où les banques échangent des liquidités, le marché des titres de court terme et le marché des changes qui lui est rattaché.',
  x='Bons du Trésor, billets de trésorerie et certificats de dépôt en sont les instruments ; les plus liquides s’apparentent à de la quasi-monnaie.',
  t='fait', b=284)

c('Qu’est-ce qu’un produit dérivé ?',
  'Un contrat dont la valeur dépend d’un sous-jacent, par exemple une devise, un taux d’intérêt ou un titre.',
  x='Les investisseurs y recourent notamment pour gérer les risques de change et de taux liés aux titres qu’ils détiennent.',
  t='def', b=294)

c('Qu’est-ce que la liquidité d’un actif ?',
  'La possibilité de le transformer rapidement en monnaie, avec peu de frais et sans baisse importante de son prix.',
  x='Elle se distingue de la maturité, qui désigne la durée jusqu’à l’échéance d’un titre de dette.',
  t='def', b=302)

c('Pourquoi maturité et liquidité mesurent-elles deux choses différentes ?',
  'Une obligation peut financer son émetteur pendant dix ans tout en étant revendue en quelques minutes par son détenteur.',
  x='La première notion concerne l’émetteur, la seconde le porteur du titre : le marché secondaire les rend compatibles.',
  t='dist', b=299)

c('Comment le risque de contrepartie est-il traité sur un marché organisé ?',
  'Une chambre de compensation peut s’interposer entre les parties, exiger des garanties et gérer un défaut.',
  x='Sur un marché de gré à gré, il dépend des garanties et de la solidité des parties, même si certains contrats y sont aussi compensés centralement.',
  t='dist', b=309)

c('Qu’appelle-t-on le décloisonnement des marchés de capitaux ?',
  'L’effacement des barrières entre leurs compartiments, qui facilite la circulation entre titres, devises et instruments.',
  x='Un même placement peut ainsi combiner une obligation, un achat de devises et un dérivé de couverture.',
  t='def', b=320)

c('Une couverture par produit dérivé fait-elle disparaître le risque du système financier ?',
  'Non : elle réduit l’exposition de celui qui l’achète en transférant le risque à sa contrepartie.',
  x='L’acteur qui conserve une exposition non couverte garde, lui, une position de change ouverte.',
  t='mec', b=323)

c('Quelles trois difficultés l’interconnexion des marchés crée-t-elle pour la supervision ?',
  'Localiser les risques, réguler des marchés complexes et transfrontaliers, et suivre le déplacement de l’activité vers d’autres intermédiaires.',
  x='La crise des subprimes illustre la première : un problème sur un segment s’est diffusé bien au-delà des emprunteurs initiaux.',
  t='mec', b=329)

c('Pourquoi la régulation de marchés complexes est-elle difficile à assurer ?',
  'Les produits sont techniques, les opérations transfrontalières, les expositions difficiles à reconstituer, et autorités et firmes se disputent les spécialistes.',
  x='Même un compartiment bien surveillé peut voir l’activité se déplacer vers d’autres intermédiaires.',
  t='mec', b=332)

c('Quel effet ambivalent le décloisonnement produit-il sur la stabilité financière ?',
  'Il élargit l’accès aux capitaux et multiplie les possibilités de couverture, mais accroît l’interdépendance des bilans et peut transformer un choc localisé en instabilité systémique.',
  x='Un marché plus complet est donc aussi un marché plus contagieux.',
  t='mec', b=339)

c('Quelles sept questions permettent de qualifier un mode de financement ?',
  'Épargne contre investissement, origine interne ou externe, fonds propres ou dette, épargne ex ante ou ex post, circuit dominant, titre émis ou revendu, liquidité ou maturité.',
  x='Cette grille évite les confusions de vocabulaire les plus coûteuses, notamment entre désintermédiation et disparition des banques.',
  t='mec', b=341)

# ---------------------------------- introduction : rappels et problématique

c('Quelle double question l’introduction du chapitre pose-t-elle ?',
  'Comment les systèmes financiers orientent-ils les ressources vers ceux qui investissent, et pourquoi certains projets restent-ils difficiles à financer malgré une épargne abondante ?',
  x='Le chapitre répond en distinguant le volume de l’épargne disponible et son orientation effective vers les emplois utiles.',
  t='mec', b=4)

c('Comment les entreprises combinent-elles leurs sources de financement ?',
  'Elles associent ressources internes, crédit bancaire et émission de titres, selon le coût, le partage du risque et le contrôle du capital.',
  x='Les capitaux se dirigent vers les projets jugés assez rentables compte tenu de leur risque et de leur durée.',
  t='mec', b=7)

c('Quel effet ambivalent la globalisation financière produit-elle, dès l’introduction du chapitre ?',
  'Elle élargit les possibilités de financement, mais facilite aussi la transmission des risques entre les marchés.',
  x='Cette ambivalence est le fil conducteur du chapitre : les mêmes mécanismes produisent l’efficacité et l’instabilité.',
  t='mec', b=9)

c('Quelle est la problématique générale du chapitre sur le marché mondial des capitaux ?',
  'Comment est-on passé de systèmes financiers nationaux encadrés par les États à un marché mondial, et pourquoi cette ouverture a-t-elle créé de nouvelles formes d’instabilité ?',
  x='Trois questions en découlent : la constitution de ce marché, l’instabilité qu’engendre son intégration, et les moyens de limiter la propagation des crises.',
  t='mec', b=1)
