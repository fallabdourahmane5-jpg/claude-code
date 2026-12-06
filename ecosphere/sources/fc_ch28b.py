# -*- coding: utf-8 -*-
"""Deuxième année — chapitre 8 (ch. 28), deuxième partie.

De l'encadrement national à l'ouverture, les 3D et les avantages attendus,
acteurs internationaux et finance de l'ombre, déséquilibres extérieurs et
sudden stop, les trois générations de crises, stabilité hégémonique et filet
de sécurité financière mondial.
"""
from fc_base import lot, c

L = lot(28)

# ------------------------------------- de l'encadrement à l'ouverture

c('Pourquoi le contrôle des capitaux était-il nécessaire sous Bretton Woods ?',
  'En changes fixes, il réduit la pression sur la monnaie et laisse à la banque centrale la latitude de fixer ses taux selon la situation intérieure.',
  x='C’est une application du triangle de Mundell : sans lui, une baisse des taux domestiques provoquerait des sorties que la parité obligerait à contrer.',
  t='mec', b=356)

c('Quels enseignements les crises de l’entre-deux-guerres laissent-elles sur les mouvements de capitaux ?',
  'Qu’une sortie rapide peut déstabiliser une monnaie et fragiliser les banques, ce qui justifie une mobilité internationale limitée.',
  x='Le système de 1944 associe donc des changes fixes mais ajustables et des restrictions sur les transactions financières.',
  t='mec', b=352)

c('Quels trois éléments caractérisent l’économie d’endettement selon le cours ?',
  'La prépondérance du financement intermédié, des marchés de capitaux étroits et cloisonnés, et une épargne surtout liquide et à court terme.',
  x='En France autour de 1980, le crédit bancaire représente près de 90 % des besoins de financement dans cet ordre de grandeur historique.',
  t='mec', b=361)

c('Que signifie la formule de De Gaulle sur la politique de la France et la corbeille ?',
  'Que les pouvoirs publics entendent conserver la maîtrise des grandes orientations économiques, la corbeille désignant la Bourse.',
  x='Elle accompagne un dispositif complet : crédit orienté, établissements spécialisés et concurrence bancaire limitée.',
  t='aut', b=375)

c('Quelle différence sépare la banque de dépôt de la banque d’affaires ?',
  'La première gère dépôts, paiements et crédits ; la seconde réalise des opérations sur titres, des participations et du financement de marché.',
  x='La banque universelle, produit du décloisonnement, réunira ces activités au sein d’un même groupe.',
  t='dist', b=378)

c('Pourquoi le flottement des monnaies rend-il possible l’ouverture financière ?',
  'Il lève la contrainte du triangle de Mundell : les pays peuvent libéraliser les mouvements de capitaux tout en gardant une marge de manœuvre sur leurs taux directeurs.',
  x='L’abandon de la fixité du change est donc la condition monétaire de la globalisation financière.',
  t='mec', b=391)

c('En quoi la lutte contre l’inflation favorise-t-elle le recours aux marchés ?',
  'Les autorités encouragent les émissions de titres pour mobiliser l’épargne existante et réduire la dépendance au crédit, dont l’expansion crée de la monnaie.',
  x='Après les chocs pétroliers, la priorité donnée à la désinflation disqualifie le financement administré par le crédit.',
  t='mec', b=397)

c('Quels trois facteurs internationalisent l’épargne et l’investissement dans les années 1970 ?',
  'Le recyclage des pétrodollars, l’apparition de nouveaux épargnants et l’internationalisation des grandes entreprises.',
  x='Ces opérations incitent les États à libéraliser les transactions inscrites au compte financier, au bas de la balance des paiements.',
  t='mec', b=400)

# ------------------------------------------------------------- les 3D

c('Qu’est-ce que la désintermédiation, premier des « 3D » de Bourguinat ?',
  'Le recul relatif du crédit bancaire au profit du financement par émission de titres.',
  x='Henri Bourguinat forge cette typologie en 1987 pour décrire la transformation du financement externe et de l’organisation des marchés.',
  t='def', b=412)

c('Que recouvre la déréglementation dans la typologie des « 3D » ?',
  'La levée de contraintes administratives et la réorganisation de la supervision prudentielle.',
  x='À l’intérieur des pays, les dispositifs de bonification reculent et la supervision se tourne vers des règles limitant les risques des institutions.',
  t='def', b=420)

c('La désintermédiation signifie-t-elle la disparition des banques du financement ?',
  'Non : les intermédiaires participent toujours à l’émission, achètent les titres ou les gèrent pour le compte de leurs clients.',
  x='Les investisseurs institutionnels placent l’épargne collectée, et les banques conseillent les émetteurs et opèrent pour compte propre.',
  t='dist', b=418)

c('Comment évolue la part des pays industrialisés restreignant les transactions financières extérieures ?',
  'D’environ 80 % dans les années 1970 à environ 20 % dans les années 1990, selon le FMI.',
  x='Dans les années 2000, l’ouverture est largement généralisée dans les économies avancées, avec des restrictions qui varient encore.',
  t='fait', b=427)

c('Quels repères illustrent l’essor de la banque universelle ?',
  'La loi bancaire française de 1984 et la levée de barrières majeures aux États-Unis en 1999.',
  x='Un même groupe peut dès lors combiner dépôts, crédit, opérations de marché et gestion d’actifs.',
  t='fait', b=433)

c('Qu’affirme l’efficience informationnelle au sens d’Eugene Fama ?',
  'Que les prix des actifs intègrent l’information disponible, selon l’ensemble d’informations retenu.',
  x='C’est l’un des avantages attendus des marchés : fournir aux investisseurs de quoi départager les projets.',
  t='aut', b=459)

c('Quel est l’intérêt de la diversification pour un épargnant ?',
  'Combiner des actifs imparfaitement corrélés limite l’exposition à une entreprise, un secteur ou un pays particulier.',
  x='Chacun peut ainsi choisir des placements adaptés à son horizon et à son aversion au risque.',
  t='mec', b=465)

c('Quelle part de la dette publique française est détenue par des non-résidents ?',
  'Environ 55 %, contre une moyenne de référence de 30 %, 25 % aux États-Unis et 13 % au Japon.',
  x='Les parts dépendent de l’année et du périmètre retenus ; certains détenteurs étrangers réduisent leurs positions en dette américaine.',
  t='fait', b=472)

c('Quel principe budgétaire le cours rappelle-t-il à propos des obligations souveraines ?',
  'Une dépense pérenne appelle une recette pérenne ; la sécurité d’un titre d’État dépend de la capacité de l’émetteur à honorer ses engagements.',
  x='Les obligations souveraines peuvent servir d’actifs sûrs, sans que cette qualité soit acquise une fois pour toutes.',
  t='mec', b=476)

c('Quelle est la situation financière de la Corée du Sud dans les années 1960 ?',
  'Une épargne domestique inférieure à 10 % du PIB et des emprunts extérieurs annuels de l’ordre de 10 % du PIB.',
  x='Une croissance rapide peut faire diminuer le ratio dette sur PIB, mais l’endettement en devises reste exposé à une dépréciation.',
  t='fait', b=485)

c('Quel raisonnement néoclassique fonde l’allocation internationale attendue du capital ?',
  'Les rendements marginaux décroissants : les capitaux devraient affluer là où le facteur est le plus rare, donc le plus productif.',
  x='Lors de la première mondialisation, l’épargne britannique et française finance effectivement des investissements en Europe centrale.',
  t='mec', b=484)

c('Quelle question Robert Lucas pose-t-il en 1990 ?',
  'Pourquoi les capitaux des pays riches se dirigent-ils vers les pays pauvres moins massivement que ne le prévoit la théorie ?',
  x='Les flux Nord-Nord restent importants et certains émergents excédentaires placent leur épargne dans les pays avancés.',
  t='aut', b=494)

c('Quelles trois explications le cours donne-t-il au paradoxe de Lucas ?',
  'La profondeur et la liquidité des marchés d’accueil, le rendement corrigé du risque, et les complémentarités du capital humain et des externalités positives.',
  x='Infrastructures, compétences et connaissances déjà accumulées peuvent contrebalancer les rendements décroissants du capital physique.',
  t='mec', b=497)

c('Que conclut le cours du paradoxe de Lucas ?',
  'Que la rareté du capital ne suffit pas à attirer les investisseurs : la qualité des institutions, la liquidité des marchés et la productivité atteignable comptent aussi.',
  x='La promesse macroéconomique d’une meilleure allocation mondiale de l’épargne n’est donc pas vérifiée.',
  t='mec', b=501)

# ---------------------------------------- acteurs et finance de l'ombre

c('Quels sont les trois grands types d’investisseurs institutionnels ?',
  'Les fonds de pension, qui gèrent l’épargne-retraite par capitalisation ; les compagnies d’assurance, qui placent leurs primes ; les sociétés de gestion collective.',
  x='Leur essor accompagne la progression du financement direct et la concentration des décisions de placement.',
  t='fait', b=508)

c('Quelle part des actions les investisseurs institutionnels détiennent-ils, selon Dominique Plihon ?',
  'Plus de 50 % en France et aux États-Unis, et un tiers environ des sociétés du CAC 40 ont un actionnariat étranger majoritaire.',
  x='Les capitalismes contemporains (2025) cite TotalEnergies et BNP Paribas, ainsi que les opérations concernant Lafarge et Alcatel-Lucent.',
  t='fait', b=512)

c('Comment Plihon oppose-t-il le capitalisme fordiste au capitalisme financier ?',
  'Le premier repose sur un compromis salarial et un financement bancaire administré, le second sur le poids des actionnaires et des marchés libéralisés et mondialisés.',
  x='La comparaison porte sur quatre dimensions : rapport capital-travail, place de l’État, système financier et insertion internationale.',
  t='dist', b=515)

c('Quels trois principes de gouvernance caractérisent le capitalisme actionnarial ?',
  'La transparence, qui renforce l’information des apporteurs de capitaux, la menace des OPA, et la rémunération indexée sur le cours.',
  x='La limite principale est le court-termisme, que Plihon discute à partir des affaires Enron, WorldCom, Vivendi Universal et France Télécom.',
  t='mec', b=519)

c('Comment le partage de la valeur ajoutée a-t-il été compensé aux États-Unis et en France ?',
  'Par le développement du crédit aux ménages outre-Atlantique, et par le rôle des revenus de transfert dans l’Hexagone.',
  x='L’endettement immobilier de ménages fragiles contribue ensuite à la crise des subprimes et à celle de 2008.',
  t='dist', b=538)

c('Pourquoi les banques recherchent-elles une taille critique ?',
  'Pour s’implanter dans plusieurs pays, proposer davantage de produits, répartir les risques entre activités et financer de grandes opérations internationales.',
  x='La concentration augmente en revanche les conséquences possibles d’une défaillance.',
  t='mec', b=543)

c('Qu’est-ce qu’un établissement « too big to fail » ?',
  'Un établissement dont la défaillance menacerait le système financier en raison de sa taille, de ses interconnexions ou de la difficulté à remplacer ses services.',
  x='La crise de la dette mexicaine de 1982, sous la présidence Volcker à la Fed, en fournit une illustration historique.',
  t='def', b=547)
c('Qu’est-ce qu’un fonds souverain ?',
  'Un véhicule d’investissement détenu ou contrôlé par un État, alimenté par des rentes de matières premières, des excédents durables ou des réserves accumulées.',
  x='Sa logique peut être patrimoniale, comme pour le fonds norvégien, ou stratégique, comme pour les investissements chinois ciblés.',
  t='def', b=556)

c('Quels ordres de grandeur caractérisent les fonds souverains aujourd’hui ?',
  'Environ 179 véhicules et plus de 16 000 milliards de dollars d’actifs, après une multiplication par sept de leur nombre en une vingtaine d’années.',
  x='Parmi les 2 000 plus grandes entreprises mondiales, la part de celles à participation publique dominante serait passée de 10 % à 20 % environ.',
  t='fait', b=559)

c('Pourquoi les fonds souverains investissent-ils dans l’intelligence artificielle ?',
  'Parce qu’il s’agit d’une innovation à usage général, susceptible de transformer de nombreux processus productifs.',
  x='Les capitaux liés au Qatar dans Anthropic et aux Émirats arabes unis dans OpenAI illustrent cet intérêt.',
  t='mec', b=566)

c('Qu’est-ce qu’un hedge fund ?',
  'Un fonds d’investissement destiné principalement aux investisseurs institutionnels et aux clients fortunés, aux stratégies peu contraintes.',
  x='Le cours recense environ 30 000 de ces fonds fin 2022, dont plus de 65 % aux États-Unis, et plus de 5 000 milliards de dollars d’actifs fin 2024.',
  t='def', b=569)

c('Qu’est-ce que la vente à découvert ?',
  'Une position qui peut dégager un gain si le prix baisse et une perte s’il monte.',
  x='Avec les dérivés et l’effet de levier, elle fait partie des instruments mobilisés par les fonds les plus exposés au risque.',
  t='def', b=570)

c('Qu’est-ce que l’intermédiation financière non bancaire ?',
  'L’ensemble des activités de collecte, de placement et d’octroi de financements exercées par des acteurs extérieurs au système bancaire traditionnel.',
  x='La notion est associée à l’ancienne appellation shadow banking, jugée trop péjorative.',
  t='def', b=578)

c('Quel poids l’intermédiation non bancaire représente-t-elle en 2024 ?',
  '256 800 milliards de dollars sur 503 700 milliards d’actifs financiers, soit environ 51 % du total au sens large.',
  x='Les « autres intermédiaires financiers » comptent pour 169 400 milliards ; le périmètre large inclut assureurs et fonds de pension.',
  t='fait', b=584)

c('Que sont les organismes de titrisation ?',
  'Des structures qui regroupent des créances et émettent des titres adossés à ces créances.',
  x='Ils appartiennent à l’intermédiation non bancaire, aux côtés des fonds monétaires, obligataires, d’actions et des fonds cotés.',
  t='def', b=583)

c('Quels mécanismes amplifient les risques portés par les intermédiaires non bancaires ?',
  'La transformation de maturité, la transformation de liquidité et l’effet de levier.',
  x='Ces trois mécanismes ont aggravé la crise de 2008 ; or les règles de Bâle visent les banques, pas ces acteurs.',
  t='mec', b=593)

c('Pourquoi une perte survenue hors du système bancaire peut-elle devenir systémique ?',
  'Parce que les banques prêtent à ces véhicules, détiennent leurs titres ou leur vendent des dérivés, et se trouvent donc exposées.',
  x='Le cours cite un ordre de grandeur indicatif d’environ 20 % pour les expositions bancaires considérées.',
  t='mec', b=595)

c('Quels trois stades de la finance internationale Bourguinat distingue-t-il ?',
  'L’économie internationale d’endettement, l’économie internationale de marchés financiers, et l’économie internationale de spéculation.',
  x='Pétrodollars et crise mexicaine de 1982, puis essor du capitalisme actionnarial, puis levier, dérivés et retournements de portefeuille.',
  t='aut', b=603)

c('Que montre Pierre-Noël Giraud dans Le Commerce des promesses ?',
  'Que la valeur d’un actif financier dépend des revenus futurs attendus, de sorte qu’un changement d’anticipations la modifie rapidement.',
  x='Le crédit amplifie cette variation lorsqu’il finance des positions supérieures aux fonds propres disponibles.',
  t='aut', b=605)

c('Comment les flux financiers internationaux évoluent-ils après 2008 ?',
  'Les IDE, plus longs, résistent relativement mieux que certains flux de portefeuille de court terme.',
  x='À partir de 2018, les investissements de portefeuille remontent, dans un contexte de retour des déséquilibres extérieurs mondiaux.',
  t='fait', b=609)

# -------------------------------------- déséquilibres et sudden stop

c('Quels deux prix doivent assurer l’ajustement dans l’approche libérale ?',
  'Le taux de change, dont la dépréciation peut redresser le compte courant, et le taux d’intérêt, qui agit sur l’attractivité des placements et le coût de l’emprunt.',
  x='Mais l’effet du premier dépend de la réaction des volumes échangés, celui du second de la confiance des investisseurs.',
  t='mec', b=620)

c('Comment se décompose l’identité du solde courant en soldes sectoriels ?',
  'X − M = (S − I) + (T − G) : la capacité de la nation est la somme de celle des agents privés et de celle des administrations publiques.',
  x='Pour le compte courant complet, il faut ajouter au solde des biens et services les revenus primaires et secondaires nets.',
  t='form', b=638)

c('Un déficit public entraîne-t-il nécessairement un déficit courant ?',
  'Non : il peut coexister avec un excédent extérieur si la capacité de financement des agents privés dépasse le besoin des administrations.',
  x='La Chine, l’Allemagne ou le Danemark se trouvent dans cette configuration selon les périodes.',
  t='dist', b=641)

c('Pourquoi la coexistence de déficits et d’excédents courants est-elle inévitable ?',
  'Parce qu’à l’échelle mondiale, les excédents ont pour contrepartie les déficits, sous réserve des écarts statistiques.',
  x='Pour juger un déséquilibre, il faut donc examiner son origine et ses conséquences, non son seul signe.',
  t='mec', b=646)

c('Quelles quatre origines un déficit courant peut-il avoir ?',
  'Une faible compétitivité, une dépendance aux importations, des revenus du capital versés à l’étranger, ou un investissement dynamique excédant l’épargne.',
  x='La dernière origine peut être favorable : la soutenabilité dépend alors des revenus futurs et des conditions d’emprunt.',
  t='mec', b=650)

c('Comment distinguer compétitivité-prix et compétitivité hors prix ?',
  'La première renvoie au niveau des prix relatifs, la seconde à la qualité, à la gamme, à l’innovation et à l’adaptation de l’offre.',
  x='Une insuffisance d’exportations peut tenir à l’une comme à l’autre, avec des remèdes très différents.',
  t='dist', b=652)

c('Pourquoi la théorie du cycle de vie ne suffit-elle pas à prédire un solde courant ?',
  'Parce que le Japon, l’Allemagne et la Corée du Sud restent excédentaires malgré le vieillissement, le cas coréen atteignant environ 6 % du PIB.',
  x='Système de retraite, épargne de précaution et niveau d’investissement pèsent autant que la structure démographique.',
  t='dist', b=681)

c('Quand un excédent courant est-il favorable, et quand devient-il préoccupant ?',
  'Favorable s’il reflète la compétitivité des entreprises et permet d’accumuler des actifs à l’étranger ; préoccupant s’il révèle une demande intérieure ou un investissement insuffisants.',
  x='L’Allemagne illustre le débat sur le frein à l’endettement et le financement de l’investissement public.',
  t='dist', b=695)

c('Comment le FMI évalue-t-il le caractère excessif d’un déséquilibre extérieur ?',
  'Il compare le solde courant corrigé des effets conjoncturels à une norme estimée à partir des fondamentaux de l’économie.',
  x='Démographie, niveau de développement et caractéristiques de l’épargne et de l’investissement entrent dans cette estimation, avec les politiques jugées souhaitables.',
  t='mec', b=701)

c('Comment le rapport du FMI sur le secteur extérieur classe-t-il les grandes économies ?',
  'La France et la zone euro sont globalement conformes ; l’Allemagne, la Chine, Singapour, la Corée et le Japon plus forts que leurs fondamentaux ; les États-Unis, le Royaume-Uni et le Canada plus faibles.',
  x='Les écarts excessifs se creusent de nouveau en 2025, principalement sous l’effet américain et chinois.',
  t='fait', b=703)

c('Qu’est-ce que la position extérieure nette d’un pays ?',
  'La valeur des avoirs de ses résidents à l’étranger diminuée de leurs engagements envers les non-résidents, mesurée à une date donnée.',
  x='C’est un stock, là où la balance des paiements mesure des flux sur une période.',
  t='def', b=708)

c('Pourquoi la position extérieure nette ne se réduit-elle pas au cumul des soldes courants ?',
  'Parce qu’elle varie aussi sous l’effet de la valorisation : une hausse du prix des titres ou un mouvement de change modifie la valeur des actifs déjà détenus.',
  x='La position française s’établit à environ −27 % du PIB en 2024, puis −30 % en 2025.',
  t='mec', b=711)

c('Jusqu’à quel niveau la position extérieure nette américaine s’est-elle dégradée ?',
  'Jusqu’à un ordre de grandeur voisin de −90 % du PIB, malgré le privilège financier lié au dollar.',
  x='Une moindre demande officielle de titres et des primes de risque plus élevées pourraient renchérir ce financement.',
  t='fait', b=722)

c('Comment un sudden stop se déroule-t-il selon le régime de change du pays touché ?',
  'En changes fixes, la banque centrale vend des réserves puis dévalue si la défense devient trop coûteuse ; en changes flottants, la dépréciation alourdit les dettes en devises.',
  x='Dans les deux cas l’effet est récessif : la chute des entrées de capitaux se double souvent d’une fuite des fonds déjà placés.',
  t='mec', b=727)

c('Qu’est-ce qu’une dévaluation interne ?',
  'La recherche d’une baisse des prix et des coûts intérieurs pour restaurer la compétitivité, lorsque le taux de change est maintenu.',
  x='C’est la version contemporaine de l’ajustement déflationniste de l’étalon-or, avec le même coût en activité et en emploi.',
  t='def', b=731)

c('Quelle part des prêts internationaux est libellée en dollars ?',
  'Un ordre de grandeur d’environ 60 %, selon le périmètre retenu.',
  x='Le risque est maximal quand les débiteurs gagnent leurs revenus en monnaie nationale et doivent rembourser dans cette devise.',
  t='fait', b=736)
c('Qu’est-ce qui change dans le financement des nouveaux déséquilibres mondiaux ?',
  'Le poids croissant des flux privés et des intermédiaires financiers non bancaires, au détriment des banques centrales et des investisseurs de long terme.',
  x='Dans les émergents, ces intermédiaires réalisent environ 80 % des entrées de capitaux de portefeuille dans le périmètre considéré.',
  t='mec', b=746)

c('Quelle part des actions américaines les non-résidents détiennent-ils ?',
  'Environ 20 %, dans un contexte de redressement récent de leurs achats nets.',
  x='Les prix de ces titres réagissent fortement aux anticipations de bénéfices et au risque, ce qui rend les flux plus volatils.',
  t='fait', b=749)

c('Quelles origines les déséquilibres des trois grandes zones ont-ils aujourd’hui ?',
  'Épargne privée insuffisante et déficit public aux États-Unis, épargne disponible mais investissement insuffisant en Europe, épargne très élevée et consommation contenue en Chine.',
  x='Le rapport Draghi de septembre 2024 chiffre l’effort européen supplémentaire jusqu’à 800 milliards d’euros par an.',
  t='mec', b=754)

c('Qu’appelle-t-on l’involution en Chine ?',
  'La situation où, faute de débouchés suffisants, les entreprises augmentent leur production ou baissent leurs prix pour défendre leurs parts, ce qui entretient les surcapacités.',
  x='À l’échelle du secteur, ces stratégies compriment les marges et nourrissent les pressions déflationnistes.',
  t='def', b=758)

c('Quelle confusion de périmètre le cours signale-t-il sur les taux d’épargne ?',
  'Les 45 % chinois portent sur l’épargne nationale, les 17 % français sur l’épargne des ménages rapportée à leur revenu disponible.',
  x='Comparer directement ces deux indicateurs conduirait à une erreur de lecture.',
  t='dist', b=755)

c('Quel enchaînement relie les capitaux américains à la crise bancaire européenne de la fin des années 1920 ?',
  'Les capitaux affluent vers l’Europe, puis le resserrement de la Fed à partir de 1928 les rappelle, fragilisant les économies qui en dépendaient.',
  x='L’Allemagne et l’Autriche sont les plus touchées par ce reflux.',
  t='mec', b=765)

c('Comment les accords du Plaza contribuent-ils à la bulle japonaise ?',
  'L’appréciation du yen qu’ils organisent inquiète un pays dont la croissance repose sur les exportations, et la baisse des taux destinée à soutenir l’activité nourrit le crédit.',
  x='Les bulles immobilière et boursière qui en résultent éclatent au début des années 1990.',
  t='mec', b=768)

c('Quelles pistes de rééquilibrage le cours propose-t-il pour les trois grandes zones ?',
  'Réduire progressivement le déficit public aux États-Unis, relancer l’investissement innovant en Europe, et renforcer la protection sociale en Chine pour soutenir la consommation.',
  x='Côté américain figurent un impôt fédéral sur la consommation et une fiscalité du revenu plus progressive ; côté chinois, la réorientation de l’investissement vers les services.',
  t='mec', b=771)

c('Pourquoi la coordination est-elle d’autant plus nécessaire que le système dépend d’un actif de référence ?',
  'Parce que si la sécurité de cet actif est contestée, les protections dont disposent les investisseurs en période de crise s’affaiblissent.',
  x='La fuite vers la qualité, mécanisme habituel des épisodes de tension, suppose un actif refuge incontesté.',
  t='mec', b=779)

c('Quelles trois questions permettent d’analyser un solde courant ?',
  'D’où vient-il, que financent les capitaux, et la situation est-elle soutenable ?',
  x='La troisième dépend de la devise et de la maturité de la dette, de la stabilité des créanciers et des revenus futurs attendus.',
  t='mec', b=790)

# ---------------------------------------- les trois générations de crises

c('Qu’est-ce qu’une crise financière ?',
  'La rupture brutale du fonctionnement d’un ou de plusieurs segments du système financier, pouvant perturber les paiements, la valorisation des actifs ou l’accès au financement.',
  x='Krach, crise bancaire, crise inflationniste, crise de change et crise de dette souveraine en sont les formes recensées.',
  t='def', b=796)

c('Quel avertissement Reinhart et Rogoff formulent-ils en 2009 ?',
  'Que l’idée selon laquelle « cette fois, c’est différent » conduit à sous-estimer des fragilités déjà observées dans le passé.',
  x='Montée du levier, du crédit ou de l’endettement extérieur signalent la vulnérabilité, même si la date du retournement reste incertaine.',
  t='aut', b=798)

c('Quels seuils statistiques le cours retient-il pour un krach boursier et une crise de change ?',
  'Une baisse de l’ordre de 20 % des cours pour le premier, une dépréciation annuelle supérieure à 15 % pour la seconde.',
  x='Une crise bancaire relève de la liquidité si les retraits ne peuvent être honorés, de la solvabilité si les pertes absorbent les fonds propres.',
  t='fait', b=799)

c('Quelles deux situations justifient particulièrement le recours à l’emprunt public ?',
  'Un choc exceptionnel, qui creuse un déficit temporaire par effet de ciseaux, et une dépense dont les bénéfices s’étendent aux générations futures.',
  x='Un déficit permanent destiné à financer des dépenses courantes sans recettes durables pose en revanche une question de soutenabilité.',
  t='dist', b=805)

c('Pourquoi la résidence des créanciers et la devise de la dette sont-elles deux questions distinctes ?',
  'Un État peut emprunter auprès d’un non-résident dans sa propre monnaie : la dette grecque détenue à l’étranger était libellée en euros.',
  x='Le danger apparaît quand il emprunte en devise étrangère, car une baisse de sa monnaie renchérit alors le remboursement.',
  t='dist', b=810)

c('Quel est le dernier échelon de la catégorie investment grade, et que se passe-t-il en dessous ?',
  'BBB− ; à partir de BB+ et au-dessous, le titre relève de la catégorie spéculative.',
  x='Certains investisseurs institutionnels ne pouvant détenir que la première catégorie, le franchissement renchérit le refinancement.',
  t='fait', b=816)

c('Qu’est-ce qu’un défaut souverain ?',
  'Le manquement d’un État aux conditions de paiement prévues envers ses créanciers.',
  x='La restructuration peut prendre plusieurs formes, dont la réduction des intérêts, le rééchelonnement ou une décote sur le principal.',
  t='def', b=821)

c('Combien d’épisodes de défaut souverain le XXe siècle compte-t-il, et pour quelle perte moyenne ?',
  'Environ 250 épisodes, avec une perte moyenne de l’ordre de 40 % pour les créanciers sur ceux considérés.',
  x='La restructuration grecque de 2012 compte parmi les plus importantes par les montants concernés.',
  t='fait', b=826)

c('À quoi renvoie l’expression « Consensus de Washington » ?',
  'À un ensemble de recommandations élaborées par John Williamson en 1989 à propos de l’Amérique latine, et par extension à l’orientation des programmes d’ajustement de cette période.',
  x='Certains de ces programmes ont aussi promu une ouverture financière étendue et une plus grande flexibilité du change.',
  t='aut', b=832)

c('Dans quelles conditions l’effet boule de neige fait-il croître le ratio d’endettement ?',
  'À solde primaire nul, lorsque le taux d’intérêt effectif sur la dette dépasse durablement la croissance du PIB.',
  x='Il faut comparer des grandeurs homogènes : taux nominal et croissance nominale, ou taux réel et croissance réelle.',
  t='form', b=845)

c('Quel est le point de départ des crises de change de première génération ?',
  'Une parité fixe devenue incompatible avec la politique économique ou les déséquilibres du pays, selon le modèle de Paul Krugman (1979).',
  x='La question décisive est alors de savoir si fondamentaux et réserves permettent encore de défendre cette parité.',
  t='aut', b=850)

c('De combien la formation brute de capital recule-t-elle au Mexique en 1995 ?',
  'De 30,9 %, selon la Banque du Mexique, la monnaie ayant perdu de l’ordre de 60 % de sa valeur.',
  x='À court terme, la dévaluation renchérit les importations avant que les volumes exportés ne s’ajustent, et la hausse des prix érode le gain de compétitivité.',
  t='fait', b=857)

c('Qu’est-ce qu’un currency board ?',
  'Un régime dans lequel la monnaie nationale est convertible à parité fixe et où l’émission de monnaie centrale est étroitement liée aux réserves en devise.',
  x='C’est le régime argentin jusqu’en 2001-2002 : son abandon s’accompagne d’une dévaluation de 30 à 40 %, puis d’une dépréciation continue.',
  t='def', b=860)

c('Quelle est l’ampleur sociale de la crise argentine de 2001-2002 ?',
  'La pauvreté touche environ la moitié de la population au plus fort de la crise.',
  x='Crise bancaire, chute de l’activité et paupérisation se renforcent mutuellement.',
  t='fait', b=862)

c('Quel est le point de départ des crises de deuxième génération selon Maurice Obstfeld ?',
  'L’anticipation par les marchés que les autorités préféreront abandonner la parité plutôt que maintenir des taux élevés.',
  x='L’anticipation accroît le coût de la défense et peut conduire les autorités à la décision même que les investisseurs redoutaient.',
  t='aut', b=865)

c('Pourquoi la livre sterling quitte-t-elle le mécanisme de change européen en septembre 1992 ?',
  'Les taux allemands sont élevés après la réunification alors que l’activité britannique est faible : les spéculateurs anticipent que Londres privilégiera son économie.',
  x='George Soros figure parmi ceux qui prennent position contre la monnaie britannique.',
  t='mec', b=875)

c('Quel est le point de départ des crises de troisième génération selon Krugman (1998) ?',
  'L’accumulation par les banques et les entreprises de dettes à court terme en devises, pour financer des actifs au rendement incertain, notamment immobiliers.',
  x='La fragilité des bilans déclenche le reflux, et la baisse de la monnaie amplifie ensuite les pertes.',
  t='aut', b=879)

c('Par quels trois canaux la crise asiatique se propage-t-elle dans la région ?',
  'Un canal commercial par la compétitivité-prix, un canal de confiance par la réévaluation du risque régional, et un canal financier par les bilans des groupes exposés.',
  x='La contagion atteint ainsi des économies différentes, comme la Corée du Sud, par le seul effet de la réévaluation du risque.',
  t='mec', b=886)

c('Que reprochent Krugman et Stiglitz aux réponses apportées à la crise asiatique ?',
  'Des ajustements trop centrés sur l’austérité, alors que l’urgence venait des banques et du manque de liquidités.',
  x='Pourquoi les crises reviennent développe cette critique ; la Chine et l’Inde, aux marchés moins ouverts, sont moins exposées à la contagion.',
  t='aut', b=888)

c('Qu’est-ce que la procyclicité d’un comportement financier ?',
  'Le fait qu’il accentue les phases du cycle économique, au lieu de les atténuer comme le ferait une politique contracyclique.',
  x='L’accélérateur financier en est le mécanisme : les prêteurs desserrent les conditions en expansion et les durcissent au retournement.',
  t='def', b=904)

c('Quel est le coût durable d’un défaut souverain, selon l’étude de 2022 sur 131 épisodes ?',
  'Une croissance inférieure de 3,6 points la première année, de 2,4 points la deuxième, et une production par habitant encore inférieure d’environ 17 % dix ans après.',
  x='C’est l’idée de « décennie perdue » : l’écart à la trajectoire sans défaut ne se referme pas.',
  t='fait', b=907)

c('Comment l’usage des fonds emprunté détermine-t-il la soutenabilité d’une dette ?',
  'L’investissement productif crée les revenus du remboursement, le surinvestissement engendre des surcapacités, et la consommation à crédit reporte la contrainte sans accroître les revenus.',
  x='L’emprunt peut aussi amortir un choc exceptionnel ou répartir le coût d’une dépense entre générations bénéficiaires.',
  t='mec', b=910)

c('Que souligne Atif Mian sur les deux versants de l’endettement ?',
  'La capacité d’emprunt des ménages et des États a pour contrepartie l’abondance de l’épargne des plus riches et de certains pays excédentaires.',
  x='Dans « Briser le supercycle de la dette » (mars 2024), il montre qu’une part importante de cette épargne a financé la consommation à crédit.',
  t='aut', b=915)

c('Quelle part des recettes publiques sri-lankaises les intérêts de la dette absorbent-ils en 2022 ?',
  'Plus de 70 %, selon la Banque mondiale.',
  x='L’épuisement des réserves et le poids des échéances conduisent en avril 2022 à suspendre les paiements sur une partie de la dette extérieure.',
  t='fait', b=937)

c('Quel parcours la dette ghanéenne suit-elle jusqu’à la suspension de 2022 ?',
  'Après une expansion où la croissance dépasse 10 % en 2010 et 2011, la hausse du coût du financement et la dépréciation du cedi rendent le service insoutenable.',
  x='Le FMI approuve en mai 2023 un programme de trois ans, le dix-septième soutenu depuis l’indépendance du pays.',
  t='fait', b=938)

c('Quelle part des pays à faible revenu le FMI juge-t-il surendettés ou à risque élevé en avril 2022 ?',
  'Environ 60 % des 73 pays de son échantillon, contre moins de 30 % en 2015.',
  x='On recense par ailleurs environ neuf pays en défaut entre début 2020 et début 2023, contre environ treize entre 2000 et 2019.',
  t='fait', b=941)

c('Comment se calcule le service de la dette d’un État ?',
  'En additionnant les intérêts versés et le principal à rembourser sur la période.',
  x='Trois facteurs déterminent la pression sur le budget : le niveau des recettes, le taux de refinancement et la devise de la dette.',
  t='form', b=944)

c('Quels ordres de grandeur caractérisent la dette de l’Afrique subsaharienne en 2025 ?',
  'Une dette publique d’environ 63 % du PIB pour un service d’un ordre de grandeur de 70 milliards de dollars.',
  x='Ce service absorbe environ 20 % des dépenses publiques dans près de la moitié des pays, et les intérêts dépassent la santé ou l’éducation dans quatre pays sur cinq.',
  t='fait', b=950)

# -------------------------------- hégémonie et filet de sécurité mondial

c('Pourquoi la stabilité internationale est-elle un bien public mondial chez Kindleberger ?',
  'Parce qu’elle profite à l’ensemble des économies alors que sa fourniture a un coût, qu’une puissance dominante peut accepter de supporter.',
  x='Le monde en dépression, 1929-1939 (1973) montre qu’elle y a intérêt, bénéficiant elle-même d’un système international stable.',
  t='aut', b=960)

c('Quelles sont les cinq fonctions de l’hégémon selon Kindleberger ?',
  'Maintenir un marché ouvert, fournir des prêts longs contracycliques, veiller à la stabilité des changes, favoriser la coordination macroéconomique et prêter en dernier ressort.',
  x='Les quatre premières s’exercent en temps normal, la cinquième lorsque les financements se raréfient.',
  t='mec', b=962)

c('Pourquoi le Royaume-Uni ne peut-il plus jouer ce rôle dans l’entre-deux-guerres ?',
  'La faiblesse relative de ses réserves métalliques l’empêche de fournir des liquidités au reste du monde tout en défendant sa monnaie.',
  x='Après 1945, les États-Unis assument davantage cette fonction dans le cadre de Bretton Woods.',
  t='mec', b=970)

c('Quels deux services distincts la position américaine permet-elle de fournir ?',
  'L’émission d’actifs refuges par le Trésor, et la mise à disposition de dollars aux autres banques centrales par la Fed.',
  x='Le premier relève de l’assureur en dernier ressort, le second du prêteur en dernier ressort.',
  t='dist', b=972)

c('Comment la fuite vers la qualité profite-t-elle simultanément aux États-Unis et à leurs partenaires ?',
  'La forte demande de titres facilite leur emprunt, tandis que les réserves liquides permettent aux autres pays de mobiliser des ressources quand leurs banques manquent de financement.',
  x='L’appréciation du dollar qui accompagne ce mouvement peut toutefois pénaliser les exportateurs américains.',
  t='mec', b=978)

c('Quels deux risques une crise d’hégémonie ferait-elle peser sur cette protection ?',
  'Une dévalorisation des titres du Trésor, qui atteindrait les réserves constituées avec eux, et un accès plus sélectif aux lignes de swap.',
  x='Si cet accès dépendait davantage des alliances politiques, certains pays manqueraient de dollars au moment où le financement privé se retire.',
  t='mec', b=991)

c('Quels trois problèmes de financement extérieur appellent trois réponses distinctes ?',
  'Un manque temporaire de devises, une dette insoutenable, et une fragilité persistante.',
  x='Mobiliser des liquidités, négocier un traitement de la dette, ou modifier la structure du financement et les politiques en cause.',
  t='dist', b=998)

c('De quoi dépendent les besoins de réserves de change d’un pays ?',
  'De son exposition à un retrait brutal des capitaux : des engagements en devises élevés et proches de leur échéance augmentent les besoins de protection.',
  x='En 2014, les réserves estimées optimales dépassent les réserves observées dans la plupart des pays représentés, l’écart étant marqué en Ukraine.',
  t='mec', b=1002)

c('Quels sont les quatre niveaux du filet de sécurité financière mondial ?',
  'National par les réserves de change, bilatéral par les prêts entre États et les swaps, régional par les accords de financement, et multilatéral par le FMI.',
  x='Initiative de Chiang Mai, Fonds monétaire arabe et Mécanisme européen de stabilité illustrent le troisième niveau.',
  t='mec', b=1006)

c('À combien s’élèvent les liquidités d’urgence liées aux swaps chinois entre 2000 et 2021 ?',
  'Plus de 170 milliards de dollars selon Horn et al. (2023), auxquels s’ajoutent environ 70 milliards de prêts de sauvetage.',
  x='Les créances publiques chinoises sur les émergents atteignent environ 350 milliards de dollars vers 2017.',
  t='fait', b=1014)

c('Qu’est-ce que le Club de Paris ?',
  'Un groupe de créanciers publics bilatéraux qui coordonnent le traitement des dettes des États emprunteurs.',
  x='Les créances publiques chinoises sur les économies émergentes dépassent celles de ses membres à partir du milieu des années 2010.',
  t='def', b=1016)

c('Quel montant d’engagements de prêts chinois envers l’Afrique recense-t-on entre 2000 et 2024 ?',
  'Environ 181 milliards de dollars, selon le Global Development Policy Center de l’université de Boston.',
  x='Une partie soutient des infrastructures de transport, d’énergie ou d’extraction, qui renforcent aussi les chaînes d’approvisionnement chinoises.',
  t='fait', b=1019)

c('Pourquoi un nouveau prêt de sauvetage ne restaure-t-il pas la solvabilité d’un État surendetté ?',
  'Parce qu’il répond à une échéance immédiate, alors que la solvabilité dépend du coût du nouveau financement et du traitement de la dette existante.',
  x='Certains pays recherchent des financements aux conditions macroéconomiques moins explicites, mais ces prêts ont leurs propres clauses et peuvent être coûteux.',
  t='mec', b=1030)

c('Quelles réformes le FMI peut-il demander dans un programme de stabilisation ?',
  'Élargir la base fiscale et améliorer le recouvrement, renforcer la supervision bancaire et la transparence des comptes, modifier les règles de certains secteurs, et prévoir un filet social.',
  x='Le rythme de l’ajustement et la protection des ménages déterminent largement les effets du programme.',
  t='mec', b=1038)

c('Quelle particularité présente l’accord entre le FMI et le Salvador en 2025 ?',
  'L’acceptation du bitcoin devient volontaire, les impôts restent payables en dollars et l’exposition du secteur public à ce cryptoactif est encadrée.',
  x='L’accord porte sur environ 1,4 milliard de dollars.',
  t='fait', b=1045)

c('Pourquoi l’ajustement demandé par un programme peut-il être contre-productif ?',
  'En pleine récession, une hausse rapide des impôts ou une baisse des dépenses comprime la demande et aggrave la contraction.',
  x='C’est la critique adressée aux réponses apportées à la crise asiatique de 1997-1998.',
  t='mec', b=1047)
c('Comment se répartit l’allocation de DTS de 2021 entre le G7 et l’Afrique ?',
  'Environ 282 milliards de dollars pour le premier, contre environ 33 milliards pour l’ensemble du continent africain.',
  x='L’allocation étant proportionnelle aux quotes-parts, elle ne suit pas les besoins : d’où le mécanisme de recyclage.',
  t='fait', b=1052)

c('Qu’est-ce que la « peur du flottement » telle que la définit le cours ?',
  'La réticence à laisser varier librement la monnaie, une appréciation pénalisant les exportateurs et une dépréciation alourdissant les dettes en devises.',
  x='En changes fixes comme flottants, entrées massives et sorties brutales incitent toutes deux les autorités à intervenir.',
  t='def', b=1059)

c('Que soutient Hélène Rey en passant « du trilemme au dilemme » ?',
  'Que la liberté des mouvements de capitaux prive largement les pays d’autonomie monétaire, même en changes flottants : le choix réel se réduit à deux termes.',
  x='Lorsque la fragilité vient de dettes courtes en devises, agir sur les entrées peut limiter le risque avant le retrait des créanciers.',
  t='aut', b=1063)

c('Quels outils préventifs ciblent les flux de capitaux les plus volatils ?',
  'La réserve obligatoire non rémunérée, la taxation de certains flux entrants, et les outils macroprudentiels plafonnant les dettes en devises.',
  x='Le Chili et la Colombie ont pratiqué le premier instrument, le Brésil le second notamment à partir de 2009.',
  t='mec', b=1065)

c('Que soutient Gita Gopinath en 2019 sur les contrôles de capitaux ?',
  'Que des contrôles ciblés peuvent servir d’instrument prudentiel lorsque des financements étrangers trop faciles encouragent l’accumulation de dette.',
  x='La logique est temporelle : encadrer les entrées réduit le montant à refinancer si les prêteurs se retirent.',
  t='aut', b=1066)

c('Quelle différence entre encadrer les entrées de capitaux et freiner les sorties ?',
  'La première action réduit en amont l’accumulation de dettes courtes et en devises ; la seconde ne fait que gagner du temps sur une dette déjà contractée.',
  x='L’encadrement préventif agit donc sur la vulnérabilité qui s’accumule pendant la phase d’expansion.',
  t='dist', b=1068)

c('Quels avantages l’emprunt public en monnaie nationale procure-t-il ?',
  'Une dépréciation n’augmente pas mécaniquement le montant dû, les paiements dépendent moins des réserves de devises, et un marché obligataire intérieur se développe.',
  x='Sa contribution à la stabilité dépend néanmoins de la profondeur de ce marché, du coût des emprunts et de l’exposition des banques à l’État.',
  t='mec', b=1074)

c('Comment la dette intérieure évolue-t-elle dans le financement des États entre 2000 et 2024 ?',
  'Elle prend davantage de place, ce qui réduit l’exposition directe au risque de change.',
  x='Le coût des emprunts, leur maturité et la concentration des titres chez certains créanciers restent cependant déterminants.',
  t='fait', b=1082)

c('Que retenir de l’enchaînement qui va de la crise de change à sa prévention ?',
  'Trois générations de crises, une dette en devises qui relie la chute de la monnaie aux crises bancaires et souveraines, un filet de liquidités, et une prévention par la qualité des investissements.',
  x='La maîtrise des engagements courts en devises et le développement de financements domestiques soutenables en sont les deux leviers principaux.',
  t='mec', b=1089)
