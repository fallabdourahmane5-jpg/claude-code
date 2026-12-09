# -*- coding: utf-8 -*-
"""Monnaie internationale : comment un privilège devient une responsabilité.

Sources : 2ᵉ année, chapitre 7 (introduction, livre sterling, Bretton Woods,
privilège exorbitant, dilemme de Triffin, SMI actuel et scénarios), chapitre 8
(stabilité hégémonique, actifs sûrs, crises de dette en devises), chapitre 1
(position extérieure nette, déséquilibres mondiaux), chapitre 4 (gouvernance).
"""

from vz_base import nd, ln, v

N = [
    nd('monnaie', 'La monnaie internationale', 'coeur',
       'Une monnaie acceptée au-delà de son pays d’émission pour payer, libeller, conserver de '
       'la valeur et intervenir sur les changes. Le statut se gagne, il ne se décrète pas.',
       grp=0,
       defi='Une monnaie internationale remplit les trois fonctions traditionnelles de la '
            'monnaie à l’échelle mondiale : intermédiaire des échanges, unité de compte et '
            'réserve de valeur. Krugman distingue pour chacune un usage privé et un usage '
            'public : la même devise sert à facturer une livraison de pétrole et à constituer '
            'des réserves officielles, à régler une transaction et à ancrer une parité. Plus une '
            'monnaie remplit ces fonctions, plus sa position se renforce — et plus l’économie '
            'qui l’émet occupe une place particulière dans le système.',
       mec=[('Les trois fonctions, deux usages',
             'Intermédiaire des échanges : monnaie véhiculaire pour les paiements et les '
             'interventions de change. Unité de compte : facturation, cotation des matières '
             'premières, monnaie d’ancrage. Réserve de valeur : dépôts, obligations et réserves '
             'officielles.'),
            ('Une infrastructure, pas un symbole',
             'La monnaie internationale est une infrastructure commune : elle réduit les coûts '
             'de transaction pour tous, puisqu’il devient inutile de trouver une contrepartie '
             'dans chacune des monnaies des partenaires.'),
            ('Un statut historique et révisable',
             'La livre sterling domine jusqu’en 1914, l’entre-deux-guerres est une période de '
             'désordre et de transition, le dollar s’impose à partir de 1944 : la domination '
             'suit la puissance économique, financière et politique de l’émetteur.')],
       aut=[{'n': 'Paul Krugman',
             'i': 'Les trois fonctions de la monnaie se dédoublent à l’international en usages '
                  'privés et publics, ce qui permet de mesurer précisément le degré '
                  'd’internationalisation d’une devise.'}],
       faits=[{'f': 'Le dollar intervient dans 88 % des opérations de change et représente 58,5 % '
                    'des réserves mondiales en 2022.',
               'p': 'Les statistiques de change comptent les deux monnaies de chaque '
                    'transaction : une part de 88 % signifie que le dollar est présent dans '
                    '88 % des opérations, sur un total de 200 %.'}],
       termes=['monnaie internationale', 'unite de compte', 'reserve de valeur',
               'monnaie vehiculaire'],
       dos=['n21-monnaie-internationale', 'n11-fonctions-monnaie']),

    nd('conditions', 'Les conditions pour le devenir', 'pilier',
       'Convertibilité complète, économie de grande taille, marchés profonds et liquides, '
       'confiance institutionnelle : quatre conditions, et aucune n’est suffisante seule.',
       grp=1,
       defi='Aglietta et Coudert identifient quatre conditions d’émergence d’une monnaie '
            'internationale. La convertibilité d’abord : la monnaie doit pouvoir être librement '
            'achetée, vendue et détenue par les non-résidents. La taille ensuite : l’économie '
            'émettrice doit pouvoir fournir une quantité importante de monnaie au reste du '
            'monde. Des marchés financiers profonds et liquides, capables d’absorber de gros '
            'volumes sans faire bouger les prix et d’offrir des instruments de couverture. Et '
            'enfin une confiance économique, institutionnelle et politique, qui n’est jamais '
            'définitivement acquise.',
       mec=[('Pourquoi la puissance ne suffit pas',
             'La Chine dispose d’une économie de très grande taille, mais les restrictions sur '
             'certains mouvements de capitaux limitent encore l’internationalisation du yuan : '
             'sans convertibilité, la taille ne se transforme pas en statut monétaire.'),
            ('Profondeur et liquidité',
             'Un marché profond absorbe des transactions de grande ampleur sans fortes '
             'variations de prix ; un marché liquide permet d’acheter et de vendre rapidement à '
             'faible coût. Les deux sont nécessaires pour accueillir l’épargne du monde.'),
            ('La confiance comme condition finale',
             'Stabilité économique, solidité des institutions, crédibilité des politiques, '
             'sécurité juridique et prévisibilité : les investisseurs doivent croire à la valeur '
             'future de la monnaie et à la possibilité de récupérer leurs placements.')],
       aut=[{'n': 'Michel Aglietta',
             'i': 'Avec Virginie Coudert, il énumère les conditions d’une monnaie '
                  'internationale : convertibilité pleine, taille de l’économie émettrice, '
                  'profondeur des marchés financiers et confiance institutionnelle.'}],
       faits=[{'f': 'La zone euro dispose d’environ 37 % du PIB d’actifs souverains sûrs, contre '
                    'environ 89 % aux États-Unis.',
               'p': 'La condition de profondeur financière sépare aujourd’hui l’euro du dollar '
                    'bien plus que la taille de l’économie ou le poids commercial.'}],
       termes=['convertibilite', 'marches financiers', 'actifs surs',
               'confiance'],
       dos=['n21-monnaie-internationale', 'n11-confiance']),

    nd('diffusion', 'Diffuser sa monnaie au reste du monde', 'pilier',
       'Une monnaie internationale doit circuler hors de chez elle : par les importations de '
       'l’émetteur et par ses sorties de capitaux.',
       grp=1,
       defi='Pour qu’une monnaie serve au reste du monde, encore faut-il que le reste du monde '
            'en détienne. Deux canaux l’assurent : les importations du pays émetteur, qui paie '
            'ses fournisseurs étrangers dans sa propre monnaie, et les sorties de capitaux, '
            'lorsque ses entreprises et ses investisseurs placent à l’étranger. Ce mécanisme '
            'explique une particularité du système : l’émetteur alimente le monde en liquidités '
            'précisément lorsqu’il dépense plus qu’il ne reçoit, c’est-à-dire lorsqu’il est en '
            'déficit extérieur.',
       mec=[('Le canal commercial',
             'Les importations américaines sont payées en dollars à des entreprises étrangères, '
             'qui détiennent alors des dollars : le déficit commercial de l’émetteur est une '
             'source directe de liquidité internationale.'),
            ('Le canal financier',
             'Les investissements américains à l’étranger provoquent des sorties de capitaux en '
             'dollars : prêts, IDE et placements diffusent la monnaie sans passer par le '
             'commerce.'),
            ('Le dollar gap et le plan Marshall',
             'Après 1945, l’Europe manque de dollars pour acheter les biens américains : les '
             'États-Unis organisent volontairement la diffusion de leur monnaie, notamment par '
             'le plan Marshall de 1948-1952, pour rendre le système praticable.')],
       faits=[{'f': 'Les États-Unis représentent environ 14 à 15 % des importations mondiales.',
               'p': 'La diffusion du dollar repose moins sur le poids commercial américain que '
                    'sur l’émission de titres libellés en dollars et sur les flux de capitaux.'},
              {'f': 'Les eurodollars sont des dépôts en dollars détenus dans des banques situées '
                    'hors des États-Unis, notamment à Londres.',
               'p': 'La monnaie internationale finit par circuler hors du contrôle direct de son '
                    'émetteur, ce qui rend son volume encore plus difficile à maîtriser.'}],
       termes=['liquidites internationales', 'dollar', 'sorties de capitaux',
               'plan marshall'],
       dos=['n21-systeme-monetaire-international', 'n11-liquidite']),

    nd('privilege', 'Le privilège exorbitant', 'pilier',
       'Quatre avantages : pas de risque de change, un déficit financé dans sa propre monnaie, '
       'des taux plus bas, et des effets de valorisation favorables.',
       grp=1,
       defi='L’expression, employée par Valéry Giscard d’Estaing en 1964 et reprise par Barry '
            'Eichengreen, désigne les avantages que procure l’émission de la principale monnaie '
            'internationale. Les entreprises de l’émetteur règlent leurs transactions dans leur '
            'propre monnaie et n’ont pas à se couvrir ; l’État finance ses déficits en émettant '
            'des titres que le monde souhaite détenir ; la demande mondiale pour ces titres '
            'abaisse leur rendement, donc le coût de l’endettement ; et la structure du bilan '
            'extérieur produit des effets de valorisation favorables.',
       mec=[('Le financement sans contrainte immédiate',
             'Déficit américain, puis émission de dollars et de titres, puis demande étrangère '
             'pour ces actifs, puis financement du déficit : Jacques Rueff dénonçait en 1963 le '
             '« merveilleux secret du déficit sans pleurs ».'),
            ('Des taux abaissés par la demande mondiale',
             'La demande internationale de bons du Trésor fait monter leur prix, donc baisser '
             'leur rendement : l’État émetteur se finance à un coût plus faible que ses '
             'fondamentaux ne le justifieraient.'),
            ('L’asymétrie du bilan extérieur',
             'À l’actif des IDE et des actions, plus rémunérateurs ; au passif des titres de '
             'dette, moins rémunérateurs : l’écart de rendement permet d’accumuler des déficits '
             'courants sans dégradation équivalente de la position extérieure nette.')],
       aut=[{'n': 'Barry Eichengreen',
             'i': 'Il reprend l’expression de privilège exorbitant pour analyser les avantages '
                  'tirés de l’émission de la monnaie internationale, et la question de leur '
                  'durabilité face au déclin relatif de la puissance américaine.'},
            {'n': 'Jacques Rueff',
             'i': 'Le système permet à l’émetteur de régler ses déficits avec sa propre monnaie, '
                  'que ses créanciers lui renvoient en achetant ses titres : c’est le « déficit '
                  'sans pleurs ».'}],
       faits=[{'f': 'Environ 65,5 % des émissions de dettes internationales et 52 % des prêts '
                    'internationaux sont libellés en dollars.',
               'p': 'Le privilège n’est pas seulement commercial : il porte d’abord sur le '
                    'financement, donc sur le passif du reste du monde.'}],
       termes=['privilege exorbitant', 'bons du tresor', 'risque de change',
               'cout de financement'],
       dos=['n21-hegemonie-dollar', 'n20-position-exterieure-nette']),

    nd('actifs', 'La demande mondiale d’actifs sûrs', 'pilier',
       'Le monde ne demande pas seulement des dollars : il demande des actifs sûrs libellés en '
       'dollars, et cette demande monte quand l’incertitude monte.',
       grp=1,
       defi='Les bons du Trésor américain jouent un rôle central : leur liquidité et leur '
            'sécurité perçue en font des actifs proches de la quasi-monnaie pour les '
            'investisseurs internationaux. Banques centrales, fonds souverains et investisseurs '
            'privés cherchent à détenir une réserve sûre, et l’offre d’actifs de cette qualité '
            'est rare. Cette demande explique une anomalie : les capitaux ne vont pas des pays '
            'riches vers les pays pauvres comme le suggérerait la productivité marginale du '
            'capital, mais convergent vers l’économie qui fournit l’actif de référence.',
       mec=[('Le paradoxe de Lucas',
             'La théorie néoclassique prévoit que les capitaux aillent là où le capital est rare '
             'et son rendement élevé ; dans les faits, les économies émergentes financent les '
             'déficits des pays avancés en achetant leurs titres.'),
            ('La demande officielle et la demande privée',
             'Réserves de change des banques centrales, placements des fonds souverains, '
             'portefeuilles des investisseurs institutionnels : la même rareté d’actifs sûrs '
             'alimente trois demandes de nature différente.'),
            ('La fuite vers la qualité',
             'En période d’incertitude, les investisseurs recherchent des valeurs refuges : la '
             'demande d’actifs sûrs augmente précisément au moment où les autres marchés se '
             'tendent, ce qui renforce la centralité de l’émetteur.')],
       faits=[{'f': 'La dette publique américaine est proche de 120 % du PIB, avec une '
                    'trajectoire pouvant atteindre environ 170 % à l’horizon 2055.',
               'p': 'L’offre d’actifs sûrs se construit en émettant de la dette : la satisfaction '
                    'de la demande mondiale passe par l’endettement de l’émetteur.'},
              {'f': 'Le Japon, l’Allemagne et la Corée du Sud, pourtant vieillissants, restent '
                    'excédentaires et placent leur épargne à l’étranger.',
               'p': 'La répartition internationale du capital ne suit ni les rendements '
                    'théoriques ni la seule démographie : la recherche de sécurité pèse autant '
                    'que le rendement.'}],
       termes=['actifs surs', 'paradoxe de lucas', 'reserves officielles',
               'bons du tresor'],
       dos=['n12-marches-financiers', 'n21-hegemonie-dollar']),

    nd('triffin', 'Le dilemme de Triffin, ancien et nouveau', 'pilier',
       'Fournir assez de monnaie au monde finit par miner la confiance dans cette monnaie : la '
       'contradiction a changé de support, pas de nature.',
       grp=1,
       defi='Robert Triffin met en évidence en 1960 une contradiction propre à Bretton Woods : '
            'pour remplir son rôle international, le dollar doit être abondant ; pour rester '
            'convertible en or à parité fixe, sa création doit être limitée. Les États-Unis ne '
            'peuvent pas satisfaire les deux exigences à la fois. La fin de la convertibilité en '
            'or n’a pas supprimé la contradiction : Gourinchas et Rey formulent un nouveau '
            'dilemme de Triffin, dans lequel la demande mondiale d’actifs sûrs pousse à émettre '
            'une dette dont l’accumulation peut, à terme, éroder la confiance qu’elle suppose.',
       mec=[('La version de 1960',
             'Dollars émis en hausse, donc transactions et réserves internationales assurées, '
             'mais risque croissant de perte de confiance ; émission limitée, donc convertibilité '
             'crédible, mais pénurie de liquidités internationales.'),
            ('La version contemporaine',
             'Instabilité mondiale, puis hausse de la demande d’actifs sûrs, puis incitation à '
             'émettre davantage de dette publique américaine, puis doute possible sur sa '
             'soutenabilité : la contrainte n’est plus métallique, elle est budgétaire.'),
            ('Trois scénarios ouverts',
             'Le dollar reste la valeur refuge et les capitaux continuent d’affluer ; les '
             'stablecoins libellés en dollars soutiennent la demande privée ; ou une crise de '
             'confiance dans la dette américaine fait monter les taux exigés.')],
       aut=[{'n': 'Robert Triffin',
             'i': 'Les États-Unis ne peuvent simultanément fournir assez de dollars au monde et '
                  'garantir durablement leur conversion en or à parité fixe : la liquidité et la '
                  'confiance s’excluent.'},
            {'n': 'Hélène Rey',
             'i': 'Avec Pierre-Olivier Gourinchas, elle montre que la demande mondiale d’actifs '
                  'sûrs rejoue la contradiction de Triffin sur le terrain de la dette publique '
                  'de l’émetteur.'}],
       faits=[{'f': 'Part américaine dans les réserves mondiales d’or : 66 % en 1946, 38 % en '
                    '1961, 24 % en 1971.',
               'p': 'Les engagements en dollars envers l’étranger finissent par dépasser la '
                    'valeur des réserves d’or : la promesse de convertibilité cesse d’être '
                    'crédible avant d’être abandonnée.'}],
       termes=['dilemme de triffin', 'liquidite internationale', 'convertibilite or',
               'confiance'],
       dos=['n21-bretton-woods', 'n21-systeme-monetaire-international']),

    nd('charge', 'Ce que l’émetteur doit supporter', 'limite',
       'Monnaie forte qui pèse sur les exportateurs, conflit entre objectifs internes et '
       'responsabilité systémique : le privilège a un prix, que l’émetteur peut refuser de payer.',
       grp=1,
       defi='La position d’émetteur n’apporte pas que des avantages. La demande mondiale '
            'entretient une monnaie forte, ce qui renchérit les produits nationaux pour les '
            'acheteurs étrangers et affaiblit la compétitivité-prix des exportateurs. Surtout, '
            'l’émetteur est responsable de sa propre stabilité économique tandis que ses '
            'décisions engagent la stabilité du système entier : ses autorités monétaires '
            'privilégient généralement leurs objectifs intérieurs. Cette contradiction a été au '
            'cœur de la crise de Bretton Woods.',
       mec=[('La charge de fournir deux biens publics',
             'Le leader hégémonique est censé assurer la stabilité monétaire internationale et '
             'la stabilité financière internationale, en fournissant notamment des liquidités en '
             'période de tension : ces fonctions dépassent son mandat domestique.'),
            ('Le conflit de 1971',
             'Confrontés à une balance commerciale dégradée et à une inflation supérieure à '
             'celle de la RFA, les États-Unis auraient dû mener une politique restrictive pour '
             'défendre la parité ; Nixon choisit l’expansion, puis suspend la convertibilité en '
             'or le 15 août 1971.'),
            ('Les autres pays subissent l’ajustement',
             'Les pays déficitaires épuisent leurs réserves pour défendre leur parité, les pays '
             'excédentaires créent de la monnaie pour empêcher l’appréciation et importent ainsi '
             'de l’inflation : la défense de la parité devient coûteuse des deux côtés.')],
       aut=[{'n': 'John Connally',
             'i': 'La formule « le dollar est notre monnaie, mais c’est votre problème » résume '
                  'l’asymétrie : l’émetteur conduit sa politique pour lui-même, les autres en '
                  'subissent les conséquences.'}],
       faits=[{'f': 'Royaume-Uni, 1967 : la livre sterling est dévaluée d’environ 14,3 % après '
                    'des pressions persistantes sur sa parité.',
               'p': 'Les anticipations de dévaluation deviennent autoréalisatrices : les sorties '
                    'de capitaux aggravent précisément la tension qu’elles anticipent.'}],
       termes=['benign neglect', 'parite', 'politique monetaire americaine',
               'stabilite hegemonique'],
       dos=['n21-bretton-woods', 'n15-politique-monetaire']),

    nd('exterieur', 'Ce que le reste du monde subit', 'limite',
       'Une décision prise pour des raisons intérieures américaines se propage en sorties de '
       'capitaux, en dépréciations et en dettes en dollars plus lourdes.',
       grp=1,
       defi='La domination d’une monnaie fait des politiques monétaires de son émetteur un choc '
            'mondial. Une hausse des taux directeurs américains rend les placements en dollars '
            'plus attractifs, attire les capitaux, apprécie le dollar et, symétriquement, fait '
            'refluer les capitaux des économies émergentes, déprécie leurs monnaies et alourdit '
            'leurs dettes libellées en dollars. Le canal n’est ni commercial ni volontaire : '
            'c’est la contrepartie financière de la centralité de la devise.',
       mec=[('La transmission par les taux',
             'Taux américains en hausse, puis rémunération des placements en dollars en hausse, '
             'puis entrées de capitaux vers les États-Unis, puis appréciation du dollar : les '
             'autres économies voient leurs conditions de financement se durcir sans avoir rien '
             'décidé.'),
            ('L’effet sur les dettes en devises',
             'Monnaie nationale en baisse, donc dette libellée en dollars plus lourde en monnaie '
             'nationale, donc difficultés de remboursement accrues : la politique intérieure '
             'd’un pays devient une crise de bilan ailleurs.'),
            ('L’arsenalisation de la monnaie',
             'Sanctions financières, restrictions d’accès aux circuits de paiement, gel '
             'd’avoirs : la centralité monétaire peut être utilisée comme instrument '
             'géopolitique, ce qui incite certains pays à réduire leur dépendance.')],
       faits=[{'f': 'Sri Lanka, 2022 : les intérêts de la dette absorbent plus de 70 % des '
                    'recettes publiques selon la Banque mondiale.',
               'p': 'Resserrement américain et dollar fort transforment une dette soutenable en '
                    'dette impayable, sans qu’aucune décision locale n’ait changé.'},
              {'f': 'En avril 2022, le FMI estime qu’environ 60 % des 73 pays à faible revenu de '
                    'son échantillon sont surendettés ou à risque élevé, contre moins de 30 % en '
                    '2015.',
               'p': 'Le cycle monétaire de l’émetteur structure le cycle financier des pays qui '
                    'empruntent dans sa monnaie.'}],
       termes=['dette en devises', 'taux directeurs', 'economies emergentes',
               'sanctions financieres'],
       dos=['n20-crise-change', 'n27-dependance']),

    nd('erosion', 'La contestation et la diversification', 'debat',
       'Dédollarisation des réserves, retour de l’or, monnaies non traditionnelles : la part du '
       'dollar recule sans qu’un successeur apparaisse.',
       grp=1,
       defi='La part du dollar dans les réserves officielles est passée d’environ 70 % au début '
            'des années 2000 à un niveau proche de 60 %. Mais cette baisse ne profite pas '
            'principalement à l’euro, dont la part reste autour de 20 % : elle alimente des '
            'devises non traditionnelles — dollar canadien, dollar australien, renminbi — et '
            'l’or, dont les banques centrales émergentes augmentent les réserves. Il s’agit donc '
            'd’une diversification, et non d’un remplacement. La fragmentation géopolitique '
            'nourrit cette tendance sans produire d’alternative.',
       mec=[('Pourquoi l’or revient',
             'Rareté physique, durabilité, reconnaissance universelle et absence de risque de '
             'contrepartie lorsqu’il est détenu physiquement : l’or protège de ce qui menace les '
             'créances, au prix de la volatilité et des coûts de conservation.'),
            ('La fragmentation monétaire',
             'Défiance entre États, puis volonté de réduire les dépendances, puis accords '
             'bilatéraux et alliances monétaires : la mondialisation monétaire connaît des '
             'dynamiques de fragmentation comparables à celles du commerce.'),
            ('La concurrence numérique',
             'Monnaies numériques de banque centrale, stablecoins et infrastructures de paiement '
             'déplacent la rivalité : pour l’Europe, réduire sa dépendance à Visa et Mastercard '
             'peut compter autant que réduire sa dépendance au dollar.')],
       faits=[{'f': 'Les réserves officielles d’or de la Chine sont passées d’environ 1 000 '
                    'tonnes à près de 2 300 tonnes.',
               'p': 'La diversification est d’abord une stratégie de réduction de vulnérabilité '
                    'aux sanctions, et non un pari sur le rendement.'},
              {'f': 'Le marché des stablecoins est concentré à environ 90 % autour de Tether et '
                    'Circle.',
               'p': 'La dédollarisation des réserves officielles coexiste avec une dollarisation '
                    'des nouveaux instruments privés : les deux mouvements se compensent en '
                    'partie.'}],
       termes=['dedollarisation', 'reserves de change', 'or', 'stablecoins'],
       dos=['n21-hegemonie-dollar', 'n27-souverainete']),

    nd('successeur', 'Pourquoi personne ne prend la place', 'sortie',
       'Externalités de réseau, profondeur des marchés américains, absence de concurrent '
       'complet : la domination se maintient par cumul, pas par décret.',
       grp=1,
       defi='Camille Grekou avance trois facteurs pour expliquer la résilience du dollar. Les '
            'externalités de réseau d’abord : une monnaie internationale est un bien de réseau, '
            'et plus elle est utilisée, plus elle est utile aux autres, ce qui crée un avantage '
            'cumulatif. La puissance des marchés financiers américains ensuite, liquides, '
            'profonds et diversifiés. L’absence de concurrent crédible enfin : le yuan souffre '
            'd’une convertibilité limitée, l’euro d’une fragmentation financière et d’une offre '
            'insuffisante d’actifs sûrs communs.',
       mec=[('L’avantage cumulatif',
             'Grand nombre d’utilisateurs, puis coûts de transaction réduits, puis liquidité '
             'accrue, puis attractivité renforcée, puis nouveaux utilisateurs : la boucle se '
             'referme en faveur de la monnaie déjà dominante.'),
            ('Ce qui manque à l’euro',
             'Chaque État émet sa propre dette — Bunds, OAT, BTP — avec des niveaux de risque '
             'différents, mesurés par les spreads : la zone euro n’offre donc pas un volume '
             'homogène d’actifs sûrs comparable aux Treasuries.'),
            ('Les pistes de réforme',
             'Émission de dette commune pour accroître l’offre d’actifs sûrs en euros, '
             'approfondissement de l’union des marchés de capitaux, ou monnaie hégémonique '
             'synthétique adossée à un panier de monnaies numériques.')],
       aut=[{'n': 'Camille Grekou',
             'i': 'Le dollar est contesté mais non détrôné : externalités de réseau, profondeur '
                  'des marchés américains et absence de substitut crédible expliquent sa '
                  'résilience malgré le recul relatif de la puissance américaine.'},
            {'n': 'Mark Carney',
             'i': 'Il envisage une monnaie hégémonique synthétique fondée sur un panier de '
                  'monnaies numériques, qui réduirait les délais et certains coûts de règlement '
                  'sans supprimer le risque de change.'}],
       faits=[{'f': 'La note du Conseil d’analyse économique de mars 2026 retourne la formule '
                    'américaine en « Our euro, your solution ».',
               'p': 'Renforcer le rôle international de l’euro est présenté comme un moyen de '
                    'réduire la dépendance mondiale au dollar autant que d’accroître l’autonomie '
                    'financière européenne.'}],
       termes=['externalites de reseau', 'euro', 'yuan', 'actifs surs communs'],
       dos=['n21-uem', 'n21-hegemonie-dollar']),
]

L = [
    ln('monnaie', 'conditions', 'suppose de réunir', 'Le statut international ne se décrète pas : '
       'il suppose une monnaie convertible, une économie assez grande, des marchés capables '
       'd’accueillir l’épargne mondiale et une confiance durable dans l’émetteur.', 'conditionne'),
    ln('conditions', 'diffusion', 'impose de diffuser', 'Une fois les conditions réunies, encore '
       'faut-il que les non-résidents détiennent la monnaie : la diffusion passe par les '
       'importations de l’émetteur et par ses sorties de capitaux.'),
    ln('diffusion', 'privilege', 'procure', 'Parce que ses paiements sont acceptés dans sa propre '
       'monnaie et que ses titres sont recherchés, l’émetteur finance ses déficits sans devoir '
       'se procurer des devises : la diffusion se transforme en avantage.'),
    ln('privilege', 'actifs', 'repose sur', 'Le privilège n’existe que si le monde veut détenir '
       'les titres de l’émetteur : c’est la demande d’actifs sûrs qui abaisse ses taux et '
       'finance ses déficits, non une décision politique.', 'conditionne'),
    ln('actifs', 'triffin', 'engendre la contradiction', 'Satisfaire une demande croissante '
       'd’actifs sûrs suppose d’en émettre toujours davantage, donc de s’endetter : l’offre qui '
       'répond à la demande finit par fragiliser la confiance qui la fondait.'),
    ln('triffin', 'charge', 'met l’émetteur en tension', 'Le dilemme oblige l’émetteur à choisir '
       'entre un objectif intérieur et une responsabilité systémique : la contradiction '
       'théorique devient un conflit de politique économique.'),
    ln('charge', 'exterieur', 'se reporte sur les autres', 'Lorsque l’émetteur privilégie sa '
       'situation intérieure, l’ajustement est supporté ailleurs : les partenaires défendent '
       'leur parité, importent de l’inflation ou voient leurs dettes en devises s’alourdir.'),
    ln('exterieur', 'erosion', 'nourrit la contestation', 'Subir des chocs venus d’une décision '
       'étrangère, et risquer des sanctions financières, pousse les banques centrales à '
       'diversifier leurs réserves et à chercher des circuits de paiement alternatifs.'),
    ln('erosion', 'successeur', 'bute sur', 'La diversification progresse, mais elle ne désigne '
       'aucun remplaçant : aucune autre monnaie ne réunit simultanément convertibilité, '
       'profondeur financière et offre massive d’actifs sûrs.', 'limite'),
    ln('successeur', 'monnaie', 'reconduit le statut', 'Faute de concurrent complet, les '
       'externalités de réseau maintiennent en place la monnaie dominante : le cycle recommence '
       'avec le même émetteur, et la contradiction reste entière.', 'renforce'),
    ln('privilege', 'charge', 'a pour contrepartie', 'Les mêmes flux qui financent l’émetteur '
       'entretiennent une monnaie forte et l’exposent à un conflit permanent entre ses objectifs '
       'intérieurs et son rôle international.', 'oppose'),
    ln('diffusion', 'triffin', 'alimente directement', 'Plus l’émetteur diffuse sa monnaie, plus '
       'les engagements détenus à l’étranger dépassent ses contreparties : c’est la mécanique '
       'même que Triffin met en évidence dès 1960.'),
    ln('actifs', 'exterieur', 'détourne les capitaux', 'Si l’épargne mondiale se dirige vers '
       'l’actif sûr de référence, elle ne finance pas les économies où le capital est rare : le '
       'paradoxe de Lucas prive les pays pauvres d’une partie des capitaux attendus.', 'limite'),
    ln('conditions', 'successeur', 'sert de grille d’évaluation', 'Les quatre conditions '
       'd’émergence fournissent la mesure de ce qui manque aux prétendants : convertibilité pour '
       'le yuan, profondeur et actifs sûrs communs pour l’euro.', 'mesure'),
    ln('charge', 'erosion', 'justifie la méfiance', 'Quand l’émetteur refuse d’ajuster sa '
       'politique à son rôle, ou utilise sa monnaie comme instrument de pression, ses partenaires '
       'y voient une raison supplémentaire de réduire leur exposition.', 'renforce'),
]

v('vz-monnaie-internationale',
  'Monnaie internationale : du privilège à la responsabilité',
  '2ᵉ année, chapitres 7 et 8 · une boucle qui se referme',
  'cycle',
  'Émettre la monnaie du monde procure des avantages considérables — financer ses déficits dans '
  'sa propre monnaie, emprunter moins cher, ignorer le risque de change. Mais ces avantages '
  'naissent d’une demande mondiale de liquidités et d’actifs sûrs qu’il faut bien satisfaire, et '
  'c’est précisément cette fourniture qui mine la confiance dont elle dépend. Cette '
  'visualisation suit la boucle complète, des conditions d’émergence au dilemme de Triffin, puis '
  'des tensions sur l’émetteur à la contestation de sa position — et à son maintien faute de '
  'successeur.',
  [('Suivre la boucle, pas les cases',
    'Chaque étape engendre la suivante et la dernière ramène à la première : c’est le bouclage '
    'qui fait la démonstration, puisque l’absence de successeur reconduit exactement la situation '
    'qui pose problème.'),
   ('Le privilège et la charge sont le même mécanisme',
    'Ce qui permet de financer un déficit sans contrainte est ce qui impose de fournir des '
    'liquidités au monde, donc d’accumuler des engagements. Séparer les deux faces conduit à une '
    'copie qui énumère au lieu de démontrer.'),
   ('Deux dilemmes de Triffin, un seul raisonnement',
    'En 1960, la contrainte était la convertibilité en or ; aujourd’hui, c’est la soutenabilité '
    'de la dette publique américaine. Le support change, la contradiction entre liquidité et '
    'confiance reste la même.'),
   ('Diversification n’est pas succession',
    'La part du dollar dans les réserves recule, mais au profit de devises secondaires et de '
    'l’or : parler de fin de l’hégémonie du dollar sans examiner les conditions d’émergence '
    'd’une monnaie internationale est l’erreur la plus fréquente.')],
  N, L,
  fam='Monnaie et finance internationales')
