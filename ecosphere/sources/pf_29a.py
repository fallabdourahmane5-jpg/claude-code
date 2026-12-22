# -*- coding: utf-8 -*-
"""Apports du chapitre 9 de 2ᵉ année aux dossiers de l'ensemble 21 —
La régionalisation, l'Europe et la gouvernance mondiale."""

from pf_base import dossier, ap, mec, arg, crit, aut, fait, diss

# ============================================= n21-zone-monetaire-optimale
dossier(
    'n21-zone-monetaire-optimale',
    etat='redige',
    poids=58,
    court=(
        'Espace dans lequel l’adoption d’une monnaie commune est économiquement '
        'justifiée. Trois critères — mobilité des facteurs chez Mundell, ouverture '
        'commerciale chez McKinnon, diversification productive chez Kenen — dont la '
        'zone euro ne remplit vraiment que le deuxième.'
    ),
    defi=(
        'Une zone monétaire optimale est un espace géographique dans lequel l’adoption '
        'd’une monnaie commune est économiquement justifiée, compte tenu des avantages '
        'qu’elle procure et des coûts qu’elle impose. Deux conditions peuvent rendre une '
        'zone optimale : une faible probabilité d’apparition de chocs asymétriques, et '
        'l’existence de mécanismes capables de les absorber lorsqu’ils surviennent. '
        'C’est le second volet qui compte, car une monnaie unique prive ses membres du '
        'taux directeur national et du taux de change : il faut bien que l’ajustement '
        'passe par autre chose.'
    ),
    expl=(
        'La notion répond à une question simple : jusqu’où peut-on étendre une même '
        'monnaie sans que cela coûte plus qu’il ne rapporte ? Le chapitre 9 de 2ᵉ année '
        'pose d’abord la tension qui commande toute l’analyse. L’utilité d’une monnaie '
        'commune croît avec le nombre de participants — effets de réseau, échanges '
        'intra-zone facilités, possibilités de spécialisation accrues. Mais sa '
        'faisabilité décroît avec ce même nombre, puisque l’hétérogénéité augmente, donc '
        'la probabilité de chocs asymétriques, donc les difficultés de conduite d’une '
        'politique monétaire unique. Entre les deux courbes se loge la question de '
        'l’optimalité. Le cours propose ensuite un exemple décisif, parce qu’il '
        'déplace le regard : lorsqu’une région française connaît des difficultés, '
        'personne n’envisage de l’exclure de l’espace monétaire national. Pourquoi ? '
        'Parce que les travailleurs y circulent sans obstacle et parce que le budget '
        'national opère des transferts automatiques vers les territoires en difficulté. '
        'La France est donc une zone monétaire optimale non parce que ses régions se '
        'ressemblent, mais parce qu’elle dispose de deux mécanismes d’absorption. Toute '
        'la question européenne tient dans la comparaison. Viennent alors les trois '
        'critères. Pour Robert Mundell, en 1961, la mobilité des facteurs suffit : si '
        'le pays A subit une baisse de demande extérieure pendant que le pays B connaît '
        'une pénurie de main-d’œuvre, la migration des travailleurs de A vers B réduit '
        'le chômage ici et les tensions inflationnistes là. Mundell raisonne à prix '
        'fixes, dans un cadre keynésien : l’ajustement se fait par les quantités, donc '
        'par les hommes, et non par les prix. La zone euro respecte mal ce critère — '
        'barrières linguistiques et culturelles, diversité des systèmes de formation et '
        'de reconnaissance des diplômes, faible portabilité des droits sociaux. La '
        'preuve empirique est accablante : en 2013, le chômage grec atteint près de '
        '28 % tandis que l’Allemagne retrouve une situation favorable, sans que la '
        'mobilité rééquilibre quoi que ce soit. Pour Ronald McKinnon, en 1963, le '
        'critère est l’ouverture : plus une économie est ouverte, moins la dévaluation '
        'lui est utile, puisque la hausse du prix des importations se répercute '
        'rapidement sur les coûts de production et les prix domestiques et érode les '
        'gains initiaux de compétitivité. Si l’instrument est peu efficace, y renoncer '
        'coûte peu. Ce critère-là, la zone euro le remplit assez bien, et il explique '
        'que les petites économies très ouvertes — Estonie, Lettonie, Lituanie, '
        'Slovaquie, Croatie — aient rejoint la zone après 2008. Pour Peter Kenen, en '
        '1969, le critère est la diversification : une économie répartie entre '
        'plusieurs activités encaisse un choc sectoriel sans être renversée, là où une '
        'économie spécialisée le subit de plein fouet — la crise sanitaire de 2020 et '
        'les économies touristiques en donnent l’illustration. Ce critère n’est que '
        'partiellement respecté : les grandes économies européennes sont diversifiées, '
        'plusieurs petites ne le sont pas. Un critère sur trois : d’où la formule du '
        'cours, la zone euro constitue une zone monétaire non optimale. Reste la '
        'question la plus intéressante : l’optimalité peut-elle venir après ? Jeffrey '
        'Frankel et Andrew Rose, en 1998, soutiennent qu’elle est endogène — la monnaie '
        'unique accroît les échanges, donc l’interdépendance, donc la synchronisation '
        'des cycles, donc elle réduit la probabilité même des chocs asymétriques qu’on '
        'lui reprochait. Paul Krugman, dès 1993, répond par la nouvelle économie '
        'géographique : l’intégration favorise la spécialisation territoriale, par les '
        'effets d’agglomération dont la Silicon Valley est l’exemple, et donc creuse '
        'l’hétérogénéité productive. Les deux thèses décrivent le même mouvement et en '
        'tirent des conclusions opposées, ce qui en fait une opposition très rentable '
        'en dissertation. L’enjeu final est pratique : puisque la zone euro remplit mal '
        'les critères, elle doit se doter de mécanismes d’absorption de substitution. '
        'Or son budget plafonné à environ 1 % du revenu national brut — 1,6 % du PIB en '
        'y ajoutant NextGenerationEU, contre environ 25 % pour le budget fédéral '
        'américain — ne lui en donne pas les moyens. L’optimalité n’est donc pas une '
        'propriété figée des économies : c’est un problème institutionnel.'
    ),
    ch=['29'],
    voisins=['n21-chocs-asymetriques', 'n21-uem', 'n21-convergence-europeenne',
             'n20-triangle-incompatibilite', 'n21-monnaie-internationale'],
    add={
        'mec': [
            mec('L’arbitrage entre utilité et faisabilité',
                'L’utilité d’une monnaie commune croît avec le nombre de participants, '
                'par les effets de réseau et la facilitation des échanges intra-zone ; '
                'sa faisabilité décroît avec ce même nombre, parce que l’hétérogénéité '
                'augmente la probabilité de chocs asymétriques. L’optimalité se situe '
                'entre les deux.'),
            mec('Le critère de Mundell : la mobilité des facteurs',
                'Choc asymétrique : chômage dans le pays A, pénurie de main-d’œuvre '
                'dans le pays B → migration des travailleurs de A vers B → chômage ↓ en '
                'A et tensions inflationnistes ↓ en B. L’ajustement passe par les '
                'quantités, dans un cadre keynésien à prix fixes.'),
            mec('Le critère de McKinnon : l’ouverture commerciale',
                'Économie très ouverte → dévaluation → prix des importations ↑ → coûts '
                'de production et prix domestiques ↑ → gains de compétitivité-prix '
                'érodés. L’instrument de change étant peu efficace, son abandon est peu '
                'coûteux.'),
            mec('Le critère de Kenen : la diversification productive',
                'Économie diversifiée → un choc sectoriel ne touche qu’une part limitée '
                'de la production → amortissement ; économie spécialisée → le même choc '
                'frappe l’essentiel de l’activité → récession.'),
            mec('L’endogénéité de l’optimalité',
                'Monnaie unique → échanges intra-zone ↑ → interdépendance ↑ → '
                'synchronisation des cycles ↑ → probabilité de chocs asymétriques ↓. '
                'Frankel et Rose en déduisent qu’une zone peut devenir optimale après '
                'coup.'),
            mec('L’objection de Krugman par l’agglomération',
                'Intégration ↑ → spécialisation territoriale ↑ → hétérogénéité '
                'productive ↑ → probabilité de chocs asymétriques ↑. Les effets '
                'd’agglomération renforcent les avantages initiaux et peuvent donc '
                'aggraver la sous-optimalité.'),
        ],
        'args': [
            arg('La zone euro n’est pas une zone monétaire optimale',
                'un seul des trois critères — l’ouverture commerciale — est '
                'correctement rempli, la mobilité du travail restant faible et la '
                'diversification inégale',
                'le constat ne dit rien de ce qu’il faudrait faire : il peut conduire '
                'à réclamer la sortie comme à réclamer l’approfondissement'),
            arg('L’optimalité peut être endogène',
                'si la monnaie unique accroît assez les échanges pour synchroniser les '
                'cycles, les critères peuvent être remplis après l’entrée',
                'Krugman montre que l’intégration peut au contraire spécialiser les '
                'territoires et creuser les écarts : l’endogénéité joue dans les deux '
                'sens'),
            arg('Ce qui manque est moins l’homogénéité que les amortisseurs',
                'l’exemple des régions françaises le montre : une zone hétérogène tient '
                'si elle dispose de la mobilité du travail et de transferts budgétaires',
                'un budget européen plafonné autour de 1 % du RNB ne permet pas de '
                'jouer ce rôle, et l’approfondissement budgétaire se heurte à des '
                'obstacles politiques'),
        ],
        'crit': [
            crit('La zone euro n’aurait pas dû être constituée, puisqu’elle ne '
                 'remplissait pas les critères d’optimalité.',
                 'C’est la lecture que Joseph Stiglitz développe en 2016 : la '
                 'conception de la monnaie unique n’aurait pas tenu compte de '
                 'l’hétérogénéité des économies, d’où sa proposition de « clubs '
                 'monétaires » regroupant des économies homogènes.',
                 'L’objection a une limite pratique redoutable : à quel club la France '
                 'devrait-elle appartenir ? Jérôme Creel et Francesco Saraceno '
                 'répondent autrement — « l’euro a vingt ans et il s’agirait de '
                 'grandir » — en plaidant pour l’approfondissement plutôt que pour la '
                 'recomposition.'),
            crit('L’optimalité serait endogène : l’union monétaire créerait elle-même '
                 'ses conditions de fonctionnement.',
                 'Paul Krugman objecte dès 1993, au nom de la nouvelle économie '
                 'géographique : l’intégration favorise la spécialisation '
                 'territoriale par les effets d’agglomération, donc accroît '
                 'l’hétérogénéité productive.',
                 'Les faits de la première décennie de l’euro donnent raison aux deux '
                 'thèses à la fois : les niveaux de vie ont convergé, les structures '
                 'productives ont divergé. L’endogénéité joue, mais dans les deux '
                 'sens.'),
        ],
        'aut': [
            aut('Robert Mundell',
                'La mobilité des facteurs de production rend une zone monétaire '
                'optimale, car elle permet d’absorber les chocs asymétriques sans '
                'recourir au taux de change.',
                '« A Theory of Optimum Currency Areas » (1961)'),
            aut('Ronald McKinnon',
                'Plus une économie est ouverte, moins la dévaluation lui est utile : '
                'renoncer à sa monnaie coûte donc d’autant moins que son taux '
                'd’ouverture est élevé.',
                '« Optimum Currency Areas » (1963)'),
            aut('Peter Kenen',
                'Une économie diversifiée est moins vulnérable aux chocs sectoriels : '
                'la diversification productive est un critère d’optimalité à part '
                'entière.',
                '« The Theory of Optimum Currency Areas: An Eclectic View » (1969)'),
            aut('Jeffrey Frankel',
                'Les critères d’optimalité sont endogènes : l’intégration monétaire '
                'crée elle-même, par l’intensification des échanges, une partie des '
                'conditions de son bon fonctionnement.',
                '« The Endogeneity of the Optimum Currency Area Criteria » (1998), avec '
                'Andrew Rose'),
            aut('Paul Krugman',
                'L’intégration favorise la spécialisation territoriale par les effets '
                'd’agglomération : elle peut donc rendre les économies plus vulnérables '
                'aux chocs asymétriques, et non moins.',
                '« Lessons of Massachusetts for EMU » (1993)'),
        ],
        'faits': [
            fait('En 2013, le taux de chômage grec atteint près de 28 % alors que '
                 'l’Allemagne retrouve une situation favorable : la configuration '
                 'théorique de Mundell était réunie, l’ajustement par la mobilité n’a '
                 'pas eu lieu.',
                'Il montre que le critère de mobilité n’est pas rempli dans les faits, '
                'et pas seulement en théorie.'),
            fait('Le budget européen, NextGenerationEU compris, représente environ '
                 '1,6 % du PIB par an, contre environ 25 % du PIB pour le budget '
                 'fédéral américain.',
                'Il chiffre l’absence du second mécanisme d’absorption, les transferts '
                'budgétaires — la comparaison portant sur des institutions aux '
                'compétences très différentes.'),
            fait('Les pays entrés dans la zone euro depuis 2008 sont de petites '
                 'économies très ouvertes : Estonie, Lettonie, Lituanie, Slovaquie, '
                 'Croatie.',
                'Il illustre le critère de McKinnon : plus une économie est ouverte, '
                'moins l’abandon de sa monnaie lui coûte.'),
        ],
        'diss': [
            diss('La zone euro est-elle une zone monétaire optimale ?',
                 'Ne pas répondre par oui ou par non : examiner les trois critères un à '
                 'un, puis la question de l’endogénéité, puis celle des mécanismes de '
                 'substitution.',
                 'Un critère rempli sur trois, mais l’optimalité est moins une '
                 'propriété des économies qu’une affaire d’institutions : ce qui '
                 'manque à la zone euro, ce n’est pas la ressemblance, ce sont les '
                 'amortisseurs.',
                 'Les régions françaises, très hétérogènes, forment une zone monétaire '
                 'viable grâce à la mobilité et au budget national.'),
            diss('L’intégration monétaire rapproche-t-elle les économies ?',
                 'Opposer frontalement Frankel et Rose à Krugman, puis trancher par '
                 'les faits de la première décennie de l’euro.',
                 'Elle a rapproché les niveaux de vie et éloigné les structures '
                 'productives : la convergence nominale a masqué une divergence '
                 'réelle.',
                 'Entre 1999 et 2007, le rattrapage irlandais, espagnol et grec '
                 's’accompagne d’une dégradation des coûts salariaux unitaires du Sud.'),
        ],
    },
    apports=[
        ap('29', 'La zone euro n’est pas une zone monétaire optimale',
           'La zone euro n’est pas une zone monétaire optimale',
           'L’introduction du chapitre pose le problème avant de le traiter : la zone '
           'euro réunit des économies hétérogènes privées à la fois du taux directeur '
           'national et du taux de change, sans disposer des mécanismes d’absorption '
           'qui permettraient de s’en passer.',
           'À placer en ouverture de partie : c’est la formulation la plus courte du '
           'problème, et elle évite de commencer par les auteurs avant d’avoir énoncé '
           'la difficulté qu’ils cherchent à résoudre.'),
        ap('29', 'F. La zone euro constitue une zone monétaire non optimale',
           'Les trois critères et leur bilan',
           'Le cours expose les trois critères dans leur ordre historique et conclut '
           'par un tableau de synthèse : Mundell 1961, faiblement respecté ; McKinnon '
           '1963, relativement bien respecté ; Kenen 1969, partiellement respecté. '
           'L’exemple des régions françaises montre au passage que l’homogénéité '
           'n’est pas la condition : la mobilité et les transferts le sont.',
           'C’est la matière d’une sous-partie entière. Le tableau fournit la '
           'conclusion nuancée qu’on attend : non pas « la zone euro n’aurait jamais '
           'dû exister », mais « elle fonctionne avec un seul amortisseur sur trois ».'),
        ap('29', 'L’intégration monétaire peut-elle rendre une zone monétaire plus optimale ?',
           'Frankel et Rose contre Krugman',
           'Le chapitre met face à face l’endogénéité de l’optimalité et les effets '
           'd’agglomération, et fournit un tableau d’opposition ligne à ligne : '
           'interdépendance contre spécialisation, cycles qui se rapprochent contre '
           'structures qui divergent.',
           'C’est le moyen de dépasser le simple constat. En dissertation, cette '
           'opposition fait la transition entre un premier temps descriptif et un '
           'second temps explicatif, et elle se tranche par les faits de la première '
           'décennie de l’euro.'),
        ap('29', 'M. La zone euro peut-elle gagner en optimalité ?',
           'Ce qui manquerait pour gagner en optimalité',
           'Le cours transforme le diagnostic en programme : hétérogénéité persistante, '
           'budget européen trop faible pour stabiliser, mobilité du travail '
           'insuffisante — et il précise que l’harmonisation sociale lève des '
           'obstacles à la mobilité, donc sert directement le critère de Mundell.',
           'Utilisable comme troisième partie : la sous-optimalité n’est pas une '
           'fatalité, mais sa correction suppose des transferts de souveraineté que '
           'les États refusent. On tient là le lien entre l’Europe sociale et '
           'l’Europe monétaire.'),
    ],
)

# ============================================== n21-convergence-europeenne
dossier(
    'n21-convergence-europeenne',
    etat='redige',
    court=(
        'Rapprochement des économies européennes, qu’il faut dédoubler : convergence '
        'nominale des prix, des taux et des finances publiques, visée par Maastricht ; '
        'convergence réelle des niveaux de vie et de la productivité, visée par la '
        'cohésion. Les deux peuvent évoluer en sens contraire.'
    ),
    defi=(
        'La convergence européenne désigne le rapprochement des économies des États '
        'membres. Le chapitre 9 de 2ᵉ année impose d’en distinguer deux formes. La '
        'convergence nominale porte sur l’inflation, les taux d’intérêt et les finances '
        'publiques : ce sont les critères de Maastricht, conçus comme conditions '
        'd’entrée dans l’union monétaire. La convergence réelle porte sur les niveaux de '
        'vie, la productivité et les structures productives : c’est l’objectif de la '
        'politique de cohésion. Rien ne garantit que les deux aillent de pair, et la '
        'première décennie de l’euro montre qu’elles peuvent diverger.'
    ),
    expl=(
        'La notion n’a d’intérêt que dédoublée, et c’est le premier apport du chapitre 9 '
        'de 2ᵉ année. Les critères de Maastricht sont des critères de convergence '
        'nominale : une inflation ne dépassant pas de plus de 1,5 point celle des trois '
        'États les plus stables, des taux longs ne dépassant pas de plus de 2 points '
        'ceux des États de référence, deux ans au moins dans le mécanisme de change, un '
        'déficit public de référence de 3 % du PIB et une dette de 60 %. Leur logique '
        'est défendable : la convergence des inflations limite les divergences de '
        'compétitivité-prix, celle des taux rapproche les conditions de financement, la '
        'discipline budgétaire protège la politique monétaire commune. Mais le cours '
        'avertit aussitôt : ces critères ne garantissent ni la convergence des '
        'structures productives, ni celle des niveaux de vie. L’Espagne les respectait '
        'en 2007 — dette publique à 36 % du PIB — tout en accumulant une dette privée '
        'considérable et un déficit courant proche de 10 % du PIB. La convergence '
        'réelle, elle, est l’affaire de la politique de cohésion : une région dont le '
        'PIB par habitant est inférieur à 75 % de la moyenne européenne bénéficie de '
        'financements renforcés, par le FEDER créé en 1975 et par la Banque européenne '
        'd’investissement créée en 1958. Et les résultats existent : entre 2007 et 2024, '
        'le PIB par habitant en parité de pouvoir d’achat progresse de 53 % en moyenne '
        'dans la zone euro et de 140 % dans les pays d’Europe centrale et orientale. La '
        'Pologne est l’étude de cas du chapitre : d’environ 52 % de la moyenne '
        'européenne en 2004 à près de 80 % aujourd’hui, avec environ 80 % de ses '
        'exportations dirigées vers l’Union et l’équivalent de 2 % de son PIB en aides '
        'européennes. Un point y est décisif pour la dissertation : la Pologne a '
        'conservé le zloty. La convergence réelle n’est donc pas un effet de la monnaie '
        'unique — elle vient de l’accès au marché intérieur et des fonds structurels. '
        'Vient alors le paradoxe central. La première décennie de l’euro associe un '
        'rattrapage rapide des niveaux de vie au Sud et une divergence des structures '
        'productives : les salaires y progressent plus vite que la productivité, donc '
        'les coûts salariaux unitaires augmentent, donc la compétitivité-prix se '
        'dégrade, pendant que l’Allemagne et les Pays-Bas accumulent des excédents par '
        'la modération salariale. Convergence des revenus, divergence des appareils '
        'productifs : les deux mouvements sont simultanés, et c’est le second qui '
        'prépare la crise. Le chapitre ajoute deux divergences que l’on oublie souvent. '
        'Les divergences fiscales et sociales, d’abord : les écarts de prélèvements '
        'nourrissent une concurrence entre territoires qui améliore l’attractivité de '
        'chacun tout en réduisant collectivement les capacités de financement. Les '
        'divergences régionales ensuite, puisque Krugman rappelle que l’intégration '
        'peut concentrer les activités là où elles sont déjà. Enfin, le chapitre relie '
        'la convergence à ses conséquences politiques : l’hétérogénéité qui subsiste '
        'complique la conduite des politiques communes, puisqu’une politique monétaire '
        'unique est nécessairement inadaptée aux extrêmes de la distribution.'
    ),
    ch=['29'],
    voisins=['n21-zone-monetaire-optimale', 'n21-uem', 'n21-chocs-asymetriques'],
    add={
        'mec': [
            mec('Convergence nominale et convergence réelle',
                'La première porte sur l’inflation, les taux d’intérêt et les finances '
                'publiques — ce sont les critères de Maastricht ; la seconde sur les '
                'niveaux de vie, la productivité et les structures productives — c’est '
                'l’objet de la politique de cohésion. Les deux peuvent évoluer en sens '
                'opposé.'),
            mec('Le rattrapage par la cohésion',
                'Transferts européens vers les régions les moins développées → '
                'financement des infrastructures et des investissements productifs → '
                'attractivité des territoires ↑ → activité et niveau de vie ↑. Le seuil '
                'd’éligibilité est un PIB par habitant inférieur à 75 % de la moyenne '
                'de l’Union.'),
            mec('La convergence des revenus peut masquer une divergence productive',
                'Rattrapage financé de l’extérieur → demande intérieure ↑ → salaires '
                'progressant plus vite que la productivité → coûts salariaux unitaires '
                '↑ → compétitivité-prix ↓ → appareil exportateur fragilisé, alors même '
                'que le PIB par habitant se rapproche de la moyenne.'),
        ],
        'faits': [
            fait('Le PIB par habitant polonais passe d’environ 52 % de la moyenne '
                 'européenne en 2004 à près de 80 % aujourd’hui, alors que la Pologne a '
                 'conservé le zloty.',
                'Il sépare l’effet du marché intérieur et des fonds structurels de '
                'celui de la monnaie unique : la convergence réelle ne suppose pas '
                'l’euro.'),
            fait('Entre 2007 et 2024, le PIB par habitant en parité de pouvoir d’achat '
                 'progresse de 53 % en moyenne dans la zone euro et de 140 % dans les '
                 'pays d’Europe centrale et orientale.',
                'Il atteste que la politique de cohésion a produit une convergence '
                'réelle mesurable, ce qui nuance la thèse d’une Europe purement '
                'divergente.'),
            fait('En 2007, l’Espagne respecte les critères budgétaires — dette publique '
                 'd’environ 36 % du PIB — tout en présentant un déficit courant proche '
                 'de 10 % du PIB.',
                'Il montre qu’une convergence nominale réussie peut coexister avec des '
                'déséquilibres réels majeurs, et justifie l’élargissement de la '
                'surveillance européenne après 2011.'),
        ],
        'args': [
            arg('La politique de cohésion a produit une convergence réelle',
                'les transferts financent infrastructures et capital humain dans les '
                'régions dont le PIB par habitant est inférieur à 75 % de la moyenne, '
                'et le rattrapage des pays d’Europe centrale et orientale est '
                'mesurable',
                'la convergence entre pays peut s’accompagner d’une divergence entre '
                'régions à l’intérieur de chaque pays, les effets d’agglomération '
                'concentrant les activités là où elles sont déjà'),
            arg('Les critères de Maastricht n’assurent pas la convergence réelle',
                'ils portent sur l’inflation, les taux d’intérêt et les finances '
                'publiques, et l’Espagne les respectait en 2007 tout en accumulant une '
                'dette privée considérable',
                'ce n’était pas leur objet : ils visaient à rendre viable une politique '
                'monétaire unique, non à égaliser les niveaux de vie — la critique '
                'porte plutôt sur l’absence d’un second jeu de critères, que la '
                'surveillance macroéconomique de 2011 est venue combler'),
        ],
        'aut': [
            aut('Bela Balassa',
                'L’intégration économique se mesure par degrés, et l’élargissement '
                'géographique ne dit rien de l’approfondissement : une Union plus '
                'vaste n’est pas une Union plus intégrée.',
                'The Theory of Economic Integration (1961)'),
            aut('François Perroux',
                'L’extension géographique de l’Europe se paie d’une perte d’intensité '
                'de son intégration, parce que chaque adhésion accroît l’hétérogénéité '
                'à surmonter.',
                '« Gagnant en extension, l’Europe perd en intensité » (1974)'),
        ],
        'crit': [
            crit('L’intégration européenne serait d’abord un facteur de convergence.',
                 'Paul Krugman objecte que l’intégration favorise la spécialisation '
                 'territoriale : les effets d’agglomération renforcent les avantages '
                 'initiaux et peuvent donc creuser les écarts productifs entre '
                 'territoires.',
                 'Les deux mouvements ont été simultanés entre 1999 et 2007 : '
                 'convergence des niveaux de vie et divergence des structures '
                 'productives. La réponse n’est donc pas de trancher, mais de '
                 'distinguer ce qui converge de ce qui diverge.'),
        ],
        'diss': [
            diss('L’intégration européenne est-elle un facteur de convergence ?',
                 'Dédoubler la notion dès l’analyse des termes : convergence nominale '
                 'ou réelle, convergence des revenus ou des structures.',
                 'Elle a produit une convergence des niveaux de vie, notamment à '
                 'l’Est, et une divergence des appareils productifs, notamment au Sud '
                 'pendant la première décennie de l’euro.',
                 'La Pologne converge avec le zloty ; l’Espagne et la Grèce convergent '
                 'en revenu tout en perdant en compétitivité.'),
        ],
    },
    apports=[
        ap('29', 'C. L’intégration européenne : facteur de convergence ou de divergence ?',
           'Convergence ou divergence : la question posée frontalement',
           'Le cours traite la question en trois temps — une intégration favorable au '
           'rattrapage, une intégration qui peut renforcer les divergences productives, '
           'des divergences fiscales et sociales — et conclut que les deux mouvements '
           'sont simultanés, non successifs.',
           'C’est le plan tout fait d’une partie de dissertation. La formule à retenir : '
           'l’intégration peut rapprocher les niveaux de vie tout en éloignant les '
           'structures productives.'),
        ap('29', 'Le traité de Maastricht et le Pacte de stabilité et de croissance',
           'Les critères de Maastricht sont des critères nominaux',
           'Le cours liste les cinq critères, en expose la logique, puis avertit '
           'explicitement qu’ils ne garantissent ni la convergence des structures '
           'productives ni celle des niveaux de vie.',
           'C’est l’argument central contre l’idée que l’entrée dans l’euro suffisait à '
           'garantir la soutenabilité : l’Espagne respectait les critères budgétaires en '
           '2007 et a connu l’une des crises les plus violentes de la zone.'),
        ap('29', 'K. Étude de cas — La Pologne : un exemple de rattrapage économique réussi',
           'La Pologne, un rattrapage réussi hors de la zone euro',
           'L’étude de cas détaille le rattrapage polonais — de 52 à près de 80 % de la '
           'moyenne européenne, 80 % des exportations vers l’Union, environ 2 % du PIB '
           'en aides européennes — et souligne que la Pologne a conservé le zloty, dont '
           'la dépréciation a soutenu sa compétitivité en 2008.',
           'C’est l’exemple le plus utile du chapitre, parce qu’il isole les causes : il '
           'permet d’attribuer la convergence au marché intérieur et aux fonds '
           'structurels plutôt qu’à la monnaie unique, et de nuancer les promesses '
           'd’Emerson sur l’euro.'),
        ap('29', 'G. La première décennie de l’euro se caractérise par une croissance déséquilibrée',
           'Le paradoxe de la première décennie de l’euro',
           'Le cours démonte l’enchaînement : rattrapage financé de l’extérieur, bulles '
           'immobilières alimentées par l’intégration financière, taux réels plus bas là '
           'où l’inflation est plus forte, coûts salariaux unitaires dégradés au Sud et '
           'excédents accumulés au Nord par la modération salariale.',
           'À mobiliser pour la nuance décisive : les niveaux de vie convergent pendant '
           'que les structures divergent. C’est ce second mouvement qui explique que la '
           'crise de 2008, choc symétrique, soit devenue une crise asymétrique de la '
           'zone euro.'),
    ],
)

# ================================================================= n21-uem
dossier(
    'n21-uem',
    ch=['29'],
    add={
        'mec': [
            mec('Les trois phases du rapport Delors',
                'Première phase, 1990-1993 : organiser la convergence, avec les '
                'critères de Maastricht. Deuxième phase, 1994-1998 : préparer les '
                'institutions et instituer le Pacte de stabilité et de croissance. '
                'Troisième phase, 1999-2002 : fixation irrévocable des taux de '
                'conversion, politique monétaire unique, puis mise en circulation des '
                'billets et des pièces.'),
            mec('De la condition d’entrée à la contrainte durable',
                'Le Pacte de stabilité et de croissance de 1997 transforme la '
                'discipline budgétaire : elle n’est plus seulement une condition '
                'd’admission dans l’union monétaire, elle devient une obligation '
                'permanente, assortie d’un volet préventif et d’un volet correctif.'),
        ],
        'aut': [
            aut('Jacques Delors',
                'La construction de l’Union économique et monétaire doit être '
                'progressive et séquencée : la convergence des économies précède '
                'l’unification monétaire, qui précède elle-même l’euro fiduciaire.',
                'Rapport Delors (1989)'),
        ],
        'faits': [
            fait('Le 1ᵉʳ janvier 1999, les taux de conversion sont irrévocablement '
                 'fixés et la politique monétaire unique entre en vigueur ; les billets '
                 'et les pièces ne circulent qu’à partir du 1ᵉʳ janvier 2002.',
                'Il permet de dater correctement la naissance de l’euro, en '
                'distinguant l’euro scriptural de l’euro fiduciaire.'),
        ],
    },
    apports=[
        ap('29', 'B. Le rapport Delors organise la construction de l’UEM en trois étapes',
           'Les trois phases du rapport Delors',
           'Le chapitre donne à l’UEM sa chronologie précise et sa logique : convergence '
           'd’abord, institutions et discipline budgétaire ensuite, monnaie enfin. Il '
           'montre aussi comment la discipline budgétaire passe du statut de condition '
           'd’entrée à celui de contrainte permanente avec le Pacte de 1997.',
           'À mobiliser pour éviter la présentation en bloc de l’UEM : le séquencement '
           'explique pourquoi l’union monétaire a précédé toute union budgétaire, et '
           'donc l’asymétrie institutionnelle dont tout le reste découle.'),
        ap('29', 'Béla Balassa : les cinq étapes de l’intégration économique',
           'Où l’Union européenne se situe dans l’échelle de Balassa',
           'Le cours situe l’Union entre le quatrième et le cinquième degré : elle a '
           'unifié sa monnaie sans unifier ses budgets. Il insiste sur le fait que la '
           'progression n’est ni automatique ni historiquement inéluctable, tout en '
           'décrivant l’engrenage : marché commun → interdépendance ↑ → besoin de '
           'coordination monétaire → union monétaire → besoin de coordination '
           'budgétaire.',
           'C’est la façon la plus nette de poser la question « faut-il approfondir ? » : '
           'l’engrenage rend le fédéralisme budgétaire logique sans le rendre '
           'politiquement acquis.'),
        ap('29', 'A. L’Union économique et monétaire se construit à partir des difficultés des changes fixes',
           'L’UEM comme réponse à l’échec des changes fixes',
           'Le chapitre montre que l’union monétaire ne naît pas d’un projet abstrait '
           'mais de l’échec répété du serpent monétaire de 1972 et du SME de 1979, que '
           'l’hétérogénéité des inflations et la libéralisation des capitaux rendaient '
           'intenables.',
           'Argument de genèse très utile : l’euro se comprend comme la seule façon de '
           'tenir ensemble stabilité des changes et liberté des capitaux, une fois '
           'admise l’impossibilité du triangle de Mundell.'),
    ],
)

# =================================================== n21-chocs-asymetriques
dossier(
    'n21-chocs-asymetriques',
    ch=['29'],
    add={
        'mec': [
            mec('Pourquoi la réponse dépend du type de choc',
                'Un choc symétrique — la crise financière de 2008, la crise sanitaire '
                'de 2020 — appelle la politique monétaire commune, éventuellement '
                'complétée par des politiques budgétaires coordonnées. Un choc '
                'asymétrique ne peut être traité que par la politique budgétaire '
                'nationale, puisque la BCE ne peut pas différencier son taux directeur '
                'selon les pays.'),
            mec('Comment l’hétérogénéité transforme un choc symétrique en choc asymétrique',
                'La crise de 2008 frappe toutes les économies européennes, mais ses '
                'effets diffèrent selon l’endettement privé accumulé, la dépendance au '
                'secteur immobilier et la situation des finances publiques : le même '
                'choc produit une récession ordinaire au Nord et une crise de '
                'financement au Sud.'),
        ],
        'faits': [
            fait('En 2013, le chômage grec atteint près de 28 % tandis que l’Allemagne '
                 'retrouve une situation favorable et connaît des tensions de '
                 'recrutement.',
                'Il donne la mesure d’un choc asymétrique non absorbé, dans la '
                'configuration même que Mundell décrivait comme résoluble par la '
                'mobilité.'),
        ],
    },
    apports=[
        ap('29', 'Chocs symétriques et chocs asymétriques',
           'La définition et le tableau des réponses',
           'Le cours définit les deux types de chocs et leur associe un instrument : '
           'monétaire commun pour le symétrique, budgétaire national pour '
           'l’asymétrique. La répartition découle du régime de change propre à chaque '
           'échelle, non d’une préférence doctrinale.',
           'C’est la justification à donner avant toute discussion du policy mix '
           'européen : sans elle, la répartition des instruments paraît arbitraire.'),
        ap('29', 'L’hétérogénéité transforme le choc symétrique en choc asymétrique',
           'Un choc commun aux effets divergents',
           'Le chapitre démontre qu’un choc symétrique peut devenir asymétrique par le '
           'seul jeu des fragilités accumulées : l’Espagne respectait les critères '
           'budgétaires, la Grèce cumulait dette publique, déficit courant et dette '
           'privée en progression.',
           'Argument décisif pour une dissertation sur les crises de la zone euro : il '
           'interdit d’opposer simplement « pays vertueux » et « pays laxistes », '
           'puisque c’est la structure des économies, et pas seulement leur discipline, '
           'qui a fait diverger les trajectoires.'),
        ap('29', 'Pour Mundell, la mobilité des facteurs permet d’absorber les chocs asymétriques',
           'Le mécanisme d’absorption par la mobilité, et ses limites',
           'Le cours détaille le mécanisme pays A / pays B, précise que Mundell raisonne '
           'à prix fixes — l’ajustement passe par les quantités — puis recense les '
           'obstacles européens : langue, culture, reconnaissance des diplômes, '
           'portabilité des droits sociaux.',
           'À mobiliser pour expliquer pourquoi un choc asymétrique se traduit en '
           'chômage durable dans la zone euro là où il se résorberait par la migration '
           'aux États-Unis.'),
    ],
)

# ====================================================== n21-marche-commun
dossier(
    'n21-marche-commun',
    ch=['29'],
    add={
        'faits': [
            fait('Selon le FMI, les barrières non tarifaires qui subsistent au sein de '
                 'l’Union européenne représentent un équivalent tarifaire d’environ '
                 '44 % pour les échanges de biens et 110 % pour les échanges de '
                 'services.',
                'Il chiffre l’inachèvement du marché commun près de quarante ans après '
                'l’Acte unique, et désigne les services comme le principal gisement '
                'd’intégration restant.'),
        ],
        'mec': [
            mec('Comment la fragmentation pèse sur la taille des entreprises',
                'Différences réglementaires → coûts administratifs et coûts '
                'd’adaptation ↑ ; fragmentation des marchés → débouchés limités → '
                'volumes de production plus faibles → économies d’échelle limitées → '
                'coûts unitaires relativement élevés. C’est l’un des mécanismes du '
                'décrochage européen.'),
        ],
    },
    apports=[
        ap('29', 'Une intégration insuffisante des marchés européens',
           'Le marché commun reste inachevé, surtout pour les services',
           'Le chapitre chiffre les barrières non tarifaires intra-européennes en '
           'équivalent tarifaire — 44 % pour les biens, 110 % pour les services — et en '
           'tire deux conséquences : des coûts d’adaptation élevés et des économies '
           'd’échelle manquées. Il relève aussi que la libre circulation des '
           'travailleurs reste freinée par la faible portabilité des droits sociaux.',
           'C’est l’argument le plus concret pour relier le marché commun au décrochage '
           'européen : les entreprises européennes restent petites parce que leur marché '
           'domestique reste fragmenté. Le rapport Draghi en fait l’une de ses '
           'propositions majeures.'),
        ap('29', 'L’intégration des marchés européens améliore l’efficacité de l’appareil productif',
           'Ce que l’intégration apporte à l’appareil productif',
           'Le cours détaille les effets attendus de l’intégration : fragmentation des '
           'processus productifs qui abaisse les coûts, concurrence domestique qui '
           'maintient la pression sur les entreprises, gains pour les consommateurs.',
           'Utile en première partie, avant de nuancer : ces gains supposent un marché '
           'réellement intégré, ce que les barrières non tarifaires démentent en partie.'),
    ],
)

# ==================================================== n21-union-douaniere
dossier(
    'n21-union-douaniere',
    ch=['29'],
    apports=[
        ap('29', 'Béla Balassa : les cinq étapes de l’intégration économique',
           'L’union douanière dans l’échelle de Balassa',
           'Le chapitre replace l’union douanière comme deuxième degré d’intégration : '
           'elle ajoute à la zone de libre-échange un tarif extérieur commun, ce qui '
           'dispense de contrôler l’origine des marchandises mais oblige à négocier la '
           'politique commerciale en commun.',
           'À utiliser pour montrer que chaque degré d’intégration crée le besoin du '
           'suivant : le tarif extérieur commun est le premier transfert de '
           'souveraineté de la construction européenne.'),
        ap('29', 'Les grandes étapes de la construction européenne',
           'Onze ans entre le traité de Rome et l’union douanière',
           'La chronologie du cours montre que l’union douanière n’est achevée qu’en '
           '1968, onze ans après le traité de Rome, et que le marché commun devra être '
           'relancé par l’Acte unique de 1986.',
           'C’est le meilleur appui factuel de la formule de Perroux : « Gagnant en '
           'extension, l’Europe perd en intensité. » L’intégration est lente même quand '
           'elle est voulue.'),
    ],
)

# ====================================================== n21-regionalisation
dossier(
    'n21-regionalisation',
    ch=['29'],
    add={
        'args': [
            arg('L’élargissement peut freiner l’approfondissement',
                'chaque adhésion accroît l’hétérogénéité, multiplie les intérêts à '
                'concilier dans les domaines restés soumis à l’unanimité et augmente '
                'les besoins de convergence financés par un budget plafonné',
                'la thèse doit être nuancée : la politique de cohésion a produit une '
                'convergence réelle mesurable, et chaque élargissement a été accompagné '
                'd’une réforme institutionnelle'),
        ],
    },
    apports=[
        ap('29', 'Une tension entre élargissement et approfondissement',
           'Extension contre intensité',
           'Le chapitre formalise la tension que résume François Perroux en 1974 — '
           '« Gagnant en extension, l’Europe perd en intensité » — et la documente : '
           'hétérogénéité accrue, décisions à l’unanimité plus difficiles, besoins de '
           'convergence croissants pour un budget inchangé.',
           'C’est la distinction qui structure toute dissertation sur la '
           'régionalisation européenne : largeur et profondeur de l’intégration ne '
           'progressent pas ensemble, et peuvent se contrarier.'),
        ap('29', 'Les futurs élargissements : entre attractivité et nouveaux défis',
           'Ce que les élargissements à venir engagent',
           'Le cours montre que l’attractivité de l’Union reste intacte — la '
           'candidature ukrainienne en témoigne — mais que chaque adhésion pose la '
           'question du budget, de la décision à l’unanimité et de la solidarité '
           'financière.',
           'Exemple contemporain à mobiliser pour sortir d’un traitement purement '
           'historique de la régionalisation.'),
    ],
)

# ================================================ n21-coordination-politiques
dossier(
    'n21-coordination-politiques',
    ch=['29'],
    add={
        'mec': [
            mec('L’externalité budgétaire dans une union monétaire',
                'Relance budgétaire excessive dans un État → demande globale ↑ → '
                'tensions sur les capacités de production → inflation ↑. La BCE ne '
                'pouvant pas relever ses taux pour ce seul pays, elle choisit entre '
                'freiner des économies sans surchauffe et laisser filer l’inflation : '
                'la décision d’un État pèse sur tous les autres.'),
            mec('Le passager clandestin budgétaire',
                'Un État mène une politique restrictive pendant que ses partenaires '
                'soutiennent leur demande → leurs importations de ses produits ↑ → son '
                'activité est soutenue sans effort budgétaire propre. Mais si tous '
                'adoptent cette stratégie, la demande européenne recule et chacun perd '
                'ses débouchés.'),
        ],
        'args': [
            arg('La coordination est nécessaire parce que les politiques nationales '
                'produisent des externalités',
                'dans une union monétaire, le déficit d’un État affecte le taux '
                'directeur commun, les primes de risque des autres et leurs débouchés '
                'commerciaux',
                'la coordination par des règles uniformes peut être procyclique : les '
                'consolidations simultanées de 2010-2012 ont réduit la demande '
                'européenne de chacun'),
        ],
    },
    apports=[
        ap('29', 'Les politiques budgétaires nationales sont encadrées par des règles européennes',
           'Pourquoi encadrer, et à quel prix',
           'Le chapitre expose les externalités budgétaires d’une union monétaire : une '
           'relance excessive dans un pays contraint la banque centrale commune, et des '
           'orientations divergentes creusent les déséquilibres courants, qu’un État '
           'privé de politique monétaire ne peut plus financer par ses propres moyens.',
           'C’est la justification économique de la coordination, qu’il faut poser avant '
           'd’en critiquer les modalités. Elle évite de réduire les règles européennes à '
           'une préférence idéologique pour l’austérité.'),
        ap('29', 'Exemple — L’Allemagne au début des années 2000',
           'Le passager clandestin budgétaire',
           'Le cours illustre le comportement de passager clandestin : une politique '
           'restrictive bénéficie de la demande soutenue par les partenaires, mais '
           'généralisée elle réduit les débouchés de tous. Il avertit cependant qu’un '
           'excédent public ne suffit pas à prouver un tel comportement.',
           'Exemple à double détente en dissertation : il démontre l’intérêt de la '
           'coordination sans tomber dans le procès d’intention, grâce à la mise en '
           'garde du cours.'),
        ap('29', 'G. Le principe de subsidiarité et la coordination des politiques économiques',
           'Subsidiarité et méthode ouverte de coordination',
           'Le chapitre explique où s’arrête la compétence européenne et ce qui prend le '
           'relais : des objectifs communs, des indicateurs partagés et la comparaison '
           'des résultats, sans contrainte juridique. L’objectif de 3 % du PIB consacré '
           'à la R&D, fixé par la stratégie de Lisbonne et jamais atteint — environ '
           '2,3 % —, en montre la limite.',
           'À mobiliser pour expliquer pourquoi la coordination est faible là où elle '
           'serait la plus utile : la subsidiarité réserve aux États le social et le '
           'fiscal, où la méthode ouverte ne dispose d’aucune sanction.'),
    ],
)

# ================================================ n21-biens-publics-mondiaux
dossier(
    'n21-biens-publics-mondiaux',
    ch=['29'],
    add={
        'mec': [
            mec('Le bien public européen et son problème de coordination',
                'Un bien public européen produit des bénéfices qui dépassent les '
                'frontières nationales : chaque État profite des dépenses de ses '
                'partenaires, ce qui incite chacun à attendre, et la production '
                'collective reste inférieure au niveau souhaitable. Transition '
                'écologique, innovation, défense et santé relèvent de cette catégorie.'),
        ],
        'faits': [
            fait('Les besoins identifiés dépassent largement les moyens communs : '
                 'environ 620 milliards d’euros par an jusqu’en 2030 pour la transition '
                 'écologique selon la Commission, 750 à 800 milliards supplémentaires '
                 'par an selon le rapport Draghi, pour un projet de budget européen de '
                 '2 000 milliards sur sept ans.',
                'Il chiffre l’écart entre les ambitions européennes et les ressources '
                'communes, sans qu’il faille additionner mécaniquement des estimations '
                'qui se recoupent.'),
        ],
    },
    apports=[
        ap('29', 'La multiplication des chocs d’offre impose de repenser les politiques économiques',
           'Les biens publics européens',
           'Le chapitre transpose la notion de bien public mondial à l’échelle '
           'européenne et en nomme les domaines : transition écologique, innovation et '
           'politique industrielle, défense, santé. Il souligne que leur production '
           'répond à un double objectif de souveraineté et de compétitivité.',
           'C’est l’échelon manquant entre le bien public mondial et la politique '
           'nationale : il permet de montrer qu’un même raisonnement de passager '
           'clandestin joue entre États membres, et pas seulement entre grandes '
           'puissances.'),
        ap('29', 'Un décalage entre les ambitions européennes et les moyens financiers',
           'Des ambitions sans financement à la hauteur',
           'Le cours met en regard les besoins estimés et les instruments disponibles, '
           'et explique le blocage : chaque pays bénéficie des dépenses de ses '
           'partenaires, donc préfère attendre, et les États refusent d’augmenter '
           'fortement les ressources communes.',
           'Argument de conclusion : le problème des biens publics européens n’est pas '
           'cognitif mais institutionnel, puisque l’Union reconnaît les besoins sans se '
           'donner les moyens de les financer.'),
    ],
)

# ================================================= n21-monnaie-internationale
dossier(
    'n21-monnaie-internationale',
    ch=['29'],
    add={
        'mec': [
            mec('Pourquoi l’Europe tire peu parti du statut international de l’euro',
                'Épargne européenne abondante → marchés de capitaux fragmentés et '
                'offre d’actifs sûrs limitée → placements orientés vers les actifs '
                'étrangers, notamment américains → le privilège financier associé à '
                'l’émission d’une monnaie internationale reste largement inexploité.'),
        ],
        'faits': [
            fait('Les actifs des fonds de pension représentent environ 22 % du PIB dans '
                 'l’Union européenne, contre environ 155 % aux États-Unis.',
                'Il explique une partie du déficit européen d’actifs sûrs et de '
                'capital-risque : l’épargne existe, mais elle n’est pas canalisée vers '
                'le financement de long terme.'),
        ],
    },
    apports=[
        ap('29', 'L’euro permet à l’Europe de disposer d’une monnaie internationale',
           'L’euro, deuxième monnaie internationale',
           'Le cours rappelle le mécanisme d’auto-renforcement — nombre d’utilisateurs '
           '↑ → utilité de la monnaie ↑ → acceptation dans les échanges ↑ → '
           'attractivité renforcée — et situe l’euro comme deuxième grande monnaie '
           'internationale, dont la crédibilité tient au poids économique de la zone.',
           'À utiliser pour nuancer l’analyse du privilège exorbitant : la zone euro en '
           'remplit les conditions matérielles sans en recueillir les bénéfices, faute '
           'de marché d’actifs sûrs suffisamment profond.'),
        ap('29', 'Construire une véritable union des marchés des capitaux',
           'Des obligations européennes pour un marché d’actifs sûrs',
           'Le chapitre expose la proposition d’Enrico Letta dans Much More Than a '
           'Market (avril 2024) : l’émission d’obligations européennes communes '
           'développerait un marché d’actifs sûrs libellés en euros, renforcerait '
           'l’attractivité de la monnaie et permettrait à l’Union de bénéficier '
           'davantage du privilège financier d’un émetteur international.',
           'C’est le prolongement contemporain du dossier : la question n’est plus '
           '« l’euro peut-il concurrencer le dollar ? » mais « que faudrait-il pour '
           'qu’il le puisse ? ». La réponse est institutionnelle, non monétaire.'),
    ],
)

# ====================================== n21-systeme-monetaire-international
dossier(
    'n21-systeme-monetaire-international',
    ch=['29'],
    add={
        'mec': [
            mec('La réponse européenne à la fin de Bretton Woods',
                'Alors que le système monétaire international évolue vers les changes '
                'flottants après 1971, les Européens cherchent à maintenir des changes '
                'fixes entre eux : serpent monétaire en 1972, Système monétaire '
                'européen en 1979 autour de l’ECU. L’hétérogénéité des inflations et la '
                'libéralisation des capitaux feront échouer les deux dispositifs.'),
        ],
        'faits': [
            fait('En septembre 1992, les attaques spéculatives font sortir la livre '
                 'sterling du mécanisme de change européen ; en 1993, les marges de '
                 'fluctuation doivent être élargies.',
                'Il date l’échec du SME et justifie le passage à la monnaie unique : '
                'défendre des parités fixes devient impossible une fois les capitaux '
                'libres.'),
        ],
    },
    apports=[
        ap('29', 'Les Européens cherchent à préserver la stabilité des changes après Bretton Woods',
           'Le serpent, le SME et l’ECU',
           'Le chapitre déroule la séquence — 1971, suspension de la convertibilité du '
           'dollar ; 1972, serpent monétaire ; 1976, accords de la Jamaïque ; 1979, '
           'Système monétaire européen organisé autour de l’ECU — et montre que '
           'l’Europe prend le contre-pied du mouvement mondial vers le flottement.',
           'C’est le chaînon manquant entre le chapitre 7 de 2ᵉ année et la monnaie '
           'unique : le système monétaire international se défait pendant que l’Europe '
           'tente de reconstruire un ordre régional.'),
        ap('29', 'L’union monétaire permet de résoudre le triangle d’incompatibilité',
           'L’euro comme solution au triangle de Mundell',
           'Le cours montre que la monnaie unique tranche le triangle : elle conserve la '
           'stabilité des changes intra-européens et la liberté des capitaux, au prix de '
           'l’autonomie monétaire nationale, transférée aux institutions de '
           'l’Eurosystème.',
           'Formulation très efficace en dissertation : elle fait de l’euro non pas un '
           'projet politique abstrait, mais la conséquence logique d’un arbitrage '
           'impossible autrement.'),
    ],
)
