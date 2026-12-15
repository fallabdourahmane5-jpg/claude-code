# -*- coding: utf-8 -*-
"""Retouches des dossiers de l'ensemble 21 — La régionalisation, l'Europe et la
gouvernance mondiale — à la lumière des chapitres 7 et 8 de 2ᵉ année."""

from pf_base import dossier, ap, mec, arg, crit, aut, fait, diss

# ------------------------------------- n21-systeme-monetaire-international
dossier(
    'n21-systeme-monetaire-international',
    defi=(
        'Le système monétaire international désigne l’organisation des relations '
        'monétaires entre pays : le régime de change retenu, la monnaie qui sert de '
        'référence, les institutions qui en assurent le fonctionnement. Dominique Plihon '
        'lui assigne trois fonctions — assurer la circulation des monnaies, permettre '
        'l’ajustement des balances des paiements, fournir les liquidités internationales — '
        'et le chapitre 7 de 2ᵉ année en retrace quatre configurations successives : '
        'l’étalon-or de 1879 à 1914, les désordres de l’entre-deux-guerres, Bretton Woods '
        'de 1944 à 1973, et le flottement depuis les accords de la Jamaïque de 1976.'
    ),
    expl=(
        'Le cours aborde le système monétaire international par la question de l’ordre : '
        'quelles règles permettent à des monnaies nationales différentes d’organiser des '
        'paiements internationaux stables ? Le chapitre 7 de 2ᵉ année répond d’abord par '
        'les fonctions, avant de répondre par l’histoire, et cet ordre est le bon. Selon '
        'Dominique Plihon, tout système monétaire international doit remplir trois '
        'fonctions, auxquelles correspondent trois questions centrales. La circulation des '
        'monnaies : comment les monnaies s’échangent-elles ? Cela suppose la convertibilité '
        'et un régime de change. L’ajustement des balances des paiements : comment corriger '
        'les déséquilibres extérieurs ? Cela peut se faire par les mécanismes de marché, '
        'et le cours avertit aussitôt que cet ajustement n’est pas systématique puisqu’il '
        'dépend de la réaction des volumes exportés et importés aux variations de prix, ou '
        'par les politiques économiques. La fourniture de liquidités internationales : '
        'comment permettre aux pays de régler leurs transactions ? Les liquidités sont des '
        'actifs suffisamment liquides et largement acceptés — or monétaire, devises '
        'internationales, réserves officielles de change, droits de tirage spéciaux du FMI — '
        'et le système doit en fournir assez pour accompagner l’expansion des échanges, '
        'sans qu’une création excessive ne fragilise la confiance. Cette dernière tension '
        'est la matrice du dilemme de Triffin, et elle se retrouve à l’identique dans '
        'chacune des configurations historiques. Le chapitre souligne ensuite un caractère '
        'structurel : le système monétaire international est profondément asymétrique. '
        'Toutes les monnaies n’y occupent pas la même place — certaines ne circulent qu’à '
        'l’intérieur de leur pays, d’autres largement à l’échelle internationale — et cette '
        'asymétrie confère au pays émetteur de la monnaie dominante un pouvoir monétaire '
        'particulier. Le mécanisme est détaillé : une hausse des taux directeurs de la '
        'Réserve fédérale accroît la rémunération des placements en dollars, attire les '
        'capitaux, apprécie le dollar ; pour les économies émergentes, les capitaux '
        'partent, la monnaie se déprécie, la dette en dollars devient plus coûteuse et la '
        'stabilité financière se fragilise. Une décision prise pour répondre à un problème '
        'intérieur américain produit donc des déséquilibres ailleurs — c’est la '
        'caractéristique essentielle du système contemporain. Vient alors l’histoire, en '
        'quatre configurations qui se distinguent par leurs réponses aux trois fonctions. '
        'L’étalon-or de 1879 à 1914 définit chaque monnaie par un poids fixe d’or, charge '
        'les banques centrales d’en garantir la convertibilité et laisse circuler l’or '
        'librement : la circulation est assurée par les points d’or, l’ajustement par le '
        'mécanisme de Hume, et la liquidité par le stock métallique — au prix de la '
        'subordination de l’équilibre intérieur à l’équilibre extérieur. L’entre-deux-'
        'guerres est la période des désordres : déclin britannique, tentatives de retour à '
        'l’or, guerres monétaires. Bretton Woods, en 1944, réunit quarante-quatre pays, '
        'crée le FMI et institue des taux de change fixes mais ajustables organisés autour '
        'du dollar convertible en or pour les autorités monétaires étrangères, avec une '
        'mobilité des capitaux restreinte ; la logique est explicite — stabilité des '
        'changes, réduction de l’incertitude, facilitation des paiements, développement des '
        'échanges. Le flottement, enfin, naît d’une crise : dans les années 1970 se '
        'combinent ralentissement de la croissance, chocs pétroliers, inflation et montée '
        'du chômage ; les États-Unis suspendent la convertibilité du dollar en or en 1971, '
        'les principales monnaies passent au flottement, et les accords de la Jamaïque de '
        'janvier 1976 entérinent la transformation en supprimant le rôle officiel de l’or. '
        'Le troisième temps est contemporain. Le dollar conserve sa centralité : les titres '
        'du Trésor américain sont recherchés parce qu’ils associent liquidité, sécurité et '
        'rôle central du dollar — le cours parle d’actif sûr mondial — de sorte que les '
        'États-Unis peuvent attirer massivement les capitaux, emprunter dans leur propre '
        'monnaie et bénéficier d’une demande internationale permanente, ce qu’on qualifie '
        'de privilège exorbitant. Mais le chapitre insiste sur le caractère révocable de ce '
        'statut : la domination d’une monnaie internationale dépend de la puissance '
        'économique, financière et politique de son émetteur, et peut être remise en cause '
        'lorsque celui-ci perd sa suprématie économique, lorsque sa situation financière se '
        'dégrade, lorsque la confiance diminue, ou lorsqu’une autre puissance devient '
        'capable de fournir des liquidités et des actifs crédibles. Le précédent est connu : '
        'la livre sterling dominait jusqu’en 1914, et le dollar l’a remplacée après '
        'l’endettement britannique de la Première Guerre mondiale. D’où les scénarios que '
        'le chapitre examine pour l’avenir : le polycentrisme monétaire, dans lequel '
        'plusieurs pôles se partagent les fonctions internationales sans qu’une seule devise '
        'les exerce toutes ; la montée de l’euro comme second pilier ; ou la prolongation '
        'de l’hégémonie américaine.'
    ),
    fix={
        'faits': {4: fait(
            'Le système se structure en quatre périodes : l’étalon-or de 1879 à 1914, les '
            'désordres de l’entre-deux-guerres, Bretton Woods de 1944 à 1973, et le '
            'flottement depuis les accords de la Jamaïque de janvier 1976, qui suppriment '
            'le rôle officiel de l’or.',
            'La périodisation est l’ossature du chapitre : chaque rupture s’explique par '
            'l’impossibilité de tenir simultanément les trois réponses du régime précédent '
            '— circulation, ajustement, liquidité.'
        )},
    },
    add={
        'mec': [
            mec('Les trois fonctions, et la tension qui les relie',
                'Tout système monétaire international doit assurer la circulation des '
                'monnaies, l’ajustement des balances des paiements et la fourniture de '
                'liquidités internationales. Les deux premières sont des questions '
                'd’organisation ; la troisième porte en elle une contradiction. Le commerce '
                'international croissant accroît les besoins de paiements, donc la demande '
                'de liquidités internationales, qu’il faut alimenter suffisamment ; mais '
                'une création excessive de liquidités fragilise la confiance dans la monnaie '
                'qui les fournit. Fournir assez sans compromettre la stabilité : cette '
                'tension est la matrice du dilemme de Triffin, et elle réapparaît à chaque '
                'configuration historique.'),
            mec('L’asymétrie comme caractéristique structurelle, non comme accident',
                'Le chapitre pose l’asymétrie avant même l’histoire : toutes les monnaies '
                'n’occupent pas la même place, certaines ne circulant qu’à l’intérieur de '
                'leur pays. Il en tire que les décisions monétaires de l’émetteur de la '
                'monnaie dominante produisent des effets internationaux considérables. Une '
                'hausse des taux de la Réserve fédérale attire les capitaux et apprécie le '
                'dollar ; pour les économies émergentes, les capitaux partent, la monnaie se '
                'déprécie et la dette en dollars s’alourdit. Une décision prise pour un '
                'problème intérieur devient ainsi un choc extérieur pour les autres.'),
            mec('Un statut révocable : les quatre causes de bascule',
                'Le chapitre énumère ce qui peut mettre fin à la domination d’une monnaie : '
                'la perte de suprématie économique du pays émetteur, la dégradation de sa '
                'situation financière, la baisse de la confiance qui lui est accordée, et '
                'l’apparition d’une autre puissance capable de fournir des liquidités et '
                'des actifs crédibles. Le remplacement de la livre par le dollar après 1914 '
                'réunit les quatre conditions, ce qui en fait le précédent à partir duquel '
                'examiner l’avenir du dollar.'),
        ],
        'aut': [
            aut('Dominique Plihon',
                'Un système monétaire international remplit trois fonctions : assurer la '
                'circulation des monnaies, permettre l’ajustement des balances des '
                'paiements, fournir les liquidités internationales.',
                'Le chapitre 7 reprend cette tripartition de 2017 et lui associe trois '
                'questions centrales — comment les monnaies s’échangent-elles, comment '
                'corriger les déséquilibres extérieurs, comment permettre aux pays de régler '
                'leurs transactions. La grille a un intérêt majeur : elle permet de comparer '
                'les régimes historiques terme à terme plutôt que de les juxtaposer, et de '
                'montrer que chaque rupture vient de l’impossibilité de tenir l’une des '
                'trois réponses.'),
        ],
        'faits': [
            fait('Le chapitre énumère les formes de liquidités internationales : or '
                 'monétaire, devises internationales, réserves officielles de change, et '
                 'droits de tirage spéciaux du FMI.',
                 'La liste montre que la liquidité internationale n’est pas une catégorie '
                 'abstraite : elle a des supports identifiables, dont la composition change '
                 'avec les régimes — l’or au temps de l’étalon-or, les devises et les DTS '
                 'aujourd’hui.'),
        ],
        'diss': [
            diss('Sujet du type « Un système monétaire international peut-il reposer sur '
                 'une monnaie nationale ? »',
                 'La réponse se construit à partir des trois fonctions de Plihon. '
                 'L’avantage d’une monnaie nationale dominante est de résoudre les deux '
                 'premières à peu de frais : la circulation est assurée par une monnaie '
                 'véhiculaire unique, qui réduit les coûts de transaction, et la liquidité '
                 'internationale est fournie par l’émetteur sans qu’aucune institution '
                 'nouvelle soit nécessaire. La difficulté porte sur la troisième et sur la '
                 'nature de l’émetteur. Fournir au monde la liquidité dont il a besoin '
                 'suppose de laisser circuler un volume croissant de dollars, donc '
                 'd’accroître les engagements extérieurs américains ; mais plus ces '
                 'engagements excèdent la contrepartie disponible, plus la confiance dans '
                 'la monnaie s’érode. C’est exactement le dilemme de Triffin, que le '
                 'chapitre montre à l’œuvre deux fois : d’abord sur la livre sterling avant '
                 '1914, ensuite sur le dollar jusqu’en 1971. S’y ajoute l’asymétrie : les '
                 'décisions monétaires de l’émetteur deviennent des chocs pour les autres, '
                 'comme le montre l’enchaînement hausse des taux de la Fed, sortie de '
                 'capitaux, dépréciation, alourdissement de la dette en dollars. On nuance '
                 'enfin par l’observation : le dollar a survécu à la fin de sa '
                 'convertibilité, ce qui montre que sa centralité ne reposait pas sur son '
                 'adossement métallique mais sur les quatre conditions d’Aglietta et '
                 'Coudert — convertibilité, taille de l’économie, profondeur des marchés, '
                 'confiance. On conclut qu’un tel système est viable tant que ces conditions '
                 'tiennent, mais qu’il est structurellement exposé à la contradiction entre '
                 'les besoins du monde et l’intérêt national de l’émetteur.',
                 'Le raisonnement vaut parce qu’il ne dénonce pas l’hégémonie : il montre '
                 'qu’elle rend des services réels et qu’elle porte une contradiction '
                 'interne, ce qui permet de conclure sur les conditions de sa stabilité '
                 'plutôt que sur un jugement.',
                 'La double occurrence du dilemme de Triffin : sur la livre sterling avant '
                 '1914, puis sur le dollar jusqu’à la suspension de la convertibilité le '
                 '15 août 1971.'),
        ],
    },
    ch=['26', '28'],
    voisins=['n21-etalon-or', 'n20-desequilibres-mondiaux'],
    apports=[
        ap('27', 'À retenir — Les trois fonctions du SMI selon Plihon (2017)',
           'Les trois fonctions du système monétaire international',
           'Le chapitre donne la grille qui manquait pour comparer les régimes : '
           'circulation des monnaies, ajustement des balances des paiements, fourniture de '
           'liquidités internationales, chacune assortie de sa question centrale. Un '
           'régime n’est plus caractérisé par son degré de libéralisme mais par ses trois '
           'réponses.',
           'C’est le plan le plus solide pour un sujet sur le système monétaire '
           'international : traiter successivement les trois fonctions et montrer comment '
           'chaque régime y répond, plutôt que de dérouler la chronologie.'),
        ap('27', 'C. Le SMI est un système profondément asymétrique',
           'L’asymétrie posée d’emblée',
           'Le chapitre fait de l’asymétrie une caractéristique structurelle et non une '
           'conséquence tardive. Toutes les monnaies n’occupent pas la même place, et les '
           'décisions monétaires de l’émetteur de la monnaie dominante produisent des '
           'effets internationaux considérables : l’exemple d’une hausse des taux de la Fed '
           'en détaille l’enchaînement jusqu’à la dette en dollars des émergents.',
           'À placer en introduction d’une dissertation sur le système monétaire '
           'international : l’asymétrie est le fait premier, dont le privilège exorbitant '
           'et la dépendance des émergents sont deux faces.'),
        ap('27', 'L. Assurer l’alimentation en liquidités internationales',
           'La tension propre à la troisième fonction',
           'Le chapitre énumère les supports de la liquidité internationale — or monétaire, '
           'devises, réserves officielles, droits de tirage spéciaux — et formule la tension '
           'fondamentale : fournir suffisamment de liquidités sans compromettre la stabilité '
           'monétaire.',
           'C’est la formulation générale dont le dilemme de Triffin est le cas particulier. '
           'L’énoncer ainsi permet de montrer que la contradiction n’est pas propre au '
           'dollar : elle pèse sur tout émetteur de monnaie internationale.'),
        ap('27', 'H. La domination d’une monnaie internationale évolue historiquement',
           'Les quatre causes d’une bascule monétaire',
           'Le chapitre énumère ce qui peut mettre fin à une domination monétaire : perte '
           'de suprématie économique, dégradation financière, baisse de la confiance, '
           'apparition d’un concurrent capable de fournir liquidités et actifs crédibles. '
           'Il en tire que l’histoire de la livre sterling éclaire les interrogations '
           'contemporaines sur le dollar.',
           'Donne une grille de pronostic plutôt qu’une prédiction : examiner les quatre '
           'conditions pour l’euro et pour le yuan est la manière la plus rigoureuse de '
           'traiter un sujet sur l’avenir du système monétaire international.'),
    ],
)

# ----------------------------------------------- n21-monnaie-internationale
dossier(
    'n21-monnaie-internationale',
    expl=(
        'Le cours part d’une définition fonctionnelle et non juridique : ce qui fait d’une '
        'monnaie une monnaie internationale n’est pas une décision mais un usage. Une '
        'monnaie internationale est utilisée au-delà des frontières nationales à la fois '
        'par le secteur privé et par les banques centrales, et Krugman répartit ses six '
        'fonctions selon ces deux points de vue. Du côté privé : monnaie de libellé, '
        'puisque les contrats commerciaux et financiers sont rédigés dans cette monnaie '
        'même lorsque ni l’acheteur ni le vendeur n’en sont les ressortissants ; monnaie '
        'véhiculaire, puisque les transactions entre deux monnaies peu échangées passent '
        'par elle ; monnaie d’investissement, puisque les actifs qui en sont libellés sont '
        'recherchés. Du côté des banques centrales : monnaie d’ancrage — franc CFA ancré '
        'sur l’euro, dollar de Hong Kong sur le dollar américain ; monnaie d’intervention, '
        'achetée ou vendue pour agir sur le change ; monnaie de réserve, détenue dans les '
        'avoirs de réserve qui servent à intervenir sur le marché des changes, à payer des '
        'importations, à faire face à une sortie de capitaux et à assurer le service de la '
        'dette extérieure. Le chapitre 7 de 2ᵉ année reprend cette approche fonctionnelle '
        'en la ramenant aux trois fonctions traditionnelles de la monnaie portées à '
        'l’échelle mondiale — intermédiaire des échanges, unité de compte, réserve de '
        'valeur — et surtout il ajoute ce que la grille fonctionnelle ne disait pas : les '
        'conditions d’émergence. Michel Aglietta et Virginie Coudert en retiennent quatre, '
        'que le chapitre présente comme essentielles. La pleine convertibilité d’abord : '
        'une monnaie dont la conversion est administrativement limitée ne peut servir ni de '
        'monnaie de libellé ni de réserve, ce qui explique le retard du yuan. La taille et '
        'la puissance de l’économie émettrice ensuite, car il faut que la monnaie se '
        'diffuse aux non-résidents, ce qui se fait par deux canaux — les importations du '
        'pays émetteur, qui mettent sa monnaie entre les mains de ses fournisseurs, et ses '
        'exportations de capitaux. La profondeur et la liquidité des marchés financiers '
        'ensuite, car détenir une monnaie suppose de pouvoir y placer des fonds et les '
        'retirer sans provoquer de variation de prix. La confiance économique, '
        'institutionnelle et politique enfin, qui est la condition la moins technique et '
        'la plus décisive. Ces quatre conditions permettent d’évaluer les concurrents du '
        'dollar, ce que le chapitre fait explicitement. Le yuan progresse dans les '
        'paiements internationaux grâce à la puissance commerciale chinoise, mais '
        'l’inconvertibilité partielle, l’insuffisante profondeur des marchés financiers et '
        'les incertitudes institutionnelles l’empêchent encore de constituer une '
        'alternative crédible — le cours notant toutefois que les États-Unis eux-mêmes ne '
        'disposaient pas, au début du XXᵉ siècle, de marchés aussi sûrs et structurés '
        'qu’aujourd’hui, et que la création de la Fed en 1913 a participé à leur '
        'transformation. L’euro est le concurrent le plus crédible, puisqu’il réunit déjà '
        'convertibilité complète, zone économique importante, poids élevé dans le commerce '
        'et banque centrale crédible ; mais il n’a pas été conçu pour devenir la monnaie '
        'dominante du monde, son internationalisation ayant été largement laissée aux '
        'mécanismes de marché, et il bute sur la fragmentation des marchés de capitaux '
        'européens, faute d’un marché unique de dette souveraine — Bunds, OAT, BTP et '
        'obligations espagnoles ne présentant pas le même niveau de risque, ce que mesure '
        'le spread souverain. Le déficit d’actifs sûrs est chiffré : environ trente-sept '
        'pour cent du produit intérieur brut d’actifs souverains nationaux sûrs en Europe, '
        'contre environ quatre-vingt-neuf pour cent aux États-Unis. Le cours ajoute enfin '
        'une dimension géopolitique nouvelle, l’arsenalisation de la monnaie : sanctions '
        'financières, restrictions d’accès aux circuits de paiement, gel d’avoirs. Ces '
        'pratiques incitent certains pays à réduire leur dépendance au dollar, mais ne '
        'suffisent pas à remettre en cause sa domination, parce qu’aucune autre monnaie ne '
        'réunit aujourd’hui aussi complètement les quatre conditions.'
    ),
    add={
        'mec': [
            mec('Les quatre conditions d’émergence d’une monnaie internationale',
                'Aglietta et Coudert retiennent quatre conditions essentielles. La pleine '
                'convertibilité, sans laquelle la monnaie ne peut servir ni de libellé ni '
                'de réserve. La taille et la puissance de l’économie émettrice, qui '
                'déterminent la capacité à diffuser la monnaie hors des frontières. La '
                'profondeur et la liquidité des marchés financiers, qui permettent de '
                'placer et de retirer des fonds sans déplacer les prix. La confiance '
                'économique, institutionnelle et politique, qui est la moins technique et '
                'la plus difficile à acquérir. Les quatre sont cumulatives : c’est leur '
                'conjonction, et non l’une d’elles, qui fait une monnaie internationale.'),
            mec('La diffusion aux non-résidents par deux canaux',
                'Une monnaie ne devient internationale que si les non-résidents en '
                'détiennent. Le chapitre identifie deux voies. Les importations du pays '
                'émetteur, qui mettent sa monnaie entre les mains de ses fournisseurs '
                'étrangers. Et ses exportations de capitaux, qui la placent entre les mains '
                'des emprunteurs étrangers. La première voie explique que l’émetteur d’une '
                'monnaie internationale soit souvent déficitaire ; la seconde explique le '
                'rôle de Londres avant 1914 puis de New York après 1945.'),
            mec('L’arsenalisation, nouveau risque pour le statut international',
                'La puissance monétaire peut être employée comme instrument géopolitique : '
                'sanctions financières, restrictions d’accès aux circuits de paiement, gel '
                'd’avoirs. Le mécanisme se retourne partiellement contre son auteur, '
                'puisqu’il incite les pays visés et leurs partenaires à rechercher des '
                'circuits alternatifs. Mais le cours en borne la portée : ces pratiques ne '
                'suffisent pas à remettre en cause la domination du dollar, parce qu’aucune '
                'autre monnaie ne réunit aussi complètement les quatre conditions '
                'nécessaires.'),
        ],
        'aut': [
            aut('Michel Aglietta',
                'Quatre conditions sont nécessaires pour qu’une monnaie devienne '
                'internationale : pleine convertibilité, taille de l’économie émettrice, '
                'profondeur et liquidité des marchés financiers, confiance économique, '
                'institutionnelle et politique.',
                'Le chapitre 7 présente ces quatre conditions, établies avec Virginie '
                'Coudert, comme la grille d’évaluation du statut international d’une '
                'monnaie. Leur intérêt est d’être cumulatives et inégalement difficiles à '
                'remplir : la convertibilité relève d’une décision, la taille d’une '
                'trajectoire économique, la profondeur des marchés d’une construction '
                'institutionnelle longue, et la confiance d’un jugement que l’émetteur ne '
                'contrôle pas. C’est cette dernière qui explique que l’arsenalisation du '
                'dollar soit un risque pour son propre statut.'),
        ],
        'faits': [
            fait('La zone euro ne dispose pas d’un marché unique de dette souveraine : '
                 'Bunds allemands, OAT françaises, BTP italiens et obligations espagnoles '
                 'ne présentent pas le même niveau de risque, écart que mesure le spread '
                 'souverain. L’Europe compte environ 37 % du PIB d’actifs souverains '
                 'nationaux sûrs, contre environ 89 % aux États-Unis.',
                 'Le chiffre identifie l’obstacle précis à l’internationalisation de l’euro : '
                 'ce n’est ni sa convertibilité ni la taille de son économie qui lui '
                 'manquent, c’est la profondeur d’un marché d’actifs sûrs homogène — la '
                 'troisième condition d’Aglietta et Coudert.'),
            fait('Le yuan progresse dans les paiements internationaux grâce à la puissance '
                 'commerciale chinoise, mais l’inconvertibilité partielle, l’insuffisante '
                 'profondeur des marchés financiers et les incertitudes institutionnelles '
                 'l’empêchent de constituer une alternative crédible ; le cours rappelle '
                 'toutefois que les États-Unis eux-mêmes ne disposaient pas de marchés aussi '
                 'structurés au début du XXᵉ siècle, la création de la Fed en 1913 ayant '
                 'participé à leur transformation.',
                 'La nuance historique est décisive : elle interdit de conclure à '
                 'l’impossibilité définitive du yuan, et montre que la profondeur des '
                 'marchés est une construction institutionnelle, non une donnée.'),
        ],
        'diss': [
            diss('Sujet du type « L’euro peut-il devenir une monnaie internationale de '
                 'premier rang ? »',
                 'Le sujet se traite condition par condition, à partir de la grille '
                 'd’Aglietta et Coudert. Convertibilité : acquise, l’euro est pleinement '
                 'convertible. Taille et puissance de l’économie émettrice : acquises '
                 'également, la zone euro pèse lourd dans le commerce international et '
                 'l’euro est déjà la deuxième monnaie internationale, utilisée comme ancrage '
                 'au-delà de la zone. Profondeur et liquidité des marchés financiers : c’est '
                 'ici que l’obstacle est décisif, puisque la zone ne dispose pas d’un marché '
                 'unique de dette souveraine — Bunds, OAT, BTP et obligations espagnoles ne '
                 'portent pas le même risque, ce que mesure le spread souverain — et que '
                 'l’offre d’actifs sûrs y représente environ 37 % du PIB contre 89 % aux '
                 'États-Unis. Confiance : elle dépend de la pérennité perçue de l’union, '
                 'et le chapitre rappelle que la zone euro ne constitue pas une zone '
                 'monétaire optimale parfaitement intégrée, l’absence d’union budgétaire '
                 'pleinement fédérale entretenant un risque. La solution que le cours '
                 'examine est l’émission de dette commune, les eurobonds, qui accroîtrait '
                 'l’offre d’actifs sûrs, approfondirait et unifierait les marchés, et '
                 'renforcerait le rôle de réserve de l’euro — le plan de relance post-Covid '
                 'ayant constitué une première étape, mais certains États dits frugaux '
                 'restant réticents à la mutualisation. Hélène Rey et Ludovic Subran '
                 'défendent en mars 2026, dans une note du Conseil d’analyse économique, '
                 'ce renforcement de la capacité européenne à fournir des actifs sûrs. On '
                 'conclut que deux conditions sur quatre sont remplies, que la troisième '
                 'relève d’une décision politique identifiée, et que la quatrième en dépend.',
                 'Le plan par conditions est supérieur au plan pour-contre parce qu’il '
                 'identifie précisément l’obstacle : non pas la faiblesse de l’économie '
                 'européenne, mais la fragmentation de son marché de dette. Il désigne du '
                 'même coup le levier, ce qui donne une conclusion opératoire.',
                 'L’émission de dette commune du plan de relance post-Covid, présentée par '
                 'le cours comme une étape importante vers une offre d’actifs sûrs en euros.'),
        ],
    },
    ch=['28'],
    voisins=['n21-hegemonie-dollar', 'n21-etalon-or'],
    apports=[
        ap('27', 'À retenir — Les quatre conditions essentielles d’Aglietta et Coudert',
           'Les quatre conditions d’Aglietta et Coudert',
           'Le chapitre complète l’approche fonctionnelle de Krugman par une approche en '
           'termes de conditions : pleine convertibilité, taille et puissance de l’économie '
           'émettrice, profondeur et liquidité des marchés financiers, confiance '
           'économique, institutionnelle et politique. Krugman dit ce qu’une monnaie '
           'internationale fait, Aglietta et Coudert disent ce qu’il faut pour le devenir.',
           'Grille d’évaluation directement applicable au yuan et à l’euro. En '
           'dissertation, elle transforme un sujet sur l’avenir du dollar en examen '
           'méthodique de quatre conditions, ce qui évite la prophétie.'),
        ap('27', 'O. Les conditions nécessaires pour devenir une monnaie internationale',
           'Comment une monnaie se diffuse aux non-résidents',
           'Le chapitre détaille les deux canaux par lesquels une monnaie sort de ses '
           'frontières : les importations du pays émetteur, qui la mettent entre les mains '
           'de ses fournisseurs, et ses exportations de capitaux. Il examine ensuite chaque '
           'condition et prend le yuan comme contre-exemple de la convertibilité.',
           'Explique un paradoxe utile en dissertation : l’émetteur d’une monnaie '
           'internationale est souvent déficitaire, puisque c’est par ses déficits qu’il '
           'approvisionne le monde en sa monnaie. C’est le pont vers le dilemme de Triffin.'),
        ap('27', 'L’arsenalisation du dollar',
           'L’arsenalisation, et sa portée limitée',
           'Le chapitre introduit la dimension géopolitique : sanctions financières, '
           'restrictions d’accès aux circuits de paiement, gel d’avoirs. Il note que ces '
           'pratiques incitent certains pays à réduire leur dépendance, mais qu’elles ne '
           'suffisent pas à remettre en cause la domination du dollar, faute de monnaie '
           'réunissant aussi complètement les quatre conditions.',
           'Permet de traiter la dédollarisation sans céder à l’annonce : montrer que '
           'l’incitation existe et que l’alternative manque est exactement la position que '
           'le cours défend.'),
        ap('27', 'Premier obstacle : la fragmentation des marchés financiers européens',
           'Le déficit européen d’actifs sûrs',
           'Le chapitre chiffre l’obstacle principal à l’internationalisation de l’euro : '
           'l’absence de marché unique de dette souveraine, les spreads entre Bunds, OAT, '
           'BTP et obligations espagnoles, et une offre d’actifs souverains sûrs d’environ '
           '37 % du PIB en Europe contre 89 % aux États-Unis.',
           'Chiffres décisifs pour un sujet sur l’euro ou sur l’avenir du système monétaire '
           'international. Ils désignent le levier — l’émission de dette commune — et '
           'permettent de citer la note du Conseil d’analyse économique de mars 2026.'),
    ],
)

# ---------------------------------------------------- n21-hegemonie-dollar
dossier(
    'n21-hegemonie-dollar',
    expl=(
        'Le cours construit l’hégémonie du dollar à partir du comportement des '
        'investisseurs. Les titres du Trésor américain sont particulièrement recherchés '
        'parce qu’ils associent trois propriétés : la liquidité, la sécurité et le rôle '
        'central du dollar. On peut donc parler d’actif sûr mondial. Mais pour acheter cet '
        'actif, un résident étranger doit obtenir des dollars : un résident français offre '
        'des euros et demande des dollars, de sorte que les mouvements internationaux de '
        'capitaux soutiennent mécaniquement le dollar, indépendamment du solde commercial. '
        'D’où l’anomalie que le cours souligne : les États-Unis peuvent attirer massivement '
        'les capitaux sans offrir nécessairement les rendements les plus élevés. C’est le '
        'privilège exorbitant — emprunter dans sa propre monnaie, bénéficier d’une demande '
        'internationale permanente, différer l’ajustement extérieur. Le déficit courant '
        'américain dépasse mille deux cents milliards de dollars et approche quatre pour '
        'cent du produit intérieur brut en 2025, avec un déficit public d’environ six pour '
        'cent depuis 2022, et l’identité X − M = (S − I) + (T − G) permet d’en attribuer une '
        'part au déficit public. Les chapitres 7 et 8 de 2ᵉ année ajoutent trois éléments '
        'qui changent la portée de l’analyse. Le premier est la mesure du privilège : il ne '
        'se réduit pas à la facilité d’emprunter, il prend la forme d’un écart de rendement '
        'entre les avoirs américains à l’étranger — actions et investissements directs, '
        'mieux rémunérés — et les engagements envers les non-résidents — obligations du '
        'Trésor, peu rémunérées. Kenneth Rogoff estime cet avantage entre zéro virgule cinq '
        'et un pour cent du produit intérieur brut, et les effets de valorisation amortissent '
        'de surcroît l’incidence des déficits sur la position extérieure nette — laquelle '
        's’est néanmoins dégradée jusqu’à un ordre de grandeur voisin de moins quatre-vingt-'
        'dix pour cent du produit intérieur brut. Le deuxième élément est la contrepartie du '
        'privilège, qui en fait une responsabilité et non seulement un avantage. Le '
        'chapitre 8 décrit les États-Unis comme assureur et prêteur en dernier ressort du '
        'système. Assureur, par la fourniture d’actifs sûrs : lorsque l’inquiétude '
        'financière monte, la demande de titres du Trésor augmente, leur prix monte, et la '
        'valeur des portefeuilles et des réserves qui en détiennent s’en trouve accrue — '
        'c’est la fuite vers la qualité, qui donne aux banques centrales du monde entier '
        'des actifs mobilisables en période de tension. Prêteur, par les lignes de swap : '
        'la Réserve fédérale fournit des dollars à une banque centrale partenaire, qui les '
        'redistribue à ses établissements, pour un encours au pic d’environ cinq cent '
        'quatre-vingt-trois milliards de dollars en 2008 et quatre cent quarante-neuf '
        'milliards en 2020. Le privilège a donc pour envers une fonction : l’émetteur de '
        'l’actif sûr mondial doit en garantir la valeur et l’accès au moment où tous le '
        'demandent. Le troisième élément est le risque que cette fonction cesse d’être '
        'assurée. Le chapitre décrit un scénario de fragilisation en deux branches. Un doute '
        'sur la solvabilité ou la crédibilité institutionnelle américaine provoquerait des '
        'ventes de titres du Trésor, donc une baisse de leur prix et une hausse des '
        'rendements, donc des pertes pour les détenteurs et un financement plus coûteux aux '
        'États-Unis comme ailleurs : l’actif refuge deviendrait lui-même une source de '
        'tension. Et si l’accès aux lignes de swap dépendait davantage des alliances '
        'politiques, certains pays manqueraient de dollars au moment même où le financement '
        'privé se retire. Le chapitre examine enfin les scénarios d’avenir : le '
        'polycentrisme monétaire envisagé par Jean-François Ponsot, dans lequel le dollar '
        'recule sans être remplacé et plusieurs pôles se partagent les fonctions '
        'internationales ; la montée de l’euro comme second pilier, que Jacques Mistral '
        'juge possible ; ou la prolongation de l’hégémonie actuelle, faute de concurrent '
        'réunissant les quatre conditions d’une monnaie internationale.'
    ),
    add={
        'mec': [
            mec('L’assureur en dernier ressort : la fuite vers la qualité',
                'Le privilège a une contrepartie fonctionnelle. Lorsque l’inquiétude '
                'financière monte, la demande d’obligations du Trésor américain augmente, '
                'leur prix s’élève, et la valeur des portefeuilles et des réserves qui en '
                'détiennent s’accroît au moment précis où les détenteurs en ont besoin. '
                'Cette fuite vers la qualité facilite le financement américain, mais elle '
                'rend surtout un service au reste du monde : elle fournit aux investisseurs '
                'et aux banques centrales des actifs liquides mobilisables en période de '
                'tension. L’émetteur de l’actif sûr mondial assure ainsi le système, et '
                'l’appréciation du dollar qui l’accompagne pénalise ses propres '
                'exportateurs.'),
            mec('Le prêteur en dernier ressort : les lignes de swap',
                'Une ligne de swap est un accord d’échange temporaire de monnaies : la '
                'Réserve fédérale fournit des dollars à une banque centrale partenaire, qui '
                'les distribue aux établissements de son ressort. Le dispositif répond à un '
                'besoin que les réserves ne couvrent pas, celui d’un accès immédiat aux '
                'dollars lorsque le financement privé se retire. Les encours au pic — '
                'environ 583 milliards de dollars en 2008, environ 449 en 2020 — mesurent '
                'l’ampleur de cette fonction, qui fait des États-Unis le prêteur en dernier '
                'ressort du système financier international.'),
            mec('La crise d’hégémonie : quand l’assurance devient le risque',
                'Le chapitre décrit deux branches de fragilisation. Première branche, la '
                'dévalorisation des titres : un doute sur la crédibilité budgétaire ou '
                'institutionnelle américaine déclencherait des ventes de Treasuries, donc '
                'une baisse des prix et une hausse des rendements, donc des pertes pour les '
                'détenteurs et des tensions de financement aux États-Unis et à l’étranger. '
                'L’actif censé protéger deviendrait la source du choc. Seconde branche, '
                'l’accès sélectif aux swaps : si leur attribution dépendait davantage des '
                'alliances politiques, certains pays manqueraient de dollars au moment où '
                'le financement privé se retire.'),
        ],
        'aut': [
            aut('Kenneth Rogoff',
                'Le privilège exorbitant prend la forme d’un écart de rendement entre les '
                'avoirs américains à l’étranger et les engagements envers les non-résidents, '
                'estimé entre 0,5 et 1 % du PIB.',
                'Le chapitre 8 attribue à Rogoff cette estimation, qui donne au privilège '
                'une mesure. Le mécanisme est double : les États-Unis s’endettent par des '
                'titres du Trésor recherchés pour leur liquidité et leur sécurité, donc peu '
                'rémunérés, et placent à l’étranger des actions et des investissements '
                'directs mieux rémunérés. Ils perçoivent donc un revenu net positif tout en '
                'étant débiteurs nets. Le chapitre ajoute cependant que cet avantage '
                'dépend de la demande officielle de titres en dollars, et qu’une hausse des '
                'primes de risque le réduirait.'),
            aut('Jean-François Ponsot',
                'L’avenir du système monétaire international pourrait être un polycentrisme, '
                'organisé autour de plusieurs pôles monétaires sans qu’une seule devise '
                'exerce incontestablement toutes les fonctions internationales.',
                'Dans « Les pays du Sud entre dollarisation et dédollarisation », publié '
                'dans L’Économie politique en mai 2024, Ponsot envisage un scénario où le '
                'dollar demeure important mais voit sa domination reculer, où l’euro '
                'consolide son rôle, où le yuan progresse dans les échanges des émergents, '
                'et où les systèmes de paiement se diversifient. Il ne s’agirait pas d’un '
                'remplacement du dollar mais d’une répartition plus large des fonctions '
                'monétaires internationales — avec le risque, que le cours signale, d’une '
                'fragmentation des échanges et d’une concurrence entre blocs monétaires.'),
        ],
        'faits': [
            fait('Les encours au pic des lignes de swap de la Réserve fédérale atteignent '
                 'environ 583 milliards de dollars en 2008 et environ 449 milliards en 2020.',
                 'Les deux chiffres mesurent la fonction de prêteur en dernier ressort '
                 'exercée par les États-Unis à l’échelle internationale : le privilège '
                 'exorbitant s’accompagne d’une charge, et celle-ci se chiffre.'),
            fait('Le chapitre 7 identifie deux fragilités contemporaines de la confiance '
                 'dans le dollar : les déficits jumeaux américains, déficit public et '
                 'déficit courant simultanés, et l’arsenalisation du dollar par les '
                 'sanctions financières, les restrictions d’accès aux circuits de paiement '
                 'et le gel d’avoirs.',
                 'Les deux fragilités sont de nature différente : la première est '
                 'économique et porte sur la soutenabilité, la seconde est politique et '
                 'porte sur la confiance — c’est-à-dire sur la quatrième condition '
                 'd’Aglietta et Coudert, la plus difficile à reconstituer une fois perdue.'),
        ],
        'diss': [
            diss('Sujet du type « Le privilège exorbitant est-il aussi une responsabilité ? »',
                 'Il faut d’abord établir le privilège dans ses deux dimensions. Dimension '
                 'de financement : les États-Unis empruntent dans leur propre monnaie, '
                 'attirent massivement les capitaux sans offrir les rendements les plus '
                 'élevés, et peuvent différer l’ajustement d’un déficit courant supérieur à '
                 '1 200 milliards de dollars. Dimension de rendement : Kenneth Rogoff estime '
                 'entre 0,5 et 1 % du PIB l’écart entre la rémunération des avoirs '
                 'américains à l’étranger et celle des engagements envers les non-résidents. '
                 'On montre ensuite que ce privilège est l’envers d’une fonction, en '
                 'suivant Kindleberger : la stabilité du système est un bien public mondial '
                 'dont la fourniture a un coût, qu’une puissance hégémonique accepte de '
                 'supporter parce qu’elle bénéficie elle-même d’un système stable. Les '
                 'États-Unis en exercent deux formes. Assureur en dernier ressort, par la '
                 'fourniture d’actifs sûrs : la fuite vers la qualité fait monter le prix '
                 'des Treasuries au moment où les détenteurs en ont besoin, ce qui leur '
                 'donne des réserves mobilisables — au prix d’une appréciation du dollar qui '
                 'pénalise les exportateurs américains. Prêteur en dernier ressort, par les '
                 'lignes de swap, dont l’encours atteint environ 583 milliards de dollars '
                 'en 2008 et 449 en 2020. On conclut sur le risque d’une crise d’hégémonie : '
                 'si la responsabilité cessait d’être assurée — ventes de Treasuries après '
                 'un doute institutionnel, ou accès aux swaps conditionné aux alliances '
                 'politiques — l’actif refuge deviendrait la source du choc, et le système '
                 'perdrait sa protection au moment où il en aurait le plus besoin.',
                 'Le raisonnement vaut parce qu’il ne se contente pas de dire que le '
                 'privilège a des contreparties : il nomme les deux fonctions précises que '
                 'l’émetteur exerce, les chiffre, et montre que leur défaillance est le vrai '
                 'risque systémique — ce qui donne une conclusion sur la stabilité et non '
                 'sur l’équité.',
                 'Les lignes de swap de la Réserve fédérale en 2008 et en 2020, qui ont '
                 'fourni des dollars aux banques centrales partenaires alors que le '
                 'financement privé se retirait.'),
        ],
    },
    ch=['28'],
    voisins=['n21-monnaie-internationale', 'n20-position-exterieure-nette'],
    apports=[
        ap('28', 'Assureur en dernier ressort — La fourniture d’actifs sûrs',
           'Les États-Unis comme assureur du système',
           'Le chapitre renverse la lecture du privilège : la fuite vers la qualité, qui '
           'fait monter le prix des Treasuries quand l’inquiétude monte, rend un service au '
           'reste du monde en fournissant des actifs liquides mobilisables en période de '
           'tension. Il note aussi le coût pour l’émetteur, puisque l’appréciation du '
           'dollar pénalise ses exportateurs.',
           'Permet de dépasser le plan avantages-inconvénients du privilège exorbitant. '
           'L’hégémonie n’est pas qu’une rente : c’est aussi une fonction d’assurance, ce '
           'qui conduit à la question de ce qui arriverait si elle n’était plus exercée.'),
        ap('28', 'Prêteur en dernier ressort — Les lignes de swap',
           'Les lignes de swap de la Réserve fédérale',
           'Le chapitre définit l’instrument — un échange temporaire de monnaies par lequel '
           'la Fed fournit des dollars à une banque centrale partenaire, qui les distribue '
           'à ses établissements — et en donne les encours au pic, environ 583 milliards '
           'de dollars en 2008 et 449 en 2020.',
           'Chiffres précis pour établir que les États-Unis exercent une fonction de '
           'prêteur en dernier ressort à l’échelle internationale. À articuler avec '
           'Kindleberger : c’est la cinquième des fonctions de l’hégémon.'),
        ap('28', 'Une crise d’hégémonie fragiliserait cette protection',
           'Les deux risques d’une crise d’hégémonie',
           'Le chapitre décrit ce qui se passerait si la protection cessait : un doute sur '
           'la crédibilité budgétaire ou institutionnelle américaine déclencherait des '
           'ventes de Treasuries, une hausse des rendements et des pertes pour les '
           'détenteurs ; et un accès aux swaps conditionné aux alliances politiques '
           'priverait certains pays de dollars au pire moment.',
           'C’est la troisième partie d’une dissertation sur l’hégémonie du dollar : non '
           'pas son remplacement, mais sa défaillance. L’hypothèse est plus intéressante '
           'parce qu’elle rend la question systémique et non géopolitique.'),
        ap('27', 'J. Premier scénario : vers un polycentrisme monétaire',
           'Le polycentrisme monétaire selon Ponsot',
           'Le chapitre expose un scénario d’avenir qui n’est ni le maintien ni le '
           'remplacement : plusieurs pôles monétaires se partagent les fonctions '
           'internationales, le dollar reculant sans disparaître, l’euro consolidant son '
           'rôle, le yuan progressant chez les émergents. Le cours signale la limite — une '
           'multipolarisation peut s’accompagner d’une fragmentation des échanges.',
           'Donne une issue à un sujet sur l’avenir du dollar autre que « il tombe » ou '
           '« il reste » : la répartition des fonctions. C’est aussi le moyen de relier le '
           'sujet monétaire à la fragmentation géoéconomique.'),
    ],
)

# -------------------------------------------------------------- n21-uem
dossier(
    'n21-uem',
    expl=(
        'Le cours définit l’union économique et monétaire comme la quatrième étape de la '
        'typologie de Bela Balassa : elle ajoute une coordination approfondie des '
        'politiques économiques — monétaire, budgétaire, industrielle, agricole, '
        'conjoncturelle — et peut conduire à l’adoption d’une monnaie commune. L’Union '
        'européenne a atteint un niveau très avancé d’intégration, mais tous ses États '
        'membres n’appartiennent pas à la zone euro. L’euro entre en vigueur en 1999, '
        'd’abord avec quinze pays, puis vingt en 2025 et vingt et un en 2026 avec l’entrée '
        'de la Bulgarie. Avant 1999, il existait quinze politiques monétaires ; désormais '
        'une seule, conduite par la Banque centrale européenne. Le cours rappelle le '
        'dispositif antérieur, le système monétaire européen, dans lequel le cours des '
        'monnaies ne devait pas varier de plus de deux et demi pour cent, et qui n’a pas '
        'duré parce que les banques centrales nationales ne parvenaient plus à stabiliser '
        'les monnaies par rapport à l’écu, lequel n’était pas une véritable monnaie mais '
        'une moyenne pondérée. Il précise le vocabulaire institutionnel — l’Eurosystème '
        'réunit la Banque centrale européenne et les banques centrales des pays ayant '
        'l’euro, le Système européen de banques centrales y ajoute celles des pays hors '
        'zone euro, et Andorre utilise l’euro sans appartenir à l’Union — et le bilan : le '
        'risque de change a disparu à l’intérieur de la zone, les prix sont plus '
        'transparents et les échanges facilités, mais les taux étant décidés pour toute la '
        'zone, un choc asymétrique ne peut plus être amorti par une dévaluation nationale. '
        'Les chapitres de deuxième année apportent à ce tableau deux prolongements '
        'importants. Le premier est analytique, et vient du chapitre 5 : l’union monétaire '
        's’analyse avec le modèle de Mundell-Fleming, à condition de raisonner à deux '
        'échelles différentes. À l’échelle d’un État membre, le change est irrévocablement '
        'fixe à l’égard des partenaires et les capitaux sont parfaitement mobiles : c’est '
        'la configuration dans laquelle la politique monétaire est inefficace et la '
        'politique budgétaire très efficace — sauf que la première n’existe plus comme '
        'instrument national, et que la seconde est encadrée par les critères de Maastricht. '
        'À l’échelle de la zone prise comme un bloc, le change est flexible à l’égard du '
        'reste du monde : c’est la configuration inverse, dans laquelle la politique '
        'monétaire est très efficace — mais elle est unique. L’architecture européenne '
        'cumule donc les deux cas, ce qui explique sa dissymétrie : une politique monétaire '
        'commune face à des politiques budgétaires nationales, sans budget européen de '
        'taille comparable aux budgets nationaux, et confrontée à une hétérogénéité qui '
        'rend un taux unique trop restrictif pour les uns et trop accommodant pour les '
        'autres. Le second prolongement vient du chapitre 7 et porte sur l’euro comme '
        'monnaie internationale. L’euro est la deuxième monnaie internationale et réunit '
        'déjà plusieurs conditions — convertibilité complète, zone économique importante, '
        'poids élevé dans le commerce, banque centrale crédible — mais le cours souligne '
        'qu’il n’a pas été conçu pour devenir la monnaie dominante du monde : son objectif '
        'était de construire une union monétaire régionale, et son internationalisation a '
        'été largement laissée aux mécanismes de marché. Deux obstacles subsistent. La '
        'fragmentation des marchés de capitaux, d’abord : la zone ne dispose pas d’un '
        'marché unique de dette souveraine, chaque État émettant ses propres titres — Bunds, '
        'OAT, BTP, obligations espagnoles — dont le risque diffère, ce que mesure le spread '
        'souverain, et l’offre d’actifs souverains sûrs ne représente qu’environ '
        'trente-sept pour cent du produit intérieur brut en Europe contre quatre-vingt-neuf '
        'pour cent aux États-Unis. La confiance dans la pérennité de la zone, ensuite : le '
        'cours note que la zone euro ne constitue pas une zone monétaire optimale '
        'parfaitement intégrée, que les différences de structures économiques et l’absence '
        'd’union budgétaire pleinement fédérale entretiennent un risque de crise, et qu’un '
        'État confronté à une crise majeure ne peut plus dévaluer individuellement. La '
        'solution examinée est l’approfondissement : intégration financière et émission '
        'de dette commune, les eurobonds, qui accroîtraient l’offre d’actifs sûrs en euros, '
        'amélioreraient la profondeur et la liquidité des marchés et réduiraient leur '
        'fragmentation — le plan de relance post-Covid ayant constitué une étape importante, '
        'certains États dits frugaux restant réticents à une mutualisation accrue.'
    ),
    fix={
        'args': {4: arg(
            'Elle prive les membres d’un instrument d’ajustement, ce qui est un coût assumé '
            'mais explicitement identifié par le cours.',
            'L’argument suppose la définition du choc asymétrique : un événement économique '
            'qui n’affecte pas de la même manière tous les pays d’une union monétaire.',
            'Le chapitre 5 identifie les instruments de substitution et leurs bornes : '
            'l’ajustement retombe sur la politique budgétaire nationale, elle-même encadrée '
            'par les critères de Maastricht, et le budget européen reste limité par rapport '
            'aux budgets nationaux, ce qui prive la zone d’un mécanisme de transfert vers le '
            'pays touché. À défaut, l’ajustement passe par les prix et les coûts intérieurs '
            '— ce que le chapitre 8 nomme dévaluation interne — dont le coût est social '
            'plutôt que monétaire.'
        )},
    },
    add={
        'mec': [
            mec('Deux échelles, deux régimes de change',
                'La zone euro ne peut pas être analysée à une seule échelle. Pour un État '
                'membre, la parité avec les partenaires est irrévocablement fixe et les '
                'capitaux parfaitement mobiles : selon Mundell-Fleming, la politique '
                'monétaire y est inefficace et la budgétaire très efficace. Pour la zone '
                'prise comme un bloc, le change est flexible face au reste du monde : la '
                'politique monétaire y est au contraire très efficace. L’architecture '
                'européenne cumule les deux situations, ce qui explique que l’instrument '
                'efficace ne soit pas détenu au même niveau que celui sur lequel pèse '
                'l’ajustement.'),
            mec('Le déficit d’actifs sûrs comme obstacle à l’internationalisation',
                'Une monnaie internationale suppose des marchés profonds et liquides, donc '
                'un stock important d’actifs sûrs homogènes. La zone euro n’en dispose pas, '
                'faute de marché unique de dette souveraine : les titres nationaux ne '
                'portent pas le même risque, et l’écart se lit dans les spreads souverains. '
                'L’offre d’actifs souverains sûrs atteint environ 37 % du PIB en Europe '
                'contre 89 % aux États-Unis. L’émission de dette commune accroîtrait ce '
                'stock, unifierait le marché et renforcerait le rôle de réserve de l’euro : '
                'c’est pourquoi la question des eurobonds est monétaire autant que '
                'budgétaire.'),
        ],
        'faits': [
            fait('La zone euro ne dispose pas d’un marché unique de dette souveraine : '
                 'chaque État émet ses propres titres, Bunds allemands, OAT françaises, BTP '
                 'italiens, obligations espagnoles, dont le risque diffère — écart mesuré '
                 'par le spread souverain, généralement calculé par rapport au Bund '
                 'allemand à dix ans. L’offre d’actifs souverains sûrs représente environ '
                 '37 % du PIB en Europe contre environ 89 % aux États-Unis.',
                 'Le chiffre relie une question budgétaire, la mutualisation de la dette, à '
                 'une question monétaire, le rang international de l’euro : sans actif sûr '
                 'commun, la deuxième monnaie du monde reste une monnaie régionale.'),
            fait('Le cours souligne que l’euro n’a pas été conçu pour devenir la monnaie '
                 'dominante du monde : son objectif était de construire une union monétaire '
                 'régionale, et son internationalisation a été largement laissée aux '
                 'mécanismes de marché.',
                 'La précision explique un paradoxe : l’euro réunit plusieurs conditions '
                 'd’une grande monnaie internationale sans en avoir le rang, parce '
                 'qu’aucune politique n’a visé ce rang — ce qui déplace la question vers une '
                 'décision politique à prendre plutôt que vers une faiblesse à constater.'),
        ],
    },
    ch=['25', '28'],
    voisins=['n21-chocs-asymetriques', 'n15-policy-mix', 'n21-monnaie-internationale'],
    apports=[
        ap('25', '91. La zone euro doit être analysée à deux échelles différentes',
           'Les deux échelles de la zone euro',
           'Le chapitre énonce la distinction qui commande toute l’analyse : selon que l’on '
           'considère un État membre ou la zone comme un bloc, le régime de change n’est '
           'pas le même — irrévocablement fixe dans le premier cas, flexible dans le '
           'second. Les conclusions de Mundell-Fleming s’inversent donc d’une échelle à '
           'l’autre.',
           'C’est la clé d’une dissertation sur les politiques économiques européennes. '
           'Elle permet d’expliquer sans contradiction que la politique monétaire soit '
           'inefficace pour un État et très efficace pour la zone, donc que l’instrument '
           'disponible ne soit pas au niveau où le choc se produit.'),
        ap('25', '97. Le budget européen reste limité par rapport aux budgets nationaux',
           'L’absence de budget fédéral de taille comparable',
           'Le chapitre pointe ce qui distingue l’union monétaire européenne d’une '
           'fédération : la politique monétaire est commune, mais aucun budget commun de '
           'taille comparable aux budgets nationaux ne permet d’absorber un choc à '
           'l’échelle de la zone ou de transférer des ressources vers un pays touché.',
           'Argument central pour discuter de l’achèvement de l’union monétaire. Il relie '
           'la question institutionnelle — capacité budgétaire commune — à la question des '
           'chocs asymétriques, et prépare celle des eurobonds.'),
        ap('27', 'Les atouts de l’euro',
           'Ce que l’euro a déjà, et ce qui lui manque',
           'Le chapitre dresse l’inventaire des atouts — convertibilité complète, zone '
           'économique importante, poids élevé dans le commerce international, banque '
           'centrale crédible, utilisation internationale déjà développée — puis signale '
           'que l’euro n’a pas été conçu pour devenir la monnaie dominante et que son '
           'internationalisation a été laissée aux mécanismes de marché.',
           'Permet de traiter le rang international de l’euro comme un choix non fait '
           'plutôt que comme un échec. C’est une nuance que les correcteurs apprécient, '
           'parce qu’elle déplace la discussion vers la décision politique.'),
        ap('27', 'La solution : approfondir l’intégration financière et développer les eurobonds',
           'Les eurobonds comme levier monétaire',
           'Le chapitre énumère ce que l’émission de dette commune changerait : accroître '
           'l’offre d’actifs sûrs en euros, améliorer la profondeur et la liquidité des '
           'marchés, réduire leur fragmentation, attirer davantage de capitaux '
           'internationaux, renforcer le rôle de réserve de l’euro. Il cite le plan de '
           'relance post-Covid comme première étape et la réticence des États dits frugaux.',
           'Conclusion opératoire pour un sujet sur l’euro ou sur l’avenir du système '
           'monétaire international : l’obstacle est identifié, le levier aussi, et le '
           'blocage est politique — ce qui permet de citer la note du Conseil d’analyse '
           'économique de mars 2026.'),
    ],
)

# ------------------------------------------------- n21-chocs-asymetriques
dossier(
    'n21-chocs-asymetriques',
    court='Un choc qui ne frappe pas tout le monde, dans une union où l’instrument est unique',
    expl=(
        'Le cours définit le choc asymétrique dans le chapitre consacré à la monnaie, '
        'immédiatement après avoir constaté ce que l’union monétaire retire aux États. Le '
        'point de départ est la perte de l’instrument de change : avant 1999, chaque pays '
        'européen avait sa monnaie, et toute variation créait un risque de change, une '
        'dépréciation renchérissant les importations et une réévaluation rendant les '
        'exportations moins compétitives ; le dumping monétaire, qui consiste à dévaluer '
        'pour rendre ses exportations plus compétitives, n’est plus possible entre membres '
        'd’une même monnaie. C’est dans ce contexte qu’intervient la définition : un choc '
        'asymétrique est un événement économique qui n’affecte pas de la même manière tous '
        'les pays d’une union monétaire, par exemple une crise touchant un seul pays ou un '
        'seul secteur, l’exemple retenu étant une récession en Espagne mais pas en '
        'Allemagne. La difficulté est structurelle : les taux d’intérêt sont décidés par la '
        'Banque centrale européenne pour toute la zone, de sorte que la monnaie ne joue '
        'plus le rôle d’amortisseur national — ni la dévaluation ni une baisse de taux '
        'spécifique au pays touché ne sont disponibles. Le cours relie cette situation au '
        'triangle de Mundell : en adoptant une monnaie unique et la libre circulation des '
        'capitaux, les membres renoncent définitivement à une politique monétaire nationale '
        'autonome. Les chapitres de deuxième année donnent à ce constat ses trois '
        'prolongements. Le premier est le mécanisme par lequel l’hétérogénéité devient un '
        'problème : le chapitre 5 explique qu’un taux directeur unique ne peut pas convenir '
        'à des économies qui ne sont pas au même point de leur cycle, de sorte que le même '
        'taux est trop restrictif pour les unes et trop accommodant pour les autres. Le '
        'choc asymétrique n’est donc pas seulement un choc qui frappe inégalement : c’est '
        'un choc auquel l’instrument unique répond nécessairement mal pour une partie des '
        'membres. Le deuxième prolongement désigne ce qui reste pour absorber le choc. '
        'Puisque le change et le taux d’intérêt sont indisponibles, l’ajustement retombe '
        'sur le budget national — lui-même encadré par les critères de Maastricht, trois '
        'pour cent de déficit et soixante pour cent de dette — et, à défaut, sur les prix '
        'et les coûts internes, ce que le chapitre 8 nomme dévaluation interne lorsque le '
        'taux de change est maintenu et qu’une baisse des prix ou des coûts intérieurs est '
        'recherchée pour restaurer la compétitivité. Le cours relève par ailleurs que le '
        'budget européen reste limité par rapport aux budgets nationaux, ce qui prive la '
        'zone d’un mécanisme de transfert vers le pays touché. Le troisième prolongement '
        'est la conséquence pour la monnaie elle-même : le chapitre 7 relie explicitement '
        'les chocs asymétriques à la confiance internationale dans l’euro, en notant que la '
        'zone euro ne constitue pas une zone monétaire optimale parfaitement intégrée, que '
        'les différences de structures économiques et l’absence d’union budgétaire '
        'pleinement fédérale entretiennent un risque de crise, et qu’un État membre '
        'confronté à une crise majeure ne pouvant plus dévaluer individuellement, cette '
        'contrainte peut alimenter des tensions sur la pérennité de l’union monétaire. La '
        'vulnérabilité aux chocs asymétriques n’est donc pas seulement un coût interne : '
        'c’est un obstacle au rang international de l’euro. Le cours examine enfin '
        'l’hypothèse extrême d’une sortie : un pays qui quitterait la zone devrait créer sa '
        'propre monnaie, laquelle serait moins forte que l’euro, de sorte que les '
        'importations deviendraient plus chères, que la dette en euros ou en dollars '
        'coûterait davantage à rembourser et que, les marchés ayant moins confiance, la '
        'monnaie se déprécierait vite. Le bénéfice d’un amortisseur retrouvé serait donc '
        'immédiatement payé par un renchérissement des importations et un alourdissement de '
        'la dette.'
    ),
    add={
        'mec': [
            mec('Pourquoi un taux unique répond mal à un choc asymétrique',
                'Le problème n’est pas seulement que le choc frappe inégalement, c’est que '
                'l’instrument est indivisible. Les économies de la zone n’étant pas au même '
                'point de leur cycle, un taux directeur unique est nécessairement trop '
                'restrictif pour celles qui sont en bas de cycle et trop accommodant pour '
                'celles qui sont en haut. La politique monétaire commune peut donc aggraver '
                'la divergence qu’elle devrait corriger : elle freine l’économie déjà '
                'faible, ou alimente le crédit dans celle qui est déjà en surchauffe.'),
            mec('Ce qui reste pour absorber : budget national, puis dévaluation interne',
                'Le change et le taux étant indisponibles, l’ajustement se reporte sur deux '
                'instruments. Le budget national d’abord, qui devient l’amortisseur '
                'principal — mais il est encadré par les critères de Maastricht et ne '
                'dispose d’aucun relais fédéral, le budget européen restant limité par '
                'rapport aux budgets nationaux. Les prix et les coûts intérieurs ensuite : '
                'c’est la dévaluation interne, recherche d’une baisse des prix ou des coûts '
                'pour restaurer la compétitivité lorsque le taux de change est maintenu. '
                'Elle produit le même effet qu’une dévaluation, mais par la déflation '
                'salariale et avec un coût social bien supérieur.'),
            mec('Du choc asymétrique au doute sur la monnaie',
                'Le chapitre 7 pousse la conséquence jusqu’à la confiance internationale. '
                'Un État confronté à une crise majeure ne pouvant plus dévaluer '
                'individuellement, et la zone ne disposant pas d’une union budgétaire '
                'pleinement fédérale, la capacité d’absorption est incertaine ; cette '
                'incertitude alimente des tensions sur la pérennité de l’union monétaire, '
                'donc sur la confiance dans l’euro. La vulnérabilité aux chocs asymétriques '
                'devient ainsi un obstacle à l’internationalisation de la monnaie elle-même.'),
        ],
        'faits': [
            fait('Le chapitre 7 relève que la zone euro ne constitue pas une zone monétaire '
                 'optimale parfaitement intégrée, les différences de structures économiques '
                 'et l’absence d’union budgétaire pleinement fédérale entretenant un risque '
                 'de crise, et qu’un État membre confronté à une crise majeure ne peut plus '
                 'dévaluer individuellement.',
                 'Le constat relie le coût interne des chocs asymétriques à un enjeu '
                 'externe, la confiance internationale dans l’euro : c’est le seul passage '
                 'des cours qui fasse ce lien, et il transforme une question d’ajustement '
                 'en question de statut monétaire.'),
            fait('Le chapitre 8 nomme dévaluation interne la recherche d’une baisse des '
                 'prix ou des coûts intérieurs destinée à restaurer la compétitivité '
                 'lorsque le taux de change est maintenu.',
                 'Le terme désigne précisément ce qui remplace la dévaluation dans une '
                 'union monétaire : l’ajustement passe du change aux salaires et aux prix, '
                 'ce qui explique que le coût d’un choc asymétrique y soit social plutôt '
                 'que monétaire.'),
        ],
        'diss': [
            diss('Sujet du type « Comment une union monétaire peut-elle absorber un choc '
                 'asymétrique ? »',
                 'Il faut d’abord établir ce qui a disparu. Avant l’euro, un pays touché '
                 'par une récession que ses partenaires ne connaissaient pas disposait de '
                 'deux amortisseurs : la dévaluation, qui restaurait sa compétitivité-prix, '
                 'et une baisse de taux adaptée à sa situation. L’union monétaire supprime '
                 'les deux, conformément au triangle de Mundell, puisqu’elle rend la parité '
                 'irrévocable et transfère la politique monétaire. Pire, le chapitre 5 '
                 'montre qu’un taux unique est nécessairement mal ajusté lorsque les '
                 'économies ne sont pas au même point du cycle : l’instrument commun peut '
                 'aggraver la divergence. Il faut ensuite inventorier ce qui reste. Le '
                 'budget national devient l’amortisseur principal, mais il est encadré par '
                 'les critères de Maastricht et ne dispose d’aucun relais, le budget '
                 'européen restant limité par rapport aux budgets nationaux. À défaut, '
                 'l’ajustement passe par les prix et les coûts intérieurs — la dévaluation '
                 'interne — dont le coût est social. Il faut enfin examiner les remèdes '
                 'institutionnels : une capacité budgétaire commune permettant des '
                 'transferts vers le pays touché, et une intégration financière plus '
                 'poussée accompagnée d’une émission de dette commune, que le cours '
                 'présente comme nécessaires au rang international de l’euro. On conclut '
                 'que l’absorption d’un choc asymétrique est, dans l’architecture actuelle, '
                 'un problème sans solution satisfaisante — et que la sortie n’en est pas '
                 'une, puisqu’une monnaie nationale recréée serait plus faible, '
                 'renchérirait les importations et alourdirait la dette libellée en euros '
                 'ou en dollars.',
                 'Le plan en trois temps — ce qui a disparu, ce qui reste, ce qu’il faudrait '
                 'ajouter — est préférable à un plan coûts-avantages de l’euro, parce qu’il '
                 'répond à la question « comment » et débouche sur des propositions '
                 'institutionnelles identifiables.',
                 'L’exemple du cours : une récession en Espagne mais pas en Allemagne, face '
                 'à laquelle la Banque centrale européenne ne peut pas fixer un taux '
                 'spécifique au pays touché.'),
        ],
    },
    ch=['25', '27', '28'],
    voisins=['n21-uem', 'n20-triangle-incompatibilite', 'n15-policy-mix'],
    apports=[
        ap('25', '98. L’hétérogénéité économique rend difficile la conduite d’une politique monétaire unique',
           'Pourquoi un taux unique ne peut pas convenir à tous',
           'Le chapitre explique le mécanisme que la définition du choc asymétrique laisse '
           'implicite : les économies n’étant pas au même point de leur cycle, le taux '
           'unique est trop restrictif pour les unes et trop accommodant pour les autres. '
           'L’instrument commun peut donc amplifier la divergence au lieu de la réduire.',
           'Transforme une définition en démonstration. En dissertation, c’est ce qui permet '
           'de dire que le problème n’est pas l’asymétrie du choc mais l’indivisibilité de '
           'la réponse.'),
        ap('25', '94. La politique budgétaire nationale constitue un instrument essentiel pour les États membres',
           'Le budget national comme seul amortisseur restant',
           'Le chapitre désigne l’instrument sur lequel retombe l’ajustement une fois le '
           'change et le taux indisponibles, et en signale aussitôt l’encadrement par les '
           'critères de Maastricht.',
           'Indispensable pour montrer que la contrainte est double : l’amortisseur '
           'monétaire a disparu, et l’amortisseur budgétaire est plafonné. C’est ce qui rend '
           'le problème structurel et non conjoncturel.'),
        ap('27', 'Deuxième obstacle : la confiance dans la pérennité de la zone euro',
           'Le choc asymétrique comme obstacle au rang international de l’euro',
           'Le chapitre relie une question interne à une question externe : parce que la '
           'zone euro n’est pas une zone monétaire optimale parfaitement intégrée et qu’un '
           'État en crise ne peut plus dévaluer, des tensions peuvent naître sur la '
           'pérennité de l’union — ce qui pèse sur la confiance internationale dans la '
           'monnaie.',
           'Ouvre une troisième partie inattendue sur un sujet d’apparence technique : la '
           'vulnérabilité aux chocs asymétriques n’a pas seulement un coût pour le pays '
           'touché, elle a un coût pour le statut monétaire de la zone entière.'),
        ap('28', 'Un sudden stop impose un ajustement brutal',
           'La dévaluation interne, substitut de la dévaluation',
           'Le chapitre nomme ce qui remplace la dévaluation lorsque le taux de change est '
           'maintenu : la recherche d’une baisse des prix ou des coûts intérieurs pour '
           'restaurer la compétitivité. Le mécanisme figure dans l’analyse du sudden stop, '
           'mais il vaut pour toute économie privée de l’instrument de change.',
           'Terme précis à substituer aux périphrases sur « l’ajustement par les salaires ». '
           'Il permet de qualifier exactement ce que les pays de la zone euro en crise ont '
           'dû pratiquer, et d’en mesurer le coût social.'),
    ],
)
