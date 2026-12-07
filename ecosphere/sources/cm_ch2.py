# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 2."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('2',
          'Le financement de l’économie',
          'Le chapitre part de la monnaie — ses formes, ses fonctions, sa mesure — puis '
          'demande qui la crée et si elle agit sur l’économie réelle. Il examine ensuite '
          'la politique monétaire, sa rupture de 2008, et le basculement du financement '
          'bancaire vers le financement de marché, jusqu’au risque systémique.',
          'Le financement de l’économie')

# ======================================== 1. formes et fonctions
C.zone()
C.branche(
    'Formes et fonctions de la monnaie',
    partie(
        'Avant d’expliquer la création monétaire, il faut savoir ce que l’on crée. Cette '
        'partie définit la monnaie, suit la dématérialisation de ses formes, en donne la '
        'mesure par les agrégats, puis passe de la monnaie nationale à la monnaie '
        'internationale.',
        ['La définition vient d’abord : un actif liquide servant à évaluer et à régler '
         'les échanges.',
         'L’évolution des formes montre ensuite une tendance continue à la '
         'dématérialisation.',
         'Les agrégats monétaires fournissent la mesure, du plus liquide au moins '
         'liquide.',
         'Les fonctions internationales concluent : les mêmes fonctions, portées à '
         'l’échelle mondiale, définissent une monnaie internationale.']),
    'II Formes et fonctions de la monnaie',
    schemas=['s1', 's2'],
    sous=(
        C.sous('Qu’est-ce que la monnaie ?',
               notion('La monnaie est un actif liquide qui sert à l’évaluation et au '
                      'règlement des échanges. Liquide signifie qu’elle peut être utilisée '
                      'immédiatement pour acheter, sans délai ni perte de valeur. Elle a '
                      'donc trois caractéristiques : c’est un actif, elle sert d’unité de '
                      'compte pour mesurer la valeur des biens, et elle permet de régler '
                      'les échanges.',
                      dist=('Bien public et bien privé',
                            'La monnaie est à la fois un bien public, parce qu’elle rend '
                            'service à tous les agents et engendre des externalités '
                            'positives en facilitant le commerce, et un bien privé, parce '
                            'que chacun en possède et l’utilise pour son intérêt '
                            'personnel. Les deux statuts reposent sur la confiance.'),
                      ex='Les trois fonctions de la monnaie nationale remontent à '
                         'Aristote, vers 350 avant notre ère : le billet a un pouvoir '
                         'libératoire absolu, c’est-à-dire qu’avec la monnaie on peut tout '
                         'acheter.'),
               'Monnaie un actif liquide'),
        C.sous('La dématérialisation des formes',
               fait('La monnaie change constamment de forme : sa valeur a d’abord reposé '
                    'sur les métaux, puis elle est devenue fiduciaire, et elle est '
                    'désormais scripturale. Dans la zone euro, 91 % de la monnaie est '
                    'scripturale, l’essentiel des transactions étant des virements et des '
                    'prélèvements. Les paiements par téléphone représentent 15 % des '
                    'paiements, et en France un particulier peut régler jusqu’à 1 000 € en '
                    'liquide.',
                    'Le mouvement n’est pas neutre, et le cours en expose le débat. En '
                    'faveur de la disparition des billets : la monnaie scripturale réduit '
                    'les coûts pour les banques, puisque produire des billets et entretenir '
                    'des distributeurs coûte cher ; elle met fin à la thésaurisation ; et '
                    'elle permet de tracer les transactions, le paiement en espèces étant '
                    'le seul paiement anonyme. Contre : la fraude électronique, et une loi '
                    'de la zone euro qui garantit de pouvoir payer partout en espèces.',
                    pts=['Zone euro : 91 % de monnaie scripturale.',
                         'Cartes : 56,6 % des opérations mais 1,6 % des montants.',
                         'Virements et prélèvements : près de 97 % des montants '
                         'échangés.'],
                    note='Il faut distinguer la monnaie scripturale — une somme inscrite '
                         'sur un compte — de ses supports : chèque, carte bancaire, '
                         'application mobile, virement, prélèvement. Le support n’est pas '
                         'la monnaie, il sert à la transférer.'),
               'dematerialisation de la monnaie'),
        C.sous('Les agrégats monétaires M1, M2, M3',
               notion('La masse monétaire est la quantité totale de monnaie en circulation '
                      'à un moment donné. On la mesure par trois agrégats emboîtés : M1, '
                      'la monnaie liquide, billets et comptes courants ; M2, égal à M1 '
                      'augmenté de l’épargne courte, livrets et dépôts à terme ; M3, égal '
                      'à M2 augmenté des placements monétaires, OPCVM et bons du Trésor.',
                      dist=('Monnaie et titre de créance négociable',
                            'Les titres de créances négociables sont des actifs financiers '
                            'de court ou moyen terme permettant de se procurer des fonds '
                            'sur le marché monétaire plutôt que par crédit bancaire : '
                            'certificats de dépôt émis par les banques, billets de '
                            'trésorerie émis par les entreprises, bons du Trésor émis par '
                            'l’État. Ils ne sont pas de la monnaie, mais les plus liquides '
                            'd’entre eux entrent dans M3.'),
                      ex='Quand on dit que la banque centrale contrôle la masse monétaire, '
                         'c’est M3 qu’elle contrôle : l’agrégat le plus large est celui '
                         'qui sert de cible.',
                      note='Un compte courant, ou dépôt à vue, permet de récupérer la '
                           'somme sans délai ni coût ; le compte rémunéré et le compte à '
                           'terme imposent un délai. En France, les chèques étant gratuits, '
                           'les comptes courants ne sont pas rémunérés.'),
               'Pour mesurer la masse monetaire',
               schemas=['s2']),
        C.sous('Krugman : les fonctions d’une monnaie internationale',
               auteur('Une monnaie internationale est une monnaie utilisée au-delà des '
                      'frontières nationales, à la fois par le secteur privé et par les '
                      'banques centrales. Paul Krugman en distingue les fonctions selon '
                      'ces deux points de vue.',
                      'Du point de vue du secteur privé, trois fonctions. Monnaie de '
                      'libellé : les prix sont exprimés dans cette monnaie, qui sert '
                      'd’unité de compte internationale — le pétrole est affiché en '
                      'dollars même pour une vente entre un pays européen et un pays '
                      'asiatique. Monnaie véhiculaire : elle sert aux paiements '
                      'internationaux et facilite les transactions entre pays qui n’ont '
                      'pas la même monnaie. Monnaie d’investissement : les investisseurs y '
                      'placent leurs avoirs. Du point de vue des banques centrales, trois '
                      'autres. Monnaie d’ancrage : la devise de référence à laquelle un '
                      'pays fixe son change, comme le franc CFA ancré à l’euro. Monnaie '
                      'd’intervention : celle qu’elles achètent ou vendent pour stabiliser '
                      'leur propre change. Monnaie de réserve : celle dans laquelle elles '
                      'détiennent leurs réserves officielles.',
                      'La grille de Krugman permet de répondre précisément à la question '
                      '« pourquoi le dollar et non l’euro ? » : il faut montrer que le '
                      'dollar remplit les six fonctions simultanément, alors que l’euro '
                      'n’en remplit pleinement que quelques-unes, ce qui en fait une '
                      'monnaie plutôt régionale.',
                      pts=['Secteur privé : libellé, véhiculaire, investissement.',
                           'Banques centrales : ancrage, intervention, réserve.',
                           'Jusqu’en 1914 la livre sterling tenait ce rôle, avec la bourse '
                           'de Londres.'],
                      note='Le basculement vient de la Première Guerre mondiale : le '
                           'Royaume-Uni s’endette fortement, les États-Unis deviennent la '
                           'nouvelle puissance économique, et le dollar remplace '
                           'progressivement la livre.'),
               'Krugman definie des fonctions',
               schemas=['s1']),
        C.sous('L’euro, la BCE et l’Eurosystème',
               fait('La zone euro réunit quinze pays à l’origine, vingt en 2025 et '
                    'vingt-et-un en 2026 avec l’entrée de la Bulgarie : avant 1999 il y '
                    'avait quinze politiques monétaires, il n’y en a plus qu’une, '
                    'orchestrée par la BCE, dont les banques centrales nationales '
                    'détiennent des parts. La BCE assure la stabilité des prix — une '
                    'inflation de 2 % — la liquidité du système bancaire, et agit comme '
                    'prêteur en dernier ressort.',
                    'Le vocabulaire institutionnel compte, parce qu’il ne se recouvre pas. '
                    'L’Eurosystème réunit la BCE et les banques centrales des pays ayant '
                    'l’euro pour monnaie ; le Système européen de banques centrales y '
                    'ajoute les banques centrales des pays de l’Union hors zone euro. '
                    'Andorre utilise l’euro sans appartenir à l’Union, donc sans faire '
                    'partie de l’Eurosystème. Avant l’euro, le système monétaire européen '
                    'interdisait aux monnaies de varier de plus de 2,5 %, et l’ECU n’était '
                    'pas une monnaie mais une unité de compte, moyenne pondérée des '
                    'monnaies européennes.',
                    pts=['Quinze pays à l’origine, vingt en 2025, vingt-et-un en 2026.',
                         'Objectif d’inflation : 2 %.',
                         'L’ECU : une unité de compte, pas une monnaie.'],
                    note='Avant 1999, chaque pays avait sa monnaie et les échanges '
                         'supportaient un risque de change : une dépréciation renchérissait '
                         'les importations, une réévaluation rendait les exportations moins '
                         'compétitives. La monnaie unique supprime ce risque à l’intérieur '
                         'de la zone.'),
               'Eurosysteme'),
    ))

# ======================================== 2. création monétaire
C.zone('II La creation monetaire')
C.branche(
    'La création monétaire : qui a le pouvoir ?',
    partie(
        'Cette partie répond à deux questions enchaînées : comment la monnaie est-elle '
        'créée, et qui en décide la quantité ? La première a une réponse technique, les '
        'crédits font les dépôts. La seconde est l’objet d’un désaccord théorique ancien, '
        'entre monnaie exogène et monnaie endogène.',
        ['Le système de John Law vient d’abord : un cas historique qui montre à la fois '
         'la puissance et la fragilité de la création monétaire.',
         'Le mécanisme de création est ensuite exposé : la banque transforme une créance '
         'en moyen de paiement.',
         'Le multiplicateur et le diviseur de crédit donnent deux lectures opposées du '
         'même mécanisme.',
         'Currency School et Banking School concluent en montrant que le désaccord est '
         'antérieur au XXᵉ siècle.']),
    'II La creation monetaire',
    schemas=['s3', 's4'],
    sous=(
        C.sous('Le système de John Law (1716-1720)',
               fait('La France est ruinée après les guerres de Louis XIV et manque de '
                    'monnaie métallique. John Law crée en 1716 la Banque Générale, banque '
                    'privée émettant des billets convertibles en or, qui devient Banque '
                    'Royale en 1718 avec la garantie de l’État. Il y adjoint la Compagnie '
                    'du Mississippi, chargée d’exploiter la Louisiane, dont l’action passe '
                    'de 150 à 4 100 livres.',
                    'Le fonctionnement était circulaire : la banque émet des billets, '
                    'l’État rembourse ses dettes, les individus achètent des actions, '
                    'l’argent revient à la banque, qui fabrique de nouveaux billets. En '
                    '1720 le système éclate : les porteurs veulent échanger leurs billets '
                    'contre de l’or, la banque n’a plus de réserves, c’est la panique et '
                    'l’effondrement. Les conséquences sont une crise financière, la ruine '
                    'des épargnants et une hostilité durable des Français envers les '
                    'banques et la monnaie papier, avec un retour prolongé à la monnaie '
                    'métallique. Schumpeter lui rend néanmoins hommage, le qualifiant de '
                    'monétariste et de pré-keynésien.',
                    pts=['Banque Générale en 1716, Banque Royale en 1718.',
                         'Action de la Compagnie : de 150 à 4 100 livres.',
                         'Effondrement en 1720 : première grande bulle spéculative '
                         'française.'],
                    note='Le cas sert d’avertissement sur la convertibilité : la confiance '
                         'tient aussi longtemps que personne ne demande à convertir, et '
                         'cède dès que tous le demandent en même temps.'),
               'Le systeme de John Law'),
        C.sous('Les crédits font les dépôts',
               meca('La création monétaire est la transformation de créances sur les agents '
                    'non bancaires en moyens de paiement immédiatement utilisables : on '
                    'parle de monétisation. Le mécanisme se déroule en quatre temps.',
                    [('Un ménage ou une entreprise demande un crédit à sa banque.',
                      'Parce que la dépense envisagée dépasse les ressources '
                      'disponibles : il y a besoin de financement.'),
                     ('La banque inscrit la somme au crédit du compte du client.',
                      'Parce qu’elle n’a pas besoin de dépôts préalables : elle crée la '
                      'monnaie en même temps que sa contrepartie, d’où la formule « les '
                      'crédits font les dépôts ».'),
                     ('La banque détient en échange une créance sur son client.',
                      'Parce que toute monnaie créée a une contrepartie à l’actif du '
                      'bilan : créance sur l’économie, sur l’étranger ou sur le Trésor '
                      'public.'),
                     ('Le remboursement du crédit détruit la monnaie créée.',
                      'Parce que la créance s’éteint : le mouvement est symétrique, la '
                      'masse monétaire ne croît que si les crédits nouveaux dépassent les '
                      'remboursements.')],
                    'La monnaie est donc créée par un jeu d’écritures, à trois occasions : '
                    'quand une banque de second rang accorde un crédit, quand un '
                    'exportateur demande la conversion de ses devises en monnaie '
                    'nationale, et quand une banque achète des obligations d’État — '
                    'inscrivant alors les titres à son actif et le compte du Trésor à son '
                    'passif, sans avoir sorti d’argent qu’elle possédait.',
                    hyp=['Si les agents ne demandent pas de crédit, aucune monnaie n’est '
                         'créée, quelles que soient les réserves des banques : c’est le cas '
                         'de la trappe à liquidité.',
                         'Si la banque ne trouve pas la monnaie centrale nécessaire pour '
                         'couvrir les retraits et les réserves obligatoires, elle doit '
                         'emprunter sur le marché interbancaire ou se refinancer auprès de '
                         'la banque centrale.'],
                    pts=['« Les crédits font les dépôts » : pas de dépôt préalable '
                         'nécessaire.',
                         'Trois contreparties : économie, étranger, Trésor public.',
                         'Monétisation : une dette devient un moyen de paiement.']),
               'Les credits font les depots',
               schemas=['s3']),
        C.sous('Multiplicateur ou diviseur de crédit ?',
               meca('Deux modèles expliquent le même mécanisme en sens inverse, et '
                    'désignent deux détenteurs du pouvoir monétaire. Le multiplicateur de '
                    'crédit part de la monnaie centrale ; le diviseur part de la demande de '
                    'crédit.',
                    [('Dans le multiplicateur, la banque centrale crée la monnaie '
                      'centrale.',
                      'Parce qu’elle contrôle la base monétaire et fixe les réserves '
                      'obligatoires.'),
                     ('Les banques commerciales prêtent ce qui leur reste après les '
                      'retraits.',
                      'Parce que si les clients ne retirent que 20 % en billets, la banque '
                      'peut reprêter les 80 % restants : 100 deviennent 80, puis 64, puis '
                      '51,2, et la somme de la suite géométrique atteint 500.'),
                     ('La monnaie est alors dite exogène.',
                      'Parce que sa quantité est décidée de l’extérieur de l’économie, par '
                      'la banque centrale, et non par la demande de crédit.'),
                     ('Dans le diviseur, c’est l’inverse : la banque crée d’abord les '
                      'fonds demandés.',
                      'Parce qu’elle crédite le compte sans vérifier ses réserves : elle '
                      'ne regarde qu’ensuite les retraits à prévoir et les réserves '
                      'obligatoires.'),
                     ('Si la monnaie centrale manque, elle se refinance auprès de la '
                      'banque centrale.',
                      'Parce que celle-ci la lui fournit presque toujours, devant garantir '
                      'la stabilité du système et le financement de l’économie.')],
                    'Dans le premier modèle la banque centrale commande, dans le second '
                    'elle suit : l’offre de monnaie s’adapte à la demande de crédit, et la '
                    'monnaie est dite endogène. La question posée par le cours est donc '
                    'celle du pouvoir : qui décide, en dernier ressort, de la quantité de '
                    'monnaie en circulation ?',
                    hyp=['Si la banque centrale refuse de refinancer les banques, le '
                         'diviseur cesse de fonctionner et la contrainte de réserves '
                         'redevient effective.',
                         'Si les agents ne demandent pas de crédit, le multiplicateur reste '
                         'virtuel : la base monétaire peut gonfler sans que la masse '
                         'monétaire suive.'],
                    pts=['Multiplicateur, courant monétariste : MC → M, monnaie exogène.',
                         'Diviseur, courant keynésien : M → MC, monnaie endogène.',
                         'Exemple du cours : 100 de base monétaire, 500 de monnaie créée.']),
               'Le mecanisme du multiplicateur de credit',
               schemas=['s4']),
        C.sous('Currency School et Banking School',
               notion('Le désaccord est antérieur au XXᵉ siècle : dès le XIXᵉ siècle, deux '
                      'écoles s’opposent sur la dynamique de la création monétaire. On '
                      'rapproche la Banking School de Keynes, puisqu’elle défend une '
                      'monnaie endogène, née de la demande de crédit et adaptée aux besoins '
                      'de l’économie. On rapproche la Currency School des monétaristes, '
                      'puisqu’elle veut une monnaie exogène, strictement contrôlée par une '
                      'autorité extérieure.',
                      dist=('Sphère monétaire et sphère réelle',
                            'La sphère monétaire désigne tout ce qui concerne la monnaie, '
                            'la sphère réelle la production et l’emploi. Tout le débat '
                            'porte sur l’existence et la durée d’un lien entre les deux : '
                            'c’est l’objet de la partie suivante du chapitre.'),
                      ex='Le vocabulaire des deux écoles permet de situer une position '
                         'contemporaine : défendre un contrôle strict de la masse '
                         'monétaire place dans la lignée de la Currency School, défendre un '
                         'refinancement automatique dans celle de la Banking School.'),
               'Banking School a Keynes'),
    ))

# ======================================== 3. monnaie neutre ?
C.zone('La monnaie n est qu un voile')
C.branche(
    'La monnaie est-elle neutre ?',
    partie(
        'Cette partie suit une thèse et son érosion. La thèse classique est que la monnaie '
        'n’est qu’un voile : elle agit sur les prix, jamais sur la production. Fisher la '
        'formalise, Friedman la modernise, et la courbe de Phillips — puis la stagflation '
        'des années 1970 — en fixe les limites.',
        ['Les auteurs classiques posent la thèse du voile, chacun par un argument '
         'distinct.',
         'Fisher la met en équation, MV = PT, et en fixe les deux hypothèses.',
         'Friedman la reformule en distinguant court et long terme, ce qui le conduit à '
         'contester la courbe de Phillips.',
         'L’hélicoptère monétaire conclut : une solution radicale qui, précisément, '
         'suppose que la monnaie puisse agir sur le réel.']),
    'La monnaie n est qu un voile',
    schemas=['s5'],
    sous=(
        C.sous('Les classiques : la monnaie n’est qu’un voile',
               auteur('Dire que la monnaie n’est qu’un voile signifie qu’elle n’a pas '
                      'd’effet réel : elle facilite les échanges, mais ne crée pas de '
                      'richesse et n’influence pas la production. Trois auteurs classiques '
                      'soutiennent cette thèse, chacun par un argument différent.',
                      'Jean Bodin, au XVIᵉ siècle, reconnaît que le commerce passe par la '
                      'monnaie, mais observe que trop de monnaie produit de l’inflation : '
                      'la monnaie influence les prix, pas la production. La loi de Say, au '
                      'XIXᵉ siècle, énonce que l’offre crée sa propre demande : les '
                      'échanges se font grâce à la monnaie, mais ce sont les biens '
                      'eux-mêmes qui paient les biens, de sorte que la monnaie ne joue '
                      'aucun rôle actif. David Ricardo défend une vision strictement '
                      'quantitative : plus de monnaie entraîne seulement une hausse des '
                      'prix, la production et l’emploi restant inchangés.',
                      'Avant le XXᵉ siècle, la monnaie n’a donc que deux fonctions '
                      'reconnues — unité de compte et moyen d’échange — et n’affecte que '
                      'le niveau général des prix. C’est cette position que toute la suite '
                      'du chapitre discute.',
                      pts=['Bodin (XVIᵉ) : trop de monnaie fait l’inflation.',
                           'Say (XIXᵉ) : l’offre crée sa propre demande.',
                           'Ricardo (XIXᵉ) : la monnaie ne modifie ni production ni '
                           'emploi.']),
               'auteurs classiques Bodin Ricardo Say'),
        C.sous('Fisher : la théorie quantitative de la monnaie',
               auteur('Irving Fisher prolonge l’idée du voile en la mettant en équation : '
                      'MV = PT, où M est la quantité de monnaie, V sa vitesse de '
                      'circulation, P le niveau général des prix et T le volume des '
                      'transactions.',
                      'Le raisonnement tient à deux hypothèses : V et T sont stables. '
                      'Si la vitesse de circulation est fixée par les habitudes de '
                      'paiement et le volume des transactions par les capacités de '
                      'production, alors une hausse de M ne peut se répercuter que sur P. '
                      'La relation est proportionnelle : doubler la quantité de monnaie '
                      'double le niveau des prix. La conclusion est celle qui a fait la '
                      'fortune de la formule — l’inflation est un phénomène monétaire — et '
                      'elle enferme la monnaie dans un rôle strictement nominal : elle '
                      'explique les prix, jamais la production.',
                      'L’équation MV = PT est la forme la plus efficace pour énoncer la '
                      'neutralité de la monnaie, à condition de nommer immédiatement ses '
                      'deux hypothèses : c’est en les relâchant que toute la critique '
                      'keynésienne devient possible.',
                      pts=['MV = PT, avec V et T supposés stables.',
                           'Si M augmente, P augmente proportionnellement.',
                           'L’inflation est un phénomène monétaire.']),
               'Theorie Quantitative de la Monnaie TQM de Fisher'),
        C.sous('Friedman : puissante mais inefficace',
               auteur('Milton Friedman donne en 1956 un nouvel énoncé de la théorie '
                      'quantitative. Sa thèse se résume en une formule paradoxale : la '
                      'monnaie est toute-puissante, mais la politique monétaire est '
                      'impuissante.',
                      'Friedman affirme que la monnaie est exogène, que l’inflation est '
                      'toujours et partout un phénomène monétaire, et qu’à long terme la '
                      'monnaie est neutre. Il concède pourtant un effet réel à court '
                      'terme : une politique expansionniste fait baisser les taux, '
                      'facilite le crédit, soutient l’investissement et la consommation. '
                      'Mais cette relation est instable, parce que les agents forment des '
                      'anticipations adaptatives : ils apprennent de l’inflation passée et '
                      'ajustent leur comportement — les salariés demandent des hausses de '
                      'salaires, les entreprises augmentent leurs prix. La production '
                      'retourne alors à son niveau initial, l’effet réel disparaît, seule '
                      'l’inflation reste. Le chômage revient à son taux naturel, que l’on '
                      'ne peut pas réduire.',
                      'La monnaie est toute-puissante parce qu’elle détermine l’inflation à '
                      'long terme ; la politique monétaire est impuissante parce que les '
                      'individus anticipent et neutralisent son effet réel. D’où la '
                      'solution proposée : laisser faire le marché, laisser le chômage '
                      'revenir à son niveau naturel, et contrôler la croissance de la '
                      'masse monétaire par une règle fixe.',
                      pts=['Théorie quantitative, un nouvel énoncé (1956).',
                           'Anticipations adaptatives : les agents apprennent du passé.',
                           'Taux de chômage naturel, règle de k %.']),
               'Friedman theorie quantitative de la monnaie un nouvel enonce'),
        C.sous('La courbe de Phillips et son retournement',
               meca('La position keynésienne dominante des années 1950-1960 voyait dans '
                    'l’inflation un instrument de réduction du chômage. L’enchaînement '
                    'annoncé, puis sa contestation, se suivent étape par étape.',
                    [('En 1958, Alban Phillips observe une relation inverse entre la '
                      'croissance des salaires nominaux et le chômage.',
                      'Parce que son étude empirique sur le Royaume-Uni, de 1861 à 1957, '
                      'montre que les salaires montent quand le chômage baisse.'),
                     ('Samuelson et Solow confirment la relation pour les États-Unis.',
                      'Parce qu’en période de croissance l’inflation est élevée et le '
                      'chômage faible, et inversement en période de crise.'),
                     ('On en déduit qu’une inflation modérée peut faire baisser le '
                      'chômage.',
                      'Parce que l’inflation réduit les salaires réels, ce qui conduit les '
                      'entreprises à embaucher davantage.'),
                     ('Friedman objecte que cela ne vaut qu’à court terme.',
                      'Parce que les salariés sont alors victimes d’illusion monétaire : '
                      'les prix montent mais ils ne voient pas tout de suite que leur '
                      'salaire réel baisse.'),
                     ('À long terme, l’illusion disparaît et la courbe devient '
                      'verticale.',
                      'Parce que les salariés demandent des hausses nominales, les '
                      'entreprises relèvent leurs prix, et le chômage revient à son niveau '
                      'naturel.'),
                     ('Les années 1970 tranchent empiriquement.',
                      'Parce que le choc pétrolier fait monter les coûts : les firmes '
                      'licencient, et l’on obtient inflation et chômage simultanément — '
                      'c’est la stagflation.')],
                    'La stagflation détruit expérimentalement la courbe de Phillips : '
                    'l’inflation n’a pas fait baisser le chômage, les deux ont augmenté '
                    'ensemble. Pour les monétaristes, c’est normal : les agents ne sont '
                    'plus victimes d’illusion monétaire, ils anticipent, et la politique '
                    'monétaire ne marche plus.',
                    hyp=['Si les agents sont victimes d’illusion monétaire, la relation de '
                         'Phillips tient : c’est l’hypothèse implicite des politiques des '
                         'années 1960.',
                         'Si le choc est un choc d’offre et non de demande, la relation '
                         's’inverse : les coûts montent, l’emploi baisse et les prix '
                         'montent en même temps.'],
                    pts=['Phillips (1958) : étude du Royaume-Uni, 1861-1957.',
                         'Samuelson et Solow confirment pour les États-Unis.',
                         'Stagflation des années 1970 : inflation et chômage ensemble.']),
               'Alban W PHILLIPS',
               schemas=['s5']),
        C.sous('L’hélicoptère monétaire',
               notion('L’hélicoptère monétaire consiste à créer de la monnaie et à la '
                      'distribuer directement aux agents non financiers — ménages ou '
                      'État — sans passer par les banques commerciales. Friedman l’évoque '
                      'face à l’inefficacité des instruments traditionnels.',
                      dist=('Hélicoptère monétaire et quantitative easing',
                            'Le QE injecte la monnaie dans le système bancaire, en '
                            'espérant qu’elle en ressorte sous forme de crédit. '
                            'L’hélicoptère la verse directement aux ménages ou finance une '
                            'dépense publique : il cherche à stimuler immédiatement la '
                            'demande, sans dépendre du comportement des banques.'),
                      ex='L’idée vise à contourner la trappe à liquidité : même avec des '
                         'taux très bas, les banques n’accordent pas de crédits et les '
                         'agents n’investissent pas, de sorte que la politique monétaire '
                         'devient inefficace.',
                      note='Les limites sont lourdes : risque élevé d’inflation, remise en '
                           'cause de l’indépendance de la banque centrale, et confusion '
                           'entre politique monétaire et politique budgétaire — décider qui '
                           'reçoit combien est une décision politique, et financer l’État '
                           'directement est une monétisation de la dette, interdite dans '
                           'l’Union européenne. S’ajoute un aléa moral public : si l’État '
                           'sait que la banque centrale peut financer ses dépenses, il n’a '
                           'plus d’incitation à maîtriser son déficit. L’hélicoptère '
                           'monétaire reste donc une solution surtout théorique.'),
               'l helicoptere monetaire'),
    ))

# ======================================== 4. politique monétaire
C.zone('Les objectifs de la politique monetaire')
C.branche(
    'La politique monétaire : objectifs, taux, canaux',
    partie(
        'La politique monétaire ne se limite pas à fixer un taux : elle encadre les '
        'conditions générales de circulation de la monnaie. Cette partie expose ses '
        'objectifs, ses trois taux directeurs, les canaux par lesquels elle agit, et '
        'l’élargissement contemporain de ses missions.',
        ['Les objectifs viennent d’abord : stabilité des prix, croissance, stabilité '
         'financière.',
         'Les nouveaux rôles discutés par Éric Monnet élargissent ensuite la liste.',
         'Les trois taux directeurs et le corridor donnent les instruments '
         'conventionnels.',
         'Les canaux de transmission concluent en montrant par quels chemins un taux '
         'directeur atteint les prix.']),
    'Les objectifs de la politique monetaire',
    schemas=['s6'],
    sous=(
        C.sous('Les objectifs de la banque centrale',
               notion('La politique monétaire poursuit trois objectifs : la stabilité des '
                      'prix, la croissance de la production et la stabilité financière. Le '
                      'premier est l’objectif traditionnel et central : si la création '
                      'monétaire et le crédit progressent trop vite par rapport à la '
                      'production, des tensions inflationnistes apparaissent. Dans la zone '
                      'euro, la BCE vise une inflation autour de 2 % à moyen terme.',
                      dist=('Objectif de prix et objectif de stabilité financière',
                            'Le premier porte sur l’inflation, le second sur la solidité du '
                            'système : prêteur en dernier ressort, soutien à la liquidité '
                            'bancaire, stabilisation des marchés en crise, prévention du '
                            'risque systémique. La banque centrale n’est donc plus '
                            'seulement une institution anti-inflation.'),
                      ex='La chaîne fondamentale résume l’action : taux directeurs, puis '
                         'conditions du crédit, puis création monétaire, puis demande '
                         'globale, puis inflation et activité. Un crédit trop dynamique '
                         'fait monter la masse monétaire, donc la demande, donc les prix.'),
               'Les objectifs de la politique monetaire'),
        C.sous('Éric Monnet : la banque providence',
               auteur('Éric Monnet publie en 2021 La Banque Providence, où il propose de '
                      'démocratiser les banques centrales et la monnaie. Sa thèse est que '
                      'la banque centrale contemporaine tend à devenir un acteur plus large '
                      'de la gouvernance économique.',
                      'Le raisonnement part du constat que les missions se sont élargies de '
                      'fait. À la stabilité des prix, au soutien de la croissance et à la '
                      'stabilité financière, Monnet ajoute trois rôles possibles : '
                      'accompagner la transition écologique, créer une monnaie numérique de '
                      'banque centrale, et prendre en charge la dette publique. Ce dernier '
                      'point rejoint un débat ravivé par Stephanie Kelton, Le mythe du '
                      'déficit (2021), qui redécouvre la théorie monétaire moderne. Celle-'
                      'ci reprend les idées d’Abba Lerner (1943) : l’État doit se mettre au '
                      'service de la prospérité économique, la dette publique étant '
                      'secondaire, puisqu’il n’existe pas de contrainte financière à la '
                      'dépense publique tant que l’État peut créer de la monnaie. Le seul '
                      'blocage serait réel, non monétaire.',
                      'Si les missions de la banque centrale s’élargissent, la question de '
                      'son indépendance se repose : plus elle agit sur la transition '
                      'écologique ou la dette publique, plus ses décisions deviennent '
                      'politiques, ce qui appelle précisément la démocratisation que Monnet '
                      'propose.',
                      pts=['La Banque Providence (2021) : démocratiser les banques '
                           'centrales.',
                           'Trois rôles nouveaux : transition écologique, MNBC, dette '
                           'publique.',
                           'Kelton, Le mythe du déficit (2021), et Lerner (1943) : la '
                           'théorie monétaire moderne.']),
               'Eric Monnet La Banque Providence'),
        C.sous('Les trois taux directeurs et le corridor',
               notion('Avant 2008, la politique monétaire repose sur des instruments '
                      'conventionnels centrés sur trois taux directeurs. Le taux de '
                      'facilité de dépôt est celui auquel les banques placent leurs '
                      'liquidités auprès de la banque centrale : il constitue le taux '
                      'plancher. Le taux de facilité de prêt est celui auquel elles '
                      'empruntent à très court terme : il constitue le taux plafond. Le '
                      'taux de refinancement, taux du crédit à une semaine, est le '
                      'principal signal monétaire.',
                      dist=('Les deux taux de facilité et le taux de refinancement',
                            'Les deux premiers bornent le marché : ils encadrent les taux '
                            'du marché interbancaire, formant le corridor des taux '
                            'directeurs. Le troisième n’est pas une borne mais une '
                            'orientation : c’est lui que la banque centrale modifie pour '
                            'envoyer un signal.'),
                      ex='Si le taux de facilité de dépôt est élevé, les banques peuvent '
                         'préférer placer leur argent plutôt que prêter : le plancher '
                         'devient une alternative au crédit, ce qui explique le recours '
                         'ultérieur aux taux négatifs.',
                      note='Le corridor permet d’orienter les échanges de liquidités entre '
                           'banques, de stabiliser le marché interbancaire et de '
                           'transmettre efficacement la politique monétaire.'),
               'Les trois taux directeurs'),
        C.sous('Les canaux de transmission',
               meca('Un taux directeur n’atteint pas directement les prix : il passe par '
                    'quatre canaux, qui agissent en parallèle et peuvent se renforcer ou '
                    'se contrarier.',
                    [('Le canal des taux d’intérêt : la baisse des taux directeurs fait '
                      'baisser les taux bancaires.',
                      'Parce que le crédit devient moins coûteux, ce qui soutient la '
                      'consommation et l’investissement, donc la demande, donc '
                      'potentiellement les prix.'),
                     ('Le canal du prix des actifs : la baisse des taux fait monter le '
                      'prix des obligations déjà émises.',
                      'Parce qu’elles deviennent plus attractives que les nouvelles : les '
                      'détenteurs d’actifs se sentent plus riches, ce qui produit un effet '
                      'richesse soutenant la demande.'),
                     ('Le canal des anticipations : la banque centrale annonce '
                      'l’orientation future de ses taux.',
                      'Parce que la communication modifie les anticipations : elle rassure '
                      'les marchés, réduit l’incertitude et ancre les anticipations '
                      'd’inflation — c’est la forward guidance.'),
                     ('Le canal du taux de change : une hausse des taux attire les '
                      'capitaux étrangers.',
                      'Parce que la monnaie tend alors à s’apprécier, ce qui rend les '
                      'exportations moins compétitives ; une baisse produit l’effet '
                      'inverse.')],
                    'La politique monétaire a donc des effets internes et '
                    'internationaux, et les anticipations sont devenues un instrument à '
                    'part entière. Ce cadre fonctionne tant que les taux peuvent être '
                    'librement ajustés : c’est précisément ce qui cesse après 2008.',
                    hyp=['Si les taux sont déjà proches de zéro, le premier canal se '
                         'ferme : la banque centrale perd l’essentiel de sa marge '
                         'd’action.',
                         'Si les banques ne transmettent pas la baisse des taux '
                         'directeurs à leurs clients, le canal du crédit se bouche, même '
                         'avec des taux directeurs très bas.'],
                    pts=['Quatre canaux : taux d’intérêt, prix des actifs, anticipations, '
                         'taux de change.',
                         'Forward guidance : la communication comme instrument.']),
               'Le canal des taux d interet',
               schemas=['s6']),
    ))

# ======================================== 5. 2008 et PMNC
C.zone('La rupture de 2008')
C.branche(
    '2008 et les politiques non conventionnelles',
    partie(
        'La crise de 2008 ferme le canal principal de la politique monétaire : les taux '
        'tombent à zéro et baisser davantage ne suffit plus. Cette partie expose la '
        'trappe à liquidité, puis les instruments inventés pour en sortir.',
        ['La trappe à liquidité vient d’abord : elle explique pourquoi les instruments '
         'classiques cessent d’agir.',
         'Le quantitative easing est la première réponse : agir sur la quantité plutôt '
         'que sur le prix de la monnaie.',
         'Le qualitative easing agit ensuite sur la composition du bilan plutôt que sur '
         'sa taille.',
         'Les taux négatifs concluent : une tentative de forcer la circulation de la '
         'monnaie, dont la limite est l’aléa moral.']),
    'La rupture de 2008',
    schemas=['s7'],
    sous=(
        C.sous('La trappe à liquidité',
               meca('La crise de 2008 est à la fois immobilière, bancaire, financière puis '
                    'économique. Elle provoque une chute de la confiance, un blocage du '
                    'crédit, l’effondrement de certains actifs, une récession et une montée '
                    'du chômage. Les banques centrales baissent fortement leurs taux, puis '
                    'se heurtent à une limite.',
                    [('Les taux directeurs sont ramenés très près de zéro.',
                      'Parce que c’est l’instrument conventionnel : baisser le prix de la '
                      'monnaie pour relancer le crédit.'),
                     ('Les agents préfèrent pourtant conserver des liquidités.',
                      'Parce que l’incertitude est telle que détenir de la monnaie vaut '
                      'mieux que s’engager : la préférence pour la liquidité devient '
                      'absolue.'),
                     ('Les banques restent prudentes et n’accordent pas de crédits.',
                      'Parce que la solvabilité des emprunteurs est douteuse et que leurs '
                      'propres bilans sont fragilisés.'),
                     ('L’investissement ne repart pas suffisamment.',
                      'Parce que la demande anticipée est faible : le crédit bon marché ne '
                      'crée pas de débouchés.'),
                     ('Baisser encore les taux ne sert plus à rien.',
                      'Parce que le taux ne peut guère descendre sous zéro sans que les '
                      'agents préfèrent détenir des billets : c’est la trappe à '
                      'liquidité.')],
                    'La politique monétaire conventionnelle devient donc moins efficace, et '
                    'les banques centrales doivent se tourner vers des politiques dites non '
                    'conventionnelles, dont l’objectif est de rétablir la liquidité, de '
                    'débloquer le crédit, d’éviter la déflation, de stabiliser les marchés '
                    'et de soutenir l’activité.',
                    hyp=['Si la demande de crédit reprend, la trappe se referme et les '
                         'instruments conventionnels redeviennent efficaces.',
                         'Si les agents anticipent une déflation, la trappe se renforce : '
                         'attendre devient rationnel, puisque les prix baisseront.'],
                    pts=['2008 : crise immobilière, bancaire, financière puis '
                         'économique.',
                         'Trappe à liquidité : les taux bas ne relancent plus le crédit.']),
               'La trappe a liquidite'),
        C.sous('Le quantitative easing',
               notion('Le quantitative easing consiste en des achats massifs de titres par '
                      'la banque centrale, obligations publiques comme privées. Les effets '
                      'recherchés sont l’injection de liquidité, la hausse du prix des '
                      'titres, la baisse des taux à moyen et long terme, le soutien au '
                      'crédit et à l’investissement, et la lutte contre la déflation. La '
                      'banque centrale augmente ainsi la taille de son bilan.',
                      dist=('Agir sur le prix et agir sur la quantité',
                            'La politique conventionnelle fixe le prix de la monnaie, le '
                            'taux directeur. Le QE agit sur les quantités : la banque '
                            'centrale intervient directement sur les marchés de titres, '
                            'au lieu de se contenter d’envoyer un signal de taux.'),
                      ex='Le mécanisme passe par le prix des titres : en les achetant '
                         'massivement, la banque centrale en fait monter le cours, ce qui '
                         'fait baisser leur rendement, donc les taux longs auxquels se '
                         'financent les États et les entreprises.'),
               'Le Quantitative Easing QE',
               schemas=['s7']),
        C.sous('Le qualitative easing',
               notion('Le qualitative easing consiste à modifier la composition du bilan de '
                      'la banque centrale, et non seulement sa taille. Elle achète des '
                      'actifs plus risqués contre des titres moins risqués qu’elle revend, '
                      'élargit les garanties qu’elle accepte, et réalloue son '
                      'portefeuille.',
                      dist=('Quantitative et qualitative easing',
                            'Le premier gonfle le bilan : la banque centrale détient plus '
                            'd’actifs. Le second en change la nature à taille constante : '
                            'elle accepte de porter des risques que le marché ne veut plus '
                            'porter. Le levier est la qualité des actifs, non leur '
                            'volume.'),
                      ex='Élargir les garanties acceptées en refinancement permet aux '
                         'banques d’apporter des titres qu’elles n’auraient pas pu '
                         'mobiliser autrement : la liquidité revient sans que la banque '
                         'centrale ait acheté davantage.'),
               'Le Qualitative Easing'),
        C.sous('Les taux négatifs et l’aléa moral',
               notion('Certaines banques centrales ont utilisé des taux négatifs, '
                      'notamment sur la facilité de dépôt, afin d’inciter les banques à ne '
                      'pas thésauriser leurs liquidités, à prêter davantage et à faire '
                      'circuler la monnaie. La mesure vise les banques, et non directement '
                      'les ménages.',
                      dist=('Taux nul et taux négatif',
                            'À taux nul, placer ses liquidités auprès de la banque '
                            'centrale ne rapporte rien ; à taux négatif, cela coûte. Le '
                            'raisonnement est de rendre l’immobilisation plus coûteuse que '
                            'le prêt, pour rouvrir le canal du crédit.'),
                      ex='La limite générale des politiques non conventionnelles est '
                         'l’aléa moral : si les acteurs savent que la banque centrale '
                         'soutiendra les marchés, ils peuvent prendre des risques '
                         'excessifs, ce qui accroît la fragilité du système.'),
               'Les taux negatifs',
               schemas=['s8']),
    ))

# ======================================== 6. économie de marchés financiers
C.zone('UNE ECONOMIE DE MARCHES FINANCIERS')
C.branche(
    'D’une économie d’endettement aux marchés financiers',
    partie(
        'Le financement peut être intermédié, assuré par les banques, ou direct, assuré '
        'par les marchés. Cette partie suit le basculement du premier vers le second, '
        'puis le nuance : les banques n’ont pas disparu, elles sont entrées sur les '
        'marchés.',
        ['On part de la question préalable : pourquoi les agents détiennent-ils des '
         'titres ?',
         'Les types de marchés précisent ensuite où et comment ces titres s’échangent.',
         'La Bourse apparaît alors comme l’institution centrale du financement direct.',
         'La thèse de Hicks formule le basculement, et la règle des 3D de Bourguinat en '
         'donne les causes, depuis les années 1980.']),
    'UNE ECONOMIE DE MARCHES FINANCIERS',
    schemas=['s9'],
    sous=(
        C.sous('Pourquoi détenir des titres ?',
               notion('Trois raisons conduisent à détenir un titre. Pour obtenir un '
                      'revenu : les obligations procurent des revenus fixes sous forme '
                      'd’intérêts ou de coupons, les actions des revenus variables sous '
                      'forme de dividendes, selon les résultats. Pour réaliser une '
                      'plus-value, en revendant plus cher. Pour spéculer, à la hausse en '
                      'achetant pour revendre, ou à la baisse en pariant sur un recul.',
                      dist=('Placement et spéculation',
                            'Le placement cherche un rendement : on détient le titre pour '
                            'ce qu’il rapporte. La spéculation cherche une variation de '
                            'prix : on prend une position, à la hausse ou à la baisse, par '
                            'vente à découvert, marché à terme ou produit dérivé. Le même '
                            'titre sert aux deux.'),
                      ex='Le marché ne sert donc pas seulement à financer : il permet '
                         'aussi d’arbitrer, de couvrir des risques et de spéculer. C’est '
                         'ce qui explique que son volume excède largement les besoins de '
                         'financement de l’économie.'),
               'Pourquoi detenir des titres'),
        C.sous('Les types de marchés financiers',
               notion('Le marché au comptant correspond à une transaction immédiate : '
                      'paiement et livraison du titre sont proches dans le temps. Le marché '
                      'à terme correspond à une transaction conclue aujourd’hui mais '
                      'exécutée à une date future, le prix pouvant être fixé à l’avance. Le '
                      'marché de gré à gré, ou OTC, est un marché non centralisé, négocié '
                      'bilatéralement, moins transparent et plus souple.',
                      dist=('Marché organisé et marché de gré à gré',
                            'Le marché organisé a une place boursière, des règles de '
                            'cotation et une surveillance ; le marché OTC n’en a pas '
                            'forcément : la négociation est bilatérale. Il offre plus de '
                            'souplesse et des produits sur mesure, mais il est plus '
                            'difficile à surveiller et peut accroître le risque '
                            'systémique.'),
                      ex='Le service de règlement différé permet de différer le règlement '
                         'd’une opération boursière : il donne un effet de levier et '
                         'permet de prendre position sans paiement immédiat intégral. '
                         'C’est un outil révélateur d’une logique tournée vers '
                         'l’anticipation et la spéculation.'),
               'Les principaux types de marches financiers'),
        C.sous('La Bourse',
               fait('La Bourse est un marché organisé où s’échangent des titres '
                    'financiers. Elle permet l’émission de titres, organise leur cotation, '
                    'assure la liquidité des actifs, facilite la rencontre entre offreurs '
                    'et demandeurs de capitaux et fournit une information de prix. La '
                    'Bourse de Paris est créée en 1724 ; Euronext se construit à partir de '
                    '2000, avec l’intégration de Lisbonne, du LIFFE et d’Athènes en 2002.',
                    'Les repères historiques servent un argument : la concentration et '
                    'l’internationalisation des places boursières accompagnent le '
                    'basculement vers une économie de marchés financiers. Pour être cotée, '
                    'une entreprise doit généralement être une société anonyme, fournir une '
                    'information financière transparente, respecter des obligations de '
                    'publication et accepter une surveillance des marchés : la contrepartie '
                    'de l’accès au financement direct est la transparence.',
                    pts=['1724 : création de la Bourse de Paris.',
                         '2002 : intégration de Lisbonne, du LIFFE et d’Athènes à '
                         'Euronext.',
                         'Conditions de cotation : transparence et surveillance.']),
               'La Bourse institution centrale'),
        C.sous('Hicks : de l’endettement aux marchés',
               auteur('John Hicks soutient que l’on est passé d’une économie '
                      'd’endettement à une économie de marchés financiers. Dans la '
                      'première, le financement est dominé par les banques, le crédit joue '
                      'un rôle central et l’intermédiation bancaire est forte. Dans la '
                      'seconde, le financement se fait de plus en plus par émission de '
                      'titres, les marchés de capitaux et la Bourse prenant une place '
                      'accrue.',
                      'L’opposition reste utile mais doit être nuancée, et le cours le fait '
                      'explicitement : les banques n’ont pas disparu. Elles prêtent '
                      'toujours, mais elles achètent aussi des titres, interviennent sur '
                      'les marchés, titrisent, gèrent des portefeuilles. On ne passe donc '
                      'pas d’un monde bancaire à un monde sans banques : on parle plutôt '
                      'd’intermédiation de marché, où les marchés prennent de l’importance '
                      'tandis que les banques restent centrales, en y intervenant '
                      'elles-mêmes.',
                      'Le passage à une économie de marchés financiers ne signifie pas la '
                      'disparition du système bancaire, mais une transformation profonde '
                      'des modalités de financement. C’est la formulation la plus sûre '
                      'pour traiter un sujet sur la financiarisation sans tomber dans '
                      'l’opposition simple entre banques et marchés.',
                      pts=['Économie d’endettement : crédit bancaire dominant.',
                           'Économie de marchés financiers : émission de titres '
                           'dominante.',
                           'Intermédiation de marché : les banques entrent sur les '
                           'marchés.']),
               'La these de John Hicks',
               schemas=['s9']),
        C.sous('Bourguinat : la règle des 3D',
               auteur('Henri Bourguinat, dans Les vertiges de la finance internationale '
                      '(1987), résume par la règle des 3D la transformation des marchés '
                      'financiers depuis les années 1980 : désintermédiation, '
                      'déréglementation, décloisonnement.',
                      'La désintermédiation désigne le recul du passage obligé par le '
                      'crédit bancaire : les agents se financent directement par émission '
                      'de titres. La déréglementation désigne la levée des contraintes qui '
                      'encadraient l’activité financière, ce que le cours range parmi les '
                      'traits de la globalisation financière. Le décloisonnement désigne la '
                      'disparition des frontières entre compartiments — entre marchés '
                      'nationaux, entre marché monétaire et marché financier, entre '
                      'métiers bancaires. Les trois mouvements se renforcent : ouverture '
                      'internationale des capitaux, innovation financière, montée de '
                      'nouveaux acteurs, et instabilité accrue.',
                      'La règle des 3D permet de comprendre le basculement général des '
                      'marchés depuis les années 1980 : elle fournit les causes du '
                      'mouvement que Hicks décrit, et elle explique pourquoi l’instabilité '
                      'en est une conséquence et non un accident.',
                      pts=['Les vertiges de la finance internationale (1987).',
                           'Trois D : désintermédiation, déréglementation, '
                           'décloisonnement.',
                           'Conséquence annoncée : une instabilité accrue.']),
               'la regle des 3D de Bourguinat'),
    ))

# ======================================== 7. risque systémique
C.zone('Depuis les annees 2000')
C.branche(
    'Complexité financière et risque systémique',
    partie(
        'Depuis les années 2000, la finance devient plus complexe, plus globale et plus '
        'risquée. Cette partie expose les instruments de cette complexité, puis montre '
        'comment ils transforment un défaut local en crise mondiale.',
        ['Le shadow banking vient d’abord : une finance qui fait le métier des banques '
         'sans leurs règles.',
         'Les CDO et les CDS suivent : deux innovations qui dispersent le risque et '
         'permettent de parier sur la faillite.',
         'La titrisation donne le mécanisme général : transformer des créances en titres '
         'négociables.',
         'Les institutions Too Big To Fail concluent, en reliant concentration, aléa '
         'moral et socialisation des pertes.']),
    'Depuis les annees 2000',
    schemas=['s7'],
    sous=(
        C.sous('Le shadow banking system',
               notion('Le shadow banking system désigne l’ensemble des activités de '
                      'financement réalisées en dehors du système bancaire traditionnel ou '
                      'à sa périphérie : fonds monétaires, véhicules de titrisation, '
                      'structures non bancaires, intermédiaires peu ou moins régulés. '
                      'C’est une finance de l’ombre, moins visible et parfois moins '
                      'encadrée.',
                      dist=('Banque et acteur du shadow banking',
                            'Les deux créent de la liquidité, transforment les maturités et '
                            'prennent des risques comparables. La différence n’est pas '
                            'dans l’activité mais dans le régime : les acteurs du shadow '
                            'banking ne sont pas soumis aux mêmes règles prudentielles.'),
                      ex='Les marchés de gré à gré nourrissent ce mouvement : ils se '
                         'développent parce qu’ils offrent souplesse, produits sur mesure, '
                         'rapidité et contournement partiel des contraintes des marchés '
                         'organisés — mais ils sont plus difficiles à surveiller.'),
               'Le shadow banking system'),
        C.sous('CDO et CDS',
               notion('Les CDO, Collateralized Debt Obligations, sont des produits '
                      'construits à partir d’un panier de dettes — crédits immobiliers, '
                      'prêts bancaires, autres créances — regroupées puis transformées en '
                      'titres négociables. Les CDS, Credit Default Swaps, sont des produits '
                      'dérivés fonctionnant comme une assurance contre le risque de défaut : '
                      'le détenteur d’une créance paie une prime et est indemnisé si '
                      'l’emprunteur fait défaut.',
                      dist=('CDO et CDS',
                            'Le CDO transforme une dette en titre : il déplace la créance. '
                            'Le CDS laisse la créance où elle est et en assure le risque : '
                            'il déplace le risque. Le premier dilue, le second transfère.'),
                      ex='Les CDO sont dangereux par leur opacité — l’investisseur ne voit '
                         'plus la qualité réelle des créances, mélange de titres peu et '
                         'très risqués — et par la diffusion mondiale du risque, puisqu’ils '
                         'sont vendus partout : quand les défauts augmentent, comme sur les '
                         'subprimes, la crise se propage vite.',
                      note='Les CDS sont devenus dangereux parce qu’on peut en acheter sans '
                           'posséder l’obligation : on peut donc parier sur la faillite '
                           'd’une entreprise ou d’un État. Trois risques en découlent : la '
                           'spéculation sur la faillite, l’effet de contagion si beaucoup '
                           'd’acteurs sont liés, et le risque systémique si le vendeur du '
                           'CDS est lui-même incapable d’indemniser — ce qui a rendu '
                           'certains acteurs très fragiles en 2008.'),
               'CDO et CDS'),
        C.sous('La titrisation',
               meca('La titrisation consiste à transformer des créances, souvent '
                    'bancaires, en titres négociables. Le mécanisme comporte quatre temps, '
                    'et chacun déplace le risque un peu plus loin de celui qui l’a créé.',
                    [('Une banque détient des créances, par exemple des prêts '
                      'immobiliers.',
                      'Parce qu’elle a accordé des crédits : ces créances immobilisent son '
                      'bilan et consomment ses fonds propres.'),
                     ('Elle les regroupe et les cède à un véhicule financier.',
                      'Parce qu’elle veut sortir une partie des créances de son bilan et '
                      'récupérer des liquidités.'),
                     ('Le véhicule émet des titres vendus à des investisseurs.',
                      'Parce que le risque est ainsi transféré à qui accepte de le porter, '
                      'contre rémunération.'),
                     ('La banque peut financer de nouveaux crédits.',
                      'Parce que son bilan est allégé : la capacité de financement '
                      'augmente, et avec elle le volume de crédit distribué.')],
                    'L’avantage est réel : la titrisation accroît la liquidité et la '
                    'capacité de financement de l’économie. Le risque l’est aussi : elle '
                    'dilue la responsabilité, puisque celui qui accorde le crédit n’en '
                    'porte plus le risque, rend les risques moins lisibles et favorise les '
                    'bulles, comme en 2007-2008.',
                    hyp=['Si celui qui accorde le crédit conserve une part du risque, '
                         'l’incitation à sélectionner les emprunteurs demeure : la dilution '
                         'de responsabilité est l’élément décisif du mécanisme.',
                         'Si les acheteurs de titres savent évaluer le panier de créances, '
                         'l’opacité disparaît : c’est précisément ce que les CDO rendent '
                         'impossible.'],
                    pts=['Objectifs : sortir des créances du bilan, récupérer des '
                         'liquidités, transférer le risque.',
                         'Risque : dilution de la responsabilité et bulles.']),
               'La titrisation',
               schemas=['s7']),
        C.sous('Too Big To Fail et aléa moral',
               meca('Les institutions Too Big To Fail sont de très grandes institutions '
                    'financières dont la faillite provoquerait des dégâts systémiques '
                    'majeurs. L’enchaînement qui en fait un problème se déroule en quatre '
                    'temps.',
                    [('Certaines institutions sont si grandes et si centrales que leur '
                      'faillite menacerait le système.',
                      'Parce qu’elles sont au cœur du système bancaire, des paiements et '
                      'du crédit : leur chute atteindrait l’économie réelle.'),
                     ('Elles sont donc perçues comme implicitement protégées.',
                      'Parce que les pouvoirs publics ne pourraient pas les laisser '
                      'tomber : la garantie n’a pas besoin d’être écrite pour être '
                      'anticipée.'),
                     ('Cette protection anticipée modifie leur comportement.',
                      'Parce que si les acteurs pensent qu’ils seront sauvés, ils prennent '
                      'trop de risques et sous-estiment les conséquences : c’est l’aléa '
                      'moral.'),
                     ('En cas de crise, les pertes sont en partie supportées par la '
                      'collectivité.',
                      'Parce que les banques centrales et les États interviennent : les '
                      'profits restent privés, les pertes sont socialisées.')],
                    'La concentration financière produit donc un cercle : plus une '
                    'institution est grande, plus elle est protégée ; plus elle est '
                    'protégée, plus elle peut prendre de risques ; plus elle prend de '
                    'risques, plus sa chute serait coûteuse. C’est l’argument central des '
                    'politiques prudentielles postérieures à 2008.',
                    hyp=['Si une procédure crédible de résolution ordonnée existe, la '
                         'garantie implicite disparaît et l’aléa moral se réduit.',
                         'Si les exigences de fonds propres augmentent avec la taille, le '
                         'coût de la protection est reporté sur celui qui en bénéficie.'],
                    pts=['Risque systémique : la chute d’un grand acteur contamine le '
                         'système.',
                         'Aléa moral : la protection anticipée encourage la prise de '
                         'risque.',
                         'Socialisation des pertes : profits privés, pertes collectives.']),
               'Too Big To Fail'),
    ))

# ============================================================== schémas
C.schema('s1', 'Repères : de la monnaie métallique aux marchés financiers', 'frise',
         frise([('vers 350 av. n. è.', 'Aristote énonce les trois fonctions de la '
                                       'monnaie : unité de compte, moyen d’échange, '
                                       'réserve de valeur.'),
                ('1716-1720', 'Système de John Law : Banque Générale, Compagnie du '
                              'Mississippi, puis effondrement et retour à la monnaie '
                              'métallique.'),
                ('1724', 'Création de la Bourse de Paris.'),
                ('jusqu’en 1914', 'La livre sterling est la monnaie internationale, avec '
                                  'la bourse de Londres.'),
                ('1945', 'Loi bancaire : les banques de dépôts travaillent sur des '
                         'échéances inférieures à deux ans.'),
                ('1958', 'Phillips observe la relation inverse entre salaires nominaux et '
                         'chômage au Royaume-Uni.'),
                ('1987', 'Bourguinat publie Les vertiges de la finance internationale et '
                         'formule la règle des 3D.'),
                ('1999 et 2002', 'Monnaie unique puis billets en euros : une seule '
                                 'politique monétaire remplace quinze.'),
                ('2008', 'Crise systémique, trappe à liquidité et passage aux politiques '
                         'non conventionnelles.'),
                ('2021', 'Monnet, La Banque Providence, et Kelton, Le mythe du déficit : '
                         'les missions des banques centrales en débat.'),
                ]),
         'La frise montre deux rythmes superposés : les formes de la monnaie se '
         'dématérialisent lentement, tandis que les crises — 1720, 2008 — provoquent des '
         'ruptures brusques dans la façon de la gouverner. Les deux dates de 1987 et de '
         '2008 encadrent le basculement vers la finance de marché.',
         'Monnaie un actif liquide')

C.schema('s2', 'Les trois agrégats monétaires', 'compare',
         compare(['M1', 'M2', 'M3'],
                 [('Contenu',
                   ['Billets et comptes courants',
                    'M1 + épargne courte : livrets, dépôts à terme',
                    'M2 + placements monétaires : OPCVM, bons du Trésor']),
                  ('Degré de liquidité',
                   ['Immédiatement disponible, sans délai ni coût',
                    'Disponible avec un délai',
                    'Disponible après cession du placement']),
                  ('Rôle dans la mesure',
                   ['La monnaie au sens strict',
                    'La monnaie et la quasi-monnaie',
                    'L’agrégat large, cible de la banque centrale']),
                  ('Usage',
                   ['Régler les échanges courants',
                    'Épargner en restant mobilisable',
                    'Placer sur le marché monétaire']),
                  ]),
         'Lisez les colonnes comme trois cercles emboîtés : chacun contient le précédent '
         'et y ajoute des actifs moins liquides. La dernière ligne de M3 est la plus '
         'importante : quand on dit que la banque centrale contrôle la masse monétaire, '
         'c’est de M3 qu’il s’agit.',
         'Pour mesurer la masse monetaire')

C.schema('s3', 'Comment une banque crée de la monnaie', 'chaine',
         chaine([
             ('Un agent non bancaire demande un crédit',
              'Un ménage, une entreprise ou le Trésor public a un besoin de '
              'financement.'),
             ('La banque crédite le compte du client',
              'Elle inscrit la somme au passif : la monnaie est créée par un jeu '
              'd’écritures, sans dépôt préalable.'),
             ('Elle inscrit simultanément une créance à son actif',
              'Toute monnaie créée a une contrepartie : créance sur l’économie, sur '
              'l’étranger ou sur le Trésor public.'),
             ('Le client dépense la somme : elle circule dans l’économie',
              'La monnaie scripturale passe de compte en compte, chez la même banque ou '
              'chez une autre.'),
             ('La banque doit couvrir retraits et réserves obligatoires',
              'Elle se procure la monnaie centrale nécessaire sur le marché '
              'interbancaire ou auprès de la banque centrale.'),
             ('Le remboursement du crédit détruit la monnaie',
              'La créance s’éteint : la masse monétaire ne croît que si les crédits '
              'nouveaux dépassent les remboursements.'),
         ]),
         'Le maillon 2 est le cœur du mécanisme : « les crédits font les dépôts », et non '
         'l’inverse. Le maillon 6 est celui qu’on oublie : la création monétaire est '
         'réversible, ce qui explique qu’une masse monétaire puisse se contracter.',
         'Les credits font les depots')

C.schema('s4', 'Multiplicateur ou diviseur : qui décide de la quantité de monnaie ?',
         'compare',
         compare(['Multiplicateur de crédit', 'Diviseur de crédit'],
                 [('Sens du mécanisme',
                   ['Monnaie centrale puis masse monétaire',
                    'Masse monétaire puis monnaie centrale']),
                  ('Point de départ',
                   ['La banque centrale fixe la base monétaire',
                    'Un agent demande un crédit']),
                  ('Rôle des banques commerciales',
                   ['Elles prêtent ce qui reste après retraits et réserves',
                    'Elles prêtent ce que les agents veulent emprunter']),
                  ('Rôle de la banque centrale',
                   ['Elle commande : réserves obligatoires et base monétaire',
                    'Elle suit : elle fournit les réserves nécessaires']),
                  ('Nature de la monnaie',
                   ['Exogène : décidée hors de l’économie',
                    'Endogène : née de la demande de crédit']),
                  ('Filiation',
                   ['Courant monétariste, Currency School',
                    'Courant keynésien, Banking School']),
                  ]),
         'La dernière ligne est la plus utile : le débat technique est en réalité un '
         'débat sur le pouvoir monétaire, et il remonte au XIXᵉ siècle. Dans l’exemple du '
         'cours, 100 de monnaie centrale donnent 500 de monnaie scripturale si les agents '
         'retirent 20 % en billets.',
         'Le mecanisme du multiplicateur de credit')

C.schema('s5', 'La courbe de Phillips : promesse, objection, démenti', 'chaine',
         chaine([
             ('1958 : Phillips observe une relation inverse entre salaires et chômage',
              'Étude empirique du Royaume-Uni de 1861 à 1957, confirmée par Samuelson et '
              'Solow pour les États-Unis.'),
             ('On en déduit qu’un peu d’inflation peut réduire le chômage',
              'L’inflation fait baisser les salaires réels, donc les entreprises '
              'embauchent.'),
             ('Les gouvernements des années 1960 en font une politique',
              '« Si on accepte un peu d’inflation, on peut réduire le chômage. »'),
             ('Friedman objecte : cela ne tient qu’à court terme',
              'Les salariés sont victimes d’illusion monétaire : ils ne voient pas encore '
              'que leur salaire réel baisse.'),
             ('À long terme, les salariés anticipent et la courbe devient verticale',
              'Ils demandent des hausses nominales, les entreprises relèvent leurs prix, '
              'le chômage revient à son niveau naturel.'),
             ('Les années 1970 donnent le démenti empirique',
              'Le choc pétrolier produit inflation et chômage simultanément : c’est la '
              'stagflation.'),
         ]),
         'Les trois premiers maillons sont la thèse, les trois derniers son '
         'démantèlement. Le point de bascule est le maillon 4 : tout dépend de ce que les '
         'agents savent et anticipent, ce qui fait de l’illusion monétaire l’hypothèse '
         'décisive de tout le débat.',
         'Alban W PHILLIPS')

C.schema('s6', 'Les quatre canaux de la politique monétaire', 'chaine',
         chaine([
             ('La banque centrale baisse ses taux directeurs',
              'Point de départ commun aux quatre canaux : le signal monétaire.'),
             ('Canal des taux : le crédit devient moins coûteux',
              'Les taux bancaires suivent, la consommation et l’investissement '
              'augmentent.'),
             ('Canal du prix des actifs : les obligations déjà émises montent',
              'Elles deviennent plus attractives : les détenteurs se sentent plus riches, '
              'c’est l’effet richesse.'),
             ('Canal des anticipations : l’annonce modifie les comportements',
              'La forward guidance rassure les marchés, réduit l’incertitude et ancre les '
              'anticipations d’inflation.'),
             ('Canal du change : la monnaie tend à se déprécier',
              'Les capitaux étrangers sont moins attirés, ce qui peut améliorer la '
              'compétitivité extérieure.'),
             ('La demande globale augmente, et avec elle les prix',
              'Les quatre canaux convergent sur l’inflation et l’activité : c’est la '
              'chaîne fondamentale.'),
         ]),
         'Les quatre canaux ne sont pas des variantes : ils agissent en parallèle et '
         'peuvent se contrarier. C’est pourquoi le maillon 1 ne garantit pas le '
         'maillon 6 — et pourquoi, après 2008, la fermeture du seul canal des taux a '
         'suffi à paralyser l’ensemble.',
         'Le canal des taux d interet')

C.schema('s7', 'De la titrisation au risque systémique', 'chaine',
         chaine([
             ('Une banque accorde des crédits immobiliers',
              'Point de départ : des créances qui immobilisent son bilan.'),
             ('Elle les titrise : les créances deviennent des titres négociables',
              'Elle les cède à un véhicule financier, récupère des liquidités et peut '
              'prêter davantage.'),
             ('Les titres sont regroupés en CDO et vendus dans le monde entier',
              'Le panier mêle créances peu et très risquées : l’acheteur ne voit plus leur '
              'qualité réelle.'),
             ('Des CDS sont vendus pour assurer ces titres contre le défaut',
              'Et achetés même sans détenir l’obligation : on peut parier sur la faillite '
              'd’un acteur.'),
             ('Les défauts augmentent : les subprimes font défaut',
              'La dilution de responsabilité avait relâché la sélection des '
              'emprunteurs.'),
             ('La perte se propage à tous les détenteurs, partout',
              'Diffusion mondiale du risque : la crise se transmet par les titres, non par '
              'le commerce.'),
             ('Les vendeurs de CDS ne peuvent plus indemniser',
              'Effet de contagion, puis risque systémique : c’est ce qui a rendu certains '
              'acteurs ultra-fragiles en 2008.'),
         ]),
         'Chaque maillon était présenté comme une amélioration : plus de liquidité, un '
         'risque mieux réparti, une assurance disponible. Le maillon 5 révèle le défaut '
         'commun : personne ne portait plus le risque qu’il avait créé.',
         'La titrisation')

C.schema('s8', 'Que peut faire une banque centrale quand les taux sont à zéro ?', 'arbre',
         arbre('Les taux directeurs sont au plancher et le crédit ne repart pas : quelles '
               'voies restent ouvertes ?',
               [('Agir sur la quantité de monnaie',
                 'Le quantitative easing : des achats massifs de titres publics et privés '
                 'injectent de la liquidité, font monter le prix des titres et baisser les '
                 'taux longs.'),
                ('Agir sur la qualité du bilan',
                 'Le qualitative easing : la banque centrale accepte des actifs plus '
                 'risqués et élargit les garanties, portant le risque que le marché '
                 'refuse.'),
                ('Rendre la thésaurisation coûteuse',
                 'Les taux négatifs sur la facilité de dépôt incitent les banques à prêter '
                 'plutôt qu’à placer leurs liquidités auprès de la banque centrale.'),
                ('Agir sur les anticipations',
                 'La forward guidance annonce l’orientation future des taux pour réduire '
                 'l’incertitude et ancrer les anticipations d’inflation.'),
                ('Contourner les banques',
                 'L’hélicoptère monétaire verse la monnaie directement aux ménages ou à '
                 'l’État, mais confond politique monétaire et politique budgétaire : il '
                 'reste théorique.')]),
         'Les quatre premières branches ont été employées après 2008 ; la cinquième est '
         'restée un débat. Toutes partagent la même limite, nommée par le cours : l’aléa '
         'moral, puisque la garantie anticipée d’un soutien encourage la prise de '
         'risque.',
         'Les PMNC')

C.schema('s9', 'Financement bancaire ou financement de marché : qui finance qui',
         'flux',
         flux([('Le financement intermédié : le parcours bancaire',
                [('Ménages', 'dépôts et épargne', 'Banques'),
                 ('Banques', 'crédits', 'Entreprises'),
                 ('Entreprises', 'remboursements et intérêts', 'Banques'),
                 ('Banques', 'refinancement demandé', 'Banque centrale')]),
               ('Le financement direct : le parcours de marché',
                [('Entreprises', 'émission d’actions et d’obligations', 'Marchés'),
                 ('Investisseurs', 'achat de titres', 'Marchés'),
                 ('Marchés', 'capitaux levés', 'Entreprises'),
                 ('Entreprises', 'dividendes et coupons', 'Investisseurs')]),
               ('L’intermédiation de marché : les banques sur les marchés',
                [('Banques', 'titrisation des créances', 'Marchés'),
                 ('Marchés', 'titres vendus', 'Investisseurs'),
                 ('Banques', 'achat de titres pour compte propre', 'Marchés'),
                 ('Banque centrale', 'achats de titres (QE)', 'Marchés')])]),
         'Les deux premiers parcours sont ceux de l’opposition classique de Hicks : la '
         'banque s’interpose, ou bien l’entreprise rencontre directement l’investisseur. '
         'Le troisième est la nuance décisive du cours : les banques n’ont pas disparu, '
         'elles sont entrées sur les marchés, et la banque centrale y est entrée à son '
         'tour après 2008.',
         'La these de John Hicks')
