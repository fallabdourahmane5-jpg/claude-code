# -*- coding: utf-8 -*-
"""Partager une monnaie : ce que l'on gagne, ce que l'on cède, à quelles
conditions.

Sources : 2ᵉ année, chapitre 6 (régimes d'ancrage ferme, union monétaire,
dollarisation, caisse d'émission, désinflation compétitive), chapitre 5
(policy mix de la zone euro, hétérogénéité, critères de Maastricht, crises
européennes), chapitre 7 (l'euro face au dollar, fragmentation financière,
eurobonds), chapitre 8 (restructuration grecque, créanciers et devise),
chapitre 4 (étapes de Balassa, union économique et monétaire).
"""

from vz_base import nd, ln, v

N = [
    nd('question', 'Que gagne-t-on à partager une monnaie ?', 'coeur',
       'Partager une monnaie supprime un risque et un instrument à la fois : la question est de '
       'savoir ce qui remplacera l’instrument perdu quand un choc frappera un seul membre.',
       grp=0,
       defi='Une union monétaire réunit des pays qui partagent une même monnaie ou un dispositif '
            'monétaire commun fortement intégré. Elle constitue le dernier étage de l’échelle '
            'de Balassa, après la zone de libre-échange, l’union douanière, le marché commun et '
            'l’union économique. Elle favorise les échanges, les investissements et la '
            'comparaison des prix en supprimant le risque de change entre ses membres. Mais les '
            'pays ne peuvent plus ajuster leur taux de change les uns par rapport aux autres : '
            'une perte de compétitivité ne se corrige plus par une dévaluation nationale.',
       mec=[('Le dernier étage de l’intégration',
             'Zone de libre-échange, union douanière, marché commun, union économique, union '
             'monétaire : chaque étape ajoute une mise en commun, et la dernière porte sur '
             'l’instrument monétaire lui-même.'),
            ('Deux échelles à ne jamais confondre',
             'Vu de l’intérieur, un État membre est dans une situation proche des changes fixes '
             'avec forte mobilité des capitaux ; vue de l’extérieur, la zone prise comme un bloc '
             'est en changes flexibles face au dollar et au yen.'),
            ('Ce que la monnaie unique n’est pas',
             'Elle va plus loin qu’un système de parités fixes ajustables : les monnaies '
             'nationales ont disparu, de sorte qu’aucune réalignement n’est plus possible entre '
             'les membres.')],
       faits=[{'f': 'La zone euro réunit des économies aux conjonctures très différentes sous une '
                    'politique monétaire unique.',
               'p': 'Un pays en récession voudrait des taux bas quand un autre, confronté à '
                    'l’inflation, voudrait des taux élevés : la BCE ne peut pas adapter ses taux '
                    'directeurs à chacun.'}],
       termes=['union monetaire', 'zone euro', 'integration economique',
               'monnaie unique'],
       dos=['n21-uem', 'n21-marche-commun']),

    nd('risque', 'Supprimer le risque de change', 'pilier',
       'Entre membres, il n’y a plus de parité à défendre ni de couverture à payer : le commerce '
       'et l’investissement intra-zone gagnent en lisibilité.',
       grp=1,
       defi='Le premier gain est direct. Dans un régime de changes flexibles, toute transaction '
            'entre deux monnaies comporte un risque de change, que les entreprises doivent '
            'couvrir par des instruments dérivés, ce qui représente un coût. Une monnaie unique '
            'supprime ce risque à l’intérieur de la zone : les prix deviennent directement '
            'comparables, les contrats longs plus sûrs, et les investissements transfrontaliers '
            'moins exposés. Le cours relie explicitement ce gain à l’intégration commerciale et '
            'financière.',
       mec=[('Du risque couvert au risque supprimé',
             'Sans union, une entreprise exportatrice doit soit supporter la variation du change, '
             'soit acheter une couverture ; avec la monnaie unique, cette dépense et cette '
             'incertitude disparaissent pour les échanges intra-zone.'),
            ('La comparaison des prix',
             'Une monnaie commune rend les écarts de prix immédiatement lisibles, ce qui renforce '
             'la concurrence sur le marché intérieur et accélère l’intégration des marchés de '
             'biens et de services.'),
            ('Un effet cumulatif sur l’investissement',
             'Moins de risque de change, donc des projets transfrontaliers plus rentables, donc '
             'davantage d’investissements croisés : l’intégration financière se renforce '
             'elle-même à l’intérieur de la zone.')],
       faits=[{'f': 'L’euro est aujourd’hui la deuxième monnaie de réserve mondiale, avec une '
                    'part d’environ 20 %.',
               'p': 'La mise en commun a produit une monnaie de taille internationale, mais dont '
                    'la part dans les réserves n’a pas progressé au rythme du recul du dollar.'}],
       termes=['risque de change', 'integration financiere', 'commerce intra zone',
               'marche unique'],
       dos=['n21-uem', 'n20-taux-change-nominal-reel']),

    nd('credibilite', 'Importer de la crédibilité', 'pilier',
       'S’ancrer à une monnaie forte, c’est emprunter sa réputation : l’inflation anticipée '
       'baisse, et les taux exigés avec elle.',
       grp=1,
       defi='Un pays dont la monnaie a été dévaluée à répétition peine à convaincre que sa '
            'politique monétaire sera désormais rigoureuse. S’arrimer à une monnaie crédible — '
            'par un ancrage, une caisse d’émission, une dollarisation ou une union — permet '
            'd’importer cette crédibilité : les anticipations d’inflation se calent sur celles '
            'du pays d’ancrage, ce qui réduit les primes de risque. C’est la logique que la '
            'France a suivie avec la désinflation compétitive, en choisissant de restaurer sa '
            'compétitivité par la maîtrise des prix plutôt que par la dévaluation.',
       mec=[('Le cercle vertueux de la monnaie forte',
             'Monnaie forte, puis baisse du prix des importations, puis désinflation importée, '
             'puis pression concurrentielle sur les entreprises, puis gains de productivité et '
             'montée en gamme, puis confiance renforcée et soutien au change.'),
            ('Le prix de l’engagement',
             'Dans une caisse d’émission, l’émission de monnaie centrale est étroitement liée aux '
             'réserves en devises : la crédibilité est obtenue en supprimant presque entièrement '
             'la capacité de créer de la monnaie.'),
            ('Un résultat mesurable',
             'L’inflation française passe d’environ 14 % au début des années 1980 à environ 2 % '
             'au début des années 1990, et la balance courante devient excédentaire de 1992 à '
             '2003.')],
       faits=[{'f': 'Équateur : dollarisation depuis 2000 ; Hong Kong : caisse d’émission liée au '
                    'dollar depuis 1983.',
               'p': 'Ces choix interviennent souvent après une crise monétaire majeure : la '
                    'crédibilité empruntée remplace une confiance nationale détruite.'}],
       termes=['desinflation competitive', 'credibilite monetaire', 'ancrage',
               'caisse d emission'],
       dos=['n14-credibilite-monetaire', 'n14-desinflation']),

    nd('taille', 'Peser à l’échelle internationale', 'pilier',
       'Une monnaie partagée par une grande zone peut prétendre au statut international — à '
       'condition d’offrir des actifs sûrs en quantité suffisante.',
       grp=1,
       defi='L’euro réunit plusieurs atouts d’une monnaie internationale : convertibilité '
            'complète, zone économique importante, poids élevé dans le commerce mondial, banque '
            'centrale crédible et usage international déjà développé. Il constitue de fait la '
            'principale alternative potentielle au dollar. Mais il n’a pas été conçu pour cela : '
            'son objectif initial était de construire une union monétaire régionale, et son '
            'internationalisation a été largement laissée aux mécanismes de marché.',
       mec=[('Ce que la taille apporte',
             'Une grande zone peut fournir une quantité importante de monnaie au reste du monde '
             'et absorber des placements internationaux : la taille est l’une des conditions '
             'd’émergence d’une monnaie internationale.'),
            ('Ce que la mise en commun ne produit pas automatiquement',
             'La zone euro ne dispose pas d’un marché unique de dette souveraine : chaque État '
             'émet ses propres titres, avec des niveaux de risque différents mesurés par les '
             'spreads.'),
            ('La voie des eurobonds',
             'Des titres émis conjointement accroîtraient l’offre d’actifs sûrs en euros, '
             'amélioreraient la profondeur et la liquidité des marchés et réduiraient leur '
             'fragmentation — le plan de relance post-Covid a constitué une première étape.')],
       aut=[{'n': 'Hélène Rey',
             'i': 'Renforcer le rôle international de l’euro suppose d’accroître la capacité '
                  'européenne à fournir des actifs sûrs et à développer ses infrastructures '
                  'financières.'}],
       faits=[{'f': 'Environ 37 % du PIB d’actifs souverains sûrs dans la zone euro, contre '
                    'environ 89 % aux États-Unis.',
               'p': 'L’écart ne tient ni à la taille de l’économie ni au poids commercial, mais à '
                    'l’absence d’un actif de dette commun et homogène.'}],
       termes=['euro', 'actifs surs', 'eurobonds', 'monnaie internationale'],
       dos=['n21-monnaie-internationale', 'n12-marches-financiers']),

    nd('perte_change', 'Céder l’instrument de change', 'pilier',
       'Plus de dévaluation possible : une perte de compétitivité doit désormais se corriger par '
       'les prix et les coûts intérieurs.',
       grp=2,
       defi='Dans une union, les membres ne peuvent plus ajuster leur taux de change les uns par '
            'rapport aux autres. Un pays qui perd en compétitivité ne peut plus déplacer la '
            'correction sur le change : il doit la faire porter sur ses prix, ses salaires et sa '
            'productivité. L’ajustement, qui s’opérait en une décision de dévaluation, devient un '
            'processus lent et socialement coûteux — ce que le cours nomme la dévaluation '
            'interne lorsqu’il décrit les ajustements européens.',
       mec=[('Ce que la dévaluation permettait',
             'Dévaluation, puis exportations moins chères pour les acheteurs étrangers et '
             'importations plus coûteuses, puis amélioration possible du solde extérieur si les '
             'volumes réagissent : l’ajustement passait par un prix unique, le change.'),
            ('Ce qu’il reste à ajuster',
             'Sans change, la compétitivité-prix dépend des coûts salariaux unitaires et des '
             'gains de productivité : il faut agir sur des variables plus rigides et plus '
             'conflictuelles.'),
            ('Le cas d’un choc asymétrique',
             'Si un choc frappe un seul membre, la monnaie commune ne bouge pas pour lui : elle '
             'reflète la situation moyenne de la zone, qui peut être exactement inverse de celle '
             'du pays touché.')],
       faits=[{'f': 'Le cours note que la zone euro ne constitue pas une zone monétaire optimale '
                    'parfaitement intégrée.',
               'p': 'Les différences de structures économiques et l’absence d’union budgétaire '
                    'pleinement fédérale entretiennent un risque de crise, puisqu’un État ne peut '
                    'plus dévaluer individuellement.'}],
       termes=['devaluation', 'competitivite prix', 'choc asymetrique',
               'cout salarial unitaire'],
       dos=['n20-devaluation-reevaluation', 'n21-chocs-asymetriques']),

    nd('perte_monetaire', 'Céder la politique monétaire', 'pilier',
       'Une seule politique monétaire pour des situations hétérogènes : elle ne peut être '
       'adaptée à aucun membre en particulier.',
       grp=2,
       defi='Dans la zone euro, la politique monétaire est conduite par la Banque centrale '
            'européenne, qui détermine les conditions monétaires communes et les principaux taux '
            'directeurs. Un État membre ne peut donc pas fixer seul son taux. Or les conjonctures '
            'divergent : certains pays connaissent une croissance faible, un chômage élevé et un '
            'déficit courant, d’autres une activité dynamique, des tensions inflationnistes et un '
            'excédent. La politique unique est nécessairement un compromis, inadapté aux '
            'extrêmes.',
       mec=[('Pourquoi ce renoncement a été choisi',
             'À partir des années 1980, la libre circulation des capitaux et la recherche de '
             'stabilité des changes européens rendaient les politiques monétaires nationales '
             'fortement interdépendantes : la monnaie unique institutionnalise une autonomie déjà '
             'largement perdue.'),
            ('Le policy mix éclaté',
             'Politique monétaire commune d’un côté, politiques budgétaires nationales de '
             'l’autre : les instruments relèvent de niveaux de décision différents, ce qui rend '
             'leur coordination particulièrement difficile.'),
            ('L’absence d’un recours national',
             'Un État membre confronté au chômage et à un déficit extérieur ne maîtrise pas '
             'l’instrument monétaire qui pourrait limiter les pressions extérieures : il doit '
             'faire porter tout l’ajustement sur son budget.')],
       aut=[{'n': 'Robert Mundell',
             'i': 'Le triangle des incompatibilités éclaire le choix européen : capitaux libres '
                  'et stabilité des changes supposaient de renoncer à l’autonomie monétaire '
                  'nationale.'}],
       faits=[{'f': 'La BCE fixe une politique unique pour l’ensemble de la zone.',
               'p': 'Elle ne peut pas adapter individuellement ses taux directeurs à chaque État '
                    'membre : l’hétérogénéité devient un problème structurel, et non '
                    'conjoncturel.'}],
       termes=['politique monetaire', 'bce', 'taux directeurs', 'heterogeneite'],
       dos=['n15-politique-monetaire', 'n21-uem']),

    nd('ajustement', 'Absorber un choc avec ce qui reste', 'pilier',
       'Il reste le budget national — puissant en changes fixes, mais encadré par des règles et '
       'contraint par la dette.',
       grp=2,
       defi='Dans la configuration de changes fixes avec forte mobilité des capitaux, la '
            'politique budgétaire est particulièrement efficace : c’est l’instrument qui reste à '
            'un État membre. Mais son efficacité dépend de l’ouverture commerciale du pays, des '
            'réactions de la BCE, des conditions de financement, du niveau de dette publique et '
            'des effets de débordement vers les partenaires. Et il est encadré : les critères de '
            'Maastricht retiennent des références de 3 % du PIB pour le déficit et de 60 % pour '
            'la dette, complétées par le Pacte de stabilité et de croissance.',
       mec=[('L’efficacité théorique du budget',
             'En changes fixes avec capitaux libres, la relance budgétaire attire les capitaux, '
             'crée une pression à l’appréciation et appelle un accompagnement monétaire : '
             'l’expansion est amplifiée. Dans une union, cette mécanique doit être nuancée, '
             'puisqu’aucune banque centrale ne défend la parité d’un membre.'),
            ('Les limites du niveau européen',
             'Le budget européen reste limité au regard des budgets nationaux : il ne peut pas '
             'jouer le rôle de stabilisateur qu’un budget fédéral assurerait face à un choc '
             'asymétrique.'),
            ('Le risque de procyclicité',
             'Un État touché par un choc voit ses recettes baisser et sa dette monter ; s’il doit '
             'alors réduire son déficit, la politique budgétaire amplifie la récession au lieu de '
             'l’amortir.')],
       faits=[{'f': 'Après 2008, la Grèce cumule crise budgétaire, crise de financement et '
                    'récession profonde.',
               'p': 'Les ajustements visaient la soutenabilité financière mais réduisaient la '
                    'demande intérieure : sans change ni monnaie, le coût social de la correction '
                    'devient très élevé.'},
              {'f': 'Grèce, 2012 : restructuration majeure des titres détenus par les créanciers '
                    'privés, dette en euros bien que détenue à l’étranger.',
               'p': 'La devise de la dette n’était pas en cause : c’est l’absence d’instrument '
                    'd’ajustement national qui a prolongé la crise.'}],
       termes=['politique budgetaire', 'criteres de maastricht', 'pacte de stabilite',
               'dette publique'],
       dos=['n15-politique-budgetaire', 'n15-dette-publique']),

    nd('fragmentation', 'La fragmentation financière', 'limite',
       'Des dettes nationales distinctes, des spreads, pas d’actif sûr commun : l’union '
       'monétaire n’a pas produit un marché financier unifié.',
       grp=3,
       defi='Contrairement aux États-Unis, la zone euro ne dispose pas d’un marché unique de '
            'dette souveraine : Bunds allemands, OAT françaises, BTP italiens et obligations '
            'espagnoles ne présentent pas le même niveau de risque. L’écart de rendement avec la '
            'référence allemande — le spread souverain — mesure cette fragmentation. Il en '
            'résulte une offre insuffisante d’actifs sûrs communs, qui limite à la fois '
            'l’internationalisation de l’euro et la capacité de la zone à amortir un choc.',
       mec=[('Le spread comme révélateur',
             'Un même choc affecte différemment les États membres selon la perception de leur '
             'solvabilité : les conditions de financement divergent au sein d’une zone pourtant '
             'dotée d’une seule politique monétaire.'),
            ('Le lien entre banques et États',
             'Les banques détiennent de la dette de leur propre État : une tension sur la dette '
             'souveraine fragilise leurs bilans, et le soutien aux banques alourdit la dette '
             'publique.'),
            ('Ce que l’émission commune changerait',
             'Accroître l’offre d’actifs sûrs en euros, améliorer la profondeur et la liquidité '
             'des marchés, réduire la fragmentation et attirer davantage de capitaux '
             'internationaux — mais certains États restent réticents à une mutualisation accrue.')],
       faits=[{'f': 'La zone euro présente un excédent courant souvent supérieur à 3 % du PIB.',
               'p': 'Cet excédent reflète moins une demande extérieure exceptionnelle qu’un écart '
                    'persistant entre une épargne abondante et un investissement domestique '
                    'insuffisant : l’épargne existe, c’est son allocation qui fait défaut.'}],
       termes=['spread souverain', 'fragmentation financiere', 'marches de capitaux',
               'dette souveraine'],
       dos=['n12-marches-financiers', 'n15-soutenabilite-dette']),

    nd('solidarite', 'Ce qu’il faudrait construire', 'debat',
       'Capacité budgétaire commune, union des marchés de capitaux, mobilité et transferts : '
       'les substituts possibles à l’instrument perdu.',
       grp=3,
       defi='Si un membre ne peut plus dévaluer ni fixer son taux, l’ajustement doit venir '
            'd’ailleurs : d’un budget commun capable de transférer des ressources vers la région '
            'touchée, de marchés de capitaux intégrés permettant de partager le risque entre '
            'investisseurs, ou d’une mobilité suffisante des facteurs. Le cours souligne que le '
            'budget européen reste limité et que les marchés demeurent fragmentés : les '
            'substituts existent en théorie, mais restent largement à construire.',
       mec=[('Partager le risque par les marchés',
             'Des marchés de capitaux intégrés permettent aux ménages et aux entreprises d’un '
             'pays touché de détenir des actifs ailleurs dans la zone : une partie du choc est '
             'absorbée par les revenus du patrimoine plutôt que par la demande intérieure.'),
            ('Partager le risque par le budget',
             'Un budget commun significatif transfère automatiquement des ressources vers la '
             'région en difficulté ; dans la zone euro, ce canal reste modeste et les '
             'stabilisateurs demeurent nationaux.'),
            ('Mobiliser l’épargne européenne',
             'Développer le capital-risque, unifier les marchés de biens, de services et de '
             'capitaux, investir dans le numérique, l’énergie et la défense : le rapport Draghi '
             'insiste sur le besoin d’investissement massif pour restaurer la compétitivité '
             'européenne.')],
       aut=[{'n': 'Mario Draghi',
             'i': 'Le rapport souligne le besoin d’un investissement massif et d’une '
                  'mobilisation de l’épargne européenne vers l’investissement productif pour '
                  'restaurer la compétitivité de la zone.'}],
       faits=[{'f': 'Le plan européen de relance post-Covid a constitué une étape importante dans '
                    'l’émission de dette commune.',
               'p': 'L’outil existe et a été utilisé : le débat porte désormais sur sa '
                    'permanence, à laquelle certains États, dits frugaux, restent réticents.'}],
       termes=['union des marches de capitaux', 'budget europeen', 'transferts',
               'investissement'],
       dos=['n21-cooperation-internationale', 'n21-uem']),

    nd('verdict', 'À quelles conditions l’union tient', 'sortie',
       'Partager une monnaie n’est pas un gain net : c’est un échange, dont le solde dépend de '
       'ce que l’on construit pour remplacer l’instrument cédé.',
       grp=3,
       defi='Le bilan se lit comme un arbitrage explicite. Ce que l’on gagne : suppression du '
            'risque de change, crédibilité importée, taille internationale potentielle. Ce que '
            'l’on cède : la dévaluation, le taux directeur national, une partie de la souplesse '
            'budgétaire. Ce qui décide du solde : l’homogénéité des situations économiques, '
            'l’existence de mécanismes d’absorption des chocs asymétriques et la profondeur d’un '
            'marché financier unifié. L’union est donc viable à proportion de ce qui a été '
            'construit pour compenser ce qui a été abandonné.',
       mec=[('Trois questions pour juger une union',
             'Les chocs frappent-ils les membres de la même façon ? Existe-t-il des mécanismes '
             'd’absorption quand ils divergent ? Le marché financier commun permet-il de '
             'partager le risque ? Les réponses décident du coût réel du renoncement.'),
            ('Pourquoi l’euro tient malgré tout',
             'Le risque de change supprimé, l’intégration commerciale et le coût politique d’une '
             'sortie pèsent lourd ; mais le cours rappelle que la confiance internationale dans '
             'l’euro dépend aussi de la solidité institutionnelle de la construction '
             'européenne.'),
            ('Le lien avec le statut international',
             'Approfondir l’intégration financière et fournir des actifs sûrs communs sert deux '
             'objectifs à la fois : amortir les chocs internes et rendre la monnaie attractive à '
             'l’extérieur.')],
       args=[{'a': 'Poser le partage d’une monnaie comme un échange — un risque supprimé contre '
                   'un instrument cédé — évite les copies qui opposent partisans et adversaires '
                   'de l’euro : la question devient technique et vérifiable, puisqu’elle porte '
                   'sur l’existence des mécanismes d’absorption.',
              'lim': 'Le raisonnement reste économique : la décision d’entrer ou de rester dans '
                     'une union engage aussi des considérations politiques que le modèle ne '
                     'capture pas.'}],
       faits=[{'f': 'La note du Conseil d’analyse économique de mars 2026 propose de renforcer le '
                    'rôle international de l’euro.',
               'p': 'Le même programme — intégration financière et actifs sûrs communs — répond à '
                    'la fragilité interne de la zone et à son ambition monétaire externe.'}],
       termes=['zone monetaire optimale', 'union monetaire', 'choc asymetrique',
               'integration'],
       dos=['n21-uem', 'n21-chocs-asymetriques']),
]

L = [
    ln('question', 'risque', 'premier gain', 'La suppression du risque de change entre membres '
       'est l’avantage le plus immédiat et le moins contestable : elle réduit un coût et une '
       'incertitude pour toutes les transactions intra-zone.', 'conditionne'),
    ln('question', 'perte_change', 'premier renoncement', 'En supprimant les parités internes, '
       'l’union supprime aussi la possibilité de les modifier : l’instrument qui servait à '
       'corriger une perte de compétitivité disparaît avec le risque qu’il portait.',
       'conditionne'),
    ln('risque', 'credibilite', 'se prolonge en', 'Un engagement de change crédible ancre les '
       'anticipations d’inflation : la stabilité recherchée pour faciliter les échanges devient '
       'un instrument de désinflation.'),
    ln('credibilite', 'taille', 'ouvre la question du statut', 'Une monnaie stable et partagée '
       'par une grande zone réunit plusieurs conditions d’une monnaie internationale : le gain '
       'interne peut se transformer en position externe.'),
    ln('perte_change', 'perte_monetaire', 's’accompagne de', 'Renoncer au change dans un monde de '
       'capitaux mobiles revient à renoncer aussi au taux directeur national : les deux '
       'renoncements sont les deux faces du même arbitrage.'),
    ln('perte_monetaire', 'ajustement', 'reporte la charge sur', 'Privé de la monnaie et du '
       'change, un État membre ne dispose plus que de son budget : tout l’ajustement national '
       'doit passer par la dépense et les prélèvements.'),
    ln('ajustement', 'perte_change', 'ne remplace qu’en partie', 'Le budget peut soutenir la '
       'demande, mais il ne modifie pas les prix relatifs vis-à-vis des partenaires : il amortit '
       'le choc sans corriger la compétitivité.', 'limite'),
    ln('fragmentation', 'taille', 'empêche', 'Sans actif sûr commun ni marché de dette unifié, '
       'la zone ne peut pas offrir au reste du monde ce que le statut de monnaie internationale '
       'exige : la taille économique ne suffit pas.', 'limite'),
    ln('fragmentation', 'ajustement', 'renchérit', 'Les spreads souverains font diverger les '
       'conditions de financement au sein de la zone : l’État qui aurait le plus besoin de '
       'relancer est souvent celui qui emprunte le plus cher.', 'limite'),
    ln('solidarite', 'perte_change', 'compense', 'Transferts budgétaires, partage du risque par '
       'les marchés et mobilité des facteurs sont les substituts possibles à la dévaluation : '
       'leur présence décide du coût réel du renoncement.'),
    ln('solidarite', 'fragmentation', 'réduit', 'Union des marchés de capitaux et émission '
       'commune accroissent l’offre d’actifs sûrs et la profondeur des marchés : la '
       'fragmentation n’est pas une fatalité, c’est un chantier.'),
    ln('credibilite', 'ajustement', 'contraint en retour', 'La crédibilité se paie en discipline : '
       'les règles budgétaires qui la garantissent limitent précisément l’instrument qui devait '
       'absorber les chocs.', 'oppose'),
    ln('ajustement', 'verdict', 'fixe le coût', 'Le prix de l’union se mesure dans les épisodes '
       'où l’ajustement a dû passer par la seule demande intérieure : c’est là que se décide le '
       'solde de l’échange.'),
    ln('solidarite', 'verdict', 'décide du solde', 'Plus les mécanismes d’absorption sont '
       'développés, plus le renoncement au change devient supportable : la viabilité de l’union '
       'se construit, elle ne se décrète pas.'),
    ln('taille', 'verdict', 'ajoute un enjeu externe', 'Le même programme — intégration '
       'financière et actifs sûrs communs — sert à amortir les chocs internes et à faire de la '
       'monnaie partagée une monnaie internationale.', 'renforce'),
    ln('verdict', 'question', 'reformule', 'La question initiale se précise : il ne s’agit pas de '
       'savoir si partager une monnaie est avantageux, mais à quelles conditions institutionnelles '
       'l’échange est soutenable.', 'renforce'),
]

v('vz-monnaie-partagee',
  'Partager une monnaie : ce que l’on gagne, ce que l’on cède',
  '2ᵉ année, chapitres 5, 6 et 7 · un échange, pas un gain net',
  'duel',
  'Une union monétaire supprime un risque et un instrument en même temps. À gauche, ce qu’elle '
  'apporte : plus de risque de change entre membres, une crédibilité empruntée à une monnaie '
  'forte, et la taille nécessaire pour peser à l’échelle internationale. À droite, ce qu’elle '
  'coûte : la dévaluation devient impossible, la politique monétaire est commune pour des '
  'situations hétérogènes, et le budget national reste seul — encadré par des règles. En bas, ce '
  'qui décide du solde : la fragmentation financière, les mécanismes d’absorption à construire, '
  'et les conditions auxquelles l’union tient.',
  [('Lire ligne à ligne, pas camp par camp',
    'Chaque gain de la colonne de gauche a son renoncement en face : le risque de change supprimé '
    'contre l’instrument de change perdu, la crédibilité importée contre la discipline qu’elle '
    'impose. C’est cet appariement qui fait la démonstration.'),
   ('Deux échelles, deux régimes de change',
    'Un État membre vit en changes fixes avec forte mobilité des capitaux ; la zone prise comme '
    'un bloc flotte face au dollar. Confondre les deux échelles conduit à des contresens sur '
    'l’efficacité des politiques.'),
   ('Le choc asymétrique est le cas décisif',
    'Tant que les membres subissent les mêmes chocs, la politique commune convient à tous. Le '
    'problème naît quand un seul pays est touché : il n’a plus ni change ni taux, et la monnaie '
    'commune reflète la moyenne de la zone.'),
   ('Ce que le cours dit et ne dit pas',
    'Le cours note que la zone euro n’est pas une zone monétaire optimale parfaitement intégrée, '
    'et que l’absence d’union budgétaire pleinement fédérale entretient un risque de crise. Il '
    'invite donc à juger l’union sur ses mécanismes d’absorption, non sur une doctrine.')],
  N, L,
  bandes=[(1, 'Ce que l’on gagne'), (2, 'Ce que l’on cède'),
          (3, 'Ce qui décide du solde')],
  fam='Monnaie et finance internationales')
