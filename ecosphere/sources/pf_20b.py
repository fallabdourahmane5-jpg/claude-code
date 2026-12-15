# -*- coding: utf-8 -*-
"""Retouches des dossiers de l'ensemble 20 — seconde série : parité des
pouvoirs d'achat, crise de change, position extérieure nette, déséquilibres
mondiaux, solde courant."""

from pf_base import dossier, ap, mec, arg, crit, aut, fait, diss

# --------------------------------------------------- n20-parite-pouvoir-achat
dossier(
    'n20-parite-pouvoir-achat',
    court='Un instrument de comparaison, et une théorie du change de long terme',
    defi=(
        'La parité de pouvoir d’achat a deux usages qu’il faut distinguer. C’est d’abord '
        'une méthode de conversion, qui permet de comparer les revenus entre pays en '
        'tenant compte du coût de la vie plutôt que du taux de change de marché. C’est '
        'aussi, depuis Gustav Cassel en 1918, une théorie du taux de change : à long '
        'terme, les taux tendraient à refléter les différences de niveaux de prix entre '
        'économies, de sorte qu’une même somme convertie au taux de PPA achèterait un '
        'panier identique dans les deux pays.'
    ),
    expl=(
        'Le cours de première année mobilise la parité de pouvoir d’achat comme un '
        'instrument de mesure. La justification est donnée à propos de l’indicateur de '
        'développement humain, dont la dimension monétaire est mesurée par le revenu '
        'national brut par habitant en parité de pouvoir d’achat : un simple taux de change '
        'de marché ne reflète pas correctement le niveau de vie réel, car il dépend de la '
        'spéculation, des marchés financiers, des mouvements de capitaux, des '
        'anticipations et des déséquilibres monétaires, et il ne traduit pas ce qu’un '
        'revenu permet réellement d’acheter. La parité de pouvoir d’achat permet au '
        'contraire de comparer le pouvoir d’achat réel, le volume de biens et services '
        'accessibles et le niveau de vie concret des populations ; elle sert ainsi à '
        'mesurer le développement, les inégalités mondiales et le poids économique des '
        'nations. Le chapitre 6 de 2ᵉ année ajoute le second usage, et c’est un changement '
        'de statut : la PPA n’y est plus un correctif de mesure mais une théorie du taux de '
        'change, développée par Gustav Cassel en 1918. Son fondement est la loi du prix '
        'unique : sur des marchés parfaitement intégrés, un même bien échangeable devrait '
        'avoir le même prix dans deux pays lorsqu’il est exprimé dans une monnaie commune, '
        'faute de quoi l’arbitrage rend les écarts profitables et finit par les résorber — '
        'le cours prenant l’exemple d’un ordinateur à mille euros en France et mille quatre '
        'cents dollars aux États-Unis, soit mille deux cents dollars au taux de 1,20, donc '
        'un écart de deux cents dollars qui appelle l’arbitrage. La PPA généralise cette '
        'logique d’un bien à un panier représentatif, sous deux formes. La PPA absolue '
        'détermine le taux qui égaliserait le prix d’un même panier : si le panier coûte '
        'cent euros en France et cent vingt dollars aux États-Unis, le taux théorique est '
        'de 1,20 dollar par euro, et l’écart entre le taux de marché et ce taux théorique '
        'mesure une surévaluation ou une sous-évaluation relativement à la PPA — le cours '
        'avertissant qu’une surévaluation au regard de la PPA ne signifie pas une '
        'surévaluation au regard de l’ensemble des fondamentaux. La PPA relative porte sur '
        'les variations : les évolutions du taux de change tendraient à compenser les '
        'écarts d’inflation, une inflation européenne de six pour cent contre deux pour '
        'cent aux États-Unis appelant une dépréciation de l’euro d’environ quatre pour '
        'cent. Le chapitre expose enfin quatre limites empiriques, et ce sont elles qui '
        'rendent la notion utilisable en dissertation. Les coûts de transaction — '
        'transport, droits de douane, assurance, fiscalité, réglementation — empêchent '
        'l’arbitrage dès que l’écart de prix est inférieur au coût du déplacement. '
        'L’existence de biens non échangeables, loyers, services à la personne, '
        'prestations locales, soustrait toute une part du panier à l’arbitrage '
        'international. L’effet Balassa-Samuelson, formulé en 1964, explique que ces '
        'écarts soient durables et non accidentels : dans les économies développées, la '
        'productivité du secteur exposé à la concurrence internationale est élevée et '
        'permet des salaires élevés, que la mobilité du travail diffuse vers les secteurs '
        'non échangeables dont la productivité n’augmente pas autant, d’où un niveau de '
        'prix structurellement plus haut — sans que la monnaie soit pour autant '
        'fondamentalement surévaluée. La domination des transactions financières sur le '
        'marché des changes, enfin, explique que le taux puisse s’écarter durablement de '
        'la PPA : si les investisseurs anticipent une hausse des rendements des actifs '
        'européens, ils achètent des euros alors même que la PPA appellerait une '
        'dépréciation. La PPA est donc une référence de long terme, impuissante à expliquer '
        'les fluctuations de court terme.'
    ),
    fix={
        'crit': {2: crit(
            'La parité de pouvoir d’achat détermine le taux de change à long terme, de '
            'sorte que les monnaies convergent nécessairement vers elle.',
            'La thèse que la parité des pouvoirs d’achat de Gustav Cassel suggère, et que '
            'le chapitre 6 soumet à quatre limites empiriques.',
            'Le cours reconnaît la thèse comme théorie : la PPA relative affirme bien que '
            'les variations du taux de change tendent à long terme à compenser les '
            'différences d’inflation. Mais il en borne la portée de quatre manières. Les '
            'coûts de transaction — transport, droits de douane, assurance, fiscalité, '
            'réglementation — rendent l’arbitrage non rentable en deçà d’un certain écart. '
            'Les biens non échangeables, loyers et services à la personne, échappent à '
            'l’arbitrage international. L’effet Balassa-Samuelson explique que les écarts '
            'de niveaux de prix soient durables, les pays les plus productifs présentant '
            'des prix plus élevés sans que leur monnaie soit fondamentalement surévaluée. '
            'Et le marché des changes étant dominé par les transactions financières, des '
            'anticipations de rendement peuvent soutenir une monnaie que la PPA voudrait '
            'voir se déprécier. La PPA est donc une référence de long terme, non un niveau '
            'vers lequel le marché converge — le cours rappelant d’ailleurs qu’elle '
            'constitue une référence théorique parmi d’autres.'
        )},
    },
    sup={'aut': [1, 2]},
    add={
        'mec': [
            mec('De la loi du prix unique à la parité des pouvoirs d’achat',
                'La loi du prix unique porte sur un bien : sur des marchés parfaitement '
                'intégrés, un même bien échangeable devrait avoir le même prix dans deux '
                'pays une fois exprimé dans une monnaie commune, parce que tout écart crée '
                'une possibilité d’arbitrage. La PPA généralise ce principe à un panier '
                'représentatif de biens et services, et en déduit un taux de change '
                'théorique. Le passage du bien au panier est ce qui transforme un principe '
                'de prix en théorie du change — et ce qui en fragilise la portée, puisque '
                'le panier contient des biens que l’arbitrage ne peut pas atteindre.'),
            mec('PPA absolue et PPA relative : niveaux et variations',
                'La PPA absolue compare des niveaux de prix et détermine un taux '
                'd’équilibre : un panier à cent euros en France et cent vingt dollars aux '
                'États-Unis donne un taux théorique de 1,20. La PPA relative compare des '
                'évolutions : les variations du taux tendraient à compenser les écarts '
                'd’inflation, de sorte qu’une inflation européenne supérieure de quatre '
                'points appellerait une dépréciation de l’euro d’environ quatre pour cent. '
                'La première sert à diagnostiquer une sur- ou sous-évaluation, la seconde à '
                'prévoir une trajectoire.'),
            mec('L’effet Balassa-Samuelson, ou pourquoi les écarts durent',
                'La productivité du secteur exposé à la concurrence internationale est plus '
                'élevée dans les économies développées, ce qui y permet des salaires plus '
                'élevés ; la mobilité du travail entre secteurs diffuse ces rémunérations '
                'vers les secteurs non échangeables, dont la productivité n’a pas augmenté '
                'autant. Le prix des services locaux y est donc structurellement plus haut, '
                'et le niveau général des prix aussi. L’écart à la PPA absolue n’est alors '
                'ni une anomalie ni le signe d’une monnaie surévaluée : c’est la trace '
                'd’un écart de productivité.'),
        ],
        'aut': [
            aut('Gustav Cassel',
                'À long terme, les taux de change tendent à refléter les différences de '
                'niveaux de prix entre les économies.',
                'Le chapitre 6 date de 1918 la formulation de la théorie de la parité des '
                'pouvoirs d’achat. Son principe est qu’une monnaie représente un pouvoir '
                'd’achat sur des biens et services : le taux de change d’équilibre est donc '
                'celui qui égaliserait le prix de paniers comparables entre deux pays. '
                'Cassel fournit ainsi la première théorie réelle du change, par les prix, à '
                'laquelle la globalisation financière opposera ensuite les déterminants '
                'financiers — taux d’intérêt, rendements, anticipations.'),
            aut('Bela Balassa',
                'Les différences de productivité entre secteurs échangeables et non '
                'échangeables engendrent des écarts durables de niveaux de prix entre pays.',
                'Le cours réfère l’effet à Balassa et Samuelson, en 1964. Le mécanisme est '
                'précis : la forte productivité du secteur exposé permet des salaires '
                'élevés, que la mobilité du travail diffuse vers les secteurs abrités dont '
                'la productivité progresse moins, d’où un niveau de prix plus élevé dans '
                'les pays les plus productifs. L’effet limite la portée de la PPA absolue '
                'et explique qu’un pays riche paraisse durablement « cher » sans que sa '
                'monnaie soit fondamentalement surévaluée.'),
        ],
        'faits': [
            fait('Le chapitre 6 chiffre la PPA absolue : un panier à 100 € en France et '
                 '120 USD aux États-Unis donne un taux théorique de 1 € = 1,20 USD ; si le '
                 'marché cote 1,40, le panier européen vaut 140 USD contre 120, et l’euro '
                 'est surévalué par rapport à sa parité de pouvoir d’achat.',
                 'L’exemple rend l’écart calculable et montre ce que la PPA mesure '
                 'exactement : une surévaluation relativement à un panier, et non au regard '
                 'de l’ensemble des fondamentaux, comme le cours prend soin de le préciser.'),
            fait('Le cours énumère quatre limites empiriques à la PPA : les coûts de '
                 'transaction, l’existence de biens non échangeables, l’effet '
                 'Balassa-Samuelson, et la domination des transactions financières sur le '
                 'marché des changes.',
                 'Les quatre limites se répartissent en deux familles : trois portent sur '
                 'l’impossibilité de l’arbitrage réel, la dernière sur le fait que le '
                 'change n’est plus principalement déterminé par les échanges de biens — '
                 'ce qui explique que la PPA soit une référence de long terme et non un '
                 'prédicteur.'),
        ],
        'diss': [
            diss('Sujet du type « Le taux de change reflète-t-il la valeur réelle d’une '
                 'monnaie ? »',
                 'Le sujet se traite en opposant deux familles de déterminants, que le '
                 'cours distingue explicitement. Les déterminants réels et monétaires '
                 'renvoient à la compétitivité, aux prix, à l’inflation et aux échanges de '
                 'biens et services : c’est le terrain de la PPA, formulée par Gustav '
                 'Cassel en 1918, selon laquelle le taux devrait égaliser le prix de '
                 'paniers comparables, et de sa version relative, selon laquelle les '
                 'variations du change compensent les écarts d’inflation. Les déterminants '
                 'financiers renvoient aux taux d’intérêt, aux rendements, aux mouvements '
                 'de capitaux et aux anticipations : ils expliquent qu’un pays en déficit '
                 'commercial voie sa monnaie s’apprécier si les investisseurs étrangers '
                 'achètent massivement ses titres. Le cours indique que les premières '
                 'théories insistaient sur les prix, et que la globalisation financière a '
                 'déplacé le poids vers les capitaux et les anticipations. On montre '
                 'ensuite que l’écart à la PPA n’est pas toujours un déséquilibre : l’effet '
                 'Balassa-Samuelson établit qu’un pays plus productif présente '
                 'durablement des prix plus élevés sans que sa monnaie soit surévaluée, et '
                 'les biens non échangeables comme les coûts de transaction empêchent de '
                 'toute façon l’égalisation. On conclut que le taux de change n’exprime pas '
                 'une valeur réelle mais un prix d’équilibre entre des flux de nature '
                 'différente, et que la PPA fournit une référence de long terme à partir de '
                 'laquelle mesurer l’écart, non un niveau que le marché devrait atteindre.',
                 'Le raisonnement vaut parce qu’il refuse la question telle qu’elle est '
                 'posée : il n’existe pas de valeur réelle d’une monnaie indépendante des '
                 'usages qu’on en fait, et la PPA elle-même n’est qu’un des référentiels '
                 'possibles — ce que le cours dit en toutes lettres en avertissant qu’elle '
                 'constitue une référence théorique parmi d’autres.',
                 'L’appréciation du dollar au début des années 1980, provoquée par la '
                 'hausse des taux américains et renforcée par les anticipations, alors même '
                 'que le déficit commercial se creusait — jusqu’aux accords du Plaza de '
                 'septembre 1985.'),
        ],
    },
    ch=['26'],
    voisins=['n20-taux-change-nominal-reel', 'n19-competitivite-prix'],
    apports=[
        ap('26', '8. Gustav Cassel en 1918 développe la théorie de la parité des pouvoirs d’achat',
           'Cassel : la PPA comme théorie du change',
           'Le chapitre change le statut de la notion. La parité de pouvoir d’achat n’est '
           'plus seulement une méthode de conversion pour comparer des niveaux de vie : '
           'c’est une théorie du taux de change, qui fait des différences de niveaux de '
           'prix le déterminant de long terme des parités.',
           'Permet de mobiliser la PPA dans un sujet sur les changes et non seulement dans '
           'un sujet sur la mesure du développement. Annoncer « la PPA, théorie du change '
           'de Cassel en 1918 » place d’emblée la copie au bon niveau.'),
        ap('26', '9. La loi du prix unique constitue le fondement de la PPA',
           'La loi du prix unique et l’arbitrage',
           'Le chapitre donne le fondement microéconomique : un même bien échangeable '
           'devrait avoir le même prix dans deux pays exprimé dans une monnaie commune, '
           'puisque tout écart crée une possibilité d’arbitrage. L’exemple chiffré de '
           'l’ordinateur rend le mécanisme concret.',
           'À citer pour fonder la PPA au lieu de l’affirmer, et surtout pour préparer ses '
           'limites : chacune d’elles revient à montrer que l’arbitrage est empêché, par '
           'les coûts, par la non-échangeabilité ou par la productivité.'),
        ap('26', '17. L’effet Balassa-Samuelson explique les différences durables de niveaux de prix',
           'Balassa-Samuelson (1964)',
           'Le chapitre explique pourquoi les écarts de prix entre pays sont durables : la '
           'productivité élevée du secteur échangeable permet des salaires élevés, que la '
           'mobilité du travail diffuse vers le secteur abrité sans gain de productivité '
           'équivalent, d’où un niveau de prix structurellement supérieur dans les pays les '
           'plus productifs.',
           'Argument décisif contre une lecture naïve des écarts à la PPA. Il permet de '
           'répondre à l’objection « les pays riches sont chers, donc leurs monnaies sont '
           'surévaluées » : la cherté traduit la productivité, non une distorsion monétaire.'),
        ap('26', '18. Les mouvements de capitaux peuvent éloigner le taux de change de la PPA',
           'Pourquoi la PPA n’explique pas le court terme',
           'Le chapitre conclut ses limites par la plus structurelle : le marché des '
           'changes est dominé par les transactions financières, de sorte que des '
           'anticipations de rendement peuvent soutenir une monnaie que la PPA voudrait '
           'voir se déprécier.',
           'Permet de hiérarchiser les déterminants selon l’horizon : prix et compétitivité '
           'à long terme, taux d’intérêt et anticipations à court terme. C’est le plan le '
           'plus efficace pour un sujet sur la détermination des taux de change.'),
    ],
)

# -------------------------------------------------------- n20-crise-change
dossier(
    'n20-crise-change',
    court='Trois générations de crises, de la dégradation des fondamentaux à l’effet de bilan',
    defi=(
        'Le chapitre 8 de 2ᵉ année définit la crise de change comme la dépréciation ou la '
        'dévaluation brutale d’une monnaie, le seuil statistique retenu étant une baisse '
        'annuelle supérieure à quinze pour cent. Il en distingue trois générations selon '
        'leur point de départ : la dégradation des fondamentaux chez Krugman en 1979, les '
        'anticipations autoréalisatrices chez Obstfeld en 1994, la fragilité des bilans '
        'chez Krugman en 1998. Le mécanisme commun est l’arrêt brutal des entrées de '
        'capitaux, ou sudden stop, d’autant plus destructeur que les acteurs domestiques '
        'se sont endettés en devise étrangère.'
    ),
    expl=(
        'Le cours construit d’abord le scénario d’une crise de financement extérieur. Le '
        'point de départ est la dépendance : un déficit courant n’est soutenable que si le '
        'pays attire durablement les capitaux nécessaires à son financement. Cette '
        'dépendance devient dangereuse si les investisseurs changent brutalement de '
        'comportement : un sudden stop est une chute brutale des entrées de capitaux '
        'étrangers, qui peut s’accompagner d’une fuite des fonds déjà placés, provoquée par '
        'une crise politique, une perte de confiance, une hausse du risque perçu ou une '
        'modification des taux d’intérêt internationaux. Le facteur aggravant est la dette '
        'en devises : si un pays emprunte en dollars alors que ses revenus sont en monnaie '
        'nationale, une dépréciation alourdit mécaniquement sa dette. S’y ajoute le cercle '
        'vicieux des monnaies faibles, par lequel un déficit commercial accroît l’offre de '
        'monnaie nationale, déprécie la monnaie, renchérit les importations et aggrave le '
        'déficit, jusqu’à l’inflation importée voire l’hyperinflation — le cours citant '
        'l’Argentine, le Liban et la Turquie. Le cas d’école est mexicain : Paul Volcker '
        'arrive à la Réserve fédérale en 1979 et relève fortement les taux, les États-Unis '
        'deviennent une pompe aspirante à capitaux, et le Mexique, déficitaire, endetté en '
        'dollars et dépendant des capitaux étrangers, subit simultanément la baisse des '
        'entrées, la hausse des taux et l’alourdissement de sa dette, jusqu’à la cessation '
        'de paiement de 1982. Le chapitre 8 de 2ᵉ année transforme cette description en '
        'typologie, et c’est son apport décisif. Il classe les crises de change en trois '
        'générations qui se distinguent par leur point de départ, non par leur gravité. La '
        'première génération, formulée par Paul Krugman en 1979, part de la dégradation '
        'des fondamentaux : une parité fixe devient incompatible avec la politique '
        'économique du pays, la défense par ventes de réserves épuise celles-ci, la '
        'dévaluation est anticipée, les conversions s’accélèrent et la parité est '
        'abandonnée. Le Mexique de 1994-1995 en est l’illustration, avec un peso arrimé au '
        'dollar, un taux de change réel élevé, un déficit courant alimenté par les '
        'importations, puis les tensions politiques de 1994 : l’inflation atteint près de '
        'cinquante pour cent en rythme annuel, le PIB réel recule d’environ six virgule '
        'deux pour cent en 1995, et la formation brute de capital de trente virgule neuf '
        'pour cent selon la Banque du Mexique. La deuxième génération, formulée par '
        'Maurice Obstfeld en 1994, part des anticipations : les marchés anticipent que les '
        'autorités préféreront abandonner la parité plutôt que de maintenir des taux '
        'élevés qui pénalisent l’activité, ce qui accroît le coût de la défense et rend '
        'l’abandon plus probable — l’anticipation se confirme elle-même. L’illustration '
        'est la crise du Système monétaire européen de 1992-1993 : les taux allemands sont '
        'élevés après la réunification, le Royaume-Uni aurait intérêt à des taux plus bas, '
        'les spéculateurs dont George Soros anticipent que les autorités privilégieront '
        'l’activité intérieure, et la livre quitte le mécanisme de change européen en '
        'septembre 1992. La troisième génération, formulée par Krugman en 1998, part des '
        'bilans : banques et entreprises accumulent des dettes à court terme en devises '
        'pour financer des actifs au rendement incertain, notamment immobiliers ; la '
        'défiance provoque un sudden stop, la dépréciation alourdit le coût des dettes en '
        'dollars, les pertes bancaires contractent le crédit et la crise de change devient '
        'une crise jumelle. La Thaïlande de 1997-1998 en est le cas type, avec l’effet de '
        'bilan pour mécanisme central — il faut davantage de bahts pour rembourser la même '
        'dette en dollars — et une contagion régionale qui passe par trois canaux : '
        'commercial, puisque la dépréciation du baht pénalise la compétitivité-prix des '
        'concurrents ; de confiance, puisque les investisseurs réévaluent le risque de '
        'toute la région jusqu’en Corée du Sud ; et financier, puisque les pertes chez une '
        'contrepartie fragilisent le bilan du groupe et réduisent le crédit ailleurs. Le '
        'chapitre fournit enfin la grille de lecture : chaque génération répond à une '
        'question décisive différente — les réserves permettent-elles encore de défendre la '
        'parité ? les autorités accepteront-elles le coût de cette défense ? les banques '
        'et les entreprises peuvent-elles supporter une chute de la monnaie alors qu’elles '
        'sont endettées en devises ?'
    ),
    fix={
        'args': {0: arg(
            'La notion identifie un mécanisme de crise précis, par l’arrêt des entrées de '
            'capitaux plutôt que par la seule dégradation du solde.',
            'L’argument suppose la définition du cours : un sudden stop est une chute '
            'brutale des entrées de capitaux étrangers, qui peut s’accompagner d’une fuite '
            'des fonds déjà placés, et qui provoque une crise de financement dans une '
            'économie dépendante des capitaux extérieurs.',
            'Le sudden stop est le mécanisme de propagation, non le déclencheur : le '
            'chapitre 8 montre que le point de départ varie selon la génération de crise — '
            'dégradation des fondamentaux, anticipation autoréalisatrice, ou fragilité des '
            'bilans — et c’est le déclencheur, non la propagation, qui commande la '
            'prévention.'
        )},
        'crit': {3: crit(
            'Des réserves de change suffisantes mettent un pays à l’abri d’une crise de '
            'financement.',
            'L’objection la plus courante, que la typologie des trois générations réfute '
            'précisément.',
            'Les réserves ne protègent que contre la première génération de crises, celle '
            'où la question décisive est de savoir si l’on peut encore défendre la parité. '
            'Dans la deuxième génération, la question n’est pas la capacité mais la volonté '
            ': les marchés parient que les autorités refuseront de payer le coût de la '
            'défense, et des réserves abondantes n’y changent rien. Dans la troisième, le '
            'problème n’est pas au bilan de la banque centrale mais à celui des banques et '
            'des entreprises endettées en devises, que les réserves officielles ne '
            'recapitalisent pas. Le cours ajoute que les besoins de réserves dépendent de '
            'l’exposition à un retrait brutal, et que les réserves optimales estimées par '
            'le CEPII en 2014 dépassaient les réserves observées dans la plupart des pays '
            'examinés.'
        )},
    },
    add={
        'mec': [
            mec('Première génération : la parité devient indéfendable',
                'Le point de départ est un déséquilibre réel. Une parité fixe devient '
                'incompatible avec la politique économique ou avec les déséquilibres du '
                'pays ; la banque centrale défend la parité en vendant des réserves ; la '
                'baisse des réserves rend la dévaluation prévisible ; les conversions en '
                'devises s’accélèrent et précipitent l’abandon de la parité. La question '
                'décisive est celle des moyens : les fondamentaux et les réserves '
                'permettent-ils encore de tenir ?'),
            mec('Deuxième génération : l’anticipation se vérifie elle-même',
                'Le point de départ n’est plus un déséquilibre mais un calcul sur le '
                'comportement des autorités. Les marchés anticipent qu’elles préféreront '
                'abandonner la parité plutôt que de maintenir des taux élevés qui '
                'pénalisent le crédit et l’activité. Cette anticipation déclenche des '
                'ventes de monnaie, qui obligent à relever encore les taux, ce qui rend '
                'l’abandon plus probable : la prophétie se réalise. La question décisive '
                'est celle de la volonté, non de la capacité.'),
            mec('Troisième génération : l’effet de bilan et la crise jumelle',
                'Le point de départ est la structure du passif. Banques et entreprises se '
                'sont endettées à court terme en devises pour financer des actifs au '
                'rendement incertain. La défiance provoque un sudden stop, la monnaie '
                'chute, et l’effet de bilan joue : il faut davantage de monnaie nationale '
                'pour rembourser la même dette en dollars, alors que les revenus sont en '
                'monnaie nationale. Les pertes bancaires contractent le crédit, la '
                'récession s’installe, et la crise de change devient simultanément une '
                'crise bancaire — ce que le cours nomme crise jumelle.'),
            mec('La contagion régionale par trois canaux',
                'Le chapitre décompose la propagation observée en Asie en 1997-1998. Canal '
                'commercial : la dépréciation du baht rend les exportations thaïlandaises '
                'relativement moins chères, ce qui dégrade la compétitivité-prix des '
                'concurrents dont la monnaie baisse moins. Canal de confiance : la crise '
                'dans un pays conduit les investisseurs à réévaluer le risque de toute la '
                'région, jusque dans des économies différentes comme la Corée du Sud. Canal '
                'financier : les pertes subies chez une filiale ou une contrepartie '
                'fragilisent le bilan du groupe, qui réduit son crédit ou vend des actifs '
                'dans d’autres pays.'),
        ],
        'aut': [
            aut('Maurice Obstfeld',
                'Une crise de change peut survenir sans dégradation des fondamentaux, '
                'lorsque les marchés anticipent que les autorités renonceront à défendre '
                'la parité.',
                'Le modèle de 1994 que le chapitre 8 présente comme la deuxième génération '
                'déplace la cause de l’économie réelle vers le calcul stratégique. '
                'L’anticipation d’un abandon augmente le coût de la défense — il faut '
                'relever les taux, donc pénaliser le crédit et l’activité — ce qui rend '
                'l’abandon effectivement plus probable. La crise est alors '
                'autoréalisatrice, et la sortie de la livre sterling du mécanisme de change '
                'européen en septembre 1992 en fournit l’exemple canonique.'),
            aut('Paul Krugman',
                'Les crises de change ont trois points de départ possibles : des '
                'fondamentaux dégradés, des anticipations autoréalisatrices, ou la '
                'fragilité des bilans endettés en devises.',
                'Le chapitre 8 attribue à Krugman deux des trois générations. En 1979, il '
                'montre qu’une parité devient indéfendable lorsque les déséquilibres '
                'épuisent les réserves. En 1998, après la crise asiatique, il déplace '
                'l’analyse vers les bilans : des banques et des entreprises endettées à '
                'court terme en devises pour financer des actifs risqués transforment une '
                'chute de la monnaie en crise bancaire. Dans Pourquoi les crises '
                'reviennent, il critique en outre les ajustements trop centrés sur '
                'l’austérité lorsque l’urgence vient des banques et du manque de liquidité.'),
        ],
        'faits': [
            fait('Le chapitre 8 définit la crise de change comme une dépréciation ou une '
                 'dévaluation brutale, le graphique retenant une baisse annuelle supérieure '
                 'à 15 % contre le dollar ou la monnaie d’ancrage comme seuil statistique.',
                 'Le seuil rend la notion mesurable et permet de dénombrer les épisodes : '
                 'c’est à cette condition que l’on peut parler d’une multiplication des '
                 'crises de change, et non d’une impression.'),
            fait('Le tableau de synthèse associe à chaque génération sa question décisive : '
                 'les fondamentaux et les réserves permettent-ils encore de défendre la '
                 'parité (Krugman, 1979, Mexique 1994-1995) ? les autorités accepteront-'
                 'elles le coût économique de cette défense (Obstfeld, 1994, livre sterling '
                 '1992) ? les banques et entreprises peuvent-elles supporter une chute de '
                 'la monnaie alors qu’elles sont endettées en devises (Krugman, 1998, '
                 'Thaïlande 1997-1998) ?',
                 'Les trois questions constituent une grille de diagnostic applicable à '
                 'n’importe quel épisode : elles permettent de classer une crise avant de '
                 'la raconter, ce qui est exactement ce qu’une dissertation demande.'),
            fait('En Argentine, le currency board liant la monnaie au dollar prive le pays '
                 'd’autonomie monétaire ; la récession, les retraits de capitaux et la '
                 'perte de réserves conduisent au défaut souverain de fin 2001 puis à '
                 'l’abandon de la parité début 2002, la dévaluation initiale étant de '
                 'l’ordre de 30 à 40 % et la pauvreté touchant environ la moitié de la '
                 'population au plus fort de la crise.',
                 'Le cas montre le coût social d’une crise de change dans un régime '
                 'd’ancrage rigide, et fournit le contrepoint du Mexique de 1994-1995, où '
                 'un soutien international a évité le défaut.'),
        ],
        'diss': [
            diss('Sujet du type « Toutes les crises de change ont-elles la même cause ? »',
                 'La réponse est fournie par la typologie des trois générations, qui classe '
                 'les crises par leur point de départ et non par leur gravité. Première '
                 'génération, Krugman 1979 : la cause est réelle, des déséquilibres '
                 'persistants rendent la parité indéfendable, la défense épuise les '
                 'réserves, et l’anticipation de la dévaluation précipite l’abandon — '
                 'Mexique 1994-1995. Deuxième génération, Obstfeld 1994 : la cause est '
                 'stratégique, les fondamentaux peuvent être acceptables mais les marchés '
                 'parient que les autorités refuseront de payer le coût de taux élevés, et '
                 'cette anticipation se vérifie elle-même — sortie de la livre sterling du '
                 'mécanisme de change européen en septembre 1992. Troisième génération, '
                 'Krugman 1998 : la cause est bilancielle, l’endettement à court terme en '
                 'devises transforme une dépréciation en pertes, et la crise de change '
                 'devient crise bancaire par effet de bilan — Thaïlande 1997-1998. On en '
                 'tire une conséquence pratique forte : les remèdes diffèrent selon la '
                 'génération. Des réserves abondantes protègent contre la première, non '
                 'contre les deux autres ; la crédibilité des autorités protège contre la '
                 'deuxième ; seules la limitation des dettes courtes en devises et les '
                 'mesures macroprudentielles protègent contre la troisième. On conclut que '
                 'le mécanisme de propagation est commun — sudden stop, dépréciation, '
                 'contraction du crédit — mais que le déclencheur et donc la prévention '
                 'sont spécifiques.',
                 'Le plan par générations est supérieur au plan chronologique parce qu’il '
                 'relie chaque cause à un remède : la dissertation cesse d’être un récit de '
                 'crises pour devenir une analyse des politiques de prévention.',
                 'Les trois cas canoniques que le cours associe aux trois générations : '
                 'Mexique 1994-1995, livre sterling 1992, Thaïlande 1997-1998.'),
        ],
    },
    ch=['27'],
    voisins=['n13-contagion-financiere', 'n20-position-exterieure-nette'],
    apports=[
        ap('28', 'Les trois générations de crises de change se distinguent par leur point de départ',
           'Les trois générations de crises de change',
           'Le chapitre apporte la typologie qui manquait entièrement au dossier, et il la '
           'fonde sur un critère clair : le point de départ de la crise, non son ampleur. '
           'Il associe à chacune son auteur, sa date, son mécanisme et son cas historique. '
           'Il fournit de surcroît la définition et le seuil statistique de la crise de '
           'change, une baisse annuelle supérieure à quinze pour cent.',
           'C’est la structure de toute dissertation sur les crises de change. Classer '
           'avant de raconter : annoncer les trois générations, puis traiter chacune par '
           'son mécanisme et son exemple, évite le catalogue chronologique auquel ces '
           'sujets conduisent presque toujours.'),
        ap('28', 'Deuxième génération — Maurice Obstfeld, 1994 — Anticipations autoréalisatrices',
           'Obstfeld : la crise sans dégradation des fondamentaux',
           'L’apport est conceptuel : une crise peut survenir alors que les fondamentaux '
           'sont acceptables, parce que les marchés anticipent que les autorités '
           'préféreront l’activité à la parité. L’anticipation augmente le coût de la '
           'défense et provoque ce qu’elle prévoyait.',
           'Indispensable pour réfuter l’idée que les crises sanctionnent toujours une '
           'mauvaise gestion. L’exemple de la livre en 1992, avec George Soros, permet de '
           'montrer que la crédibilité est une ressource distincte des réserves.'),
        ap('28', 'Troisième génération — Paul Krugman, 1998 — Fragilité financière et crise jumelle',
           'Krugman 1998 : l’effet de bilan',
           'Le chapitre explique comment une crise de change devient une crise bancaire. '
           'Des dettes à court terme en devises financent des actifs au rendement incertain ; '
           'la dépréciation alourdit le remboursement exprimé en monnaie nationale alors que '
           'les revenus restent nationaux ; les pertes contractent le crédit et la récession '
           's’installe.',
           'C’est le mécanisme à écrire pour relier change, banque et activité réelle. Il '
           'justifie aussi les remèdes préventifs du chapitre : plafonds sur les dettes en '
           'devises, exigences de liquidité, encadrement des prêts en devises aux '
           'emprunteurs rémunérés en monnaie nationale.'),
        ap('28', 'Un sudden stop impose un ajustement brutal',
           'Le sudden stop selon le régime de change',
           'Le chapitre distingue ce qui se passe en changes fixes — vente de réserves, '
           'puis dévaluation ou abandon de l’ancrage si la défense devient trop coûteuse — '
           'et en changes flottants — dépréciation, renchérissement des dettes en devises, '
           'fragilisation des bilans. Il explique en outre pourquoi l’effet est récessif : '
           'crédit et investissement reculent, les taux montent pour retenir les capitaux, '
           'et la dévaluation interne peut être recherchée si le change est maintenu.',
           'Permet de traiter un même choc dans deux régimes, ce qui est la forme la plus '
           'appréciée de comparaison. Le chiffre du CEPII sur l’Argentine, avec une perte '
           'de production estimée supérieure à 25 %, en donne l’ordre de grandeur.'),
    ],
)

# ---------------------------------------------- n20-position-exterieure-nette
dossier(
    'n20-position-exterieure-nette',
    expl=(
        'Le cours introduit la position extérieure nette par une distinction '
        'méthodologique essentielle : la balance des paiements mesure des flux sur une '
        'période, tandis que la position extérieure nette mesure un stock à une date '
        'donnée, en comparant les avoirs détenus par les résidents à l’étranger et les '
        'engagements envers les non-résidents. Son signe indique si le pays est créancier '
        'ou débiteur net. Des déficits courants répétés accroissent les engagements '
        'extérieurs ou réduisent les avoirs, et dégradent donc la position ; des excédents '
        'répétés l’améliorent. Mais le cours ajoute aussitôt que le stock ne varie pas '
        'seulement par les flux : les effets de valorisation comptent aussi, puisqu’une '
        'hausse du prix des titres ou un mouvement de change modifie la valeur des actifs '
        'et passifs déjà détenus, sans qu’aucune transaction ait eu lieu. Le chapitre 8 de '
        '2ᵉ année précise les trois raisons pour lesquelles cette grandeur mérite d’être '
        'suivie. La première est l’alerte institutionnelle : la surveillance européenne des '
        'déséquilibres macroéconomiques retient moins trente-cinq pour cent du produit '
        'intérieur brut comme seuil indicatif, la position française se situant à environ '
        'moins vingt-sept pour cent en 2024 puis moins trente pour cent en 2025. La '
        'deuxième est le revenu : le poids des engagements n’est qu’une première donnée, '
        'et ce sont le coût de ces engagements et le rendement des avoirs qui déterminent '
        'les revenus reçus ou versés. Les États-Unis en fournissent le cas extrême. La '
        'demande internationale de titres sûrs en dollars leur permet de se financer à des '
        'conditions favorables, tandis que leurs résidents détiennent à l’étranger des '
        'actions et des investissements directs mieux rémunérés : il en résulte un écart '
        'de rendement entre avoirs et engagements, que Kenneth Rogoff estime entre zéro '
        'virgule cinq et un pour cent du produit intérieur brut. Les effets de valorisation '
        'amortissent de surcroît l’incidence des déficits sur le stock. Mais le cours '
        'refuse d’en faire une immunité : malgré ces avantages, la position extérieure '
        'nette américaine s’est dégradée jusqu’à un ordre de grandeur voisin de moins '
        'quatre-vingt-dix pour cent du produit intérieur brut, et une moindre demande '
        'officielle de titres en dollars assortie de primes de risque plus élevées '
        'renchérirait ce financement. La troisième raison est la vulnérabilité, et c’est la '
        'plus importante. Une position négative signifie que le pays dépend d’investisseurs '
        'étrangers dont il ne contrôle pas les décisions ; si ceux-ci se retirent, '
        'l’ajustement est brutal. Le cours souligne ici une asymétrie décisive : les '
        'États-Unis disposent d’une base mondiale d’investisseurs, de sorte qu’un '
        'retournement de confiance ne les contraint pas immédiatement, tandis qu’une '
        'économie au financement extérieur plus fragile subit un ajustement beaucoup plus '
        'rapide. La vulnérabilité ne se lit donc pas sur le seul niveau de la position : '
        'elle dépend de la composition du passif — dettes courtes ou investissements '
        'directs, dettes en devises ou en monnaie nationale, créanciers stables ou '
        'spéculatifs — ce qui fait de la position extérieure nette un indicateur à '
        'décomposer plutôt qu’à comparer à un seuil.'
    ),
    add={
        'mec': [
            mec('Le différentiel de rendement entre avoirs et engagements',
                'Une position extérieure nette négative ne signifie pas nécessairement un '
                'solde de revenus négatif. Tout dépend de la rémunération comparée des deux '
                'côtés du bilan. Les États-Unis s’endettent par des titres du Trésor '
                'recherchés pour leur liquidité et leur sécurité, donc peu rémunérés, et '
                'placent à l’étranger des actions et des investissements directs mieux '
                'rémunérés. Ils perçoivent ainsi un revenu net positif alors même qu’ils '
                'sont débiteurs nets : Kenneth Rogoff estime cet avantage entre 0,5 et 1 % '
                'du PIB. C’est la forme financière du privilège exorbitant.'),
            mec('La composition du passif, et non son montant',
                'Deux pays à position extérieure nette identique ne sont pas également '
                'vulnérables. Ce qui compte est la structure des engagements : un '
                'investissement direct étranger ne se retire pas du jour au lendemain, une '
                'dette obligataire courte en devises le peut ; un créancier qui est un '
                'fonds de pension se comporte autrement qu’un fonds spéculatif ; une dette '
                'libellée en monnaie nationale n’est pas sensible au change. L’indicateur '
                'pertinent n’est donc pas le stock net mais sa décomposition par instrument, '
                'par maturité, par devise et par type de détenteur.'),
        ],
        'faits': [
            fait('La position extérieure nette française s’établit à environ − 27 % du PIB '
                 'en 2024 puis − 30 % en 2025, pour un seuil indicatif d’alerte de − 35 % '
                 'dans la surveillance européenne des déséquilibres macroéconomiques.',
                 'Les deux chiffres situent la France en deçà du seuil tout en montrant la '
                 'direction de la dégradation : l’intérêt de l’indicateur est précisément '
                 'de rendre visible une tendance que le solde courant annuel, proche de '
                 'l’équilibre, ne révèle pas.'),
            fait('La position extérieure nette des États-Unis s’est dégradée jusqu’à un '
                 'ordre de grandeur voisin de − 90 % du PIB, malgré le privilège de '
                 'financement et les effets de valorisation qui amortissent l’incidence '
                 'des déficits.',
                 'Le chiffre interdit de présenter le privilège exorbitant comme une '
                 'immunité : il ralentit la dégradation du stock, il ne l’empêche pas, et '
                 'il dépend d’une demande de titres en dollars qui n’est pas acquise.'),
        ],
    },
    ch=['27'],
    voisins=['n21-hegemonie-dollar', 'n20-crise-change'],
    apports=[
        ap('28', 'La position extérieure nette mesure un stock',
           'Flux et stock, et les effets de valorisation',
           'Le chapitre oppose terme à terme ce que mesurent la balance des paiements et '
           'la position extérieure nette, puis ajoute la précision la plus utile : la '
           'position varie aussi sous l’effet de la valorisation des stocks, une hausse du '
           'prix des titres ou un mouvement de change modifiant la valeur des actifs et '
           'passifs déjà détenus.',
           'Permet d’expliquer qu’une position se dégrade ou s’améliore sans qu’aucun '
           'déficit ne l’explique. C’est l’argument qui distingue une copie qui raisonne '
           'en comptabilité nationale d’une copie qui additionne des déficits.'),
        ap('28', 'Les États-Unis bénéficient d’un privilège financier lié au dollar',
           'Le différentiel de rendement, chiffré par Rogoff',
           'Le chapitre donne la forme financière précise du privilège exorbitant : un '
           'écart de rendement entre les avoirs américains à l’étranger, actions et '
           'investissements directs, et les engagements envers les non-résidents, '
           'obligations du Trésor. Kenneth Rogoff l’estime entre 0,5 et 1 % du PIB.',
           'Chiffre rare et précis, qui permet de quantifier un privilège qu’on se '
           'contente souvent d’affirmer. À coupler avec la dégradation de la position '
           'américaine jusqu’à environ − 90 % du PIB pour montrer que l’avantage est réel '
           'mais non illimité.'),
        ap('28', 'Un sudden stop impose un ajustement brutal',
           'L’asymétrie d’exposition entre économies avancées et émergentes',
           'Le chapitre met en regard deux structures de passif. Les économies avancées '
           'offrent des titres liquides et de qualité, des marchés profonds, et empruntent '
           'souvent en monnaie nationale. Les économies émergentes ont une monnaie moins '
           'utilisée internationalement, recourent davantage à la dette en devises, et '
           'subissent l’enchaînement dépréciation, dette plus lourde, nouvelles sorties. '
           'Le dollar représente environ 60 % des prêts internationaux selon le périmètre '
           'retenu.',
           'Argument central pour expliquer pourquoi le même niveau de position extérieure '
           'nette n’a pas le même sens partout. C’est ce qui permet de conclure qu’il faut '
           'décomposer le passif avant de comparer les stocks.'),
    ],
)

# ------------------------------------------------- n20-desequilibres-mondiaux
dossier(
    'n20-desequilibres-mondiaux',
    expl=(
        'Le cours construit les déséquilibres mondiaux comme un problème de modèles de '
        'croissance et non de comptabilité. L’idée essentielle, qu’il attribue à Hélène '
        'Rey, est que les déséquilibres excessifs sont la conséquence de stratégies '
        'nationales de croissance elles-mêmes déséquilibrées. Il décline ces faiblesses : '
        'aux États-Unis, une épargne privée insuffisante au regard d’un investissement '
        'dynamique, notamment dans l’intelligence artificielle, et un déficit public de '
        'l’ordre d’au moins six pour cent du produit intérieur brut depuis la période du '
        'Covid ; dans l’Union européenne, une épargne disponible mais un investissement '
        'insuffisant, le rapport Draghi de septembre 2024 chiffrant l’effort supplémentaire '
        'nécessaire jusqu’à huit cents milliards d’euros par an ; en Chine, une épargne '
        'nationale de l’ordre de quarante-cinq pour cent du produit intérieur brut, une '
        'consommation intérieure contenue et un investissement très élevé dans certains '
        'secteurs. Le chapitre 8 de 2ᵉ année ajoute quatre éléments qui transforment ce '
        'constat en analyse. Le premier est un critère de jugement. Le FMI, dans son '
        'External Sector Report, distingue les déséquilibres compatibles avec les '
        'fondamentaux des déséquilibres excessifs : il estime une norme de solde courant à '
        'partir de la démographie, du niveau de développement, des caractéristiques de '
        'l’épargne et de l’investissement, et des politiques jugées souhaitables, puis '
        'compare à cette norme le solde observé corrigé des effets conjoncturels. L’écart '
        'ainsi obtenu, et non le solde lui-même, mesure le déséquilibre : la zone euro '
        'apparaît globalement conforme malgré un excédent, l’Allemagne, la Chine, '
        'Singapour, la Corée du Sud et le Japon plus forts que leurs fondamentaux ne le '
        'justifient, les États-Unis plus faibles que leur norme. La comparaison entre la '
        'zone euro et l’Allemagne montre en outre qu’un résultat agrégé peut masquer des '
        'écarts entre pays membres. Le deuxième élément est chronologique : après 2008, '
        'une partie des déséquilibres courants s’était réduite, mais la réouverture '
        's’amorce au milieu des années 2010, et depuis 2018 la somme des excédents augmente '
        'd’environ vingt-cinq pour cent et celle des déficits d’environ trente-cinq pour '
        'cent. Le troisième élément est le plus neuf : ce n’est pas l’ampleur des '
        'déséquilibres qui a changé, c’est leur mode de financement. Les flux privés de '
        'portefeuille et les intermédiaires financiers non bancaires y prennent une place '
        'croissante — environ quatre-vingts pour cent des entrées de capitaux de '
        'portefeuille dans les économies émergentes du périmètre considéré — et aux '
        'États-Unis les achats étrangers se portent aussi sur les actions, dont les prix '
        'réagissent fortement aux anticipations de bénéfices, les non-résidents détenant '
        'environ vingt pour cent des actions américaines. Or une détention plus sensible '
        'aux valorisations se retourne plus vite qu’une détention officielle d’obligations : '
        'la probabilité d’un ajustement brutal s’en trouve accrue. Le quatrième élément '
        'énumère les trois raisons qui rendent ces déséquilibres préoccupants. Ils '
        'reflètent des régimes de croissance déséquilibrés, dont le cours détaille les '
        'risques propres — correction des valorisations technologiques et hausse du coût de '
        'la dette aux États-Unis, croissance atone et décrochage technologique en Europe, '
        'surcapacités et pressions déflationnistes en Chine, où l’involution pousse les '
        'entreprises à produire davantage ou à baisser leurs prix pour défendre leurs parts '
        'de marché. Ils alimentent les tensions commerciales, les déficits et excédents '
        'persistants nourrissant les accusations de concurrence déloyale puis les droits de '
        'douane et le risque de fragmentation géoéconomique. Et leur correction peut passer '
        'par une crise financière, le cours alignant quatre précédents : l’Europe de la fin '
        'des années 1920, l’Amérique latine du début des années 1980, le couple '
        'États-Unis-Japon des années 1980-1990 avec les accords du Plaza et la bulle '
        'japonaise, et les États-Unis des années 2000 jusqu’aux subprimes. D’où la '
        'conclusion de politique économique : le rééquilibrage doit être graduel et '
        'coordonné, chaque zone ayant ses pistes propres — réduction progressive du déficit '
        'public aux États-Unis, relance de l’investissement innovant en Europe, '
        'renforcement de la protection sociale en Chine pour réduire l’épargne de '
        'précaution — car si les déficitaires compriment leur demande sans que les '
        'excédentaires soutiennent la leur, la demande mondiale recule ; et si les mesures '
        'sont annoncées dans l’urgence, les investisseurs peuvent anticiper une crise et la '
        'provoquer. La limite est institutionnelle : le G7 n’inclut pas la Chine, le G20 '
        'dépend de la coopération de ses membres, et les déséquilibres relèvent à la fois '
        'des mandats de l’OMC, du FMI et de la Banque mondiale.'
    ),
    fix={
        'args': {0: arg(
            'La notion déplace l’analyse des soldes vers les modèles de croissance, ce qui '
            'en fait un objet économique et non comptable.',
            'Le déplacement suppose la thèse d’Hélène Rey reprise par le cours : les '
            'déséquilibres reflètent les faiblesses structurelles des modèles nationaux.',
            'Qualifier un modèle de déséquilibré suppose une norme, et le chapitre 8 en '
            'fournit désormais une : le FMI estime une norme de solde courant à partir des '
            'fondamentaux — démographie, niveau de développement, caractéristiques de '
            'l’épargne et de l’investissement — puis la compare au solde observé corrigé '
            'des effets conjoncturels. Cette norme reste une estimation, qui intègre un '
            'jugement sur les politiques jugées souhaitables : elle rend le diagnostic '
            'argumentable, non indiscutable.'
        )},
    },
    add={
        'mec': [
            mec('La norme de solde courant : juger un déséquilibre, non le constater',
                'Un solde courant n’est pas excessif parce qu’il est grand. Le FMI estime '
                'une norme à partir des fondamentaux du pays — démographie, niveau de '
                'développement, caractéristiques de l’épargne et de l’investissement — et '
                'des politiques jugées souhaitables, puis corrige le solde observé des '
                'effets conjoncturels avant de le comparer à cette norme. C’est l’écart qui '
                'mesure le déséquilibre. Un excédent peut ainsi être conforme aux '
                'fondamentaux d’une économie vieillissante, et un déficit modeste être jugé '
                'excessif dans un pays qui devrait épargner davantage.'),
            mec('Le changement de financement : des flux plus rapides à se retourner',
                'La nouveauté tient moins à l’ampleur des déséquilibres qu’à la nature de '
                'ceux qui les financent. Les réserves officielles et les investisseurs de '
                'long terme détiennent des titres sûrs pour répondre à des engagements '
                'futurs ; les gestionnaires privés et les placements en actions réagissent '
                'aux valorisations et à l’appétit pour le risque. La montée des seconds, '
                'environ 80 % des entrées de portefeuille dans les économies émergentes du '
                'périmètre considéré, rend le financement plus sensible à un retournement '
                'de sentiment, donc l’ajustement potentiellement plus brutal.'),
            mec('La correction par la crise, quatre précédents',
                'Le cours montre que les déséquilibres se corrigent rarement par la '
                'négociation. Europe de la fin des années 1920 : capitaux américains vers '
                'l’Europe, resserrement de la Fed à partir de 1928, retour des capitaux, '
                'fragilisation de l’Allemagne et de l’Autriche. Amérique latine du début '
                'des années 1980 : recyclage des pétrodollars, puis choc Volcker et crise '
                'mexicaine de 1982. États-Unis et Japon des années 1980-1990 : relance de '
                'Reagan et rigueur de la Fed, dollar fort, accords du Plaza de 1985, '
                'appréciation du yen, baisse des taux japonais, bulle immobilière et '
                'boursière puis éclatement. États-Unis des années 2000 : entrées de '
                'capitaux soutenant des conditions de financement favorables, endettement '
                'privé, crise des subprimes. Chaque fois, l’ajustement est imposé par la '
                'finance et coûte davantage qu’une correction négociée.'),
        ],
        'faits': [
            fait('Depuis 2018, la somme des excédents courants augmente d’environ 25 % et '
                 'celle des déficits d’environ 35 %, selon Hélène Rey et ses coauteurs dans '
                 'The New Global Imbalances (CEPR, avril 2026) ; les États-Unis occupent '
                 'une place centrale parmi les économies déficitaires.',
                 'Les chiffres établissent la réouverture : la réduction observée après '
                 '2008 n’était pas un retournement structurel, et les positions extérieures '
                 'nettes divergent de nouveau entre créanciers et débiteurs nets.'),
            fait('Le FMI évalue les positions extérieures de 2025 : globalement conformes '
                 'pour la France et la zone euro, plus fortes que les fondamentaux ne le '
                 'justifient pour l’Allemagne, la Chine, Singapour, la Corée du Sud et le '
                 'Japon, plus faibles que leur norme pour les États-Unis, le Royaume-Uni et '
                 'le Canada.',
                 'La répartition montre que l’excès se juge par rapport à une norme propre '
                 'à chaque économie, et que le cas allemand est différent du cas de la zone '
                 'euro prise globalement : un agrégat peut masquer des écarts internes.'),
            fait('En Chine, l’involution décrit le mécanisme par lequel, faute de débouchés '
                 'suffisants, les entreprises augmentent leur production ou réduisent leurs '
                 'prix pour défendre leurs parts de marché : surcapacités, concurrence par '
                 'les prix, rentabilité en baisse, puis recherche de débouchés extérieurs.',
                 'Le terme nomme ce qui relie l’excédent courant chinois à la pression '
                 'déflationniste mondiale et aux tensions commerciales : l’excédent n’est '
                 'pas seulement le résultat d’une épargne élevée, il est aussi la '
                 'conséquence d’un problème de rentabilité intérieure.'),
        ],
        'diss': [
            diss('Sujet du type « Tous les déséquilibres extérieurs sont-ils préoccupants ? »',
                 'La réponse exige d’abord un critère, et le cours en fournit un : le FMI '
                 'distingue les déséquilibres compatibles avec les fondamentaux des '
                 'déséquilibres excessifs, en estimant une norme de solde courant à partir '
                 'de la démographie, du niveau de développement et des caractéristiques de '
                 'l’épargne et de l’investissement, puis en la comparant au solde observé '
                 'corrigé des effets conjoncturels. Un excédent peut donc être conforme à '
                 'ce qu’une économie vieillissante devrait dégager, et un déficit modéré '
                 'être jugé excessif. Il faut ensuite distinguer trois dimensions. '
                 'L’origine : un déficit qui finance un investissement productif, comme en '
                 'Corée du Sud, n’a pas la portée d’un déficit qui finance la consommation. '
                 'Le financement : des investissements directs se retirent moins vite que '
                 'des placements de portefeuille, et le cours montre que la part croissante '
                 'des intermédiaires financiers non bancaires rend précisément les '
                 'déséquilibres actuels plus dangereux. La devise et la maturité : un pays '
                 'endetté en monnaie nationale, comme les États-Unis, ne subit pas l’effet '
                 'de bilan qui frappe un emprunteur en dollars. On conclut par les trois '
                 'raisons qui rendent les déséquilibres actuels préoccupants : ils '
                 'reflètent des régimes de croissance déséquilibrés, ils alimentent les '
                 'tensions commerciales et le risque de fragmentation, et leur correction '
                 'passe souvent par une crise — quatre précédents le montrent, de l’Europe '
                 'de 1929 aux subprimes.',
                 'Le plan est bon parce qu’il substitue à une question binaire une grille à '
                 'trois entrées — origine, financement, soutenabilité — qui est exactement '
                 'celle que le cours propose pour analyser un solde courant, et qui permet '
                 'de comparer des situations très différentes sans les confondre.',
                 'Le contraste entre le déficit américain, financé en dollars par une base '
                 'mondiale d’investisseurs, et celui du Sri Lanka en 2022, dont les seuls '
                 'intérêts absorbent plus de 70 % des recettes publiques.'),
        ],
    },
    ch=['25'],
    voisins=['n20-solde-courant', 'n21-coordination-politiques'],
    apports=[
        ap('28', 'Le FMI distingue les déséquilibres compatibles avec les fondamentaux des déséquilibres excessifs',
           'La norme de solde courant du FMI',
           'Le chapitre fournit le critère qui manquait pour juger un déséquilibre. Le FMI '
           'estime une norme à partir des fondamentaux du pays et des politiques jugées '
           'souhaitables, corrige le solde observé des effets conjoncturels, et mesure '
           'l’écart entre les deux. C’est cet écart, et non le solde brut, qui qualifie '
           'un déséquilibre d’excessif.',
           'Permet de ne pas traiter tous les excédents et tous les déficits de la même '
           'manière. En dissertation, c’est l’outil qui justifie que la zone euro soit '
           'jugée conforme malgré son excédent, et l’Allemagne plus forte que sa norme.'),
        ap('28', 'Hélène Rey et al., The New Global Imbalances, CEPR, avril 2026',
           'La réouverture des déséquilibres depuis 2018',
           'Le chapitre date la chronologie en trois temps : réduction après 2008, '
           'réouverture progressive à partir du milieu des années 2010, puis depuis 2018 '
           'une hausse d’environ 25 % de la somme des excédents et de 35 % de celle des '
           'déficits. Il distingue aussi ce que mesurent les flux et les stocks.',
           'Chiffres à citer pour établir que le sujet est d’actualité et non historique. '
           'Ils permettent surtout de montrer que la réduction post-2008 était '
           'conjoncturelle, ce qui déplace la discussion vers les causes structurelles.'),
        ap('28', 'Les déséquilibres se creusent de nouveau et les flux changent de composition',
           'Le changement de composition du financement',
           'C’est l’apport le plus original du chapitre : la nouveauté des déséquilibres '
           'mondiaux tient à leur mode de financement. Le poids croissant des flux privés '
           'de portefeuille et des intermédiaires financiers non bancaires, environ 80 % '
           'des entrées de portefeuille dans les émergents du périmètre considéré, rend '
           'une partie des flux sensible aux valorisations et à l’appétit pour le risque.',
           'Donne une troisième partie à une dissertation qui risquerait de répéter le '
           'diagnostic de 2008 : ce n’est pas l’ampleur des déséquilibres qui a changé, '
           'c’est la vitesse à laquelle leur financement peut se retourner.'),
        ap('28', 'Trois raisons rendent ces déséquilibres préoccupants',
           'Les trois raisons de s’en inquiéter',
           'Le chapitre organise l’argumentation en trois temps : régimes de croissance '
           'déséquilibrés, avec les risques propres à chaque zone ; tensions commerciales '
           'et risque de fragmentation géoéconomique ; correction possible par une crise '
           'financière, documentée par quatre précédents historiques.',
           'C’est un plan de partie entière, avec ses exemples déjà appariés. Le quatrième '
           'tableau, qui aligne l’Europe de 1929, l’Amérique latine de 1982, le Japon des '
           'années 1980 et les subprimes, fournit à lui seul la matière d’une '
           'démonstration sur le coût d’un ajustement imposé par la finance.'),
    ],
)

# --------------------------------------------------------- n20-solde-courant
dossier(
    'n20-solde-courant',
    expl=(
        'Le cours construit le solde courant par addition : en additionnant biens, '
        'services, revenus primaires et revenus secondaires, on obtient le solde du compte '
        'courant. Les biens et services suivent la logique crédit-débit, l’exportation '
        'étant un flux entrant de paiement. Les revenus primaires correspondent aux revenus '
        'directement liés à la participation à la production, revenus du travail des '
        'frontaliers et des expatriés, revenus du capital sous forme de dividendes, '
        'intérêts et revenus d’investissements directs. Les revenus secondaires '
        'correspondent à des transferts sans contrepartie productive directe, aide publique '
        'au développement, contributions internationales, envois de fonds des migrants. Le '
        'solde courant se traduit immédiatement en besoin ou en capacité de financement '
        'vis-à-vis du reste du monde, et l’identité macroéconomique en donne la '
        'décomposition : CC = (S − I) + (T − G), le solde courant étant la somme du solde '
        'épargne-investissement privé et du solde budgétaire public. Le chapitre 8 de '
        '2ᵉ année exploite cette identité pour en tirer ce qu’une simple lecture du solde '
        'ne donne pas. Il montre d’abord qu’un déficit public peut parfaitement coexister '
        'avec un excédent courant, dès lors que la capacité de financement des agents '
        'privés dépasse le besoin de financement des administrations, et il en donne trois '
        'configurations : les besoins s’additionnent aux États-Unis, où l’investissement '
        'privé dépasse l’épargne privée et où le déficit public est important ; l’excédent '
        'privé couvre le déficit public et laisse un surplus à placer à l’étranger en '
        'Chine, en Allemagne ou au Danemark selon la période ; les deux soldes se '
        'compensent en grande partie en France, avec un déficit courant d’environ onze '
        'milliards d’euros, inférieur à un pour cent du produit intérieur brut. Il explique '
        'ensuite ce qui fait varier chacun des termes. Du côté de l’épargne, la démographie '
        'joue par la théorie du cycle de vie d’Albert Ando et Franco Modigliani, appliquée '
        'aux nations : une population comportant beaucoup d’actifs en phase d’accumulation '
        'dégage une épargne nationale élevée, une part croissante de retraités la réduit. '
        'Mais le cours borne aussitôt ce raisonnement, le Japon, l’Allemagne et la Corée du '
        'Sud restant excédentaires malgré le vieillissement — le cas coréen avec un excédent '
        'de l’ordre de six pour cent du produit intérieur brut — le système de retraite, '
        'l’épargne de précaution et le niveau d’investissement comptant aussi. Du côté du '
        'solde lui-même, le chapitre refuse l’équation entre excédent et bonne santé. La '
        'lecture favorable existe : exportations dynamiques, importations limitées parce que '
        'l’offre domestique répond à la demande, capacité de financement permettant '
        'd’acheter des actifs étrangers et d’améliorer le solde futur des revenus. Mais la '
        'lecture préoccupante existe aussi : un sous-investissement laisse l’épargne '
        'inemployée dans le pays et affaiblit la croissance potentielle, une consommation '
        'faible pousse à chercher des débouchés à l’étranger, des dépenses publiques '
        'contraintes limitent la demande — l’Allemagne illustrant le débat sur le frein à '
        'l’endettement — et un excédent reposant sur une rente révèle une dépendance aux '
        'prix mondiaux. Symétriquement, un déficit peut soutenir le développement s’il '
        'finance des investissements productifs, le cours citant la Corée du Sud dont '
        'l’épargne extérieure a financé une partie du décollage. Le chapitre fournit enfin '
        'la grille de lecture à retenir, en trois questions : d’où vient le solde, entre '
        'échanges de biens et services, revenus du capital et écart entre épargne et '
        'investissement ? que financent les capitaux, entre investissement productif, '
        'consommation, déficit public et placement financier ? et la situation est-elle '
        'soutenable, compte tenu de la devise et de la maturité de la dette, de la '
        'stabilité des créanciers et des revenus futurs attendus ? Ces trois questions '
        'déplacent le jugement du signe du solde vers sa composition, et c’est ainsi que le '
        'cours veut qu’on analyse un déséquilibre extérieur.'
    ),
    add={
        'mec': [
            mec('Les trois configurations de soldes sectoriels',
                'L’identité CC = (S − I) + (T − G) autorise trois combinaisons que le cours '
                'illustre par des pays. Les deux besoins s’additionnent lorsque '
                'l’investissement privé dépasse l’épargne privée et que le déficit public '
                'est important, cas des États-Unis. L’excédent privé dépasse le déficit '
                'public, couvre celui-ci et laisse un surplus à placer à l’étranger, cas de '
                'la Chine, de l’Allemagne ou du Danemark selon la période. Les deux soldes '
                'se compensent en grande partie, cas de la France. La leçon est qu’un '
                'déficit public n’implique pas un déficit courant : tout dépend du '
                'comportement du secteur privé.'),
            mec('La démographie comme déterminant de l’épargne nationale, et sa limite',
                'La théorie du cycle de vie d’Ando et Modigliani, transposée aux nations, '
                'prédit qu’une population comportant beaucoup d’actifs en phase '
                'd’accumulation dégage une épargne élevée, placée à l’étranger si elle '
                'dépasse l’investissement, et qu’une part croissante de retraités puisant '
                'dans leur patrimoine la réduit. Le cours en borne immédiatement la portée : '
                'le Japon, l’Allemagne et la Corée du Sud restent excédentaires malgré le '
                'vieillissement, parce que le système de retraite, l’épargne de précaution '
                'et le niveau d’investissement pèsent également. La démographie oriente '
                'donc l’épargne sans la déterminer.'),
            mec('Lire un excédent dans les deux sens',
                'Un excédent courant admet deux interprétations opposées, et c’est ce qui '
                'en fait un objet de dissertation. Lecture favorable : exportations '
                'dynamiques grâce à la compétitivité-prix ou hors prix, offre domestique '
                'qui répond à la demande, capacité de financement qui achète des actifs '
                'étrangers et améliore le solde futur des revenus. Lecture préoccupante : '
                'sous-investissement qui laisse l’épargne inemployée et affaiblit la '
                'croissance potentielle, consommation insuffisante qui pousse à chercher '
                'des débouchés extérieurs, dépenses publiques contraintes, ou excédent de '
                'rente dépendant des prix mondiaux. Le signe du solde ne tranche pas : '
                'seule son origine le fait.'),
        ],
        'aut': [
            aut('Franco Modigliani',
                'L’épargne d’une nation dépend de la structure par âge de sa population, '
                'selon la logique du cycle de vie.',
                'Le chapitre 8 applique aux nations la théorie du cycle de vie que '
                'Modigliani a formulée avec Albert Ando : faibles revenus et faible épargne '
                'dans la jeunesse, accumulation pendant la vie active, utilisation du '
                'patrimoine à la retraite. Une population riche en actifs en phase '
                'd’accumulation dégage donc une épargne nationale élevée, placée à '
                'l’étranger si elle excède l’investissement. Le cours précise la limite du '
                'raisonnement : le Japon, l’Allemagne et la Corée du Sud restent '
                'excédentaires malgré le vieillissement, le système de retraite et '
                'l’épargne de précaution jouant aussi.'),
        ],
        'faits': [
            fait('Le chapitre 8 donne trois configurations de soldes sectoriels : besoins '
                 'additionnés aux États-Unis, excédent privé supérieur au déficit public en '
                 'Chine, en Allemagne ou au Danemark, et soldes se compensant en France, '
                 'avec un déficit courant d’environ 11 milliards d’euros, inférieur à 1 % '
                 'du PIB.',
                 'Les trois cas montrent qu’un déficit public n’entraîne pas '
                 'mécaniquement un déficit courant : c’est la réfutation la plus directe '
                 'de l’assimilation entre déficits jumeaux et loi générale.'),
            fait('Le cours retient trois questions pour analyser un solde courant : d’où '
                 'vient le solde, que financent les capitaux, et la situation est-elle '
                 'soutenable compte tenu de la devise et de la maturité de la dette, de la '
                 'stabilité des créanciers et des revenus futurs attendus.',
                 'La grille remplace le jugement par le signe. Elle fournit un plan '
                 'directement utilisable : origine, emploi, soutenabilité — trois parties '
                 'pour n’importe quel sujet sur les déséquilibres extérieurs.'),
        ],
    },
    ch=['25'],
    voisins=['n20-epargne-investissement-ouverte', 'n20-desequilibres-mondiaux'],
    apports=[
        ap('28', 'Le solde courant résulte des positions de financement du secteur privé et du secteur public',
           'Les soldes sectoriels, et le démenti des déficits jumeaux',
           'Le chapitre exploite l’identité CC = (S − I) + (T − G) pour montrer qu’un '
           'déficit public peut coexister avec un excédent courant si la capacité de '
           'financement privée dépasse le besoin public, et donne trois configurations '
           'nationales. Il précise aussi qu’il faut ajouter au solde des échanges de biens '
           'et services les revenus primaires et secondaires nets pour obtenir le compte '
           'courant complet.',
           'Démonte l’usage mécanique des déficits jumeaux. En dissertation, permet de '
           'comparer États-Unis, Allemagne et France à partir de la même identité, ce qui '
           'donne une démonstration plutôt qu’une juxtaposition de cas.'),
        ap('28', 'La démographie influence l’épargne nationale',
           'Le cycle de vie appliqué aux nations',
           'Le chapitre transpose la théorie d’Ando et Modigliani à l’échelle nationale : '
           'la structure par âge oriente l’épargne, donc la capacité à placer à l’étranger. '
           'Il en donne aussitôt la limite, le Japon, l’Allemagne et la Corée du Sud '
           'restant excédentaires malgré le vieillissement, le cas coréen présentant un '
           'excédent de l’ordre de 6 % du PIB.',
           'Fournit un déterminant structurel du solde courant, distinct de la '
           'compétitivité. C’est l’argument qui permet de dire qu’un excédent allemand ou '
           'japonais n’est pas seulement commercial, et d’introduire la notion de norme de '
           'solde courant.'),
        ap('28', 'Un excédent courant peut être favorable ou révéler un déséquilibre interne',
           'Les deux lectures d’un excédent',
           'Le chapitre met en vis-à-vis une lecture favorable — exportations dynamiques, '
           'offre domestique suffisante, accumulation d’actifs étrangers — et une lecture '
           'préoccupante — sous-investissement, consommation faible, dépenses publiques '
           'contraintes, excédent de rente. Il cite le débat allemand sur le frein à '
           'l’endettement.',
           'C’est le cœur d’un sujet sur les excédents : il interdit de conclure à la bonne '
           'santé d’un pays excédentaire, et donne les indices à chercher — taux '
           'd’investissement, part de la consommation, orientation budgétaire.'),
        ap('28', 'Idée — Dissertation sur les déséquilibres extérieurs',
           'La grille en trois questions',
           'Le chapitre condense sa méthode : le diagnostic d’un déséquilibre extérieur '
           'dépend de son origine, de l’usage des capitaux et des conditions de '
           'financement. Un déficit peut soutenir le développement s’il finance des '
           'investissements productifs ; un excédent peut révéler une insuffisance de la '
           'demande et de l’investissement domestiques.',
           'Les trois questions constituent un plan complet, que le chapitre présente '
           'lui-même comme une méthode de dissertation. Le reprendre évite le plan '
           'bénéfices-coûts, qui ne permet pas de comparer des pays dont les déséquilibres '
           'ont des origines différentes.'),
    ],
)
