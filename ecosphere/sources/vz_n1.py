# -*- coding: utf-8 -*-
"""Pourquoi certains déséquilibres extérieurs inquiètent et d'autres non.

Sources : 2ᵉ année, chapitre 1 (VI. la balance des paiements, VII. un déficit
extérieur est-il toujours un problème ?, VIII. les déséquilibres mondiaux),
chapitre 8 (persistance des déséquilibres, crises de change et de dette),
chapitre 7 (privilège exorbitant), chapitre 6 (dépréciation, courbe en J),
chapitre 5 (contrainte extérieure).
"""

from vz_base import nd, ln, v

N = [
    nd('question', 'Un déficit extérieur est-il dangereux ?', 'coeur',
       'Le signe du solde ne suffit jamais à conclure : tout dépend de son origine, '
       'de la manière dont il est financé et du stock qu’il finit par constituer.',
       grp=1,
       defi='Un déficit courant signifie qu’une économie dépense vis-à-vis du reste du monde '
            'davantage qu’elle n’en reçoit : elle est en besoin de financement et doit attirer '
            'l’épargne des non-résidents. Le cours écarte explicitement les deux lectures '
            'automatiques : penser qu’un déficit extérieur est toujours une catastrophe, et '
            'penser qu’un excédent est toujours une bonne nouvelle. Le diagnostic dépend de la '
            'durée, de l’ampleur, de la cause, du mode de financement et de la capacité du pays '
            'à continuer d’attirer des capitaux.',
       mec=[('Poser la question dans le bon ordre',
             'On part du solde observé, on remonte à son origine — compétitivité, dépense '
             'publique, investissement, choc temporaire —, puis on examine qui le finance et '
             'avec quels instruments, et seulement ensuite on juge sa soutenabilité.'),
            ('Un solde comptablement toujours équilibré',
             'La balance des paiements est équilibrée par construction, puisque chaque opération '
             'est enregistrée deux fois : les déséquilibres n’apparaissent donc jamais au total, '
             'mais dans l’écart entre le compte courant et le compte financier.'),
            ('Le déficit d’un pays est l’excédent d’un autre',
             'À l’échelle mondiale, les excédents courants ont pour contrepartie les déficits '
             'courants : un ajustement unilatéral déplace le problème au lieu de le résoudre, '
             'ce qui fait des déséquilibres une question collective.')],
       faits=[{'f': 'États-Unis : un déficit courant d’environ 4 % du PIB en 2025, contre '
                    'environ 2 % en 2019.',
               'p': 'Le déficit le plus commenté du système n’est pas un accident conjoncturel : '
                    'il est ancien, quasi continu depuis les années 1970, et se creuse à nouveau.'},
              {'f': 'France : un déficit courant limité, malgré un déficit de biens de 58 Md€ '
                    'en 2025.',
               'p': 'Les excédents de services et de revenus primaires compensent une grande '
                    'partie du déficit commercial : le solde des biens seul donnerait un '
                    'diagnostic trop sombre.'}],
       termes=['balance des paiements', 'deficit courant', 'solde courant',
               'besoin de financement'],
       dos=['n20-balance-paiements', 'n20-solde-courant', 'n20-desequilibres-mondiaux']),

    nd('identite', 'L’identité qui oblige à chercher la cause', 'pilier',
       'X − M = (S − I) + (T − G) : le solde extérieur est la somme de la capacité de '
       'financement privée et du solde public. Un déficit vient donc toujours de l’intérieur.',
       grp=2,
       defi='L’équilibre emplois-ressources en économie ouverte conduit à l’identité '
            'X − M = (S − I) + (T − G). Le solde extérieur n’est pas une donnée indépendante : '
            'il reflète l’écart entre l’épargne et l’investissement privés d’une part, entre les '
            'recettes et les dépenses publiques d’autre part. En version simplifiée sur le solde '
            'courant, on écrit aussi CC = S − I, où S désigne l’épargne nationale. Toute '
            'explication d’un déficit par les seules pratiques des partenaires commerciaux fait '
            'donc l’impasse sur sa cause macroéconomique.',
       mec=[('De l’équilibre emplois-ressources à l’identité',
             'Y + M = C + I + G + X du côté des ressources, Y = C + S + T du côté du revenu : en '
             'égalisant les deux écritures et en simplifiant la consommation, on obtient '
             'X − M = (S − I) + (T − G), qui vaut comptablement et non comme hypothèse.'),
            ('Lire les trois configurations possibles',
             'Déficit privé et déficit public s’additionnent, comme aux États-Unis ; un excédent '
             'privé supérieur au déficit public laisse un excédent à placer à l’étranger, comme '
             'en Chine ou en Allemagne ; ou les deux soldes se compensent, comme en France.'),
            ('Ce que l’identité ne dit pas',
             'Elle établit une égalité comptable, pas un sens de causalité : elle indique où '
             'chercher — l’épargne, l’investissement, le budget — sans désigner à elle seule '
             'lequel des trois a bougé en premier.')],
       args=[{'a': 'L’identité discipline le raisonnement : elle interdit d’attribuer un déficit '
                   'courant aux seules subventions ou aux normes des partenaires, puisqu’une '
                   'dégradation du solde extérieur suppose nécessairement un mouvement de '
                   'l’épargne, de l’investissement ou du solde budgétaire national.',
              'lim': 'Elle reste une comptabilité : deux pays ayant la même identité peuvent '
                     'présenter des situations radicalement différentes selon ce que leur '
                     'investissement finance réellement.'}],
       faits=[{'f': 'Le déficit public américain est de l’ordre de 6 % du PIB dans les '
                    'années 2020.',
               'p': 'Un T − G fortement négatif explique une part importante du déficit '
                    'extérieur : le FMI préconise d’ailleurs un assainissement budgétaire pour '
                    'le réduire.'}],
       termes=['epargne', 'investissement', 'solde budgetaire',
               'capacite de financement'],
       dos=['n20-epargne-investissement-ouverte', 'n20-capacite-besoin-financement']),

    nd('financement', 'Le haut et le bas se répondent', 'pilier',
       'Un déficit courant appelle des entrées nettes de capitaux ; un excédent permet d’en '
       'placer à l’étranger. La mobilité des capitaux rend donc les déséquilibres durables.',
       grp=2,
       defi='Le compte courant et le compte financier sont les deux faces d’une même opération : '
            'un pays en déficit courant est en besoin de financement et attire des capitaux '
            'étrangers ; un pays en excédent dégage une capacité de financement qu’il place en '
            'achetant des actifs étrangers, en prêtant au reste du monde ou en réalisant des IDE '
            'sortants. Sans mobilité internationale des capitaux, chaque pays devrait financer '
            'son investissement par sa seule épargne domestique : les déséquilibres extérieurs '
            'seraient alors beaucoup plus difficiles à maintenir.',
       mec=[('La chaîne complète du déficit',
             'Déficit courant, puis besoin de financement, puis entrées nettes de capitaux, puis '
             'acquisition d’actifs domestiques par les non-résidents : les engagements envers le '
             'reste du monde s’accumulent à chaque exercice.'),
            ('La globalisation financière comme condition',
             'À partir des années 1980-1990, la libéralisation des mouvements de capitaux permet '
             'de transférer l’épargne des pays en capacité de financement vers ceux en besoin de '
             'financement : elle rend possible la persistance des déséquilibres.'),
            ('Les réserves comme dernier amortisseur',
             'Quand les capitaux privés cessent d’entrer, la banque centrale peut financer un '
             'temps le déficit en puisant dans ses réserves de change ; mais ces réserves sont '
             'limitées, et leur épuisement conduit à la cessation de paiement.')],
       faits=[{'f': 'Les excédents chinois des années 2000 servent notamment à acheter des '
                    'titres de dette américaine.',
               'p': 'La contrepartie financière des déséquilibres est visible : l’épargne '
                    'excédentaire d’un pays finance directement le déficit d’un autre.'},
              {'f': 'Fonds souverains : environ 179 fonds et plus de 16 000 milliards de dollars '
                    'd’actifs.',
               'p': 'Les excédents durables se transforment en patrimoine extérieur géré par des '
                    'États, ce qui donne aux pays excédentaires un pouvoir financier et '
                    'stratégique.'}],
       termes=['compte financier', 'mouvements de capitaux', 'reserves de change',
               'globalisation financiere'],
       dos=['n20-capacite-besoin-financement', 'n17-mobilite-capital']),

    nd('competitivite', 'Un déficit qui révèle une faiblesse', 'pilier',
       'Compétitivité insuffisante, désindustrialisation, dépendance énergétique : trois '
       'origines qui signalent un problème structurel, et non un accident de conjoncture.',
       grp=3,
       defi='Un déficit commercial peut d’abord traduire une incapacité à vendre : '
            'compétitivité-prix dégradée lorsque les coûts sont trop élevés au regard de la '
            'gamme, ou compétitivité hors prix insuffisante en qualité, innovation et '
            'différenciation. Il peut aussi venir du côté des importations : une économie '
            'désindustrialisée produit moins de biens qu’elle n’en consomme, et une économie '
            'dépendante de l’énergie importée voit sa facture gonfler dès que les prix mondiaux '
            'montent. Dans ces trois cas, le déséquilibre extérieur est le symptôme d’un '
            'problème d’offre domestique.',
       mec=[('Le décalage français entre coûts et gamme',
             'Les coûts français sont proches de ceux des économies haut de gamme alors que la '
             'spécialisation reste plus souvent moyenne gamme : les produits sont donc exposés à '
             'la concurrence par les prix sans bénéficier de la protection de la qualité.'),
            ('La délocalisation qui se retourne en importations',
             'Une firme qui déplace une étape de production à l’étranger réduit l’offre produite '
             'sur le territoire, puis réimporte le bien pour satisfaire la demande intérieure : '
             'le solde commercial se dégrade deux fois.'),
            ('La dépendance énergétique',
             'Lorsque l’énergie est très majoritairement importée, une hausse des prix mondiaux '
             'alourdit la facture à volumes inchangés, et le déficit révèle alors une dépendance '
             'stratégique autant qu’un problème de compétitivité.')],
       faits=[{'f': 'L’élasticité-prix des exportations françaises est de l’ordre de 0,8, plus '
                    'élevée que l’allemande.',
               'p': 'Plus l’élasticité est forte, plus les volumes exportés reculent quand les '
                    'prix montent : c’est la mesure du défaut de compétitivité hors prix.'},
              {'f': 'Avant 2022, environ 40 % des besoins gaziers européens étaient couverts par '
                    'du gaz russe.',
               'p': 'Un déficit d’origine énergétique peut devenir un problème de sécurité : la '
                    'dépendance commerciale se double d’une dépendance géopolitique.'}],
       termes=['competitivite prix', 'competitivite hors prix', 'desindustrialisation',
               'dependance energetique'],
       dos=['n19-competitivite-prix', 'n19-competitivite-hors-prix',
            'n19-desindustrialisation']),

    nd('jumeaux', 'Les déficits jumeaux', 'detail',
       'Déficit public et déficit courant coexistent lorsque la demande intérieure soutenue par '
       'le budget se porte en partie sur les importations.',
       grp=3,
       defi='L’hypothèse des déficits jumeaux désigne la coexistence d’un déficit budgétaire et '
            'd’un déficit courant, reliés par la demande intérieure : la relance augmente le '
            'revenu disponible et la consommation, dont une partie se porte sur des produits '
            'étrangers, de sorte que les importations progressent et que le solde extérieur se '
            'dégrade. Le lien n’est pas mécanique — un excédent privé suffisant peut absorber le '
            'déficit public —, mais il explique les grands épisodes américains.',
       mec=[('La chaîne budgétaire',
             'Hausse des dépenses publiques ou baisse des impôts, puis revenu disponible en '
             'hausse, puis consommation en hausse, puis importations en hausse : le solde '
             'extérieur se détériore sans qu’aucune décision commerciale n’ait été prise.'),
            ('Trois épisodes américains',
             'Sous Reagan, baisses d’impôts et dépenses militaires portent le déficit public à '
             '5 % du PIB en 1985 ; sous George W. Bush, baisses d’impôts et guerre en Irak ; '
             'depuis 2017, de nouvelles baisses d’impôts accompagnées d’un déficit élevé.'),
            ('Pourquoi le lien n’est pas automatique',
             'La France présente un déficit public important et un déficit courant limité, parce '
             'que la capacité de financement des agents privés compense en grande partie le '
             'besoin de financement des administrations.')],
       faits=[{'f': 'Déficit public américain d’environ 6 % du PIB depuis 2022, déficit courant '
                    'd’environ 4 % du PIB.',
               'p': 'Les deux soldes se dégradent ensemble : c’est le troisième grand épisode de '
                    'déficits jumeaux depuis les années 1980.'}],
       termes=['deficits jumeaux', 'deficit public', 'demande interieure',
               'importations'],
       dos=['n15-deficit-public', 'n20-solde-courant']),

    nd('rattrapage', 'Un déficit qui finance l’investissement', 'pilier',
       'Si l’investissement dépasse l’épargne disponible, le recours à l’épargne étrangère peut '
       'financer un décollage : le déficit est alors la trace d’un effort productif.',
       grp=3,
       defi='Lorsque le budget est équilibré, un déficit extérieur signifie que I dépasse S : le '
            'pays investit davantage qu’il n’épargne et recourt à l’épargne du reste du monde. '
            'Cette configuration est fréquente au début du développement, où la faiblesse des '
            'revenus limite l’épargne disponible. La mobilité internationale des capitaux permet '
            'alors de desserrer cette contrainte : elle finance des infrastructures, des usines, '
            'de l’éducation, donc des revenus futurs. Le déficit est ici un moyen, à condition '
            'que l’investissement soit viable et le financement stable.',
       mec=[('Le cercle vicieux que le financement extérieur peut briser',
             'Faibles revenus, donc faible épargne, donc faible investissement, donc faible '
             'productivité : l’épargne étrangère permet de rompre cet enchaînement en finançant '
             'un investissement que l’épargne domestique ne pouvait pas porter.'),
            ('Le recyclage des pétrodollars',
             'Dans les années 1970, les excédents des pays exportateurs de pétrole sont déposés '
             'dans les banques occidentales, qui les prêtent aux économies en développement : '
             'l’épargne mondiale finance alors directement leur investissement.'),
            ('La condition de viabilité',
             'La soutenabilité dépend des revenus futurs que l’investissement dégage et des '
             'conditions d’emprunt, en particulier de la maturité et de la devise de la dette : '
             'un financement court en devises peut rendre insoutenable un projet rentable.')],
       aut=[{'n': 'Ragnar Nurkse',
             'i': 'Un pays est pauvre parce qu’il est pauvre : la faiblesse des revenus réduit '
                  'l’épargne, donc l’investissement, donc la productivité et les revenus futurs.'},
            {'n': 'Walt Whitman Rostow',
             'i': 'Le décollage suppose un taux d’investissement élevé, de l’ordre de 15 % du '
                  'PIB : lorsque l’épargne nationale est insuffisante, le financement extérieur '
                  'devient la condition du take-off.'}],
       faits=[{'f': 'La Corée du Sud a financé une partie de son développement par l’épargne '
                    'extérieure.',
               'p': 'Le même instrument — le déficit courant — peut accompagner un rattrapage '
                    'réussi ou précéder une crise : c’est l’usage des fonds qui sépare les deux '
                    'trajectoires.'}],
       termes=['epargne etrangere', 'cercle vicieux de la pauvrete', 'take off',
               'financement du developpement'],
       dos=['n3-cercle-vicieux', 'n20-epargne-investissement-ouverte']),

    nd('nature', 'Ce qui change tout : la nature du financement', 'pilier',
       'IDE longs, placements de portefeuille volatils, dette en devises : à déficit identique, '
       'la vulnérabilité dépend de qui prête, pour combien de temps et dans quelle monnaie.',
       grp=4,
       defi='Le même déficit peut être financé de manières très différentes, et c’est cette '
            'structure qui décide de sa dangerosité. Un investissement direct étranger engage un '
            'contrôle durable et se retire difficilement ; un investissement de portefeuille est '
            'un placement qui peut être vendu rapidement ; un prêt bancaire ou une obligation '
            'souveraine crée une échéance à refinancer. S’y ajoutent deux questions distinctes : '
            'la résidence du créancier, qui conditionne la stabilité du financement, et la devise '
            'de la dette, qui détermine si une dépréciation alourdit ou non le remboursement.',
       mec=[('IDE contre portefeuille',
             'Un IDE suppose une influence durable sur une entreprise, conventionnellement à '
             'partir de 10 % du capital ; un investissement de portefeuille vise le rendement et '
             'la diversification, et se retire donc beaucoup plus vite en cas de doute.'),
            ('Résidence du créancier',
             'Un financement par des résidents est généralement plus stable ; les non-résidents '
             'privés donnent accès à des montants plus élevés mais apportent une stabilité qui '
             'dépend de leur horizon, selon qu’il s’agit d’un fonds de pension ou d’un hedge '
             'fund.'),
            ('La devise, question séparée',
             'Un État peut emprunter à des non-résidents dans sa propre monnaie — la dette '
             'grecque détenue à l’étranger était libellée en euros — mais emprunter en devise '
             'étrangère expose le débiteur à un alourdissement mécanique en cas de dépréciation.')],
       args=[{'a': 'Distinguer la nature des flux est ce qui permet de comparer deux déficits de '
                   'même ampleur : un déficit financé par des IDE et par de la dette longue en '
                   'monnaie nationale n’expose pas aux mêmes retournements qu’un déficit financé '
                   'par des placements courts libellés en dollars.',
              'lim': 'La frontière entre les catégories est poreuse : les IDE eux-mêmes peuvent '
                     'comporter des prêts intragroupe mobiles, et un flux long peut être couvert '
                     'par des opérations de court terme.'}],
       faits=[{'f': 'Les nouveaux déséquilibres sont davantage financés par des institutions '
                    'financières non bancaires.',
               'p': 'Fonds d’investissement, fonds de gestion et hedge funds recherchent un '
                    'rendement élevé : la géographie des déséquilibres change moins que la '
                    'nature des créanciers.'}],
       termes=['investissement de portefeuille', 'investissement direct',
               'dette en devises', 'non residents'],
       dos=['n18-ide', 'n12-marches-financiers']),

    nd('pen', 'Du flux au stock : la position extérieure nette', 'pilier',
       'La PEN est la trace patrimoniale des déséquilibres passés : avoirs détenus à l’étranger '
       'moins engagements envers le reste du monde.',
       grp=4,
       defi='La balance des paiements mesure des flux sur une période ; la position extérieure '
            'nette mesure un stock à une date donnée, en comparant les actifs détenus à '
            'l’étranger par les résidents aux actifs domestiques détenus par les non-résidents. '
            'Des déficits courants répétés tendent à la dégrader, puisqu’ils accroissent les '
            'engagements ; des excédents répétés l’améliorent. Mais la PEN varie aussi sans aucun '
            'flux nouveau, par effet de valorisation : les cours boursiers, le prix des '
            'obligations et les taux de change modifient la valeur des avoirs et des engagements '
            'déjà détenus.',
       mec=[('L’accumulation des engagements',
             'Déficits courants répétés, puis entrées nettes de capitaux, puis hausse des '
             'engagements extérieurs : la position se dégrade progressivement, même si les '
             'résidents continuent d’investir massivement à l’étranger.'),
            ('L’effet de valorisation',
             'Une action américaine détenue par un résident français qui passe de 100 à 150 '
             'augmente l’avoir extérieur de 50 sans qu’aucun achat n’ait eu lieu : la PEN n’est '
             'donc pas la simple somme des soldes courants passés.'),
            ('Le cas américain',
             'À l’actif, les États-Unis détiennent surtout des IDE et des actions, plus '
             'rémunérateurs ; au passif, surtout des titres de dette, moins rémunérateurs : '
             'Gourinchas et Rey montrent que cet écart produit des effets de valorisation '
             'favorables.')],
       aut=[{'n': 'Pierre-Olivier Gourinchas',
             'i': 'La structure asymétrique du bilan extérieur américain permet au pays '
                  'd’enregistrer des déficits courants sans dégradation équivalente de sa '
                  'position extérieure nette.'}],
       faits=[{'f': 'France : position extérieure nette d’environ −30 % du PIB en 2025 ; seuil '
                    'européen d’alerte à −35 %.',
               'p': 'La procédure européenne de surveillance utilise ce repère comme signal, sans '
                    'en faire un seuil automatique d’insoutenabilité.'},
              {'f': 'États-Unis : position extérieure nette de l’ordre de −90 % du PIB.',
               'p': 'Une position très négative peut être soutenue durablement si la demande '
                    'mondiale pour les actifs du pays reste exceptionnellement forte.'}],
       termes=['position exterieure nette', 'avoirs', 'engagements',
               'effet de valorisation'],
       dos=['n20-position-exterieure-nette']),

    nd('suddenstop', 'Le retournement : le sudden stop', 'limite',
       'Un arrêt brutal des entrées de capitaux transforme un déficit financé en crise de '
       'financement, d’autant plus vite que les réserves sont faibles.',
       grp=4,
       defi='Un sudden stop désigne l’arrêt brutal des entrées de capitaux étrangers, '
            'éventuellement accompagné de sorties massives. Il peut venir d’une crise politique, '
            'd’une perte de confiance, d’une réévaluation du risque ou simplement d’un meilleur '
            'rendement ailleurs : la décision ne se prend pas nécessairement dans le pays '
            'concerné. La vulnérabilité ne se mesure donc pas au seul montant du déficit, mais à '
            'la dépendance envers des financements que le pays ne contrôle pas.',
       mec=[('Le choc Volcker et la crise de la dette',
             'À partir de 1979, la Fed relève fortement ses taux pour casser l’inflation : les '
             'placements américains deviennent plus attractifs, les capitaux quittent les '
             'économies émergentes, et les pays qui dépendaient de ces entrées subissent un '
             'arrêt brutal.'),
            ('Du sudden stop à la cessation de paiement',
             'Au Mexique en 1982, les sorties de capitaux et la persistance du déficit '
             'conduisent d’abord à puiser dans les réserves de change ; une fois celles-ci '
             'insuffisantes, le pays ne peut plus payer et doit négocier une restructuration.'),
            ('Une vulnérabilité qui s’accumule avant de se révéler',
             'La fragilité se construit pendant l’expansion — montée du levier, du crédit et de '
             'l’endettement extérieur — tandis que le déclencheur, lui, peut être politique, '
             'monétaire ou purement extérieur.')],
       aut=[{'n': 'Carmen Reinhart',
             'i': 'L’idée que « cette fois, c’est différent » conduit à sous-estimer des '
                  'fragilités déjà observées : la montée du levier et de l’endettement extérieur '
                  'signale la vulnérabilité, même si la date du retournement reste incertaine.'}],
       faits=[{'f': 'Environ neuf pays en défaut entre début 2020 et début 2023, contre environ '
                    'treize entre 2000 et 2019.',
               'p': 'Le cumul du choc sanitaire, du resserrement monétaire américain et d’un '
                    'dollar fort a rendu le refinancement beaucoup plus difficile.'}],
       termes=['sudden stop', 'sorties de capitaux', 'reserves de change',
               'crise de la dette'],
       dos=['n20-crise-change', 'n13-contagion-financiere']),

    nd('bilan', 'L’effet de bilan et le cercle vicieux de la monnaie faible', 'limite',
       'Quand la dette est en devises, la dépréciation alourdit mécaniquement son poids, et '
       'l’inflation importée peut entretenir la défiance au lieu de rétablir le solde.',
       grp=4,
       defi='Une dépréciation a deux effets opposés. Elle renchérit les importations, ce qui '
            'alourdit la facture énergétique et peut nourrir une inflation importée ; elle rend '
            'aussi les exportations moins chères, ce qui peut améliorer le solde si les volumes '
            'réagissent — c’est la logique de la courbe en J. Mais lorsque les dettes sont '
            'libellées en devises et les revenus en monnaie nationale, la baisse de la monnaie '
            'augmente mécaniquement le poids du remboursement : l’effet de bilan transforme alors '
            'la correction attendue en aggravation.',
       mec=[('Le cercle vicieux des monnaies faibles',
             'Déficit extérieur, puis pression à la dépréciation, puis importations plus chères, '
             'puis déficit encore creusé : la spirale s’entretient tant que les volumes exportés '
             'ne réagissent pas suffisamment.'),
            ('De l’inflation importée à la spirale interne',
             'Des importations plus chères élèvent les coûts de production, donc les prix '
             'domestiques ; dans les cas extrêmes, le mécanisme débouche sur une inflation très '
             'élevée, comme l’illustrent l’Argentine, le Liban ou la Turquie.'),
            ('Pourquoi la courbe en J n’est pas garantie',
             'La facture des importations augmente immédiatement, tandis que les volumes exportés '
             'mettent du temps à s’ajuster : le solde se dégrade d’abord et ne s’améliore ensuite '
             'que si l’appareil productif peut répondre à la demande supplémentaire.')],
       opp=[{'t': 'Une dépréciation rétablit toujours le solde extérieur en restaurant la '
                  'compétitivité-prix des exportateurs.',
             'qui': 'Lecture par l’ajustement automatique du change',
             'rep': 'L’effet dépend de la réaction des volumes exportés et importés, de la '
                    'compétitivité hors prix et des capacités de production disponibles ; et il '
                    'peut être annulé par l’alourdissement des dettes en devises.'}],
       faits=[{'f': 'Mexique 1994-1995 : inflation proche de 50 % en rythme annuel, PIB réel en '
                    'baisse d’environ 6,2 % en 1995.',
               'p': 'La chute du peso n’a pas d’abord relancé l’activité : elle a renchéri les '
                    'importations et comprimé l’investissement.'}],
       termes=['inflation importee', 'depreciation', 'courbe en j',
               'dette en devises'],
       dos=['n14-inflation-importee', 'n20-courbe-en-j',
            'n20-appreciation-depreciation']),

    nd('excedent', 'Un excédent n’est pas une bonne nouvelle en soi', 'debat',
       'Un excédent peut traduire une forte compétitivité, mais aussi une épargne excessive et '
       'un investissement domestique insuffisant.',
       grp=5,
       defi='Un excédent courant signifie que l’épargne dépasse l’investissement. La lecture '
            'favorable y voit des exportations dynamiques et une capacité à accumuler des actifs '
            'étrangers qui rapporteront des revenus futurs. La lecture préoccupante y voit une '
            'demande intérieure insuffisante, une épargne peu employée sur le territoire et, '
            'souvent, des règles budgétaires qui limitent l’investissement public. Dans ce second '
            'cas, l’excédent affaiblit la croissance potentielle du pays et oblige ses '
            'partenaires à porter le déficit correspondant.',
       mec=[('Le cas allemand',
             'Épargne élevée — vieillissement, prudence des ménages, réformes de la protection '
             'sociale — et investissement public longtemps faible dans une tradition '
             'ordolibérale : l’excédent révèle un sous-investissement autant qu’une '
             'compétitivité.'),
            ('Le cas chinois',
             'Taux d’épargne des ménages dépassant 40 % du revenu disponible, investissement '
             'massif, surcapacités productives : la demande intérieure n’absorbe pas la '
             'production, qui doit donc être exportée.'),
            ('Le cas européen',
             'La zone euro présente un excédent courant souvent supérieur à 3 % du PIB, qui '
             'reflète moins une demande extérieure exceptionnelle qu’un écart persistant entre '
             'une épargne abondante et un investissement domestique insuffisant.')],
       aut=[{'n': 'Hélène Rey',
             'i': 'Les déséquilibres mondiaux excessifs ne sont pas des anomalies comptables : '
                  'ils reflètent des stratégies nationales de croissance elles-mêmes '
                  'déséquilibrées, aux États-Unis comme en Chine ou en Europe.'}],
       faits=[{'f': 'Allemagne : un plan d’investissement évoqué de l’ordre de 500 milliards '
                    'd’euros.',
               'p': 'Réduire l’excédent suppose d’élever l’investissement plutôt que de comprimer '
                    'les exportations : le remède porte sur l’écart entre épargne et '
                    'investissement.'}],
       termes=['excedent courant', 'surepargne', 'sous investissement',
               'desequilibres mondiaux'],
       dos=['n20-desequilibres-mondiaux', 'n26-epargne-investissement']),

    nd('verdict', 'Ce qui permet de trancher', 'sortie',
       'Trois questions suffisent : d’où vient le solde, qui le finance et dans quelle monnaie, '
       'et que finance-t-il ? Le montant, seul, ne dit rien.',
       grp=5,
       defi='Le diagnostic se construit en comparant le solde observé à ce que l’on peut attendre '
            'des caractéristiques du pays. Le FMI estime ainsi une norme de solde courant à '
            'partir des fondamentaux — démographie, niveau de développement, comportements '
            'd’épargne et d’investissement — et compare le solde corrigé des effets '
            'conjoncturels à cette norme pour distinguer les déséquilibres compatibles avec les '
            'fondamentaux des déséquilibres excessifs. La même logique vaut pour un excédent : il '
            'peut être, lui aussi, excessif.',
       mec=[('Première question : l’origine',
             'Un déficit de compétitivité, de désindustrialisation ou de consommation financée à '
             'crédit est plus inquiétant qu’un déficit lié à un choc temporaire ou à un '
             'investissement productif en phase de rattrapage.'),
            ('Deuxième question : le financement',
             'Un financement par des IDE et de la dette longue en monnaie nationale résiste à un '
             'retournement ; un financement par des placements courts en devises transforme une '
             'perte de confiance en crise de paiement.'),
            ('Troisième question : l’usage',
             'Un investissement viable fait progresser le PIB plus vite que l’encours de dette ; '
             'un surinvestissement ou une consommation durablement financée à crédit laisse des '
             'remboursements sans revenus supplémentaires.')],
       args=[{'a': 'Ce triple examen rend comparables des situations que le seul montant du '
                   'déficit confond : il explique pourquoi un déficit américain de 4 % du PIB se '
                   'finance sans difficulté quand un déficit plus faible peut précipiter une '
                   'crise ailleurs.',
              'lim': 'Il ne fournit pas de seuil : la soutenabilité dépend d’une confiance qui '
                     'peut se retourner sans qu’aucun indicateur n’ait franchi de limite.'}],
       faits=[{'f': 'La résorption des déséquilibres mondiaux suppose une correction coordonnée.',
               'p': 'Les déficits des uns étant les capacités de financement des autres, un '
                    'ajustement unilatéral ferait porter tout le coût à une seule zone — mais la '
                    'coordination se heurte à la fragmentation géopolitique.'}],
       termes=['soutenabilite', 'norme de solde courant', 'coordination internationale',
               'desequilibres excessifs'],
       dos=['n20-desequilibres-mondiaux', 'n21-coordination-politiques']),
]

L = [
    ln('question', 'identite', 'se décompose par', 'Avant de juger un solde, le cours impose de '
       'le relier à l’épargne, à l’investissement et au budget : l’identité macroéconomique '
       'fondamentale transforme une observation extérieure en question intérieure.', 'mesure'),
    ln('question', 'financement', 'appelle un financement', 'Un déficit courant n’est pas une '
       'simple soustraction : il engage une contrepartie financière, puisque le pays doit obtenir '
       'du reste du monde les capitaux correspondant à son besoin de financement.'),
    ln('identite', 'competitivite', 'oriente vers l’offre', 'Lorsque le solde se dégrade sans que '
       'le budget ni l’investissement n’aient bougé, c’est la capacité à vendre et à produire qui '
       'est en cause : l’identité renvoie alors au diagnostic de compétitivité.'),
    ln('identite', 'jumeaux', 'oriente vers le budget', 'Si le terme T − G se creuse, le solde '
       'extérieur se dégrade toutes choses égales par ailleurs : l’identité relie directement la '
       'politique budgétaire au déficit courant, par la demande et les importations.'),
    ln('identite', 'rattrapage', 'oriente vers l’investissement', 'Un terme S − I négatif '
       'signifie que l’investissement dépasse l’épargne : le déficit extérieur mesure alors '
       'l’appel à l’épargne du reste du monde pour financer l’accumulation.'),
    ln('financement', 'nature', 'pose la question de la forme', 'Savoir qu’un déficit est financé '
       'ne suffit pas : la vulnérabilité dépend de l’horizon des créanciers et de la devise, '
       'c’est-à-dire de la facilité avec laquelle le financement peut se retirer.', 'conditionne'),
    ln('financement', 'pen', 'se cumule en', 'Chaque année de déficit ajoute des engagements '
       'envers les non-résidents : les flux de la balance des paiements se sédimentent dans un '
       'stock, la position extérieure nette, qui mesure le patrimoine extérieur du pays.'),
    ln('competitivite', 'pen', 'dégrade durablement', 'Un déficit d’origine structurelle se '
       'répète année après année, faute de correction spontanée : il pèse donc sur la position '
       'extérieure nette d’une manière qu’un choc temporaire ne produit pas.'),
    ln('rattrapage', 'suddenstop', 'expose au retournement', 'Financer son décollage par '
       'l’épargne étrangère rend l’économie dépendante des conditions financières '
       'internationales : une hausse des taux mondiaux peut interrompre les entrées dont '
       'dépendait l’investissement.', 'limite'),
    ln('nature', 'suddenstop', 'décide de la brutalité', 'Des placements de portefeuille et des '
       'dettes courtes peuvent se retirer en quelques semaines, alors que des IDE et des dettes '
       'longues laissent le temps d’ajuster : la structure du financement fixe la vitesse du '
       'choc.', 'conditionne'),
    ln('nature', 'bilan', 'commande l’effet de change', 'Une dette libellée en devises transforme '
       'une dépréciation en alourdissement du passif ; une dette en monnaie nationale ne produit '
       'pas cet effet de bilan, quelle que soit l’ampleur du mouvement de change.', 'conditionne'),
    ln('suddenstop', 'bilan', 'déclenche', 'Le retrait des capitaux fait chuter la monnaie, et '
       'cette chute alourdit immédiatement les dettes libellées en devises : la crise de '
       'financement devient une crise de bilan, puis une crise bancaire et réelle.'),
    ln('pen', 'suddenstop', 'mesure l’exposition', 'Une position extérieure très négative '
       'signifie que le pays dépend du maintien de la confiance des investisseurs : le stock '
       'accumulé indique l’ampleur du refinancement à assurer chaque année.', 'mesure'),
    ln('excedent', 'financement', 'fournit les capitaux', 'Les économies excédentaires placent '
       'leur épargne à l’étranger : ce sont elles qui rendent possibles les déficits durables des '
       'autres, ce qui fait des déséquilibres un système et non une somme de cas isolés.',
       'renforce'),
    ln('jumeaux', 'excedent', 's’articule en miroir', 'Le déficit budgétaire d’un pays appelle '
       'l’épargne de ceux qui en dégagent : les déficits jumeaux américains et les excédents '
       'chinois ou allemands décrivent deux faces d’un même arrangement.', 'oppose'),
    ln('bilan', 'verdict', 'impose d’examiner la devise', 'Puisque l’effet de bilan dépend de la '
       'monnaie d’endettement, le jugement final ne peut pas porter sur le seul montant du '
       'déficit : il doit inclure la composition du passif extérieur.'),
    ln('excedent', 'verdict', 'oblige à juger les deux soldes', 'Si un excédent peut lui aussi '
       'être excessif, alors le critère ne peut pas être le signe du solde : il faut comparer le '
       'solde observé à une norme estimée à partir des fondamentaux du pays.'),
    ln('verdict', 'question', 'reformule', 'La question initiale se déplace : il ne s’agit pas de '
       'savoir si le déficit est bon ou mauvais, mais s’il est compatible avec les fondamentaux '
       'de l’économie et avec la stabilité de son financement.', 'renforce'),
]

v('vz-desequilibres',
  'Les déséquilibres extérieurs : lesquels sont dangereux ?',
  '2ᵉ année, chapitres 1, 7 et 8 · un arbre de diagnostic',
  'arbre',
  'Un déficit extérieur n’est ni une faute ni une performance : c’est une position de '
  'financement qu’il faut interpréter. Cette visualisation descend l’arbre du diagnostic : '
  'l’identité qui relie le solde extérieur à l’épargne et au budget, les origines possibles du '
  'déséquilibre, la nature du financement qui en décide la fragilité, le stock qu’il accumule, '
  'les deux engrenages qui transforment un déficit financé en crise, et ce qui permet finalement '
  'de trancher — y compris pour les excédents.',
  [('Descendre, puis remonter',
    'Les quatre premiers niveaux établissent le diagnostic : d’où vient le solde, comment il est '
    'financé, ce qu’il accumule. Les deux derniers montrent ce qui le fait basculer et comment '
    'conclure. Une dissertation peut suivre cet ordre tel quel.'),
   ('Ne jamais juger un solde sur son signe',
    'Le cours écarte les deux automatismes : un déficit n’est pas toujours une catastrophe, un '
    'excédent n’est pas toujours une bonne nouvelle. Le déficit de rattrapage et le déficit de '
    'désindustrialisation portent le même signe et n’appellent pas le même jugement.'),
   ('Trois variables font toute la différence',
    'À montant égal, deux déficits se distinguent par l’origine — consommation ou investissement '
    '—, par la nature du financement — IDE longs ou placements courts — et par la devise de la '
    'dette. Ce sont ces trois variables qui séparent un déficit soutenable d’un sudden stop.'),
   ('Le stock derrière les flux',
    'La balance des paiements enregistre des flux annuels ; la position extérieure nette en '
    'conserve la trace patrimoniale. Mais elle bouge aussi sans flux, par effets de '
    'valorisation : c’est pourquoi une position très négative ne suffit pas à conclure à '
    'l’insoutenabilité.')],
  N, L,
  bandes=[(1, 'La question'), (2, 'Les deux lectures comptables'),
          (3, 'D’où vient le déséquilibre'),
          (4, 'Comment il est financé, ce qu’il accumule, ce qui peut se retourner'),
          (5, 'Relire, puis trancher')],
  fam='Monnaie et finance internationales')
