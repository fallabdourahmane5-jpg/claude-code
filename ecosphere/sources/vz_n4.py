# -*- coding: utf-8 -*-
"""Comment une crise financière traverse les frontières.

Sources : 2ᵉ année, chapitre 8 (instabilité de la globalisation financière, trois
générations de crises de change, accélérateur financier, stabilité hégémonique,
filet de sécurité mondial, prévention), chapitre 1 (sudden stop, Volcker, crise
mexicaine), chapitre 7 (transmission des taux américains), chapitre 6 (change et
dévaluation), chapitre 2 (risque systémique).
"""

from vz_base import nd, ln, v

N = [
    nd('vulnerabilite', 'La vulnérabilité s’accumule avant le choc', 'pilier',
       'Levier, crédit facile, dettes courtes en devises : la fragilité se construit pendant '
       'l’expansion, bien avant que quoi que ce soit ne se produise.',
       grp=1,
       defi='Une crise ne commence pas le jour où elle éclate. Pendant la phase d’expansion, les '
            'entrées de capitaux financent le crédit, la valeur des garanties monte, les '
            'emprunteurs paraissent plus solides, et l’endettement extérieur — souvent court et '
            'libellé en devises — s’accumule. Reinhart et Rogoff rappellent que l’idée selon '
            'laquelle « cette fois, c’est différent » conduit à sous-estimer des fragilités déjà '
            'observées : la montée du levier signale la vulnérabilité, même si la date du '
            'retournement reste imprévisible.',
       mec=[('L’accélérateur financier en phase haute',
             'Croissance en hausse, puis revenus et valeur des garanties en hausse, puis '
             'emprunteurs jugés plus solides, puis crédit et entrées de capitaux en hausse, puis '
             'investissement et demande en hausse : l’expansion se renforce elle-même.'),
            ('Les trois transformations qui fragilisent',
             'Transformation de maturité — se financer à court terme pour prêter à long terme ; '
             'transformation de liquidité — promettre des retraits rapides sur des actifs '
             'difficiles à vendre ; effet de levier — s’exposer au-delà de ses fonds propres.'),
            ('Pourquoi la devise compte dès ce stade',
             'Des dettes contractées en dollars par des agents dont les revenus sont en monnaie '
             'nationale créent un décalage de bilan qui ne coûte rien tant que le change est '
             'stable, et tout dès qu’il bouge.')],
       aut=[{'n': 'Kenneth Rogoff',
             'i': 'Avec Carmen Reinhart, il montre sur huit siècles que les crises se '
                  'ressemblent : la montée du crédit, du levier et de l’endettement extérieur '
                  'précède presque toujours le retournement.'}],
       faits=[{'f': 'Fin des années 1980 et début des années 1990 : afflux de capitaux vers '
                    'l’Amérique latine, l’Asie et l’ex-bloc soviétique, souvent en dollars.',
               'p': 'La stabilisation et l’ouverture rendent les économies attractives ; c’est '
                    'le type de financement reçu qui décide ensuite de leur exposition.'}],
       termes=['effet de levier', 'endettement exterieur', 'cycle du credit',
               'instabilite financiere'],
       dos=['n13-instabilite-financiere', 'n13-cycle-credit']),

    nd('declencheur', 'Trois façons de déclencher la crise', 'pilier',
       'Fondamentaux intenables, anticipations autoréalisatrices, bilans fragiles : trois '
       'générations de modèles, trois points de départ différents.',
       grp=1,
       defi='Les crises de change se distinguent par ce qui les déclenche. Dans la première '
            'génération, analysée par Krugman en 1979, des déséquilibres persistants rendent la '
            'parité indéfendable et les réserves s’épuisent. Dans la deuxième, formalisée par '
            'Obstfeld en 1994, les marchés anticipent que les autorités préféreront abandonner la '
            'parité plutôt que supporter des taux élevés, et cette anticipation se vérifie '
            'elle-même. Dans la troisième, décrite par Krugman en 1998, ce sont les bilans des '
            'banques et des entreprises, endettés à court terme en devises, qui cèdent.',
       mec=[('Première génération : les fondamentaux',
             'Déséquilibres persistants, puis défense de la parité par ventes de réserves, puis '
             'réserves en baisse, puis anticipation de dévaluation, puis conversions accélérées '
             'et abandon de la parité — Mexique 1994-1995.'),
            ('Deuxième génération : les anticipations',
             'Dévaluation anticipée, puis ventes de la monnaie, puis hausse des taux nécessaire '
             'pour défendre la parité, puis activité pénalisée, puis abandon plus probable : '
             'l’anticipation produit ce qu’elle prévoyait — SME et livre sterling, 1992.'),
            ('Troisième génération : les bilans',
             'Dettes courtes en devises finançant des actifs au rendement incertain, puis '
             'défiance envers les banques, puis sudden stop et pression sur la monnaie, puis '
             'dépréciation et pertes bancaires — Thaïlande, 1997-1998.')],
       aut=[{'n': 'Paul Krugman',
             'i': 'Il formalise la première génération en 1979, puis la troisième en 1998 : la '
                  'crise naît d’abord de l’incohérence des politiques, ensuite de la fragilité '
                  'des bilans privés.'},
            {'n': 'Maurice Obstfeld',
             'i': 'La défense d’une parité a un coût économique ; dès que les marchés doutent de '
                  'la volonté des autorités de le supporter, l’attaque devient rationnelle et '
                  'l’abandon probable.'},
            {'n': 'George Soros',
             'i': 'En septembre 1992, les spéculateurs anticipent que le Royaume-Uni privilégiera '
                  'son activité intérieure plutôt que la parité : la livre quitte le mécanisme de '
                  'change européen.'}],
       faits=[{'f': 'Argentine 2001-2002 : currency board, défaut souverain fin 2001, abandon de '
                    'la parité début 2002, pauvreté touchant environ la moitié de la population.',
               'p': 'Le régime de change le plus rigide ne protège pas : il concentre la tension '
                    'sur les réserves et sur l’activité jusqu’à la rupture.'}],
       termes=['crise de change', 'attaque speculative', 'parite',
               'anticipations autorealisatrices'],
       dos=['n20-crise-change', 'n12-speculation']),

    nd('bilans', 'Le choc se transmet d’abord par les bilans', 'pilier',
       'Une perte réduit les fonds propres, impose des ventes forcées et fait baisser encore les '
       'prix : la dévalorisation se propage sans qu’aucun échange ne soit en cause.',
       grp=2,
       defi='La première transmission est comptable. Quand le prix d’un actif baisse, les agents '
            'endettés voient leurs pertes amplifiées par le levier ; ils doivent vendre pour se '
            'désendetter, ce qui fait baisser davantage les prix et dévalorise les portefeuilles '
            'de tous les autres détenteurs. Si la dette est libellée en devises, la dépréciation '
            'ajoute son propre effet : il faut davantage de monnaie nationale pour rembourser la '
            'même somme. C’est l’effet de bilan, au cœur des crises de troisième génération.',
       mec=[('La spirale des ventes forcées',
             'Anticipation de gains, puis emprunt, puis exposition accrue, puis baisse du prix de '
             'l’actif, puis pertes amplifiées, puis ventes forcées, puis nouvelle baisse : le '
             'crédit transforme une correction en effondrement.'),
            ('L’effet de bilan en devises',
             'Avec la dépréciation, il faut davantage de monnaie nationale pour rembourser la '
             'même dette en dollars ; la hausse des taux renchérit en outre les emprunts à taux '
             'variable dont le taux de référence augmente.'),
            ('Le passage du privé au public',
             'Prêts risqués, puis défauts, puis pertes bancaires, puis crise financière et '
             'récession, puis interventions publiques et recettes fiscales en baisse : la dette '
             'privée devient dette publique, comme après 2008.')],
       aut=[{'n': 'Pierre-Noël Giraud',
             'i': 'La valeur d’un actif financier dépend des revenus futurs attendus : quand les '
                  'anticipations changent, elle se modifie brutalement, et le crédit amplifie '
                  'cette variation.'}],
       faits=[{'f': 'Thaïlande 1997 : la dépréciation du baht alourdit des dettes en dollars '
                    'contractées à court terme.',
               'p': 'Les actifs et les revenus sont en monnaie nationale, les dettes en devises : '
                    'c’est ce décalage, et non le seul niveau d’endettement, qui provoque la '
                    'crise jumelle.'}],
       termes=['effet de bilan', 'ventes forcees', 'levier', 'crise jumelle'],
       dos=['n13-crise-bancaire', 'n12-bulles']),

    nd('reseau', 'Le réseau des intermédiaires', 'pilier',
       'Fonds non bancaires, contreparties, banques prêteuses : une perte locale devient '
       'systémique par les interconnexions, pas par la taille.',
       grp=2,
       defi='Le risque systémique tient à la combinaison du levier, du financement à court terme '
            'et des interconnexions. Une opération peut avoir lieu hors du système bancaire '
            'traditionnel tout en exposant des banques qui prêtent au fonds, détiennent ses '
            'titres ou lui vendent des dérivés. L’intermédiation financière non bancaire '
            'représente aujourd’hui environ la moitié des actifs financiers mondiaux, et les '
            'règles de Bâle, conçues pour les banques, ne l’atteignent qu’indirectement.',
       mec=[('La chaîne de contagion entre bilans',
             'Pertes d’un fonds, puis baisse de la valeur de ses actifs ou difficulté de '
             'remboursement, puis pertes pour ses créanciers et contreparties, puis bilans '
             'bancaires fragilisés, puis restriction du crédit.'),
            ('Le too big to fail et son revers',
             'Un établissement dont la défaillance menacerait le système est secouru ; mais le '
             'sauvetage anticipé transfère une partie des pertes à la collectivité et encourage '
             'la prise de risque — c’est l’aléa moral.'),
            ('Pourquoi la régulation court après',
             'Les règles visent des statuts — les banques — tandis que les risques se logent dans '
             'des activités : transformation de maturité et levier migrent vers les acteurs les '
             'moins encadrés.')],
       faits=[{'f': 'En 2024, l’intermédiation financière non bancaire représente environ 51 % '
                    'des actifs financiers mondiaux.',
               'p': 'La moitié du financement mondial relève de cadres prudentiels différents '
                    'selon l’activité et la juridiction : la surveillance y est plus difficile.'},
              {'f': 'Crise de la dette mexicaine, 1982 : les pertes potentielles de banques '
                    'américaines très exposées imposent une intervention.',
               'p': 'La contagion remonte des emprunteurs vers les prêteurs : une crise '
                    'souveraine lointaine devient un risque pour le système financier du centre.'}],
       termes=['risque systemique', 'too big to fail', 'intermediation non bancaire',
               'alea moral'],
       dos=['n13-risque-systemique', 'n13-alea-moral-sauvetages']),

    nd('capitaux', 'Le reflux des capitaux', 'pilier',
       'Les mêmes flux qui finançaient l’expansion repartent en quelques semaines : '
       'l’accélérateur financier joue désormais à l’envers.',
       grp=3,
       defi='La finance est procyclique : elle accentue les phases du cycle au lieu de les '
            'amortir. En phase de retournement, la confiance baisse, le crédit et les entrées de '
            'capitaux se réduisent, la monnaie subit une pression, les garanties se dévalorisent, '
            'la solvabilité perçue recule et de nouveaux retraits suivent. Le pays qui dépendait '
            'de financements extérieurs doit alors ajuster brutalement : c’est le sudden stop, '
            'et il peut frapper une économie dont les fondamentaux n’ont pas changé.',
       mec=[('La boucle descendante',
             'Confiance en baisse, puis crédit et entrées de capitaux en baisse, puis monnaie '
             'sous pression et garanties dévalorisées, puis solvabilité en baisse, puis nouveaux '
             'retraits : la récession s’aggrave d’elle-même.'),
            ('Le rôle du centre',
             'Une hausse des taux américains suffit à déclencher le mouvement : les placements en '
             'dollars deviennent plus attractifs, les capitaux refluent, et les pays émergents '
             'subissent un choc qu’ils n’ont pas provoqué.'),
            ('Pourquoi les IDE résistent mieux',
             'Les investissements directs, plus longs, résistent relativement mieux que les flux '
             'de portefeuille à court terme : la composition des entrées décide de l’ampleur du '
             'reflux.')],
       aut=[{'n': 'Hélène Rey',
             'i': 'Le cycle financier mondial transmet les variations des taux étrangers et de '
                  'l’appétit pour le risque au crédit domestique : l’autonomie monétaire reste '
                  'limitée même en changes flottants.'}],
       faits=[{'f': 'Après 1979, le resserrement conduit par Paul Volcker fait refluer les '
                    'capitaux vers les États-Unis.',
               'p': 'Les économies qui dépendaient de ces entrées subissent un arrêt brutal : la '
                    'crise de la dette latino-américaine commence au Mexique en 1982.'}],
       termes=['sudden stop', 'procyclicite', 'flux de portefeuille',
               'accelerateur financier'],
       dos=['n13-contagion-financiere', 'n17-mobilite-capital']),

    nd('change', 'Le change, amplificateur plus qu’amortisseur', 'pilier',
       'La dépréciation devait rétablir la compétitivité ; elle alourdit d’abord les dettes en '
       'devises et la facture des importations.',
       grp=3,
       defi='Dans l’approche libérale de l’autorégulation, deux prix corrigent les '
            'déséquilibres : le taux de change et le taux d’intérêt. Mais l’effet du change '
            'dépend de la réaction des volumes exportés et importés, et celui du taux dépend de '
            'la confiance des investisseurs et de la capacité du débiteur à supporter une charge '
            'plus élevée. En crise, la dépréciation renchérit immédiatement les importations et '
            'alourdit les dettes en devises, tandis que les volumes exportés mettent du temps à '
            's’ajuster.',
       mec=[('La défense coûteuse de la parité',
             'Sorties de capitaux, puis ventes de réserves ou hausse des taux pour défendre la '
             'monnaie, puis réserves diminuées ou activité pénalisée : les deux branches de '
             'l’alternative ont un coût.'),
            ('La peur du flottement',
             'Laisser varier la monnaie n’est pas neutre : une appréciation pénalise les '
             'exportateurs, une dépréciation alourdit les dettes en devises, ce qui incite les '
             'autorités à intervenir dans les deux sens.'),
            ('L’érosion du gain de compétitivité',
             'La hausse des prix intérieurs qui suit la dépréciation peut annuler une partie du '
             'gain de compétitivité-prix : la correction attendue s’épuise avant d’avoir produit '
             'ses effets.')],
       faits=[{'f': 'Mexique 1995 : la formation brute de capital recule de 30,9 % selon la '
                    'Banque du Mexique.',
               'p': 'Le retrait des financements, la hausse des taux et l’incertitude freinent '
                    'l’investissement bien avant que les exportations ne réagissent.'}],
       termes=['depreciation', 'reserves de change', 'peur du flottement',
               'competitivite prix'],
       dos=['n20-appreciation-depreciation', 'n20-courbe-en-j']),

    nd('canaux', 'Les trois canaux de la contagion régionale', 'pilier',
       'Commercial, confiance, financier : un même choc se propage par les prix relatifs, par la '
       'réévaluation du risque et par les bilans des groupes.',
       grp=4,
       defi='La crise asiatique fournit la grille de lecture. Le canal commercial joue par les '
            'prix relatifs : une monnaie dépréciée rend les exportations du pays en crise moins '
            'chères, ce qui pénalise ses concurrents. Le canal de la confiance joue par les '
            'anticipations : les investisseurs réévaluent le risque de toute une région et se '
            'retirent même d’économies différentes. Le canal financier joue par les bilans : une '
            'perte dans une filiale ou chez une contrepartie fragilise le groupe, qui réduit son '
            'crédit ailleurs.',
       mec=[('Canal commercial',
             'Baht déprécié, puis exportations thaïlandaises relativement moins chères, puis '
             'perte de compétitivité-prix pour les concurrents dont la monnaie se déprécie moins : '
             'la crise se transmet par la concurrence.'),
            ('Canal de la confiance',
             'Crise en Thaïlande, puis réévaluation du risque régional par les investisseurs, '
             'puis retraits jusque dans des économies aux structures différentes, comme la Corée '
             'du Sud.'),
            ('Canal financier',
             'Pertes dans une filiale ou chez une contrepartie, puis bilan du groupe fragilisé, '
             'puis réduction du crédit ou ventes d’actifs dans d’autres pays : la transmission '
             'passe par les institutions, pas par les frontières.')],
       faits=[{'f': 'La Chine et l’Inde, dont les marchés étaient moins ouverts à certains flux '
                    'financiers, sont moins directement exposées à la contagion asiatique.',
               'p': 'Le degré d’ouverture financière décide de l’exposition : la contagion suppose '
                    'des canaux ouverts, elle n’est pas une fatalité géographique.'},
              {'f': '2008 : une crise née du marché américain des subprimes devient une crise '
                    'financière mondiale.',
               'p': 'L’interconnexion des systèmes financiers et l’ampleur des déséquilibres '
                    'extérieurs ont transformé un choc localisé en choc systémique.'}],
       termes=['contagion', 'crise asiatique', 'subprimes', 'interdependance'],
       dos=['n13-contagion-financiere', 'n17-interdependance']),

    nd('souverain', 'Du privé au souverain', 'limite',
       'Dépréciation, primes de risque, récession : le ratio dette/PIB s’emballe et la crise de '
       'change devient crise de dette souveraine.',
       grp=4,
       defi='La bascule est mécanique. La dépréciation alourdit la dette en devises, les pertes '
            'de bilan font monter les primes de risque, le crédit et l’activité reculent, et le '
            'ratio dette sur PIB augmente — ce qui renforce la défiance. À solde primaire nul, si '
            'le taux d’intérêt effectif dépasse durablement la croissance, le ratio '
            'd’endettement croît de lui-même : c’est l’effet boule de neige. La crise de change '
            'se double alors d’une crise souveraine, parfois d’une crise bancaire : ce sont les '
            'crises jumelles.',
       mec=[('L’effet boule de neige',
             'Taux d’intérêt effectif supérieur à la croissance nominale, puis hausse du ratio '
             'dette sur PIB à solde primaire nul, puis prime de risque plus élevée, puis coût du '
             'refinancement accru : la dynamique s’auto-entretient.'),
            ('Ce que coûte un défaut',
             'Sur 131 défauts souverains depuis 1900, la croissance est inférieure de 3,6 points '
             'la première année et de 2,4 points la deuxième ; dix ans après, la production par '
             'habitant reste inférieure d’environ 17 % à la trajectoire sans défaut.'),
            ('Le poids réel de la dette',
             'Trois facteurs décident : une base fiscale étroite limite les recettes, une prime '
             'de risque élevée renchérit le refinancement, et une dette en devises exige des '
             'recettes d’exportation ou des réserves pour être honorée.')],
       faits=[{'f': 'Grèce, 2012 : l’une des plus importantes restructurations de titres détenus '
                    'par des créanciers privés.',
               'p': 'On recense environ 250 épisodes de défaut souverain au XXᵉ siècle, avec une '
                    'perte moyenne de l’ordre de 40 % pour les créanciers.'},
              {'f': 'Afrique subsaharienne : le service de la dette extérieure absorbe environ '
                    '20 % des dépenses publiques dans près de la moitié des pays.',
               'p': 'Dans quatre pays sur cinq, le paiement des intérêts dépasse les dépenses '
                    'publiques de santé ou d’éducation : la crise financière devient une crise '
                    'sociale.'}],
       termes=['dette souveraine', 'defaut souverain', 'effet boule de neige',
               'restructuration'],
       dos=['n15-soutenabilite-dette', 'n15-dette-publique']),

    nd('reel', 'Quand le choc atteint l’économie réelle', 'limite',
       'Crédit rationné, investissement reporté, demande comprimée : le passage à la production '
       'et à l’emploi n’est pas automatique, mais il est rapide quand il a lieu.',
       grp=5,
       defi='Le choc financier devient choc réel lorsque le crédit se contracte et que la '
            'demande recule. Les banques fragilisées prêtent moins, les entreprises reportent '
            'leurs investissements, l’incertitude comprime la consommation, et les politiques '
            'd’ajustement menées en pleine récession peuvent amplifier le mouvement. Le canal '
            'n’est donc pas la finance en elle-même, mais le financement de l’activité : c’est '
            'par lui que la crise se mesure en points de PIB et en emplois.',
       mec=[('Le rationnement du crédit',
             'Bilans bancaires fragilisés, puis réduction du crédit, puis investissement et '
             'consommation financés plus difficilement, puis demande en baisse : la contraction '
             'financière se transforme en contraction réelle.'),
            ('Le coût de l’ajustement',
             'En pleine récession, une hausse rapide des impôts ou une baisse des dépenses '
             'comprime la demande : le rythme de l’ajustement et la protection des ménages '
             'décident des effets du programme.'),
            ('Un effet durable sur la trajectoire',
             'La décennie perdue n’est pas une image : dix ans après un défaut, la production par '
             'habitant reste nettement inférieure à ce qu’elle aurait été sans crise.')],
       opp=[{'t': 'Il faut d’abord rétablir les équilibres budgétaires, et l’activité repartira '
                  'ensuite d’elle-même.',
             'qui': 'Lecture par l’ajustement',
             'rep': 'Krugman critique les ajustements trop centrés sur l’austérité lorsque '
                    'l’urgence vient des banques et du manque de liquidités ; Stiglitz formule '
                    'des critiques voisines des réponses apportées à la crise asiatique.'}],
       faits=[{'f': 'Mexique 1995 : PIB réel en baisse d’environ 6,2 %.',
               'p': 'L’ordre de grandeur montre qu’une crise de change peut coûter en un an '
                    'plusieurs années de croissance.'}],
       termes=['rationnement du credit', 'recession', 'ajustement',
               'investissement'],
       dos=['n13-crises-demande', 'n15-politique-rigueur']),

    nd('amortisseurs', 'Le filet de sécurité mondial', 'pilier',
       'Réserves, swaps entre banques centrales, accords régionaux, FMI : quatre niveaux qui '
       'décident si le choc s’arrête ou se propage.',
       grp=6,
       defi='Face à un manque de devises, quatre niveaux de protection existent. Les réserves de '
            'change d’abord, première ligne mobilisable. Les prêts bilatéraux et les lignes de '
            'swap entre banques centrales ensuite, qui permettent d’obtenir des dollars '
            'directement. Les accords régionaux de financement — initiative de Chiang Mai, Fonds '
            'monétaire arabe, Mécanisme européen de stabilité. Et enfin le niveau multilatéral, '
            'avec les prêts du FMI et les allocations de DTS. Leur efficacité dépend de l’accès '
            'effectif de chaque pays à ces instruments.',
       mec=[('Le prêteur en dernier ressort international',
             'La Fed fournit des dollars à une banque centrale partenaire, qui les distribue aux '
             'établissements de son ressort : l’encours des swaps atteint environ 583 milliards '
             'de dollars en 2008 et environ 449 milliards en 2020.'),
            ('Le programme et ses conditions',
             'Besoin urgent de devises, puis accord avec le FMI, puis décaissements par étapes, '
             'puis réformes et revues du programme : l’aide est séquencée et conditionnelle, ce '
             'qui en fait aussi un instrument de politique économique.'),
            ('Le recyclage des DTS',
             'En 2021, le FMI alloue 456,5 milliards de DTS, soit environ 650 milliards de '
             'dollars, dont environ 282 milliards pour le G7 et environ 33 milliards pour '
             'l’Afrique : la réallocation volontaire corrige en partie cette répartition.')],
       aut=[{'n': 'Charles Kindleberger',
             'i': 'La stabilité est un bien public mondial : il revient à la puissance '
                  'hégémonique de maintenir un marché ouvert, de prêter à contre-courant, de '
                  'veiller aux changes, de coordonner et d’être prêteur en dernier ressort.'}],
       faits=[{'f': 'Entre 2000 et 2021, plus de 170 milliards de dollars de liquidités '
                    'd’urgence liées aux swaps chinois, et environ 70 milliards de prêts de '
                    'sauvetage.',
               'p': 'Le filet de sécurité se recompose : la Chine devient un créancier public '
                    'majeur, ce qui change les interlocuteurs d’une restructuration.'}],
       termes=['prêteur en dernier ressort', 'lignes de swap', 'fmi', 'dts'],
       dos=['n21-fmi', 'n11-preteur-dernier-ressort']),

    nd('prevention', 'Agir avant : ce qui réduit l’exposition', 'sortie',
       'Encadrer les entrées les plus volatiles, limiter les dettes courtes en devises, '
       'emprunter en monnaie nationale : la prévention porte sur la vulnérabilité, pas sur le '
       'déclencheur.',
       grp=6,
       defi='Puisque la fragilité s’accumule pendant l’expansion, c’est là qu’il faut agir. Les '
            'outils préventifs ciblent les flux les plus volatils : réserve obligatoire non '
            'rémunérée sur les capitaux entrants, taxation de certains flux de portefeuille, '
            'plafonds macroprudentiels sur les dettes en devises. Gita Gopinath souligne que des '
            'contrôles ciblés peuvent jouer un rôle prudentiel lorsque des financements étrangers '
            'trop faciles encouragent l’accumulation de dette. Développer l’emprunt en monnaie '
            'nationale supprime, lui, le risque de change — en déplaçant les autres risques.',
       mec=[('Agir en amont plutôt qu’en urgence',
             'Encadrer les entrées de court terme limite le montant à refinancer si les prêteurs '
             'se retirent ; freiner les sorties une fois la crise engagée ne fait que gagner du '
             'temps sur des dettes déjà contractées.'),
            ('Ce que change l’emprunt en monnaie nationale',
             'Une dépréciation n’augmente plus mécaniquement le montant dû, et les paiements '
             'dépendent moins des réserves de devises ; en contrepartie, il faut un marché '
             'obligataire intérieur suffisamment développé.'),
            ('La leçon des trois générations',
             'Chaque génération désigne un point faible différent : les fondamentaux, la '
             'crédibilité de l’engagement, les bilans privés. La prévention doit donc porter sur '
             'les trois, et pas seulement sur le niveau des réserves.')],
       args=[{'a': 'Raisonner en termes de vulnérabilité accumulée plutôt que de déclencheur '
                   'permet d’expliquer pourquoi des économies aux fondamentaux proches réagissent '
                   'très différemment au même choc extérieur, et pourquoi la composition des '
                   'entrées de capitaux compte plus que leur montant.',
              'lim': 'Les contrôles de capitaux ont un coût : ils réduisent l’accès aux '
                     'financements, peuvent être contournés, et une économie fermée aux flux '
                     'volatils se prive aussi de financements utiles.'}],
       faits=[{'f': 'Réserve obligatoire non rémunérée au Chili et en Colombie, taxation de '
                    'certains flux entrants au Brésil à partir de 2009.',
               'p': 'Les instruments existent et ont été utilisés : le débat ne porte plus sur '
                    'leur légitimité mais sur leur ciblage et leur calendrier.'}],
       termes=['controle des capitaux', 'macroprudentiel', 'dette en monnaie nationale',
               'prevention'],
       dos=['n12-regulation-financiere', 'n20-crise-change']),
]

L = [
    ln('vulnerabilite', 'declencheur', 'rend possible', 'Un déclencheur ne suffit pas : il frappe '
       'une économie déjà fragilisée par le levier, le crédit facile et les dettes courtes en '
       'devises accumulés pendant l’expansion.', 'conditionne'),
    ln('declencheur', 'bilans', 'ouvre la transmission', 'Quelle que soit la génération de crise, '
       'le premier effet est comptable : la chute des prix d’actifs et de la monnaie dévalorise '
       'les patrimoines et alourdit les dettes.'),
    ln('vulnerabilite', 'bilans', 'détermine l’ampleur', 'Plus le levier est élevé et plus les '
       'dettes sont courtes et en devises, plus une même baisse de prix produit de pertes : la '
       'structure du bilan multiplie le choc initial.', 'conditionne'),
    ln('bilans', 'reseau', 'se propage par', 'Les pertes d’un acteur deviennent celles de ses '
       'créanciers et de ses contreparties : l’interconnexion transforme une difficulté locale en '
       'fragilité du système.'),
    ln('bilans', 'capitaux', 'déclenche le reflux', 'Dès que les bilans sont suspects, les '
       'financements extérieurs se retirent : le crédit et les entrées de capitaux se réduisent '
       'au moment où ils seraient le plus nécessaires.'),
    ln('reseau', 'capitaux', 'amplifie', 'Un intermédiaire qui doit se désendetter vend ses '
       'actifs partout où il en détient : le retrait ne se limite pas au pays où la perte est '
       'née.', 'renforce'),
    ln('capitaux', 'change', 'met la monnaie sous pression', 'Les sorties de capitaux font '
       'baisser la monnaie ou obligent la banque centrale à vendre ses réserves et à relever ses '
       'taux : les deux issues pèsent sur l’économie.'),
    ln('change', 'bilans', 'aggrave en retour', 'La dépréciation alourdit les dettes libellées en '
       'devises : le prix censé corriger le déséquilibre détériore d’abord les bilans qu’il '
       'devait soulager.', 'renforce'),
    ln('change', 'canaux', 'ouvre le canal commercial', 'Une monnaie fortement dépréciée rend les '
       'exportations du pays en crise moins chères : ses concurrents perdent de la '
       'compétitivité-prix et subissent la crise sans l’avoir connue.'),
    ln('capitaux', 'canaux', 'ouvre le canal de la confiance', 'Les investisseurs réévaluent le '
       'risque d’une région entière : des économies aux structures différentes voient leurs '
       'financements se retirer en même temps.'),
    ln('reseau', 'canaux', 'ouvre le canal financier', 'Un groupe qui enregistre des pertes dans '
       'un pays réduit son crédit dans les autres : la contagion suit les institutions plutôt que '
       'les frontières.'),
    ln('canaux', 'souverain', 'transmet aux États', 'Quand la monnaie chute et que l’activité '
       'recule, les recettes publiques baissent et la dette en devises s’alourdit : la crise '
       'privée devient une crise de finances publiques.'),
    ln('souverain', 'reel', 'se paie en croissance', 'Primes de risque, refinancement plus coûteux '
       'et ajustement budgétaire compriment la demande : le défaut, lorsqu’il survient, laisse '
       'une trace durable sur la production par habitant.'),
    ln('capitaux', 'reel', 'rationne le financement', 'Le retrait des capitaux et la contraction '
       'du crédit reportent l’investissement et freinent la consommation : c’est par ce canal que '
       'le choc financier devient récession.'),
    ln('amortisseurs', 'capitaux', 'tente d’interrompre', 'Réserves, swaps et prêts d’urgence '
       'visent à remplacer les financements privés qui se retirent, le temps que la confiance '
       'revienne : c’est une course de vitesse.', 'limite'),
    ln('amortisseurs', 'souverain', 'conditionne l’issue', 'Un soutien international rapide peut '
       'éviter un défaut comparable à celui de l’Argentine en 2001 ; son absence ou son retard '
       'transforme un problème de liquidité en problème de solvabilité.', 'conditionne'),
    ln('prevention', 'vulnerabilite', 'agit à la source', 'Encadrer les entrées les plus volatiles '
       'et limiter les dettes courtes en devises réduit l’exposition avant le choc : c’est le '
       'seul moment où l’on agit sur la cause plutôt que sur les symptômes.', 'limite'),
    ln('prevention', 'amortisseurs', 'complète', 'Les instruments préventifs et le filet de '
       'sécurité ne s’opposent pas : les premiers réduisent le montant à refinancer, le second '
       'couvre ce qui reste exposé.', 'renforce'),
]

v('vz-contagion',
  'Comment une crise financière traverse les frontières',
  '2ᵉ année, chapitres 8, 1 et 7 · le trajet complet du choc',
  'flux',
  'Une crise ne franchit pas les frontières toute seule : elle emprunte des canaux identifiables '
  '— des bilans, des flux de capitaux, un taux de change, du crédit — et chacun peut être '
  'interrompu. Cette visualisation suit le trajet complet, de la vulnérabilité accumulée pendant '
  'l’expansion jusqu’à l’économie réelle, en montrant à chaque étape ce qui amplifie le choc et '
  'ce qui peut l’arrêter : le filet de sécurité mondial d’un côté, la prévention de l’autre.',
  [('Lire de gauche à droite, puis revenir',
    'Les colonnes suivent le trajet du choc : vulnérabilité et déclencheur, bilans et réseau, '
    'capitaux et change, canaux de contagion, économie réelle, protections. Les flèches de retour '
    'montrent les boucles d’amplification, qui sont l’essentiel.'),
   ('Distinguer la vulnérabilité du déclencheur',
    'La fragilité s’accumule pendant l’expansion ; le déclencheur, lui, peut être politique, '
    'monétaire ou purement extérieur. Une copie qui explique une crise par son seul déclencheur '
    'manque le mécanisme.'),
   ('Trois générations, trois questions',
    'Les fondamentaux permettent-ils encore de défendre la parité ? Les autorités accepteront-'
    'elles le coût de cette défense ? Les bilans peuvent-ils supporter une chute de la monnaie ? '
    'Chaque crise se range sous l’une de ces trois questions.'),
   ('Ce thème complète celui sur les crises et les politiques publiques',
    'La visualisation « Crises économiques et réponses des politiques publiques » suit le cycle à '
    'l’intérieur d’une économie : choc, multiplicateur, accélérateur, crédit, politiques. '
    'Celle-ci suit le passage d’un pays à l’autre : bilans, capitaux, change, contagion, '
    'amortisseurs internationaux.')],
  N, L,
  bandes=[(1, 'Avant le choc'), (2, 'Les bilans'), (3, 'Capitaux et change'),
          (4, 'La contagion'), (5, 'L’économie réelle'), (6, 'Ce qui peut l’arrêter')],
  fam='Monnaie, finance et crises')
