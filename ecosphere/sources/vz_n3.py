# -*- coding: utf-8 -*-
"""Même choc, marges de manœuvre différentes : l'autonomie monétaire en économie
ouverte.

Sources : 2ᵉ année, chapitre 5 (multiplicateur en économie ouverte, IS-LM-BP,
triangle des incompatibilités, contrainte extérieure, policy mix de la zone
euro), chapitre 6 (régimes de change, dévaluation, désinflation compétitive),
chapitre 7 (Bretton Woods et contrôle des capitaux), chapitre 1 (déficit
extérieur et importations).
"""

from vz_base import nd, ln, v

N = [
    nd('choc', 'Le même choc : une récession à combattre', 'coeur',
       'Activité en baisse, chômage en hausse : le gouvernement veut relancer. Ce qu’il peut '
       'réellement faire dépend de deux variables institutionnelles, pas de sa volonté.',
       grp=1,
       defi='On part d’une situation identique dans tous les cas : une économie en sous-emploi, '
            'où les autorités souhaitent soutenir la demande. Deux instruments sont disponibles, '
            'la politique budgétaire et la politique monétaire. Le modèle de Mundell-Fleming, '
            'construit par Robert Mundell et J. Marcus Fleming au début des années 1960, prolonge '
            'IS-LM en ajoutant l’équilibre extérieur : l’efficacité de chaque instrument dépend '
            'alors du régime de change et du degré de mobilité des capitaux. Le même choc '
            'n’appelle donc pas la même réponse selon le cadre institutionnel.',
       mec=[('Ce qui est fixé avant la décision',
             'Le régime de change — parité défendue ou taux librement déterminé — et l’ouverture '
             'financière — capitaux libres de circuler ou contrôlés — sont des choix '
             'institutionnels antérieurs au choc : ils décident de ce que la politique peut faire.'),
            ('Deux mécanismes d’ajustement extérieur',
             'En changes fixes, un déséquilibre extérieur oblige la banque centrale à intervenir, '
             'donc modifie la quantité de monnaie. En changes flexibles, il provoque une '
             'appréciation ou une dépréciation, donc modifie les exportations nettes.'),
            ('Pourquoi comparer plutôt que trancher',
             'Aucune configuration n’est supérieure en soi : chacune rend un instrument puissant '
             'et l’autre faible, et le bon choix dépend de la nature du choc et des priorités du '
             'pays.')],
       faits=[{'f': 'Les résultats les plus nets du modèle concernent les cas extrêmes de '
                    'mobilité parfaite des capitaux.',
               'p': 'Le cours prévient : en mobilité imparfaite, l’efficacité des politiques '
                    'dépend davantage des hypothèses retenues, ce qui interdit les conclusions '
                    'tranchées.'}],
       termes=['mundell fleming', 'relance', 'equilibre exterieur', 'is lm bp'],
       dos=['n15-islm', 'n15-politique-relance']),

    nd('fixe_forte', 'Changes fixes et capitaux libres', 'pilier',
       'La politique monétaire est neutralisée par la défense de la parité ; la politique '
       'budgétaire, elle, est amplifiée par l’accompagnement monétaire.',
       grp=2,
       defi='Dans une petite économie ouverte à mobilité parfaite des capitaux, la courbe BP est '
            'horizontale : le taux d’intérêt domestique doit rester aligné sur le taux mondial. '
            'Une expansion monétaire fait d’abord baisser le taux, ce qui provoque des sorties de '
            'capitaux et une pression à la dépréciation ; pour tenir la parité, la banque '
            'centrale doit racheter sa monnaie, ce qui annule l’expansion initiale. Une relance '
            'budgétaire fait au contraire monter le taux, attire les capitaux, crée une pression '
            'à l’appréciation, et oblige la banque centrale à créer de la monnaie : la relance '
            'est amplifiée.',
       mec=[('Pourquoi la monnaie ne peut rien',
             'Expansion monétaire, puis baisse du taux sous le taux mondial, puis sorties de '
             'capitaux, puis pression à la dépréciation, puis rachat de monnaie nationale par la '
             'banque centrale : LM revient à sa position initiale et le revenu ne bouge pas.'),
            ('Pourquoi le budget devient très puissant',
             'Relance budgétaire, puis hausse du taux d’intérêt, puis entrées de capitaux, puis '
             'pression à l’appréciation, puis achats de devises et création monétaire pour tenir '
             'la parité : l’expansion budgétaire est accompagnée par la monnaie.'),
            ('Le prix payé',
             'L’économie importe la politique monétaire du pays d’ancrage : si le taux mondial '
             'monte alors que l’activité domestique est faible, il faut suivre, quelle que soit '
             'la situation intérieure.')],
       aut=[{'n': 'Robert Mundell',
             'i': 'Chaque instrument doit être affecté à l’objectif pour lequel son efficacité '
                  'relative est la plus forte : en changes fixes et capitaux libres, le budget '
                  'tient l’activité et la monnaie tient la parité.'}],
       faits=[{'f': 'Tableau de synthèse du cours : en changes fixes et forte mobilité, '
                    'politique budgétaire très efficace, politique monétaire inefficace.',
               'p': 'C’est la configuration qui décrit le mieux un État membre d’une union '
                    'monétaire pris isolément, et elle explique pourquoi le budget y redevient '
                    'l’instrument central.'}],
       termes=['changes fixes', 'mobilite des capitaux', 'politique budgetaire',
               'parite'],
       dos=['n20-changes-fixes-flottants', 'n15-multiplicateur-budgetaire']),

    nd('flex_forte', 'Changes flexibles et capitaux libres', 'pilier',
       'Symétrie inverse : la politique monétaire devient très efficace par le change, la '
       'politique budgétaire est neutralisée par l’appréciation.',
       grp=2,
       defi='Lorsque la parité n’est plus défendue, la banque centrale peut baisser son taux sans '
            'devoir contracter la liquidité : la dépréciation qui s’ensuit est autorisée, elle '
            'améliore les exportations nettes et amplifie l’expansion. L’effet inverse frappe la '
            'politique budgétaire : la hausse du taux provoquée par la relance attire les '
            'capitaux, apprécie la monnaie, réduit les exportations nettes et ramène la courbe IS '
            'vers sa position initiale. L’autonomie monétaire est donc conquise au prix d’une '
            'exposition aux fluctuations du change.',
       mec=[('Le canal du change, cette fois favorable',
             'Expansion monétaire, puis baisse du taux, puis sorties de capitaux et dépréciation, '
             'puis exportations nettes en hausse : le change ajoute son effet à celui de la '
             'monnaie au lieu de l’annuler.'),
            ('La neutralisation du budget',
             'Relance budgétaire, puis hausse du taux, puis entrées de capitaux et appréciation, '
             'puis exportations nettes en baisse : la demande extérieure recule de ce que la '
             'demande intérieure a gagné.'),
            ('Ce que le flottement n’achète pas',
             'La dépréciation renchérit les importations, peut nourrir l’inflation importée et '
             'alourdir une dette en devises : l’autonomie monétaire ne supprime pas '
             'l’interdépendance financière.')],
       aut=[{'n': 'J. Marcus Fleming',
             'i': 'Avec Mundell, il montre que l’ajout de l’équilibre extérieur à IS-LM inverse '
                  'la hiérarchie des instruments selon que la parité est défendue ou laissée au '
                  'marché.'}],
       opp=[{'t': 'Le flottement rend la politique monétaire pleinement autonome, puisque la '
                  'banque centrale n’a plus de parité à défendre.',
             'qui': 'Hélène Rey, du trilemme au dilemme',
             'rep': 'La mobilité des capitaux expose au cycle financier mondial : les variations '
                    'des taux étrangers et de l’appétit pour le risque se transmettent au crédit '
                    'domestique, ce qui limite l’autonomie même en changes flottants.'}],
       faits=[{'f': 'Tableau de synthèse du cours : en changes flexibles et forte mobilité, '
                    'politique monétaire très efficace, politique budgétaire inefficace.',
               'p': 'La même relance budgétaire produit donc des résultats opposés selon le '
                    'régime de change : c’est l’argument central du modèle.'}],
       termes=['changes flottants', 'depreciation', 'politique monetaire',
               'exportations nettes'],
       dos=['n20-changes-fixes-flottants', 'n15-politique-monetaire']),

    nd('fixe_controle', 'Changes fixes et contrôle des capitaux', 'pilier',
       'Limiter la circulation des capitaux permet de tenir une parité tout en gardant la main '
       'sur les taux : c’est la logique de Bretton Woods.',
       grp=2,
       defi='Un État peut vouloir stabiliser sa monnaie sans renoncer à sa politique monétaire. '
            'Il doit alors restreindre les mouvements internationaux de capitaux : les contrôles '
            'limitent les sorties ou les entrées provoquées par les écarts de taux, de sorte que '
            'la pression sur la monnaie reste gérable. C’est la configuration du système de '
            'Bretton Woods, qui associe changes fixes mais ajustables et contrôle des capitaux. '
            'Le prix à payer est l’ouverture financière : l’économie se prive d’une partie des '
            'financements extérieurs et de la discipline des marchés.',
       mec=[('Pourquoi les contrôles rendent l’autonomie possible',
             'Baisse du taux directeur, puis sorties de capitaux normalement attendues, mais '
             'restrictions financières qui les limitent : la pression sur le change reste '
             'contenue et la banque centrale conserve sa liberté.'),
            ('Le cas de mobilité faible, plus nuancé',
             'Avec une faible mobilité, les variations d’importations et d’exportations pèsent '
             'relativement plus que les flux financiers dans l’équilibre extérieur : en changes '
             'fixes, l’efficacité budgétaire devient limitée.'),
            ('La sortie historique de cette configuration',
             'La libéralisation financière des années 1980 supprime la branche « contrôle des '
             'capitaux » du triangle : les pays européens doivent alors choisir entre stabilité '
             'du change et autonomie monétaire.')],
       faits=[{'f': 'Bretton Woods (1944-1971) : changes fixes mais ajustables, et contrôle des '
                    'mouvements de capitaux.',
               'p': 'Le système n’a pas choisi entre stabilité et autonomie : il a rendu les deux '
                    'compatibles en fermant la troisième branche du triangle.'},
              {'f': 'Caisse d’émission de Hong Kong depuis 1983, convertibilité argentine de 1991 '
                    'à 2002.',
               'p': 'À l’autre extrême, un currency board importe la crédibilité d’une monnaie '
                    'étrangère en supprimant presque entièrement l’autonomie monétaire.'}],
       termes=['controle des capitaux', 'bretton woods', 'caisse d emission',
               'autonomie monetaire'],
       dos=['n21-bretton-woods', 'n20-changes-fixes-flottants']),

    nd('union', 'L’union monétaire : ni change, ni taux national', 'pilier',
       'Dans une union, l’État membre renonce aux deux instruments monétaires et ne conserve que '
       'son budget — lui-même encadré par des règles communes.',
       grp=2,
       defi='La zone euro doit être lue à deux échelles. Vue de l’intérieur, un État membre est '
            'dans une situation proche des changes fixes avec forte mobilité : il n’a ni taux de '
            'change propre, ni taux directeur national, et sa politique budgétaire devient '
            'l’instrument essentiel. Vue de l’extérieur, la zone prise comme un bloc est en '
            'changes flexibles face au dollar et au yen. Cette double position explique le policy '
            'mix européen : une politique monétaire commune conduite par la BCE, des politiques '
            'budgétaires nationales encadrées par des règles.',
       mec=[('L’hétérogénéité comme difficulté centrale',
             'Un pays en récession voudrait des taux bas quand un autre, confronté à l’inflation, '
             'voudrait des taux élevés : la BCE fixe pourtant une politique unique, qui ne peut '
             'être adaptée à chaque situation nationale.'),
            ('Pourquoi l’euro a été choisi',
             'À partir des années 1980, la libre circulation des capitaux et la recherche de '
             'stabilité des changes européens rendaient les politiques monétaires nationales '
             'fortement interdépendantes : la monnaie unique institutionnalise ce renoncement.'),
            ('Les règles qui encadrent le dernier instrument',
             'Les critères de Maastricht retiennent des références de 3 % du PIB pour le déficit '
             'et de 60 % pour la dette, complétées par le Pacte de stabilité et de croissance : '
             'le budget national reste souverain, mais sous surveillance.')],
       faits=[{'f': 'Après 2008, la crise des dettes souveraines met la Grèce face à une crise '
                    'budgétaire, une crise de financement et une récession profonde.',
               'p': 'Sans dévaluation possible ni politique monétaire propre, l’ajustement s’est '
                    'fait par la compression de la demande intérieure.'}],
       termes=['union monetaire', 'zone euro', 'bce', 'criteres de maastricht'],
       dos=['n21-uem', 'n15-policy-mix']),

    nd('triangle', 'Le triangle des incompatibilités', 'pilier',
       'Stabilité du change, libre circulation des capitaux, autonomie monétaire : seuls deux '
       'objectifs sur trois peuvent être tenus ensemble.',
       grp=3,
       defi='La trinité impossible énonce qu’un État ne peut pas simultanément maintenir un taux '
            'de change fixe, autoriser la libre circulation des capitaux et conduire une '
            'politique monétaire autonome. Chaque combinaison préserve deux objectifs et impose '
            'de renoncer au troisième. Le triangle ne dit pas quel sommet sacrifier : il énonce '
            'une contrainte, et c’est la raison pour laquelle il organise la lecture des quatre '
            'configurations.',
       mec=[('Fixe et capitaux libres',
             'La banque centrale doit défendre la parité, donc intervenir à chaque écart de taux : '
             'sa politique monétaire devient subordonnée au change, quelle que soit la situation '
             'intérieure.'),
            ('Flexible et capitaux libres',
             'La banque centrale garde la main sur son taux, puisqu’aucune parité ne doit être '
             'défendue : elle accepte en contrepartie l’exposition aux fluctuations du change.'),
            ('Fixe et autonomie monétaire',
             'Les contrôles de capitaux empêchent les écarts de taux de se traduire en mouvements '
             'financiers massifs : la parité tient et la politique monétaire reste nationale.')],
       aut=[{'n': 'Robert Mundell',
             'i': 'L’intégration financière impose un arbitrage entre stabilité du change et '
                  'souveraineté monétaire : les trois objectifs ne peuvent être pleinement '
                  'conciliés.'}],
       faits=[{'f': 'Le triangle éclaire la fin de Bretton Woods autant que la création de '
                    'l’euro.',
               'p': 'La libéralisation financière a fermé l’option du contrôle des capitaux : les '
                    'Européens ont alors choisi la stabilité du change au prix de l’autonomie '
                    'monétaire nationale.'}],
       termes=['triangle des incompatibilites', 'trinite impossible',
               'autonomie monetaire', 'mobilite des capitaux'],
       dos=['n20-triangle-incompatibilite']),

    nd('fuite', 'La fuite par les importations', 'detail',
       'En économie ouverte, une partie de la relance profite aux producteurs étrangers : le '
       'multiplicateur est divisé, et la coordination devient rentable.',
       grp=3,
       defi='Le multiplicateur budgétaire s’écrit 1 / (1 − c(1 − t) + m), où m est la propension '
            'marginale à importer : plus une économie importe la demande supplémentaire, plus '
            'l’effet de la relance sur la production nationale est faible. Cette fuite n’est pas '
            'perdue pour tout le monde — elle devient une demande adressée aux partenaires — ce '
            'qui crée des effets de débordement, une tentation de passager clandestin et un '
            'argument en faveur de la coordination des politiques budgétaires.',
       mec=[('La division du multiplicateur',
             'Hausse des dépenses publiques, puis hausse du revenu, puis hausse de la '
             'consommation, mais dont une partie se porte sur des produits importés : la demande '
             'adressée aux producteurs nationaux est inférieure à la dépense engagée.'),
            ('Le passager clandestin',
             'Un gouvernement peut préférer attendre la relance de ses partenaires, qui stimulera '
             'ses exportations sans coût budgétaire pour lui ; si tous raisonnent ainsi, aucune '
             'relance suffisante n’est engagée.'),
            ('Le gain de la coordination',
             'Lorsque plusieurs pays relancent simultanément, les fuites des uns deviennent les '
             'retours des autres : les effets de débordement sont internalisés et les politiques '
             'gagnent en efficacité collective.')],
       faits=[{'f': 'La relance française de 1981 intervient alors que la croissance des '
                    'partenaires commerciaux est faible.',
               'p': 'Relancer seul dans un environnement atone revient à financer la demande des '
                    'autres : c’est le cas d’école de la fuite par les importations.'}],
       termes=['multiplicateur', 'propension a importer', 'coordination',
               'effets de debordement'],
       dos=['n15-multiplicateur-budgetaire', 'n21-coordination-politiques']),

    nd('contrainte', 'La contrainte extérieure', 'limite',
       'Quand la défense de la monnaie l’emporte sur l’objectif intérieur : la relance de 1981 '
       'et le tournant de la rigueur de 1983.',
       grp=4,
       defi='La contrainte extérieure désigne les limites imposées aux politiques nationales par '
            'la nécessité de préserver les équilibres extérieurs. Une politique peut être '
            'souhaitable pour l’activité et l’emploi tout en étant difficilement soutenable au '
            'regard du déficit extérieur ou de la stabilité monétaire. En changes fixes, la '
            'banque centrale doit défendre la parité, ce qui peut imposer une politique '
            'restrictive et l’abandon de la relance : l’objectif extérieur finit par l’emporter '
            'sur l’objectif intérieur.',
       mec=[('L’enchaînement français de 1981-1983',
             'Relance de la demande intérieure, puis fuite par les importations, puis dégradation '
             'des transactions courantes, puis anticipations de dévaluation et pressions sur le '
             'franc dans le Système monétaire européen, puis dévaluations successives.'),
            ('Le choix de mars 1983',
             'Maintenir le franc dans le SME suppose d’abandonner la stratégie de relance : la '
             'politique devient restrictive pour défendre la monnaie, contenir l’inflation et '
             'restaurer la crédibilité financière.'),
            ('Un coût durable',
             'L’orientation restrictive freine l’activité et rend plus difficile la réduction du '
             'chômage ; le cours invite à ne pas réduire les évolutions politiques ultérieures à '
             'ce seul épisode.')],
       faits=[{'f': 'Inflation française d’environ 13 % en 1981 et 12 % en 1982.',
               'p': 'La relance intervient dans une économie déjà inflationniste : le dilemme '
                    'entre emploi et équilibre extérieur s’en trouve aggravé.'}],
       termes=['contrainte exterieure', 'tournant de la rigueur',
               'systeme monetaire europeen', 'devaluation'],
       dos=['n15-contrainte-exterieure', 'n20-devaluation-reevaluation']),

    nd('japon', 'Le flottement ne supprime pas les arbitrages', 'limite',
       'Le Japon montre qu’en changes flexibles aussi, soutenir l’activité peut affaiblir la '
       'monnaie, et défendre la monnaie peut freiner l’activité.',
       grp=4,
       defi='Il serait excessif de conclure que la flexibilité résout les dilemmes. Les '
            'mouvements de capitaux restent importants et instables ; une dépréciation renchérit '
            'les importations, peut provoquer de l’inflation importée et alourdir une dette '
            'libellée en devise étrangère. De plus, la compétitivité-prix n’est pas le seul '
            'déterminant des exportations : il faut aussi des capacités de production, des '
            'produits adaptés à la demande mondiale et de la compétitivité hors prix.',
       mec=[('Le dilemme japonais',
             'Politique monétaire accommodante pour soutenir une activité faible, donc taux bas, '
             'donc moindre attractivité relative des placements en yens, donc pression à la '
             'dépréciation, donc importations plus chères.'),
            ('Les deux issues, toutes deux coûteuses',
             'Soutenir l’activité suppose de maintenir des conditions monétaires accommodantes ; '
             'soutenir la monnaie suppose de relever les taux ou d’intervenir sur le change, ce '
             'qui freine la demande intérieure.'),
            ('Pourquoi la dépréciation ne suffit pas',
             'Les volumes exportés mettent du temps à s’ajuster et dépendent de la gamme et des '
             'capacités disponibles : le gain de compétitivité-prix peut être érodé par la hausse '
             'des prix intérieurs.')],
       faits=[{'f': 'Le Japon a connu une longue période de croissance faible et de pressions '
                    'déflationnistes en régime de changes flexibles.',
               'p': 'L’autonomie monétaire n’a pas suffi à sortir de la stagnation : elle a '
                    'seulement déplacé l’arbitrage vers le taux de change.'}],
       termes=['changes flottants', 'inflation importee', 'competitivite hors prix',
               'politique monetaire'],
       dos=['n14-inflation-importee', 'n19-competitivite-hors-prix']),

    nd('verdict', 'Ce que l’on achète, ce que l’on paie', 'sortie',
       'Le choix du régime n’est pas un choix d’efficacité mais un choix d’instrument : il '
       'désigne lequel des deux leviers restera opérant.',
       grp=4,
       defi='La comparaison des quatre configurations conduit à une conclusion simple : '
            'l’ouverture financière déplace l’autonomie plutôt qu’elle ne l’abolit. En changes '
            'fixes avec capitaux libres, le pays garde un budget puissant et perd sa monnaie ; en '
            'changes flexibles, il garde sa monnaie et perd une partie de son budget ; avec '
            'contrôle des capitaux, il garde les deux et perd l’accès aux financements '
            'internationaux ; en union monétaire, il ne garde que le budget, encadré. Le bon '
            'régime dépend donc de la nature des chocs attendus et de l’instrument que l’on veut '
            'conserver.',
       mec=[('Choisir selon le choc',
             'Un choc de demande national se corrige mieux là où l’instrument correspondant reste '
             'opérant : budget en changes fixes, monnaie en changes flexibles. Un choc commun à '
             'tous les partenaires appelle au contraire une réponse coordonnée.'),
            ('Choisir selon la crédibilité recherchée',
             'Un pays qui sort d’une période d’inflation élevée peut préférer importer la '
             'crédibilité d’une monnaie forte en s’ancrant, au prix de son autonomie — c’est la '
             'logique de la désinflation compétitive.'),
            ('Ne jamais oublier la mobilité des capitaux',
             'Les résultats tranchés supposent une mobilité parfaite : avec des capitaux peu '
             'mobiles, les deux politiques peuvent redevenir efficaces en changes flexibles, et '
             'le diagnostic se nuance.')],
       args=[{'a': 'Raisonner par configuration évite les copies qui affirment qu’une relance '
                   'budgétaire « ne marche plus » ou qu’une dévaluation « rétablit toujours » le '
                   'solde : l’efficacité est conditionnelle au régime de change et à la mobilité '
                   'des capitaux, et elle s’énonce avec ces hypothèses.',
              'lim': 'Le modèle reste de court terme, à prix fixes et petite économie ouverte : '
                     'il ne dit rien des effets de long terme sur les capacités productives ni '
                     'des réactions des partenaires.'}],
       faits=[{'f': 'Le triangle de Mundell éclaire à la fois la fin de Bretton Woods et le choix '
                    'de la monnaie unique européenne.',
               'p': 'Les mêmes trois sommets expliquent deux décisions historiques opposées : '
                    'laisser flotter, ou abandonner l’autonomie monétaire nationale.'}],
       termes=['regime de change', 'policy mix', 'desinflation competitive',
               'autonomie monetaire'],
       dos=['n15-policy-mix', 'n20-changes-fixes-flottants']),
]

L = [
    ln('choc', 'fixe_forte', 'premier cas', 'Si le pays défend une parité tout en laissant '
       'circuler les capitaux, la réponse monétaire est annulée par la défense du change : seul '
       'le budget peut agir, et il agit fortement.', 'conditionne'),
    ln('choc', 'flex_forte', 'deuxième cas', 'Si la monnaie flotte, la banque centrale retrouve '
       'la main, mais la relance budgétaire est en partie annulée par l’appréciation qu’elle '
       'provoque : les rôles s’inversent exactement.', 'conditionne'),
    ln('choc', 'fixe_controle', 'troisième cas', 'Si les capitaux sont contrôlés, les écarts de '
       'taux ne déclenchent plus de mouvements financiers massifs : le pays peut tenir sa parité '
       'sans renoncer à sa politique monétaire.', 'conditionne'),
    ln('choc', 'union', 'quatrième cas', 'Dans une union monétaire, le pays n’a plus ni taux de '
       'change ni taux directeur : la question n’est plus quel instrument choisir, mais comment '
       'utiliser le seul qui reste.', 'conditionne'),
    ln('triangle', 'fixe_forte', 'explique le renoncement', 'Tenir deux sommets — change stable '
       'et capitaux libres — oblige à lâcher le troisième : c’est pourquoi la politique monétaire '
       'devient ici subordonnée à la parité.'),
    ln('triangle', 'flex_forte', 'explique le gain', 'Renoncer à la stabilité du change permet de '
       'conserver les capitaux libres et l’autonomie monétaire : l’autonomie n’est pas gratuite, '
       'elle est payée en volatilité du taux de change.'),
    ln('triangle', 'fixe_controle', 'explique la troisième voie', 'Fermer la branche financière '
       'permet de garder les deux autres : c’est exactement l’architecture de Bretton Woods, et '
       'sa disparition explique le basculement des années 1980.'),
    ln('union', 'fixe_forte', 'généralise le cas', 'Un État membre de la zone euro se trouve dans '
       'la configuration de changes fixes avec forte mobilité, poussée à l’extrême : la parité '
       'n’est plus défendable, elle est définitivement abolie.', 'renforce'),
    ln('fuite', 'fixe_forte', 'affaiblit l’instrument restant', 'Même là où le budget est '
       'théoriquement très efficace, la propension à importer divise le multiplicateur : une '
       'partie de la relance soutient la production des partenaires.', 'limite'),
    ln('fuite', 'union', 'rend la coordination décisive', 'Dans une zone très intégrée '
       'commercialement, les fuites des uns sont les débouchés des autres : relancer ensemble '
       'transforme les pertes réciproques en effets de retour.', 'conditionne'),
    ln('fixe_forte', 'contrainte', 'débouche sur', 'Quand le déficit extérieur se creuse et que '
       'la parité est attaquée, la défense de la monnaie impose une politique restrictive : '
       'l’instrument budgétaire doit être abandonné malgré le chômage.'),
    ln('contrainte', 'choc', 'renverse la priorité', 'L’épisode français de 1983 montre que '
       'l’objectif extérieur peut l’emporter sur l’objectif intérieur : le choc initial reste '
       'non traité, et c’est le cadre institutionnel qui a décidé.', 'oppose'),
    ln('flex_forte', 'japon', 'ne garantit pas', 'Le flottement rend la politique monétaire '
       'efficace sur l’activité, mais il expose la monnaie : soutenir la demande peut déprécier '
       'le change et renchérir les importations.', 'limite'),
    ln('japon', 'verdict', 'nuance la conclusion', 'Si même un régime flexible laisse subsister '
       'un arbitrage entre activité et stabilité du change, aucune configuration ne supprime la '
       'contrainte extérieure : elle en change seulement la forme.'),
    ln('contrainte', 'verdict', 'fixe le prix', 'Le coût de chaque configuration se mesure dans '
       'les épisodes où l’instrument manquant aurait été nécessaire : c’est là que se décide '
       'réellement le choix du régime.'),
    ln('union', 'verdict', 'illustre l’arbitrage extrême', 'Renoncer définitivement au change et '
       'au taux directeur achète la suppression du risque de change entre membres, au prix d’une '
       'politique monétaire unique pour des situations hétérogènes.'),
    ln('verdict', 'triangle', 'reformule', 'La conclusion ramène au principe : on ne choisit pas '
       'un degré d’autonomie, on choisit quel sommet du triangle sacrifier, et donc quel '
       'instrument restera disponible au choc suivant.', 'renforce'),
]

v('vz-autonomie',
  'Autonomie monétaire : un même choc, quatre configurations',
  '2ᵉ année, chapitres 5, 6 et 7 · scénarios comparés',
  'strates',
  'Une économie entre en récession et son gouvernement veut relancer. Ce qu’il peut réellement '
  'faire ne dépend pas de sa volonté mais de deux choix institutionnels antérieurs : le régime '
  'de change et la liberté de circulation des capitaux. Cette visualisation part du même choc, '
  'déploie les quatre configurations possibles, montre le principe qui les ordonne — le triangle '
  'des incompatibilités — puis ce qui reste contraint dans tous les cas.',
  [('Un seul choc, quatre couloirs',
    'La deuxième bande se lit horizontalement : ce sont quatre réponses au même problème. '
    'Comparer les cases deux à deux — fixe contre flexible, capitaux libres contre contrôlés — '
    'est exactement l’exercice attendu en dissertation.'),
   ('La symétrie à retenir',
    'En mobilité parfaite, changes fixes et changes flexibles donnent des résultats exactement '
    'inversés : le budget est très efficace dans le premier cas et neutralisé dans le second, la '
    'monnaie fait l’inverse. C’est la démonstration centrale de Mundell-Fleming.'),
   ('Le triangle n’est pas une quatrième case',
    'Il n’est pas une configuration de plus mais le principe qui explique les trois autres : '
    'stabilité du change, libre circulation des capitaux et autonomie monétaire ne peuvent pas '
    'être tenues ensemble, et chaque régime indique lequel des trois a été sacrifié.'),
   ('Ce qu’aucun régime ne supprime',
    'La fuite par les importations réduit le multiplicateur partout ; la contrainte extérieure '
    'peut imposer l’abandon d’une relance ; et même un régime flexible laisse un arbitrage entre '
    'activité et stabilité du change, comme le montre le cas japonais.')],
  N, L,
  bandes=[(1, 'Le même choc'), (2, 'Quatre configurations'),
          (3, 'Ce qui ordonne le résultat'), (4, 'Ce qui reste contraint')],
  fam='Monnaie et finance internationales')
