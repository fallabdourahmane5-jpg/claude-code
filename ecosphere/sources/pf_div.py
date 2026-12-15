# -*- coding: utf-8 -*-
"""Retouches diverses (ensembles 13 et 20) et rédaction de deux dossiers que
les chapitres récents permettent désormais d'écrire : la condition de
Marshall-Lerner et l'étalon-or."""

from pf_base import dossier, ap, mec, arg, crit, aut, fait, diss

# ---------------------------------------------------- n13-contagion-financiere
dossier(
    'n13-contagion-financiere',
    defi=(
        'La contagion financière est le processus par lequel une défaillance initialement '
        'localisée se propage aux autres acteurs et aux autres pays. Le cours en identifie '
        'quatre canaux : la dispersion internationale des titres issus de la titrisation ; '
        'les engagements croisés, qui font qu’une défaillance provoque une chaîne de '
        'pertes ; le canal commercial, par lequel la dépréciation d’une monnaie dégrade la '
        'compétitivité des concurrents ; et le canal de confiance, par lequel les '
        'investisseurs réévaluent le risque de toute une région à partir d’un seul pays.'
    ),
    expl=(
        'Le cours ne consacre pas de définition abstraite à la contagion mais la décrit à '
        'travers les instruments qui la produisent, et c’est cette approche concrète qui en '
        'fait la force démonstrative. Premier canal, la dispersion des titres. Les produits '
        'issus de la titrisation sont construits à partir d’un panier de dettes — crédits '
        'immobiliers, prêts bancaires, autres créances — regroupées puis transformées en '
        'titres négociables vendus dans le monde entier : le risque est donc dispersé '
        'internationalement, de sorte que lorsque les défauts augmentent, la crise se '
        'propage très vite. L’opacité aggrave le phénomène, l’investisseur ne voyant plus '
        'clairement la qualité réelle des créances contenues dans le panier : ne sachant pas '
        'qui détient les mauvaises créances, chacun se méfie de tous. Second canal, les '
        'engagements croisés : avec les contrats d’assurance contre le défaut, la '
        'défaillance d’un gros débiteur peut provoquer une chaîne de pertes, et le vendeur '
        'de la protection peut lui-même se révéler incapable d’indemniser. La contagion suit '
        'donc la structure des promesses réciproques autant que la circulation des titres. '
        'Le cours valide ces mécanismes par l’expérience de 2008, où des déséquilibres '
        'mondiaux élevés combinés à une forte intégration financière ont transformé une '
        'crise localisée dans le marché américain des subprimes en crise mondiale, et '
        'applique la même grille au présent : si une bulle liée à l’intelligence '
        'artificielle éclatait, la concentration des flux internationaux sur les actions '
        'technologiques américaines produirait pertes financières, sorties de capitaux et '
        'contagion internationale. Le chapitre 8 de 2ᵉ année ajoute une seconde famille de '
        'canaux, et c’est son apport principal : celle qui opère non par les titres mais par '
        'les pays. L’analyse de la crise asiatique de 1997-1998 en distingue trois. Le canal '
        'commercial : la dépréciation du baht rend les exportations thaïlandaises '
        'relativement moins chères, ce qui dégrade la compétitivité-prix des concurrents '
        'dont la monnaie se déprécie moins — la contagion passe alors par le marché des '
        'biens et non par celui des actifs. Le canal de confiance : la crise dans un pays '
        'conduit les investisseurs à réévaluer le risque de toute la région, d’où des '
        'retraits jusque dans des économies dont la situation est différente, comme la '
        'Corée du Sud ; c’est le canal le plus indifférent aux fondamentaux, et donc le plus '
        'injuste. Le canal financier : les pertes subies chez une filiale ou chez une '
        'contrepartie fragilisent le bilan du groupe, qui réduit son crédit ou vend des '
        'actifs dans d’autres pays — un canal de bilan, qui transmet la crise sans '
        'qu’aucune créance commune n’existe entre les deux économies. Le chapitre ajoute '
        'deux précisions utiles. La première est que la contagion suppose une exposition '
        'préalable : la Chine et l’Inde, dont les marchés étaient moins ouverts à certains '
        'flux financiers, ont été moins directement touchées — ce qui fait de l’ouverture '
        'financière une condition de la contagion, et non seulement son véhicule. La '
        'seconde concerne la structure contemporaine du financement : les intermédiaires '
        'financiers non bancaires réalisent environ quatre-vingts pour cent des entrées de '
        'capitaux de portefeuille dans les économies émergentes du périmètre considéré, et '
        'les règles de Bâle visent les banques tandis que ces acteurs relèvent de cadres '
        'différents selon leurs activités et leur juridiction. Le canal de confiance est '
        'donc plus rapide aujourd’hui qu’en 1997, et moins encadré.'
    ),
    add={
        'mec': [
            mec('Le canal commercial : la contagion par les prix relatifs',
                'La dépréciation d’une monnaie ne frappe pas seulement le pays qui la subit. '
                'Elle rend ses exportations relativement moins chères, donc dégrade la '
                'compétitivité-prix de ses concurrents dont la monnaie se déprécie moins. '
                'Ceux-ci perdent des parts de marché, ce qui dégrade leur solde extérieur et '
                'peut à son tour attirer les attaques. La contagion emprunte ici le marché '
                'des biens et non celui des actifs, ce qui explique qu’elle touche en '
                'priorité des pays spécialisés dans les mêmes produits.'),
            mec('Le canal de confiance : la réévaluation en bloc',
                'La crise dans un pays conduit les investisseurs à réévaluer le risque de '
                'toute une région, sans examiner la situation propre de chaque économie. Le '
                'cours cite les retraits qui ont touché la Corée du Sud après la crise '
                'thaïlandaise, alors même que sa situation était différente. C’est le canal '
                'le plus indifférent aux fondamentaux : il frappe par appartenance à une '
                'catégorie, ce qui explique qu’un pays bien géré puisse être emporté et '
                'justifie, pour le cours, les dispositifs collectifs de filet de sécurité '
                'financière.'),
            mec('Le canal financier : la contagion par les bilans',
                'Les pertes subies chez une filiale ou chez une contrepartie fragilisent le '
                'bilan du groupe, qui réduit son crédit ou vend des actifs dans d’autres '
                'pays pour reconstituer ses fonds propres. La transmission ne suppose donc '
                'aucune créance commune entre l’économie touchée et l’économie atteinte : '
                'il suffit qu’un même acteur soit présent dans les deux. C’est ce canal que '
                'la montée des intermédiaires financiers non bancaires rend aujourd’hui plus '
                'difficile à surveiller, les règles de Bâle visant les banques tandis que '
                'ces acteurs relèvent de cadres différents selon leurs activités et leur '
                'juridiction.'),
        ],
        'faits': [
            fait('Le chapitre 8 décompose la contagion régionale de la crise asiatique de '
                 '1997-1998 en trois canaux : commercial, par la perte de '
                 'compétitivité-prix des concurrents ; de confiance, par la réévaluation du '
                 'risque de toute la région jusqu’en Corée du Sud ; et financier, par la '
                 'fragilisation du bilan des groupes exposés.',
                 'La décomposition fournit une grille applicable à n’importe quelle crise : '
                 'identifier par quel canal la contagion opère conditionne le remède, '
                 'puisque le premier appelle une coordination des changes, le deuxième un '
                 'filet de sécurité collectif, le troisième une supervision des groupes.'),
            fait('La Chine et l’Inde, dont les marchés étaient moins ouverts à certains flux '
                 'financiers, sont moins directement exposées à la contagion asiatique de '
                 '1997-1998.',
                 'Le contre-exemple établit que l’ouverture financière est une condition de '
                 'la contagion et pas seulement son véhicule : c’est l’argument qui fonde '
                 'le retour des contrôles ciblés de capitaux comme instrument prudentiel.'),
        ],
        'diss': [
            diss('Sujet du type « Par quels canaux une crise financière devient-elle '
                 'mondiale ? »',
                 'La réponse consiste à distinguer deux familles de canaux, ce que les deux '
                 'chapitres permettent désormais de faire. Première famille, les canaux par '
                 'les titres, que le cours de première année décrit à propos de 2008 : la '
                 'titrisation disperse internationalement un risque né sur un marché local, '
                 'et l’opacité des paniers transforme l’incertitude sur la qualité des '
                 'créances en méfiance généralisée ; les engagements croisés y ajoutent une '
                 'chaîne de pertes, le vendeur de protection pouvant lui-même faire défaut. '
                 'Seconde famille, les canaux par les pays, que le chapitre 8 dégage de la '
                 'crise asiatique : le canal commercial, par lequel la dépréciation d’une '
                 'monnaie dégrade la compétitivité de ses concurrents ; le canal de '
                 'confiance, par lequel les investisseurs réévaluent le risque d’une région '
                 'entière sans examiner chaque pays ; le canal financier, par lequel les '
                 'pertes d’un groupe dans un pays réduisent son crédit dans un autre. On '
                 'montre ensuite que ces canaux se combinent et s’accélèrent : les '
                 'déséquilibres mondiaux alimentent la circulation internationale des '
                 'capitaux, et la montée des intermédiaires financiers non bancaires — '
                 'environ 80 % des entrées de portefeuille dans les émergents du périmètre '
                 'considéré — rend le canal de confiance plus rapide, alors que les règles '
                 'de Bâle visent les banques. On conclut par la condition de la contagion : '
                 'elle suppose une exposition préalable, ce que montre le cas de la Chine et '
                 'de l’Inde en 1997-1998, d’où la logique préventive des contrôles ciblés '
                 'de capitaux.',
                 'Le plan par familles de canaux évite le récit chronologique des crises. '
                 'Il a surtout l’avantage d’appeler des remèdes distincts : la supervision '
                 'des véhicules de titrisation ne traite pas le canal de confiance, et '
                 'réciproquement.',
                 'La propagation régionale de la crise thaïlandaise de 1997 jusqu’à la '
                 'Corée du Sud, par un canal de confiance indépendant des fondamentaux '
                 'coréens.'),
        ],
    },
    ch=['27'],
    voisins=['n20-crise-change', 'n13-risque-systemique'],
    apports=[
        ap('28', 'Précision sur la Thaïlande',
           'Les trois canaux de la contagion régionale',
           'Le chapitre décompose ce que le dossier traitait comme un seul mouvement. La '
           'contagion asiatique passe par trois canaux distincts — commercial, de '
           'confiance, financier — dont chacun a son mécanisme propre et peut opérer '
           'indépendamment des deux autres. Il définit aussi l’effet de bilan : avec la '
           'dépréciation, il faut davantage de bahts pour rembourser la même dette en '
           'dollars.',
           'Transforme une affirmation en démonstration. En dissertation, nommer le canal '
           'permet de justifier que la Corée du Sud ait été touchée alors que sa situation '
           'différait : c’est le canal de confiance, indifférent aux fondamentaux.'),
        ap('28', 'Trois enseignements',
           'L’exposition préalable comme condition de la contagion',
           'Le chapitre note que la Chine et l’Inde, dont les marchés étaient moins ouverts '
           'à certains flux financiers, ont été moins directement exposées, et rapporte les '
           'critiques de Krugman et de Stiglitz envers des ajustements trop centrés sur '
           'l’austérité lorsque l’urgence vient des banques et du manque de liquidités.',
           'Contre-exemple indispensable : il établit que la contagion n’est pas une '
           'fatalité de la mondialisation mais la conséquence d’un degré d’ouverture, ce qui '
           'ouvre sur la prévention par les contrôles ciblés.'),
        ap('28', 'C. Le décloisonnement facilite à la fois le transfert et la propagation des risques',
           'Le décloisonnement : transférer le risque, c’est le propager',
           'Le chapitre énonce l’ambivalence centrale du marché mondial des capitaux : les '
           'mêmes mécanismes qui permettent de transférer un risque à qui veut bien le '
           'porter en organisent la propagation lorsque personne ne veut plus le porter.',
           'Formule à reprendre en transition : elle évite de présenter la contagion comme '
           'un dysfonctionnement, et montre qu’elle est l’envers d’une fonction utile du '
           'système financier.'),
    ],
)

# -------------------------------------------------------- n20-balance-paiements
dossier(
    'n20-balance-paiements',
    expl=(
        'Le cours fait de la balance des paiements le document de référence pour mesurer '
        'les flux entre une économie nationale et le reste du monde : elle enregistre les '
        'échanges de biens et de services, les revenus, les transferts, les investissements '
        'directs étrangers, les placements financiers, les prêts et les emprunts, et permet '
        'de répondre à deux questions — comment un pays échange-t-il avec le reste du monde, '
        'et comment finance-t-il ses éventuels déficits extérieurs. L’idée centrale est '
        'qu’elle est toujours comptablement équilibrée sans que cela signifie l’absence de '
        'déséquilibre. Le principe est celui de la partie double : si la France exporte un '
        'bien pour cent euros, il y a sortie d’un bien et entrée d’un paiement de cent '
        'euros, l’opération étant enregistrée deux fois. Le critère d’enregistrement n’est '
        'pas la nationalité mais le lieu principal d’activité économique. Le cours distingue '
        'le haut et le bas de la balance : le haut est le compte des transactions courantes, '
        'qui comprend biens, services, revenus primaires et revenus secondaires, les '
        'exportations y étant inscrites en crédit ; entre les deux figure le compte de '
        'capital, quantitativement moins central ; le bas est le compte financier, qui '
        'enregistre investissements directs, investissements de portefeuille, produits '
        'dérivés, autres investissements et avoirs de réserve, en distinguant les avoirs '
        'des engagements. Le haut et le bas se répondent : un déficit courant crée un '
        'besoin de financement compensé par des entrées nettes de capitaux. Le chapitre 5 '
        'de 2ᵉ année ajoute la notion qui manquait pour passer de la comptabilité à '
        'l’analyse : la balance globale. Puisque la balance des paiements est équilibrée par '
        'construction, dire qu’elle est déficitaire n’a pas de sens ; ce qui peut être '
        'déficitaire, c’est la balance globale, somme du solde courant et du solde des '
        'mouvements autonomes de capitaux. L’objectif est de déterminer si les mouvements de '
        'capitaux compensent les besoins ou capacités de financement issus des transactions '
        'courantes. Trois cas se présentent : la balance globale est équilibrée lorsque les '
        'capitaux compensent exactement le solde courant — un déficit courant de cent '
        'financé par cent d’entrées de capitaux donne bien zéro ; elle est déficitaire '
        'lorsque les capitaux ne suffisent pas à compenser le déséquilibre courant ; elle '
        'est excédentaire dans le cas inverse. Le cours prend soin de préciser le périmètre '
        'de cette simplification : on ne retient pas exactement tout le compte financier, '
        'les opérations sur réserves officielles et certains instruments financiers, '
        'notamment les dérivés, n’étant pas intégrés de la même manière dans le solde '
        'autonome étudié, et le compte de capital étant laissé de côté dans le raisonnement '
        'élémentaire. Cette précision n’est pas un détail : c’est elle qui donne son sens '
        'économique à la courbe BP du modèle de Mundell-Fleming, dont l’équilibre extérieur '
        'ne signifie pas que les transactions courantes sont équilibrées, mais que leur '
        'solde est compensé par des mouvements autonomes de capitaux. Le chapitre 8 complète '
        'enfin par le passage du flux au stock : la balance des paiements mesure des '
        'opérations sur une période, la position extérieure nette mesure la valeur nette du '
        'stock d’actifs et de passifs extérieurs à une date donnée, et la seconde ne se '
        'déduit pas de l’accumulation des premières, puisque la valorisation des actifs déjà '
        'détenus la modifie aussi.'
    ),
    add={
        'faits': [
            fait('Le chapitre 5 précise le périmètre de la balance globale : on ne retient '
                 'pas exactement tout le compte financier, les opérations sur réserves '
                 'officielles et certains instruments comme les dérivés n’étant pas intégrés '
                 'de la même manière dans le solde autonome étudié, et le compte de capital '
                 'étant laissé de côté dans le raisonnement élémentaire.',
                 'La précision distingue un raisonnement de modèle d’un relevé comptable : '
                 'la balance globale est une construction analytique destinée à isoler les '
                 'mouvements autonomes de capitaux, et non une ligne du document publié par '
                 'la banque centrale.'),
        ],
    },
    ch=['28'],
    voisins=['n15-islm', 'n20-position-exterieure-nette'],
    apports=[
        ap('25', '6. La balance des paiements est comptablement équilibrée',
           'Équilibre comptable et équilibre économique',
           'Le chapitre énonce la distinction qui commande tout le reste : la balance des '
           'paiements est équilibrée par construction comptable, sous réserve des erreurs et '
           'omissions, mais certains de ses soldes intermédiaires peuvent être déficitaires '
           'ou excédentaires. Parler d’un déficit de la balance des paiements est donc un '
           'contresens.',
           'Correction de vocabulaire que les correcteurs attendent. Écrire « déficit de la '
           'balance globale » ou « déficit courant » plutôt que « déficit de la balance des '
           'paiements » suffit à signaler qu’on a compris le mécanisme de la partie double.'),
        ap('25', '7. La balance globale compare les transactions courantes et les mouvements autonomes de capitaux',
           'La balance globale, et son périmètre',
           'Le chapitre définit la grandeur qui peut être en déséquilibre : la somme du '
           'solde courant et du solde des mouvements autonomes de capitaux. Il précise ce '
           'que la présentation simplifiée laisse de côté — réserves officielles, certains '
           'dérivés, compte de capital — ce qui évite de confondre un outil d’analyse avec '
           'une rubrique comptable.',
           'C’est le chaînon qui relie la balance des paiements au modèle IS-LM-BP : la '
           'courbe BP représente l’équilibre de la balance globale, de sorte qu’un pays peut '
           'être en équilibre extérieur avec un solde courant déficitaire, pourvu que les '
           'capitaux le financent.'),
        ap('28', 'La position extérieure nette mesure un stock',
           'Du flux au stock, et les effets de valorisation',
           'Le chapitre oppose ce que mesurent la balance des paiements — les flux '
           'd’opérations sur une période — et la position extérieure nette — la valeur '
           'nette du stock d’actifs et de passifs à une date donnée — et ajoute que cette '
           'dernière varie aussi par la valorisation des actifs déjà détenus.',
           'Permet de ne pas déduire le stock de la somme des flux. En dissertation, c’est '
           'ce qui explique qu’une position extérieure se dégrade ou s’améliore sans qu’un '
           'solde courant l’explique.'),
    ],
)

# ------------------------------------------- n20-epargne-investissement-ouverte
dossier(
    'n20-epargne-investissement-ouverte',
    add={
        'mec': [
            mec('Les déficits jumeaux : une possibilité, non une loi',
                'L’identité CC = (S − I) + (T − G) n’impose aucun sens de causalité. Un '
                'déficit public accroît le déficit courant seulement si le comportement du '
                'secteur privé ne le compense pas. Le chapitre 8 en donne la vérification : '
                'les besoins s’additionnent aux États-Unis, où l’investissement privé '
                'dépasse l’épargne privée et où le déficit public est important ; mais '
                'l’excédent privé couvre le déficit public et laisse un surplus à placer à '
                'l’étranger en Chine, en Allemagne ou au Danemark selon la période ; et en '
                'France les deux soldes se compensent en grande partie, pour un déficit '
                'courant inférieur à 1 % du PIB. Les déficits jumeaux décrivent donc une '
                'configuration américaine, non une loi générale.'),
            mec('Ce que l’identité ne dit pas : l’usage des capitaux',
                'L’identité indique d’où vient le besoin de financement, pas ce que les '
                'capitaux financent. Le chapitre 8 complète par cette seconde question : '
                'investissement productif, consommation, déficit public ou placement '
                'financier. Un déficit courant qui finance des équipements, des '
                'infrastructures ou de la formation accroît la production et les revenus '
                'futurs, donc la capacité de remboursement ; un déficit qui finance la '
                'consommation courante ne le fait pas. C’est le passage de la mesure du '
                'déséquilibre à son diagnostic.'),
        ],
        'faits': [
            fait('Le chapitre 8 vérifie l’identité sur trois cas : besoins de financement '
                 'additionnés aux États-Unis, excédent privé supérieur au déficit public en '
                 'Chine, en Allemagne ou au Danemark, et soldes se compensant en France, '
                 'avec un déficit courant d’environ 11 milliards d’euros, soit moins de 1 % '
                 'du PIB.',
                 'Les trois configurations réfutent l’usage mécanique des déficits jumeaux : '
                 'un déficit public élevé ne produit un déficit courant que si le secteur '
                 'privé n’épargne pas davantage, ce que l’Allemagne et la Chine démentent.'),
        ],
    },
    ch=['28'],
    voisins=['n20-solde-courant', 'n15-soutenabilite-dette'],
    apports=[
        ap('28', 'Rappel : CC = S − I',
           'L’identité, écrite dans les deux formes',
           'Le chapitre rappelle l’identité sous ses deux écritures, CC = S − I puis '
           'CC = (S − I) + (T − G), et précise que pour analyser le compte courant complet '
           'il faut ajouter au solde des échanges de biens et services les revenus primaires '
           'et secondaires nets reçus du reste du monde.',
           'La précision sur les revenus évite un raccourci fréquent : X − M n’est pas le '
           'solde courant, mais seulement sa composante commerciale. Elle est indispensable '
           'pour comprendre qu’un pays puisse être déficitaire en biens et excédentaire en '
           'courant.'),
        ap('28', 'Signification économique',
           'Un déficit public peut coexister avec un excédent courant',
           'Le chapitre tire de l’identité la conclusion qui réfute l’automatisme des '
           'déficits jumeaux : un déficit public peut parfaitement coexister avec un '
           'excédent courant lorsque la capacité de financement des agents privés dépasse le '
           'besoin de financement des administrations publiques.',
           'Argument à opposer directement à l’usage mécanique des déficits jumeaux. Les '
           'trois configurations nationales que le chapitre donne fournissent les exemples '
           'appariés : États-Unis, Allemagne ou Chine, France.'),
        ap('28', 'La soutenabilité de la dette dépend de l’usage des fonds',
           'La question que l’identité ne pose pas',
           'Le chapitre complète la mesure par le diagnostic : au-delà de l’origine du '
           'besoin de financement, il faut savoir ce que les capitaux financent — '
           'investissement productif, surinvestissement, ou consommation durablement '
           'financée à crédit — chacun ayant un effet différent sur les revenus futurs.',
           'C’est ce qui permet de conclure une dissertation sur les déficits jumeaux '
           'autrement que par un constat comptable : le jugement porte sur l’emploi des '
           'fonds, non sur le signe des soldes.'),
    ],
)

# ----------------------------------- n20-condition-de-marshall-lerner (rédigé)
dossier(
    'n20-condition-de-marshall-lerner',
    etat='redige',
    poids=6,
    court='La somme des élasticités doit dépasser l’unité',
    defi=(
        'Le théorème des élasticités critiques de Marshall-Lerner précise les conditions '
        'permettant à une dévaluation d’améliorer le solde commercial : il faut que la '
        'somme des élasticités-prix des demandes d’exportations et d’importations, prises en '
        'valeur absolue, soit supérieure à l’unité. Au-dessous de ce seuil, les volumes '
        'réagissent trop peu et le renchérissement de la facture importée l’emporte sur le '
        'gain à l’exportation : la dévaluation dégrade le solde au lieu de l’améliorer.'
    ),
    expl=(
        'Le chapitre 6 de 2ᵉ année introduit la condition de Marshall-Lerner à l’endroit '
        'exact où elle est nécessaire : après avoir exposé les effets espérés d’une '
        'dévaluation compétitive, puis la courbe en J qui montre que ces effets ne sont pas '
        'immédiats. La question qu’elle résout est donc précise : à quelle condition la '
        'courbe remonte-t-elle ? Le point de départ est la distinction entre deux effets '
        'd’une dévaluation. L’effet-prix est immédiat : les produits nationaux deviennent '
        'moins chers pour les étrangers, les produits étrangers plus chers pour les '
        'nationaux. L’effet-volume est différé : les acheteurs mettent du temps à changer de '
        'fournisseur, les consommateurs à remplacer les produits importés, les producteurs à '
        'augmenter leurs capacités. À court terme, l’effet-prix domine donc, et il joue '
        'contre le solde : à quantités inchangées, la facture des importations libellées en '
        'devises augmente immédiatement en monnaie nationale. Le solde ne peut se redresser '
        'que si les volumes finissent par réagir suffisamment, et c’est ce « suffisamment » '
        'que le théorème chiffre. Une élasticité-prix mesure la sensibilité d’une quantité '
        'demandée à une variation du prix. La condition s’écrit avec deux élasticités prises '
        'en valeur absolue, celle de la demande étrangère adressée aux exportations et celle '
        'de la demande nationale d’importations, et elle distingue trois situations. Si la '
        'somme est supérieure à un, les volumes réagissent suffisamment et le solde '
        's’améliore. Si elle est égale à un, les effets-volume compensent approximativement '
        'les effets-prix et l’effet global est nul dans le cadre simplifié. Si elle est '
        'inférieure à un, les volumes réagissent insuffisamment et la dévaluation dégrade le '
        'solde. Le cours prend soin d’indiquer que cette formulation simple suppose '
        'notamment une situation initiale de commerce équilibré et des hypothèses '
        'particulières de prix et de facturation : ce n’est donc pas une loi universelle mais '
        'un critère valable sous conditions. L’illustration chiffrée est le meilleur moyen '
        'de retenir le résultat. À partir d’un solde commercial nul, le cours suppose une '
        'dévaluation de dix pour cent. Dans le cas d’élasticités élevées, les exportations '
        'passent à cent huit et les importations à cent multipliés par un virgule dix puis '
        'par zéro virgule quatre-vingt-quatorze, soit cent trois virgule quatre : le solde '
        'devient plus quatre virgule six. Dans le cas d’élasticités faibles, le solde devient '
        'cent trois moins cent sept virgule huit, soit moins quatre virgule huit. La même '
        'dévaluation produit donc des effets opposés — le cours précisant qu’il s’agit d’une '
        'illustration simplifiée et non d’une démonstration exacte du théorème. La leçon est '
        'posée explicitement : ce n’est pas la baisse du taux de change qui garantit '
        'l’amélioration du solde commercial, mais la réaction des volumes échangés. Reste à '
        'savoir d’où viennent les élasticités, et le chapitre y consacre l’essentiel de son '
        'analyse, car elles ne sont pas des paramètres techniques mais le reflet de la '
        'structure productive. Du côté des exportations, l’élasticité dépend de la '
        'spécialisation : une économie spécialisée en compétitivité-prix voit ses acheteurs '
        'comparer fortement les prix, de sorte que la dévaluation est efficace ; une économie '
        'spécialisée en compétitivité hors prix, dont les acheteurs privilégient la qualité, '
        'l’innovation, la marque et la technologie, en tire peu de profit — plus un pays '
        'monte en gamme, moins ses exportations dépendent des prix. Le cours ajoute une '
        'nuance importante : une faible sensibilité aux prix peut traduire un fort pouvoir '
        'de marché plutôt qu’un manque de compétitivité. Du côté des importations, '
        'l’élasticité dépend de la substituabilité, et le cours distingue trois cas : les '
        'biens non indispensables, dont on peut réduire la consommation ; les biens pour '
        'lesquels des substituts nationaux existent ; et les importations indispensables, '
        'comme le pétrole pour un pays très dépendant des hydrocarbures, dont l’élasticité '
        'est faible. Le rôle de la désindustrialisation est alors décisif : une économie '
        'fortement désindustrialisée ne dispose pas des capacités de production permettant '
        'de satisfaire la demande intérieure, de sorte que la dévaluation ne réduit pas '
        'automatiquement la dépendance extérieure. La réussite d’une dévaluation dépend '
        'ainsi du degré d’industrialisation, de la diversification productive, de '
        'l’existence de substituts nationaux et de la dépendance aux matières premières et '
        'aux intrants étrangers. Les élasticités dépendent donc elles-mêmes de la '
        'spécialisation productive et de la structure des importations, ce qui fait de la '
        'condition de Marshall-Lerner moins un seuil à vérifier qu’un programme d’examen de '
        'l’appareil productif.'
    ),
    add={
        'mec': [
            mec('Effet-prix contre effet-volume',
                'Une dévaluation produit deux effets de sens opposé sur la valeur du solde. '
                'L’effet-prix joue immédiatement et défavorablement : à quantités '
                'inchangées, les importations facturées en devises coûtent davantage en '
                'monnaie nationale. L’effet-volume joue avec retard et favorablement : les '
                'exportations augmentent, les importations diminuent. Le solde s’améliore '
                'si et seulement si le second l’emporte sur le premier, et la condition de '
                'Marshall-Lerner énonce à quel seuil de réaction des volumes cette '
                'domination est acquise.'),
            mec('Les trois cas du théorème',
                'La somme des élasticités-prix des demandes d’exportations et '
                'd’importations, prises en valeur absolue, décide du résultat. Supérieure à '
                'un, les volumes réagissent suffisamment et le solde commercial s’améliore. '
                'Égale à un, les effets-volume compensent approximativement les effets-prix '
                'et l’effet global est nul dans le cadre simplifié. Inférieure à un, les '
                'volumes réagissent trop peu et la hausse de la facture importée l’emporte : '
                'la dévaluation dégrade le solde.'),
            mec('D’où viennent les élasticités : la spécialisation à l’exportation',
                'L’élasticité des exportations n’est pas un paramètre libre : elle reflète '
                'ce que le pays vend. Si la spécialisation repose sur la compétitivité-prix, '
                'les acheteurs étrangers comparent fortement les prix et la dévaluation est '
                'efficace. Si elle repose sur la compétitivité hors prix — qualité, '
                'innovation, marque, technologie — les acheteurs y sont peu sensibles. Le '
                'cours ajoute une nuance décisive : une faible élasticité peut traduire un '
                'fort pouvoir de marché, donc une position favorable, et non une faiblesse.'),
            mec('D’où viennent les élasticités : la substituabilité à l’importation',
                'Réduire les importations suppose de pouvoir y renoncer ou les remplacer. '
                'Trois cas se présentent : des biens non indispensables, dont la '
                'consommation peut baisser ; des biens pour lesquels existent des substituts '
                'nationaux ; et des importations indispensables, comme le pétrole pour une '
                'économie très dépendante des hydrocarbures, dont l’élasticité est faible. '
                'La désindustrialisation agit directement sur le deuxième cas : faute de '
                'capacités de production nationales, la demande intérieure ne peut pas être '
                'réorientée vers des producteurs locaux.'),
            mec('La condition comme examen de l’appareil productif',
                'Le cours refuse de traiter les élasticités comme des données. Elles '
                'dépendent de la spécialisation productive et de la structure des '
                'importations, c’est-à-dire du degré d’industrialisation, de la '
                'diversification productive, de l’existence de substituts nationaux et de '
                'la dépendance aux matières premières et aux intrants étrangers. Vérifier la '
                'condition de Marshall-Lerner revient donc à examiner l’appareil productif, '
                'et non à consulter une estimation économétrique.'),
        ],
        'args': [
            arg('La condition transforme une intuition en critère vérifiable : elle dit à '
                'quel seuil précis la réaction des volumes suffit à renverser l’effet-prix.',
                'Le cours précise les hypothèses sous lesquelles la formulation simple est '
                'valable : une situation initiale de commerce équilibré, et des hypothèses '
                'particulières de prix et de facturation.',
                'Hors de ces hypothèses, le seuil d’un n’est plus exact : un pays '
                'initialement déficitaire a besoin d’une réaction des volumes plus forte, '
                'puisque la hausse de la facture importée porte sur une base plus large que '
                'les recettes d’exportation.'),
            arg('Elle explique la forme de la courbe en J, et notamment sa branche '
                'descendante : à court terme les élasticités sont faibles, parce que les '
                'contrats sont déjà conclus et les comportements non encore adaptés.',
                'L’argument suppose que les élasticités dépendent de l’horizon temporel, ce '
                'que le cours établit en montrant que les entreprises étrangères ne '
                'changent pas instantanément de fournisseur et que les capacités de '
                'production ne s’ajustent pas immédiatement.',
                'Si l’inflation importée renchérit durablement les coûts nationaux, le gain '
                'de compétitivité s’érode avant que les volumes n’aient fini de réagir : la '
                'condition peut être remplie à court terme sans que le solde se redresse '
                'durablement.'),
            arg('Elle relie la politique de change à la politique industrielle, puisque les '
                'élasticités dépendent de la spécialisation et de la capacité de production '
                'nationale.',
                'Le raisonnement suppose qu’une économie puisse réorienter sa demande vers '
                'des producteurs nationaux, ce qui exige un appareil productif capable de '
                'prendre le relais.',
                'Le cours en tire la limite pour les économies désindustrialisées : faute de '
                'substituts nationaux, la dévaluation ne réduit pas la dépendance '
                'extérieure, et son seul effet durable est le renchérissement des '
                'importations.'),
            arg('Elle fournit un critère de diagnostic applicable avant la décision, et non '
                'seulement une explication après coup.',
                'L’usage prospectif suppose de disposer d’une estimation des élasticités, '
                'que le cours illustre par une élasticité d’environ 0,8 en valeur absolue.',
                'Les élasticités estimées sont instables et dépendent de la période, de la '
                'gamme des produits et du comportement de marge des entreprises : le cours '
                'présente ses calculs comme une illustration simplifiée et non comme une '
                'démonstration exacte.'),
        ],
        'crit': [
            crit('La condition est purement technique et ne dit rien d’intéressant sur '
                 'l’économie : elle se réduit à une inégalité entre deux coefficients.',
                 'L’objection d’un lecteur pressé, que la construction du chapitre réfute '
                 'point par point.',
                 'Le cours consacre l’essentiel de son analyse à montrer d’où viennent ces '
                 'coefficients : spécialisation en compétitivité-prix ou hors prix, '
                 'substituabilité des importations, degré d’industrialisation, dépendance '
                 'aux intrants étrangers. L’inégalité est donc le résumé d’un diagnostic '
                 'structurel, et c’est ce diagnostic qui a un contenu économique. Le cours '
                 'conclut d’ailleurs que l’efficacité d’une dévaluation dépend de la '
                 'structure productive du pays.'),
            crit('Une faible élasticité des exportations traduit un défaut de '
                 'compétitivité qu’il faut corriger.',
                 'L’interprétation spontanée, que le cours contredit explicitement.',
                 'Le cours formule la nuance inverse : une faible sensibilité aux prix peut '
                 'traduire un fort pouvoir de marché plutôt qu’un manque de compétitivité. '
                 'Une entreprise dont les acheteurs privilégient la qualité, l’innovation, '
                 'la marque ou la technologie n’a pas besoin de baisser ses prix pour '
                 'vendre. La faible élasticité est alors le signe d’une montée en gamme '
                 'réussie, qui rend simplement l’instrument de change inopérant.'),
            crit('Si les élasticités sont favorables, la dévaluation produit son effet : la '
                 'condition est suffisante.',
                 'L’objection que le chapitre lève en ajoutant une condition de '
                 'comportement aux conditions de structure.',
                 'Le cours montre que même avec des élasticités favorables, un autre '
                 'obstacle peut apparaître : le comportement de marge. Les entreprises '
                 'peuvent conserver le gain de change au lieu de le répercuter sur leurs '
                 'prix, d’autant plus facilement que la concurrence est faible. La '
                 'transmission de la dévaluation aux prix d’exportation est donc partielle, '
                 'et la condition de Marshall-Lerner est nécessaire sans être suffisante.'),
            crit('La condition suppose un commerce initialement équilibré, ce qui la rend '
                 'inapplicable aux pays qui ont précisément besoin de dévaluer.',
                 'L’objection technique la plus sérieuse, que le cours anticipe lui-même.',
                 'Le cours signale explicitement cette hypothèse, ainsi que celles portant '
                 'sur les prix et la facturation, et présente ses calculs comme une '
                 'illustration simplifiée. La réponse consiste à traiter le seuil d’un '
                 'comme un repère et non comme une valeur exacte : un pays initialement '
                 'déficitaire a besoin d’une réaction des volumes plus forte, ce qui durcit '
                 'la condition sans en changer la logique.'),
        ],
        'aut': [
            aut('Alfred Marshall',
                'Une dévaluation n’améliore le solde commercial que si les quantités '
                'échangées réagissent suffisamment aux variations de prix.',
                'Le cours désigne sous le nom de théorème des élasticités critiques de '
                'Marshall-Lerner la condition qui gouverne l’efficacité d’une dévaluation. '
                'L’apport est de déplacer l’attention du taux de change vers la demande : ce '
                'qui compte n’est pas l’ampleur de la baisse décidée, mais la sensibilité '
                'des acheteurs étrangers et nationaux à la modification des prix relatifs '
                'qu’elle produit.'),
            aut('Abba Lerner',
                'La somme des élasticités-prix des demandes d’exportations et '
                'd’importations doit dépasser l’unité pour que la dévaluation améliore le '
                'solde.',
                'Le chapitre 6 associe son nom à celui de Marshall pour le théorème des '
                'élasticités critiques et en énonce les trois cas : somme supérieure à un, '
                'les volumes réagissent suffisamment ; somme égale à un, effet global nul '
                'dans le cadre simplifié ; somme inférieure à un, les volumes réagissent '
                'insuffisamment et le solde se dégrade. Le cours ajoute que la formulation '
                'simple suppose un commerce initialement équilibré et des hypothèses '
                'particulières de prix et de facturation.'),
            aut('Dominique Plihon',
                'Le solde commercial suit une courbe en J après une dévaluation : il se '
                'dégrade d’abord, puis se redresse si les volumes réagissent.',
                'Le graphique de Plihon que reprend le chapitre 6 fournit la représentation '
                'temporelle dont la condition de Marshall-Lerner est la condition logique. '
                'Les deux notions forment un couple : la courbe décrit la trajectoire, le '
                'théorème énonce à quelle condition elle remonte. Sans la seconde, la '
                'première décrirait une loi de retour à l’équilibre qu’aucun mécanisme ne '
                'garantit.'),
        ],
        'faits': [
            fait('Le cours illustre le théorème par deux dévaluations de 10 % à partir d’un '
                 'solde nul : avec des élasticités élevées, exportations 108 et importations '
                 '100 × 1,10 × 0,94 = 103,4, soit un solde de + 4,6 ; avec des élasticités '
                 'faibles, un solde de 103 − 107,8 = − 4,8.',
                 'La même dévaluation produit des effets opposés : la démonstration '
                 'chiffrée établit que l’instrument n’a pas d’effet propre, seulement un '
                 'effet conditionnel à la réaction des volumes. Le cours précise qu’il '
                 's’agit d’une illustration simplifiée et non d’une démonstration exacte.'),
            fait('Le cours retient dans son exemple une élasticité d’environ 0,8 en valeur '
                 'absolue.',
                 'L’ordre de grandeur est instructif : si les deux élasticités étaient de '
                 'cet ordre, leur somme dépasserait l’unité de peu, ce qui situe beaucoup '
                 'd’économies réelles près du seuil critique plutôt que loin de lui.'),
            fait('Le cours conclut que ce n’est pas la baisse du taux de change qui garantit '
                 'l’amélioration du solde commercial, mais la réaction des volumes échangés, '
                 'et que les élasticités dépendent elles-mêmes de la spécialisation '
                 'productive et de la structure des importations.',
                 'La formule est la synthèse du chapitre : elle subordonne la politique de '
                 'change à la structure productive, et explique qu’une même dévaluation '
                 'réussisse dans une économie industrialisée et diversifiée et échoue dans '
                 'une économie désindustrialisée et dépendante de ses importations.'),
            fait('Le cours distingue trois cas de substituabilité des importations : biens '
                 'non indispensables, biens pour lesquels existent des substituts nationaux, '
                 'et importations indispensables comme le pétrole pour un pays très '
                 'dépendant des hydrocarbures étrangers, dont l’élasticité est faible.',
                 'La typologie permet d’estimer qualitativement l’élasticité des '
                 'importations d’un pays à partir de sa structure d’approvisionnement, sans '
                 'recourir à une estimation économétrique.'),
        ],
        'diss': [
            diss('Sujet du type « Une dévaluation améliore-t-elle le solde commercial ? »',
                 'La réponse est conditionnelle, et la condition porte un nom. Il faut '
                 'poser d’abord l’opposition entre effet-prix et effet-volume : le premier '
                 'joue immédiatement et contre le solde, puisque les importations facturées '
                 'en devises coûtent plus cher en monnaie nationale à quantités inchangées ; '
                 'le second joue avec retard et en faveur du solde. La courbe en J, d’après '
                 'Dominique Plihon, décrit cette trajectoire en trois phases. Le théorème de '
                 'Marshall-Lerner en donne la condition logique : la somme des '
                 'élasticités-prix des demandes d’exportations et d’importations, prises en '
                 'valeur absolue, doit dépasser l’unité. L’illustration chiffrée du cours '
                 'montre qu’à dévaluation identique de 10 %, le solde passe de + 4,6 avec '
                 'des élasticités élevées à − 4,8 avec des élasticités faibles. Il faut '
                 'ensuite remonter des élasticités à leurs déterminants, ce qui constitue le '
                 'cœur du devoir : la spécialisation à l’exportation, une économie montée en '
                 'gamme étant peu sensible aux prix ; la substituabilité des importations, '
                 'nulle pour les biens indispensables comme le pétrole ; et le degré '
                 'd’industrialisation, une économie désindustrialisée ne pouvant pas '
                 'remplacer les produits importés. On ajoute enfin la condition de '
                 'comportement : les entreprises peuvent conserver le gain de change en '
                 'marges plutôt que de le répercuter sur leurs prix, d’autant plus que la '
                 'concurrence est faible. On conclut que la dévaluation n’a pas d’effet '
                 'propre : son résultat est entièrement déterminé par la structure '
                 'productive et par le comportement des entreprises, ce qui la rend '
                 'd’autant moins efficace que le pays en aurait besoin.',
                 'Ce plan est le bon parce qu’il suit la construction du cours, qui pose la '
                 'condition puis en examine les déterminants. Il évite surtout la réponse '
                 'binaire : la question n’est pas de savoir si la dévaluation marche, mais '
                 'quelles caractéristiques d’une économie la rendent opérante.',
                 'Les deux cas chiffrés du cours, où une dévaluation de 10 % améliore le '
                 'solde de 4,6 ou le dégrade de 4,8 selon la seule valeur des élasticités.'),
            diss('Sujet du type « La compétitivité-prix est-elle encore un levier pour les '
                 'économies avancées ? »',
                 'La condition de Marshall-Lerner fournit un angle d’attaque inattendu et '
                 'efficace. Elle établit que l’efficacité d’une baisse de prix dépend de la '
                 'sensibilité des acheteurs, donc de la nature de ce que le pays vend. Or '
                 'les économies avancées sont précisément celles qui se sont spécialisées '
                 'en compétitivité hors prix : leurs acheteurs privilégient la qualité, '
                 'l’innovation, la marque et la technologie, de sorte que leur élasticité-'
                 'prix à l’exportation est faible. Le cours en tire une formule directe : '
                 'plus un pays monte en gamme, moins ses exportations peuvent dépendre '
                 'exclusivement des prix. Mais il ajoute la nuance qui empêche de conclure à '
                 'une faiblesse : une faible sensibilité aux prix peut traduire un fort '
                 'pouvoir de marché. Autrement dit, l’inefficacité du levier prix est ici le '
                 'symptôme d’une réussite et non d’un échec. Du côté des importations, le '
                 'diagnostic est inverse et moins favorable : la désindustrialisation prive '
                 'l’économie des capacités de production permettant de substituer une offre '
                 'nationale aux produits importés, de sorte que l’élasticité des '
                 'importations est faible pour une mauvaise raison. On conclut que pour une '
                 'économie avancée, les deux élasticités sont faibles mais pour des motifs '
                 'opposés — pouvoir de marché à l’exportation, dépendance productive à '
                 'l’importation — ce qui rend le levier prix doublement inopérant et '
                 'déplace la politique de compétitivité vers la montée en gamme et la '
                 'réindustrialisation.',
                 'L’intérêt du raisonnement est de dissocier deux faiblesses apparentes '
                 'd’élasticité qui n’ont pas la même signification. C’est ce qui permet de '
                 'conclure sur la politique industrielle plutôt que sur la politique de '
                 'change.',
                 'Le contraste franco-allemand du début des années 2000 que le cours '
                 'développe : modération salariale, réformes Hartz et préservation des '
                 'marges d’un côté, pressions sur les marges et délocalisations de l’autre.'),
        ],
    },
    ch=['26'],
    voisins=['n20-courbe-en-j', 'n20-devaluation-reevaluation',
             'n19-competitivite-prix', 'n19-competitivite-hors-prix'],
    apports=[
        ap('26', '13. La condition de Marshall-Lerner : les élasticités critiques',
           'L’énoncé du théorème et ses trois cas',
           'C’est le passage qui permet d’écrire ce dossier. Il définit l’élasticité-prix, '
           'énonce la condition sur la somme des élasticités prises en valeur absolue, '
           'distingue les trois situations selon que cette somme est supérieure, égale ou '
           'inférieure à l’unité, et signale les hypothèses de la formulation simple — '
           'commerce initialement équilibré, hypothèses de prix et de facturation.',
           'Référence à citer intégralement : nommer le théorème, énoncer la condition, et '
           'mentionner l’hypothèse de commerce équilibré suffit à montrer qu’on ne récite '
           'pas une formule.'),
        ap('26', '14. Illustration : des élasticités fortes ou faibles changent le résultat',
           'La démonstration chiffrée',
           'Le tableau comparatif établit qu’une dévaluation de 10 % à partir d’un solde nul '
           'améliore le solde de + 4,6 avec des élasticités élevées et le dégrade de − 4,8 '
           'avec des élasticités faibles. Le cours en tire que ce n’est pas la baisse du '
           'taux de change qui garantit l’amélioration du solde, mais la réaction des '
           'volumes.',
           'Chiffres courts et mémorisables, qui remplacent une démonstration algébrique. '
           'Les citer avec la réserve du cours — illustration simplifiée, non démonstration '
           'exacte — est la bonne manière de les utiliser.'),
        ap('26', '15. Spécialisation en compétitivité hors prix',
           'Pourquoi la montée en gamme réduit l’élasticité',
           'Le chapitre explique que les acheteurs d’une économie spécialisée hors prix '
           'privilégient la qualité, l’innovation, la marque et la technologie, et en tire '
           'que plus un pays monte en gamme, moins ses exportations dépendent des prix. Il '
           'ajoute la nuance que cette faible sensibilité peut traduire un pouvoir de marché '
           'plutôt qu’un manque de compétitivité.',
           'Permet de relier la condition de Marshall-Lerner à la stratégie industrielle, et '
           'd’expliquer pourquoi l’instrument de change est d’autant moins utile que '
           'l’économie est avancée — sans y voir une faiblesse.'),
        ap('26', '16. Le rôle de la désindustrialisation',
           'La désindustrialisation comme obstacle structurel',
           'Le chapitre montre qu’une économie fortement désindustrialisée ne dispose pas '
           'des capacités de production permettant de satisfaire la demande intérieure, de '
           'sorte que la dévaluation ne réduit pas automatiquement la dépendance '
           'extérieure. Il récapitule les déterminants de la réussite : degré '
           'd’industrialisation, diversification productive, existence de substituts '
           'nationaux, dépendance aux matières premières et intrants étrangers.',
           'Conclusion de partie toute trouvée : l’efficacité d’une dévaluation dépend de la '
           'structure productive, ce qui subordonne la politique de change à la politique '
           'industrielle.'),
    ],
)

# ------------------------------------------------------ n21-etalon-or (rédigé)
dossier(
    'n21-etalon-or',
    etat='redige',
    poids=8,
    court='Trois règles, un ajustement automatique, et un équilibre intérieur sacrifié',
    defi=(
        'L’étalon-or est le système monétaire international qui s’est diffusé au cours du '
        'XIXᵉ siècle, et qui prévaut entre 1879 et 1914. Il repose sur trois règles : chaque '
        'monnaie est définie par un poids fixe d’or, les banques centrales garantissent sa '
        'convertibilité en or, et la circulation internationale de l’or est libre. Il n’est '
        'issu d’aucun accord international : il résulte d’engagements nationaux convergents, '
        'sans institution chargée de son organisation.'
    ),
    expl=(
        'Le chapitre 7 de 2ᵉ année traite l’étalon-or comme le premier système monétaire '
        'international complet, et insiste d’emblée sur sa particularité institutionnelle : '
        'contrairement à Bretton Woods, il ne résulte pas d’un accord monétaire '
        'international et aucune institution n’est chargée de son organisation. Les pays '
        'adoptent progressivement des règles communes, fondées sur la définition des '
        'monnaies en or et sur leur convertibilité : le système repose donc sur des '
        'engagements nationaux convergents. Pourquoi convergent-ils ? Parce que le système '
        'stabilise les relations de change, dans un monde où les échanges étaient '
        'compliqués par les fluctuations de la valeur des monnaies, l’incertitude sur les '
        'moyens de paiement et les difficultés de conversion. L’enchaînement est explicite : '
        'définition des monnaies en or, détermination des parités, stabilité des taux de '
        'change, diminution du risque de change, facilitation des échanges, développement de '
        'la première mondialisation. Les trois règles fondamentales commandent tout le '
        'reste. Première règle, chaque monnaie est définie par un poids fixe d’or : une livre '
        'sterling vaut sept virgule trente-deux grammes d’or, un dollar environ un virgule '
        'cinquante gramme, un franc environ zéro virgule vingt-neuf gramme d’or fin. Ces '
        'définitions suffisent à calculer les parités croisées : sept virgule trente-deux '
        'divisé par zéro virgule vingt-neuf donne environ vingt-cinq, d’où une livre pour '
        'environ vingt-cinq francs vingt-deux, et environ quatre dollars quatre-vingt-huit '
        'pour une livre. Deuxième règle, les banques centrales garantissent la '
        'convertibilité : les autorités s’engagent à échanger la monnaie nationale contre la '
        'quantité d’or correspondant à sa parité officielle, ce qui rend les parités '
        'crédibles. Troisième règle, la circulation internationale de l’or est libre, '
        'condition sans laquelle les deux premières resteraient théoriques. De ces règles '
        'découle un mécanisme de stabilisation que le cours détaille soigneusement, celui '
        'des points d’or. Un agent qui doit régler une dette à l’étranger a le choix entre '
        'acheter la devise et expédier de l’or ; il choisit le moyen le moins coûteux. Dès '
        'que le coût d’achat des devises dépasse celui d’un règlement en or, transport et '
        'assurance compris, il devient avantageux d’envoyer de l’or : c’est le point de '
        'sortie. Symétriquement, une appréciation suffisante rend avantageuse l’entrée '
        'd’or : c’est le point d’entrée. Les deux points délimitent donc des bornes de '
        'fluctuation autour de la parité centrale, et le cours en donne les valeurs — '
        'parité centrale de vingt-cinq francs vingt-deux pour une livre, point supérieur à '
        'environ vingt-cinq francs vingt-sept, point inférieur à environ vingt-cinq francs '
        'dix-sept, pour des coûts de transport et d’assurance d’environ zéro virgule deux '
        'pour cent. La stabilité des changes ne repose donc pas sur une intervention '
        'publique mais sur les arbitrages des agents économiques, ce qui suppose que la '
        'convertibilité et la liberté de circulation de l’or soient effectivement garanties. '
        'Le résultat est mesurable : entre 1879 et 1914, les grandes monnaies conservent '
        'globalement leurs parités-or, ce qui facilite les échanges commerciaux, les '
        'investissements internationaux, les contrats financiers et les placements de '
        'capitaux à l’étranger. Le deuxième mécanisme est celui de l’ajustement des '
        'déséquilibres extérieurs, que David Hume formule bien avant la généralisation du '
        'système. Le cours le décompose en cinq étapes pour un pays déficitaire : sortie '
        'd’or, contraction monétaire, diminution des prix, amélioration de la '
        'compétitivité, rééquilibrage extérieur. Et en cinq étapes symétriques pour un pays '
        'excédentaire : entrée d’or, expansion monétaire, hausse des prix, dégradation de la '
        'compétitivité-prix, réduction de l’excédent. Le système possède donc théoriquement '
        'un caractère autorégulateur, puisque chaque déséquilibre engendre sa propre '
        'correction sans décision politique. Mais le chapitre consacre une section entière à '
        'montrer que ce rééquilibrage repose sur trois hypothèses restrictives. Il suppose '
        'd’abord une relation entre quantité de monnaie et niveau des prix, dans une logique '
        'proche de la théorie quantitative, alors qu’en réalité les variations monétaires '
        'modifient aussi la production, l’investissement, l’emploi et la demande intérieure. '
        'Il suppose ensuite une capacité d’ajustement des prix et des salaires, car une '
        'baisse des prix exige une diminution des coûts de production, une pression sur les '
        'salaires, une contraction de la demande et des réductions d’effectifs. Il suppose '
        'enfin l’absence de neutralisation des mouvements d’or, alors que les banques '
        'centrales peuvent agir sur le crédit et la liquidité, notamment par leur taux '
        'd’escompte. Le mécanisme de Hume est donc une représentation théorique essentielle, '
        'mais l’ajustement réel dépend aussi des politiques bancaires et des mouvements de '
        'capitaux. Surtout, même lorsqu’il fonctionne, cet ajustement a un coût, et c’est la '
        'thèse centrale du chapitre : l’étalon-or privilégie l’équilibre extérieur au '
        'détriment de l’équilibre intérieur. Le pays déficitaire doit accepter une politique '
        'déflationniste, selon l’enchaînement sortie d’or, masse monétaire en baisse, '
        'crédit plus contraint, consommation et investissement en baisse, demande globale en '
        'baisse, production en baisse, chômage en hausse — avec pour les entreprises une '
        'diminution des ventes, une réduction des marges, des difficultés financières et des '
        'faillites. Jacques Rueff a résumé cette discipline par l’expression de régulation '
        'par la faillite : les déséquilibres se corrigent par une contrainte monétaire qui '
        'impose baisse des prix, diminution des salaires, faillites et contraction de '
        'l’activité. La loi du prix unique renforce encore cette contrainte, puisque le '
        'producteur national confronté aux prix internationaux ne peut pas compter sur une '
        'dépréciation pour retrouver sa compétitivité : il doit réduire ses coûts. Reste à '
        'expliquer la fin du système, et le chapitre la cherche moins dans un événement que '
        'dans une transformation. Le développement des grandes entreprises, dont certaines '
        'acquièrent un pouvoir de marché important, limite la flexibilité des prix ; le '
        'développement du syndicalisme à la fin du XIXᵉ siècle limite la flexibilité des '
        'salaires, les organisations cherchant à protéger les rémunérations et à défendre '
        'l’emploi. La rigidité accrue rend l’ajustement des coûts plus difficile, donc la '
        'baisse de l’activité et le chômage plus importants, donc le coût social de '
        'l’étalon-or plus élevé. Et les États, au XXᵉ siècle, accordent une importance '
        'croissante à l’emploi, à la croissance, à la stabilité de l’activité et à la '
        'protection sociale : la défense d’une parité fixe entre alors en contradiction avec '
        'les objectifs économiques nationaux. Le système n’est donc pas tombé par accident : '
        'il est devenu politiquement insoutenable à mesure que la hiérarchie de ses '
        'objectifs s’inversait.'
    ),
    add={
        'mec': [
            mec('Les trois règles, et ce que chacune garantit',
                'Première règle, la définition de chaque monnaie par un poids fixe d’or : '
                'elle fournit les parités, calculables par simple division — 7,32 grammes '
                'pour une livre sterling divisés par 0,29032 gramme pour un franc donnent '
                'environ 25,22 francs pour une livre. Deuxième règle, la convertibilité '
                'garantie par les banques centrales : elle rend la parité crédible, puisque '
                'tout détenteur peut en exiger l’exécution. Troisième règle, la libre '
                'circulation internationale de l’or : elle rend l’arbitrage possible, sans '
                'quoi les deux premières resteraient des déclarations. Les trois sont '
                'nécessaires ensemble, et c’est la suspension de la deuxième qui mettra fin '
                'au système pendant la guerre.'),
            mec('Les points d’or : une stabilité produite par l’arbitrage privé',
                'Un débiteur a le choix entre acheter des devises et expédier de l’or, et '
                'choisit le moins coûteux. Dès que la devise devient plus chère que le '
                'règlement en or, transport et assurance compris, l’or sort : c’est le point '
                'de sortie. Symétriquement, une appréciation suffisante rend l’entrée d’or '
                'avantageuse : c’est le point d’entrée. Les deux points bornent les '
                'fluctuations autour de la parité centrale — 25,22 francs pour une livre, '
                'bornes à environ 25,27 et 25,17, pour des coûts d’environ 0,2 %. La '
                'stabilité des changes ne résulte donc d’aucune intervention publique, mais '
                'des arbitrages des agents, à condition que la convertibilité et la liberté '
                'de circulation de l’or soient effectivement garanties.'),
            mec('Le mécanisme de Hume, en cinq étapes',
                'Pour un pays déficitaire : sortie d’or, contraction monétaire, diminution '
                'des prix, amélioration de la compétitivité, rééquilibrage extérieur. Pour '
                'un pays excédentaire, la séquence symétrique : entrée d’or, expansion '
                'monétaire, hausse des prix, dégradation de la compétitivité-prix, réduction '
                'de l’excédent. Le système possède ainsi théoriquement un caractère '
                'autorégulateur : le déséquilibre engendre sa propre correction, et aucune '
                'décision politique n’est requise. C’est cette propriété qui a fait la '
                'réputation de l’étalon-or, et c’est elle que les trois hypothèses '
                'restrictives viennent relativiser.'),
            mec('Les trois hypothèses dont dépend l’automaticité',
                'Le rééquilibrage suppose d’abord que les variations de la masse monétaire '
                'se répercutent sur les prix, dans une logique proche de la théorie '
                'quantitative — alors qu’elles modifient aussi la production, '
                'l’investissement, l’emploi et la demande. Il suppose ensuite que les prix '
                'et les salaires puissent effectivement baisser, ce qui exige une '
                'diminution des coûts, une pression sur les salaires et des réductions '
                'd’effectifs. Il suppose enfin que les banques centrales laissent les '
                'mouvements d’or produire leurs effets, alors qu’elles peuvent les '
                'neutraliser en agissant sur le crédit et la liquidité, notamment par leur '
                'taux d’escompte. L’ajustement réel dépend donc des politiques bancaires '
                'autant que des flux métalliques.'),
            mec('La hiérarchie des objectifs : l’extérieur avant l’intérieur',
                'Le coût de l’automaticité est intérieur. Pour un pays déficitaire, '
                'l’enchaînement est : sortie d’or, masse monétaire en baisse, crédit plus '
                'contraint, consommation et investissement en baisse, demande globale en '
                'baisse, production en baisse, chômage en hausse — avec pour les entreprises '
                'baisse des ventes, réduction des marges, difficultés financières et '
                'faillites. Le système rétablit l’équilibre extérieur en dégradant la '
                'situation intérieure : c’est un choix de hiérarchie entre objectifs, non '
                'une neutralité technique.'),
            mec('Pourquoi le système devient insoutenable',
                'Trois transformations se conjuguent. Le développement des grandes '
                'entreprises, dont certaines acquièrent un pouvoir de marché, rend les prix '
                'moins réactifs aux variations monétaires. Le développement du syndicalisme '
                'à la fin du XIXᵉ siècle rend la baisse des salaires plus difficile à '
                'imposer. Et les États accordent au XXᵉ siècle une importance croissante à '
                'l’emploi, à la croissance, à la stabilité de l’activité et à la protection '
                'sociale. Les rigidités rendent l’ajustement plus coûteux au moment même où '
                'les gouvernements deviennent moins disposés à l’imposer : la défense de la '
                'parité entre en contradiction avec les objectifs nationaux.'),
        ],
        'args': [
            arg('L’étalon-or a effectivement rempli sa fonction principale : entre 1879 et '
                '1914, les grandes monnaies étudiées conservent globalement leurs '
                'parités-or, ce qui facilite les échanges commerciaux, les investissements '
                'internationaux, les contrats financiers et les placements de capitaux à '
                'l’étranger.',
                'La stabilité suppose que les trois règles soient respectées, et en '
                'particulier que la convertibilité et la libre circulation de l’or soient '
                'effectivement garanties : ce sont elles qui rendent l’arbitrage possible et '
                'donc les points d’or opérants.',
                'Cette stabilité est celle des parités, non celle de l’activité : le cours '
                'montre que son maintien suppose d’accepter la déflation, le chômage et les '
                'faillites dans les pays déficitaires. La réussite du système se mesure sur '
                'le change, son coût sur l’emploi.'),
            arg('Le système est remarquable par sa nature institutionnelle : il fonctionne '
                'sans accord international ni institution de gestion, par la seule '
                'convergence d’engagements nationaux.',
                'La convergence suppose que les pays aient le même intérêt à la stabilité '
                'des changes, ce que le cours explique par les difficultés antérieures des '
                'échanges — fluctuations des monnaies, incertitude sur les moyens de '
                'paiement, risques supportés par les commerçants.',
                'L’absence d’institution est aussi une faiblesse : il n’existe ni prêteur '
                'en dernier ressort international, ni mécanisme de concertation en cas de '
                'crise, ce que l’entre-deux-guerres révélera cruellement et que Bretton '
                'Woods corrigera en créant le FMI.'),
            arg('Le mécanisme de Hume fournit le premier modèle complet d’ajustement '
                'automatique des balances des paiements, et reste la référence à laquelle '
                'tous les régimes ultérieurs se comparent.',
                'L’automaticité suppose les trois hypothèses que le cours énumère : '
                'transmission de la monnaie aux prix, flexibilité des prix et des salaires, '
                'absence de neutralisation des mouvements d’or par les banques centrales.',
                'Aucune des trois n’est pleinement vérifiée. Le cours conclut que '
                'l’ajustement réel ne dépend pas uniquement des mouvements physiques d’or, '
                'mais aussi des politiques bancaires et des mouvements de capitaux : le '
                'modèle décrit une tendance, non un automatisme.'),
            arg('L’étalon-or éclaire par contraste tous les régimes suivants, puisqu’il '
                'représente le cas limite où l’équilibre extérieur prime absolument sur '
                'l’équilibre intérieur.',
                'La comparaison suppose de raisonner par le triangle d’incompatibilité : '
                'l’étalon-or combine fixité des changes et mobilité des capitaux en '
                'renonçant à l’autonomie monétaire.',
                'Le contraste a une limite : le système ne fonctionnait pas aussi '
                'automatiquement que son principe le suggère, les banques centrales '
                'disposant d’une marge pour neutraliser partiellement les mouvements d’or, '
                'et la Banque d’Angleterre jouant un rôle central dans son fonctionnement '
                'effectif.'),
        ],
        'crit': [
            crit('L’étalon-or était un système automatique, qui fonctionnait sans '
                 'intervention des autorités.',
                 'La présentation habituelle, que le chapitre nuance explicitement.',
                 'Le cours distingue le modèle théorique de son fonctionnement effectif. '
                 'L’automaticité suppose que les banques centrales laissent les mouvements '
                 'd’or produire leurs effets sur la masse monétaire ; or elles peuvent agir '
                 'sur le crédit et la liquidité, notamment en modifiant leur taux '
                 'd’escompte. L’ajustement réel dépend donc aussi des politiques bancaires '
                 'et des mouvements de capitaux. Le système était en outre organisé en '
                 'pratique autour de la livre sterling, la Banque d’Angleterre jouant un '
                 'rôle central, ce qui contredit la symétrie théorique entre les monnaies.'),
            crit('Le retour à l’étalon-or serait souhaitable, puisqu’il garantissait la '
                 'stabilité monétaire et la discipline des États.',
                 'L’argument des partisans d’un ancrage métallique, auquel le chapitre '
                 'oppose le coût de l’ajustement.',
                 'Le cours montre que la discipline avait un prix précis : l’ajustement '
                 'passait par la contraction de l’activité, la baisse des prix et des '
                 'salaires, les faillites et le chômage — ce que Jacques Rueff appelait la '
                 'régulation par la faillite. Ce coût est devenu politiquement intenable à '
                 'mesure que les États accordaient davantage d’importance à l’emploi, à la '
                 'croissance et à la protection sociale. Le retour supposerait donc de '
                 'renoncer à cette hiérarchie des objectifs, et non seulement d’adopter une '
                 'règle monétaire.'),
            crit('La fin de l’étalon-or s’explique par la Première Guerre mondiale, qui a '
                 'contraint les États à suspendre la convertibilité.',
                 'L’explication événementielle, que le chapitre complète par une explication '
                 'structurelle.',
                 'La guerre fournit l’occasion, non la cause. Le cours montre que le système '
                 'devenait de moins en moins soutenable avant 1914 : le développement des '
                 'grandes entreprises limitait la flexibilité des prix, celui du '
                 'syndicalisme la flexibilité des salaires, et les États accordaient une '
                 'importance croissante à la stabilité intérieure. Les rigidités rendaient '
                 'l’ajustement plus coûteux au moment où les gouvernements devenaient moins '
                 'disposés à l’imposer. La suspension de la convertibilité pendant la '
                 'guerre vient donc achever une contradiction déjà constituée.'),
            crit('L’étalon-or était un système symétrique, dans lequel toutes les monnaies '
                 'avaient le même statut.',
                 'La lecture que suggèrent les trois règles, et que le chapitre corrige dans '
                 'sa partie sur la livre sterling.',
                 'Le cours établit que le système, officiellement symétrique, fonctionnait '
                 'en pratique autour de la livre sterling. La domination industrielle et '
                 'financière britannique, la place de Londres comme centre financier '
                 'international et les exportations de capitaux britanniques diffusaient la '
                 'livre auprès des non-résidents, de sorte que le Royaume-Uni pouvait régler '
                 'ses transactions sans exporter systématiquement de l’or. Le cours y voit '
                 'les prémices du dilemme de Triffin : la diffusion internationale de la '
                 'livre augmentait les engagements de conversion et fragilisait donc la '
                 'convertibilité même qui la fondait.'),
        ],
        'aut': [
            aut('David Hume',
                'Un déséquilibre extérieur se corrige de lui-même par les flux d’or et les '
                'variations de prix qu’ils provoquent.',
                'Le chapitre 7 décompose le mécanisme en cinq étapes pour un pays '
                'déficitaire — sortie d’or, contraction monétaire, diminution des prix, '
                'amélioration de la compétitivité, rééquilibrage extérieur — et en cinq '
                'étapes symétriques pour un pays excédentaire. L’apport de Hume est de '
                'montrer qu’un régime de changes fixes adossé à un métal possède '
                'théoriquement un caractère autorégulateur. Le cours en expose aussitôt les '
                'trois hypothèses restrictives : transmission de la monnaie aux prix, '
                'flexibilité des prix et des salaires, absence de neutralisation des '
                'mouvements d’or par les banques centrales.'),
            aut('Jacques Rueff',
                'L’ajustement sous l’étalon-or est une « régulation par la faillite ».',
                'La formule que rapporte le chapitre 7 résume le caractère contraignant de '
                'la discipline métallique : les déséquilibres se corrigent par une '
                'contrainte monétaire qui impose baisse des prix, diminution des salaires, '
                'faillites et contraction de l’activité. La séquence complète est : déficit '
                'extérieur, sortie d’or, contraction monétaire, déflation, difficultés des '
                'entreprises, faillites et chômage, réduction des coûts de production, '
                'restauration progressive de la compétitivité. L’expression a l’avantage de '
                'nommer le coût social d’un mécanisme habituellement présenté comme '
                'purement technique.'),
            aut('Robert Triffin',
                'La diffusion internationale d’une monnaie augmente les engagements de '
                'conversion de son émetteur et finit par fragiliser la confiance dans sa '
                'convertibilité.',
                'Le chapitre 7 montre que la contradiction apparaît dès l’étalon-or, sur la '
                'livre sterling, avant de se reproduire sur le dollar à Bretton Woods. La '
                'séquence est en trois étapes : diffusion internationale de la livre, '
                'augmentation des engagements de conversion, apparition d’un risque de '
                'confiance. Le Royaume-Uni pouvait régler ses transactions sans exporter '
                'systématiquement de l’or, ce qui constituait un privilège — mais ce '
                'privilège même minait la crédibilité de la convertibilité sur laquelle il '
                'reposait.'),
            aut('Robert Peel',
                'La création monétaire doit être strictement encadrée par les réserves d’or.',
                'Le chapitre 7 présente le Peel’s Act de 1844 comme l’institutionnalisation '
                'du principe défendu par la Currency School, qui soutenait que l’émission de '
                'billets devait être gagée sur l’or afin d’éviter les excès de crédit. '
                'L’opposition avec la Banking School, favorable à une conception plus souple '
                'de la création monétaire, structure le débat monétaire du XIXᵉ siècle et '
                'fournit l’arrière-plan théorique de l’étalon-or : la règle métallique y est '
                'tenue pour la garantie contre l’arbitraire monétaire.'),
            aut('Charles Kindleberger',
                'La stabilité du système international suppose une puissance capable d’en '
                'supporter le coût, et le déclin britannique a ouvert une crise d’hégémonie '
                'monétaire.',
                'Le chapitre 7 mobilise Kindleberger au moment du déclin de la livre : la '
                'Première Guerre mondiale accélère l’affaiblissement financier britannique, '
                'la faiblesse relative des réserves d’or limite la capacité du Royaume-Uni à '
                'fournir des liquidités tout en défendant sa monnaie, et son rôle de prêteur '
                'international en dernier ressort s’en trouve réduit. L’étalon-or classique '
                'ne disparaît donc pas seulement parce que ses règles sont suspendues, mais '
                'parce que la puissance qui en assurait le fonctionnement effectif ne peut '
                'plus le faire.'),
        ],
        'faits': [
            fait('Les parités-or du cours : 1 livre sterling = 7,32 grammes d’or, 1 dollar '
                 '≈ 1,50 gramme, 1 franc ≈ 0,29032 gramme d’or fin, d’où 1 livre ≈ 25,22 '
                 'francs et 1 livre ≈ 4,88 dollars.',
                 'Les parités croisées se calculent par simple division des poids d’or : '
                 'c’est ce qui rend le système lisible et explique qu’il ait pu se diffuser '
                 'sans accord international ni institution de gestion.'),
            fait('Les points d’or délimitent les fluctuations : parité centrale de 25,22 '
                 'francs pour une livre, point supérieur à environ 25,27 francs, point '
                 'inférieur à environ 25,17 francs, pour des coûts de transport et '
                 'd’assurance d’environ 0,2 %.',
                 'L’écart entre les bornes est exactement le coût d’expédition de l’or : la '
                 'bande de fluctuation n’est pas décrétée, elle est le produit d’un calcul '
                 'économique privé, ce qui fait de l’étalon-or un régime de change fixe sans '
                 'autorité de change.'),
            fait('Entre 1879 et 1914, les grandes monnaies étudiées conservent globalement '
                 'leurs parités-or.',
                 'La performance est réelle et mesurable : c’est elle qui fonde la réputation '
                 'du système et qui explique qu’il ait accompagné la première mondialisation '
                 'des échanges et des capitaux.'),
            fait('Le cours récapitule les trois hypothèses du rééquilibrage automatique : '
                 'une relation entre quantité de monnaie et niveau des prix, une capacité '
                 'd’ajustement des prix et des salaires, et l’absence de neutralisation des '
                 'mouvements d’or par les banques centrales.',
                 'Les trois hypothèses fournissent un plan de critique complet du mécanisme '
                 'de Hume, et chacune renvoie à un débat ultérieur : théorie quantitative, '
                 'rigidités nominales, indépendance de la politique monétaire.'),
            fait('Le système ne résulte d’aucun accord monétaire international et aucune '
                 'institution n’est chargée de son organisation : les pays adoptent '
                 'progressivement des règles communes fondées sur la définition des monnaies '
                 'en or et sur leur convertibilité.',
                 'C’est la différence décisive avec Bretton Woods, et elle explique à la '
                 'fois la souplesse du système — il se diffuse par convergence — et sa '
                 'fragilité : il n’existe ni concertation ni prêteur en dernier ressort '
                 'international en cas de crise.'),
        ],
        'diss': [
            diss('Sujet du type « L’étalon-or était-il un système automatique ? »',
                 'La réponse exige de séparer le principe et le fonctionnement effectif, ce '
                 'que le chapitre fait explicitement. Au principe, l’automaticité est '
                 'double. Sur le change d’abord, par les points d’or : les agents arbitrent '
                 'entre l’achat de devises et l’expédition d’or, ce qui borne les '
                 'fluctuations autour de la parité centrale sans aucune intervention '
                 'publique — 25,22 francs pour une livre, bornes à 25,27 et 25,17 pour des '
                 'coûts d’environ 0,2 %. Sur les déséquilibres ensuite, par le mécanisme de '
                 'Hume : un déficit provoque une sortie d’or, donc une contraction '
                 'monétaire, donc une baisse des prix, donc un gain de compétitivité, donc '
                 'un rééquilibrage. Mais l’automaticité repose sur trois hypothèses que le '
                 'cours énumère et qu’aucune n’est pleinement vérifiée : la transmission des '
                 'variations monétaires aux seuls prix, alors qu’elles affectent aussi la '
                 'production et l’emploi ; la flexibilité des prix et des salaires, que le '
                 'développement des grandes entreprises et du syndicalisme réduit ; et '
                 'l’absence de neutralisation des mouvements d’or, alors que les banques '
                 'centrales peuvent agir sur le crédit et la liquidité par leur taux '
                 'd’escompte. S’y ajoute une asymétrie de fait : le système, officiellement '
                 'symétrique, fonctionnait en pratique autour de la livre sterling et de la '
                 'Banque d’Angleterre. On conclut que l’étalon-or n’était pas un automate '
                 'mais un régime dont la règle structurait fortement les choix, tout en '
                 'laissant aux autorités monétaires une marge d’action — et dont le '
                 'fonctionnement supposait un acteur central capable d’en assurer la '
                 'liquidité.',
                 'Le plan principe-pratique est le bon parce que le chapitre lui-même '
                 'procède ainsi : il expose Hume, puis consacre une section aux hypothèses '
                 'restrictives. Il permet surtout de conclure sans trancher par oui ou non, '
                 'ce qui est la réponse juste.',
                 'La marge dont disposaient les banques centrales pour neutraliser '
                 'partiellement les mouvements d’or en modifiant leur taux d’escompte.'),
            diss('Sujet du type « Pourquoi les régimes de change fixe finissent-ils par '
                 'céder ? »',
                 'L’étalon-or fournit le cas d’école, parce que sa fin ne s’explique ni par '
                 'une erreur de gestion ni par un choc unique. Il faut partir de la '
                 'hiérarchie des objectifs que tout régime de change fixe impose : la parité '
                 'd’abord, l’activité intérieure ensuite. L’ajustement d’un déficit passe par '
                 'une sortie d’or, une contraction monétaire, une déflation, des faillites '
                 'et du chômage — ce que Jacques Rueff nomme la régulation par la faillite. '
                 'Ce coût est supportable tant que deux conditions tiennent : que les prix '
                 'et les salaires soient effectivement flexibles, et que les gouvernements '
                 'acceptent de faire primer l’extérieur sur l’intérieur. Or le chapitre '
                 'montre que les deux conditions se dégradent simultanément à partir de la '
                 'fin du XIXᵉ siècle. La concentration industrielle donne aux entreprises un '
                 'pouvoir de marché qui rend les prix moins réactifs ; le développement du '
                 'syndicalisme rend la baisse des salaires plus difficile à imposer ; et les '
                 'États accordent une importance croissante à l’emploi, à la croissance et à '
                 'la protection sociale. L’ajustement devient donc plus coûteux au moment '
                 'même où il devient politiquement moins acceptable. La guerre fournit '
                 'l’occasion de suspendre la convertibilité, elle ne crée pas la '
                 'contradiction. On généralise ensuite : le même schéma vaut pour Bretton '
                 'Woods, dont la fixité cède lorsque la mobilité des capitaux rend son '
                 'arbitrage trop coûteux, et pour le Système monétaire européen en 1992-1993, '
                 'lorsque les taux allemands élevés rendent la défense des parités '
                 'incompatible avec l’activité intérieure. On conclut qu’un régime de change '
                 'fixe cède lorsque le coût interne de la parité dépasse ce que le système '
                 'politique est disposé à supporter.',
                 'La force de ce raisonnement est de ne pas chercher la cause dans un '
                 'événement mais dans un rapport entre un coût économique et une tolérance '
                 'politique, ce qui le rend transposable à tous les régimes de change fixe et '
                 'donne au devoir sa portée générale.',
                 'La sortie de la livre sterling du mécanisme de change européen en septembre '
                 '1992, où le Royaume-Uni refuse de maintenir des taux élevés alignés sur '
                 'ceux de l’Allemagne au détriment de son activité.'),
        ],
    },
    ch=['26', '21'],
    voisins=['n21-systeme-monetaire-international', 'n21-bretton-woods',
             'n20-changes-fixes-flottants', 'n20-triangle-incompatibilite'],
    apports=[
        ap('27', 'C. Les trois règles fondamentales de l’étalon-or',
           'Les trois règles et les parités-or',
           'Le chapitre énonce les trois règles — définition de chaque monnaie par un poids '
           'fixe d’or, convertibilité garantie par les banques centrales, libre circulation '
           'internationale de l’or — et donne les parités chiffrées : 7,32 grammes pour une '
           'livre sterling, environ 1,50 gramme pour un dollar, environ 0,29032 gramme pour '
           'un franc, d’où une livre à environ 25,22 francs.',
           'Base de tout développement sur l’étalon-or. Donner les trois règles dans l’ordre '
           'et montrer que les parités croisées se calculent par division permet d’expliquer '
           'que le système ait pu se passer d’institution.'),
        ap('27', 'D. Les points d’or assurent la stabilité des taux de change',
           'Les points d’or',
           'Le chapitre explique le mécanisme le plus élégant du système : les agents '
           'choisissent le moyen de paiement le moins coûteux, de sorte que l’arbitrage '
           'entre achat de devises et expédition d’or borne les fluctuations. Il donne les '
           'valeurs — parité de 25,22 francs, bornes à 25,27 et 25,17, coûts de transport et '
           'd’assurance d’environ 0,2 %.',
           'Mécanisme à exposer plutôt qu’à mentionner : il montre qu’un régime de change '
           'fixe peut tenir sans autorité de change, et que la largeur de la bande est '
           'déterminée par un coût de transport. C’est l’exemple le plus frappant d’une '
           'stabilité produite par des comportements privés.'),
        ap('27', 'A. David Hume explique le mécanisme d’ajustement par les flux d’or',
           'Le mécanisme de Hume en cinq étapes',
           'Le chapitre décompose l’ajustement d’un pays déficitaire — sortie d’or, '
           'contraction monétaire, diminution des prix, amélioration de la compétitivité, '
           'rééquilibrage extérieur — puis la séquence symétrique pour un pays excédentaire, '
           'et conclut que le système possède théoriquement un caractère autorégulateur.',
           'À écrire étape par étape, dans les deux sens : traiter aussi le cas excédentaire '
           'montre que l’ajustement est censé être symétrique, ce qui prépare la critique — '
           'il ne l’était pas, les pays excédentaires pouvant neutraliser les entrées d’or.'),
        ap('27', 'B. Le rééquilibrage automatique repose sur des hypothèses restrictives',
           'Les trois hypothèses du rééquilibrage',
           'Le chapitre énumère ce que l’automaticité suppose : une relation entre quantité '
           'de monnaie et niveau des prix, une capacité d’ajustement des prix et des '
           'salaires, et l’absence de neutralisation des mouvements d’or par les banques '
           'centrales. Il conclut que l’ajustement réel dépend aussi des politiques bancaires '
           'et des mouvements de capitaux.',
           'Plan de critique complet, en trois points, chacun renvoyant à un débat plus large. '
           'C’est la deuxième partie naturelle d’un sujet sur l’automaticité de l’étalon-or.'),
        ap('27', 'C. L’étalon-or privilégie l’équilibre extérieur au détriment de l’équilibre intérieur',
           'Le coût interne de la discipline, et la formule de Rueff',
           'Le chapitre donne l’enchaînement complet — sortie d’or, masse monétaire en '
           'baisse, crédit contraint, demande et production en baisse, chômage en hausse — '
           'et rapporte l’expression de Jacques Rueff, la régulation par la faillite. Il '
           'ajoute que la loi du prix unique renforce la contrainte, le producteur national '
           'ne pouvant compter sur une dépréciation pour retrouver sa compétitivité.',
           'C’est le cœur du sujet pour toute dissertation comparant les régimes de change : '
           'la fixité n’élimine pas l’ajustement, elle le déplace du change vers les prix, '
           'les salaires et l’emploi. La formule de Rueff est la citation à retenir.'),
        ap('27', 'D. Les transformations économiques et sociales rendent l’étalon-or de moins en moins soutenable',
           'Pourquoi le système devient politiquement intenable',
           'Le chapitre explique la fin du régime par trois transformations convergentes : '
           'le pouvoir de marché des grandes entreprises réduit la flexibilité des prix, le '
           'syndicalisme réduit celle des salaires, et les États accordent une importance '
           'croissante à l’emploi, à la croissance et à la protection sociale.',
           'Argument décisif pour éviter l’explication par la seule guerre. Il permet de '
           'conclure qu’un régime de change fixe cède lorsque le coût interne de la parité '
           'dépasse la tolérance politique — thèse transposable à Bretton Woods et au '
           'Système monétaire européen.'),
    ],
)
