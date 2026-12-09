# -*- coding: utf-8 -*-
"""Que deviennent les gains de productivité ?

Sources : 1re année, chapitre 6 (productivité, PGF, hétérogénéité sectorielle,
déversement, tertiarisation), chapitre 1 (partage de la valeur ajoutée, taux de
marge, usage de l'excédent brut d'exploitation), chapitre 8 (taylorisme,
fordisme, toyotisme), chapitre 10 (organisation du travail, syndicats),
2ᵉ année, chapitre 2 (coût salarial unitaire, modération salariale, allègements
de cotisations), chapitre 6 (désinflation compétitive), chapitre 8 (partage de
la valeur ajoutée et soutien de la demande).
"""

from vz_base import nd, ln, v

N = [
    nd('source', 'D’où viennent les gains', 'pilier',
       'Investissement, progrès technique, organisation du travail, qualification : la '
       'productivité ne monte pas toute seule, et ce qui l’élève détermine déjà qui peut en '
       'réclamer le fruit.',
       grp=1,
       defi='La productivité rapporte la production aux facteurs mobilisés. Ses gains viennent '
            'de l’accumulation de capital, du progrès technique incorporé dans les équipements, '
            'de l’organisation du travail et de la qualification de la main-d’œuvre. La '
            'productivité globale des facteurs mesure ce que l’accumulation seule n’explique '
            'pas : en France, le cours retient 3,1 points sur 5,2 % de croissance, soit environ '
            '60 %, mais obtenus par soustraction — ce résidu reste un indicateur d’ignorance '
            'autant qu’une mesure.',
       mec=[('Le résidu de Solow',
             'On mesure la contribution du travail et du capital, puis on attribue le reste au '
             'progrès technique : la PGF est donc définie par différence, ce qui en fait une '
             'mesure utile mais indirecte.'),
            ('L’organisation comme source distincte',
             'Taylorisme, chaîne de montage, juste-à-temps : les gains ne viennent pas seulement '
             'des machines mais de la manière dont le travail est prescrit, divisé et contrôlé.'),
            ('Des gains très inégaux selon les secteurs',
             'La productivité progresse rapidement dans l’agriculture et l’industrie, beaucoup '
             'plus lentement dans de nombreux services : cette hétérogénéité commande tout ce qui '
             'suit.')],
       aut=[{'n': 'Robert Solow',
             'i': 'La décomposition de la croissance attribue au progrès technique le résidu que '
                  'l’accumulation du travail et du capital n’explique pas.'},
            {'n': 'Frederick Taylor',
             'i': 'Observer les gestes, découper les tâches et chronométrer : l’organisation '
                  'scientifique du travail est elle-même une source de gains de productivité.'}],
       faits=[{'f': 'En France, la productivité globale des facteurs explique environ 3,1 points '
                    'sur 5,2 % de croissance, soit près de 60 %.',
               'p': 'L’essentiel de la croissance ne vient pas de l’accumulation de facteurs mais '
                    'de leur efficacité : c’est ce qui rend la question du partage décisive.'}],
       termes=['productivite', 'progres technique', 'productivite globale des facteurs',
               'investissement'],
       dos=['n1-productivite', 'n1-pgf']),

    nd('partage', 'Le moment du partage', 'coeur',
       'Un gain de productivité est une valeur ajoutée supplémentaire : elle peut aller aux '
       'prix, aux salaires, aux profits ou à l’emploi — et le choix n’a rien d’automatique.',
       grp=2,
       defi='Lorsque la production par unité de facteur augmente, l’économie dispose d’un surplus '
            'à répartir. Le partage de la valeur ajoutée se lit dans le taux de marge, qui '
            'rapporte l’excédent brut d’exploitation à la valeur ajoutée : un taux élevé signifie '
            'que l’essentiel revient à l’entreprise, un taux faible que l’essentiel a été versé '
            'en salaires et cotisations. Le cours pose explicitement la question : à qui doit '
            'revenir le profit, et avec quel effet sur la croissance ?',
       mec=[('Les destinations possibles',
             'Baisse des prix de vente, hausse des salaires, hausse de l’excédent brut '
             'd’exploitation, ou libération de main-d’œuvre : la même valeur ajoutée '
             'supplémentaire peut emprunter quatre chemins différents.'),
            ('Ce que mesure le taux de marge',
             'Taux de marge égal à l’excédent brut d’exploitation rapporté à la valeur ajoutée : '
             'c’est la part qui reste à l’entreprise après les salaires, les cotisations et les '
             'impôts de production.'),
            ('Ce que l’entreprise fait de l’excédent',
             'Verser des intérêts aux créanciers, payer l’impôt sur les sociétés, distribuer des '
             'dividendes, ou conserver une épargne brute qui finance l’investissement : le '
             'partage se rejoue à l’intérieur du profit.')],
       faits=[{'f': 'En 2022, le taux de marge des entreprises françaises s’élevait à 32 %.',
               'p': 'Le partage de la valeur ajoutée n’est pas une abstraction : il se mesure, et '
                    'ses variations sont au cœur des débats sur les salaires et '
                    'l’investissement.'},
              {'f': 'Un taux d’autofinancement supérieur à 100 % signifie que l’entreprise peut '
                    'financer seule ses investissements.',
               'p': 'La part du gain conservée en épargne brute décide de l’autonomie de '
                    'l’entreprise vis-à-vis des banques et des marchés.'}],
       termes=['partage de la valeur ajoutee', 'taux de marge', 'excedent brut d exploitation',
               'salaires'],
       dos=['n22-partage-valeur-ajoutee', 'n1-productivite']),

    nd('prix', 'Vers les prix', 'pilier',
       'Répercuter les gains en baisse de prix élève le pouvoir d’achat de tous et renforce la '
       'compétitivité — mais réduit la part qui revient aux salariés et aux actionnaires.',
       grp=3,
       defi='Un gain de productivité réduit le coût unitaire de production. Si l’entreprise le '
            'répercute sur son prix de vente, le pouvoir d’achat réel augmente pour l’ensemble '
            'des acheteurs, y compris les autres entreprises qui utilisent ce bien comme '
            'consommation intermédiaire. C’est le canal par lequel la productivité agit sur '
            'l’inflation et sur la compétitivité-prix : le cours en fait l’un des ressorts du '
            'cercle vertueux de la monnaie forte, où la pression concurrentielle pousse à des '
            'gains que la désinflation rend nécessaires.',
       mec=[('Du coût unitaire au prix',
             'Productivité en hausse à salaire inchangé, puis coût salarial unitaire en baisse, '
             'puis possibilité de baisser le prix sans réduire la marge : la concurrence décide '
             'si cette possibilité devient réalité.'),
            ('Le lien avec la désinflation',
             'Des gains de productivité répercutés sur les prix freinent l’inflation : la '
             'compétitivité se restaure par la maîtrise des coûts plutôt que par la dévaluation.'),
            ('Un gain qui se diffuse',
             'La baisse du prix d’un bien intermédiaire réduit les coûts des entreprises qui '
             'l’emploient : le gain initial se propage à des secteurs qui n’ont rien amélioré '
             'eux-mêmes.')],
       faits=[{'f': 'L’inflation française passe d’environ 14 % au début des années 1980 à '
                    'environ 2 % au début des années 1990.',
               'p': 'La désinflation s’appuie sur la maîtrise des coûts et sur les gains de '
                    'productivité : le partage vers les prix a une portée macroéconomique.'}],
       termes=['desinflation', 'competitivite prix', 'pouvoir d achat',
               'cout salarial unitaire'],
       dos=['n14-desinflation', 'n19-competitivite-prix']),

    nd('salaires', 'Vers les salaires', 'pilier',
       'Indexer les salaires sur la productivité soutient la demande et fonde le compromis '
       'fordiste : produire en masse suppose de pouvoir consommer en masse.',
       grp=3,
       defi='Le salaire est à la fois un coût pour l’entreprise et un revenu pour l’économie. '
            'Lorsque les gains de productivité sont partagés avec les salariés, le pouvoir '
            'd’achat progresse et la demande suit la production : c’est le principe du fordisme, '
            'qui associe la chaîne de montage pour produire en masse et la hausse des salaires '
            'pour que cette production trouve des débouchés. Le capitalisme fordiste se '
            'caractérise précisément par un compromis salarial et un partage des gains de '
            'productivité.',
       mec=[('Le bouclage de la demande',
             'Gains de productivité partagés, puis salaires en hausse, puis consommation en '
             'hausse, puis débouchés assurés pour la production supplémentaire : le partage rend '
             'la croissance soutenable du côté de la demande.'),
            ('Ce qui a changé avec le capitalisme financier',
             'Individualisation des salaires, flexibilité et poids accru des actionnaires '
             'remplacent le compromis salarial : les salaires d’une partie des ménages '
             'progressent moins vite que la productivité.'),
            ('Le substitut par le crédit',
             'Lorsque les salaires décrochent, la demande peut être soutenue autrement : aux '
             'États-Unis par le développement du crédit aux ménages, en France davantage par les '
             'revenus de transfert.')],
       aut=[{'n': 'Henry Ford',
             'i': 'La production de masse n’a de sens que si elle rencontre une consommation de '
                  'masse : la hausse des salaires fait partie du système productif, et non de sa '
                  'charité.'},
            {'n': 'Dominique Plihon',
             'i': 'Le passage du capitalisme fordiste au capitalisme financier substitue '
                  'l’individualisation des salaires et le pouvoir actionnarial au compromis '
                  'salarial fondé sur le partage des gains de productivité.'}],
       faits=[{'f': 'L’endettement immobilier de ménages fragiles contribue à la crise des '
                    'subprimes et à la crise de 2008.',
               'p': 'Quand le crédit remplace le salaire comme soutien de la demande, le partage '
                    'de la valeur ajoutée devient une question de stabilité financière.'}],
       termes=['fordisme', 'salaire', 'consommation de masse', 'pouvoir d achat'],
       dos=['n26-salaire-cout-revenu', 'n9-fordisme']),

    nd('profits', 'Vers les profits', 'pilier',
       'Conserver le gain finance l’investissement et l’innovation — ou alimente les dividendes '
       'et les rachats d’actions, selon la gouvernance.',
       grp=3,
       defi='La part du gain conservée par l’entreprise élève son excédent brut d’exploitation. '
            'Elle peut servir à investir, à innover et à monter en gamme, ce qui prépare les '
            'gains de productivité suivants ; elle peut aussi être distribuée aux actionnaires '
            'sous forme de dividendes ou de rachats d’actions. Le cours relie explicitement ce '
            'choix à la gouvernance : dans le capitalisme actionnarial, la valeur créée pour les '
            'actionnaires devient le critère de gestion.',
       mec=[('Le circuit vertueux',
             'Marge en hausse, puis capacité d’autofinancement accrue, puis investissement et '
             'montée en gamme, puis nouveaux gains de productivité : le profit conservé est le '
             'carburant de la productivité future.'),
            ('Le circuit financier',
             'Distribution de dividendes et rachats d’actions : lorsque les titres rachetés sont '
             'annulés, le bénéfice par action augmente à bénéfice total donné, sans qu’aucune '
             'capacité productive n’ait été créée.'),
            ('Le court-termisme',
             'La pression sur les résultats boursiers immédiats favorise les décisions dont les '
             'effets sont rapidement visibles, au risque de reporter des investissements '
             'productifs de long terme.')],
       faits=[{'f': 'Les investisseurs institutionnels détiennent plus de 50 % des actions en '
                    'France et aux États-Unis.',
               'p': 'La concentration de l’actionnariat donne aux détenteurs les moyens de peser '
                    'sur l’affectation du profit, donc sur la destination des gains de '
                    'productivité.'}],
       termes=['taux de marge', 'dividendes', 'autofinancement',
               'capitalisme actionnarial'],
       dos=['n8-capitalisme-actionnarial', 'n12-autofinancement']),

    nd('emploi', 'Vers l’emploi libéré', 'pilier',
       'Produire autant avec moins de travail libère de la main-d’œuvre : elle se déverse vers '
       'd’autres secteurs — à condition qu’ils existent et qu’elle puisse s’y adapter.',
       grp=3,
       defi='Un gain de productivité permet de produire la même quantité avec moins de travail. '
            'La main-d’œuvre ainsi libérée ne disparaît pas : selon Alfred Sauvy, elle se déverse '
            'vers d’autres secteurs. L’histoire économique montre deux grands déversements : de '
            'l’agriculture vers l’industrie, puis de l’industrie vers les services. La '
            'tertiarisation est donc la conséquence logique de gains de productivité inégaux '
            'selon les secteurs, et non un choix de société.',
       mec=[('Le mécanisme du déversement',
             'Gains de productivité dans un secteur, puis besoin de main-d’œuvre réduit à '
             'production donnée, puis transfert vers des secteurs où la productivité progresse '
             'moins vite et où la demande augmente : l’emploi se déplace au lieu de disparaître.'),
            ('Pourquoi le tertiaire absorbe',
             'La demande de santé, d’éducation, de loisirs et de services aux entreprises '
             'progresse tandis que la productivité y augmente lentement : l’emploi tertiaire '
             'croît mécaniquement.'),
            ('Ce qui peut bloquer le déversement',
             'Sauvy répond à l’idée que les machines détruisent l’emploi : le chômage ne vient '
             'pas des machines mais des difficultés d’adaptation de l’économie, donc de la '
             'formation, de la mobilité et du rythme du changement.')],
       aut=[{'n': 'Alfred Sauvy',
             'i': 'Les gains de productivité d’un secteur libèrent de la main-d’œuvre qui se '
                  'déverse vers un autre : le progrès technique détruit des emplois ici et en '
                  'crée ailleurs.'},
            {'n': 'Jean Fourastié',
             'i': 'La productivité transforme la structure des emplois : la tertiarisation '
                  'découle de gains très inégaux entre les trois secteurs.'}],
       faits=[{'f': 'Deux déversements historiques : agriculture vers industrie, puis industrie '
                    'vers services.',
               'p': 'La même cause — des gains de productivité inégaux — produit deux '
                    'transformations structurelles successives, séparées par un siècle.'}],
       termes=['deversement', 'tertiarisation', 'emploi', 'progres technique'],
       dos=['n10-travail-emploi', 'n1-productivite']),

    nd('rapport', 'Ce qui décide : le rapport de force et les règles', 'pilier',
       'Syndicats, salaire minimum, réformes du marché du travail, allègements de cotisations : '
       'le partage est un résultat institutionnel, pas une loi économique.',
       grp=4,
       defi='Rien dans la théorie n’impose qu’un gain de productivité aille aux salaires plutôt '
            'qu’aux marges. Ce sont les institutions qui tranchent : la négociation collective et '
            'la capacité d’action syndicale, le salaire minimum comme prix plancher, les règles '
            'du marché du travail, et la fiscalité qui pèse sur le coût du travail. Les '
            'trajectoires allemande et française illustrent deux choix opposés sur la même '
            'période.',
       mec=[('La modération salariale allemande',
             'Réformes du marché du travail et développement des mini-jobs, puis progression '
             'limitée des coûts salariaux, puis marges et capacité d’investissement en hausse, '
             'puis montée en gamme et exportations : le gain a été orienté vers la compétitivité.'),
            ('Le retournement de 2015',
             'La modération salariale ayant contribué au développement d’emplois faiblement '
             'rémunérés, l’Allemagne introduit un salaire minimum légal généralisé au 1er janvier '
             '2015, et son coût salarial unitaire progresse ensuite davantage.'),
            ('La voie française',
             'Depuis le début des années 1990, la France multiplie les allègements de cotisations '
             'patronales, notamment sur les bas salaires : le salaire net est maintenu tandis que '
             'le coût employeur diminue.')],
       aut=[{'n': 'Robert Boyer',
             'i': 'Le capitalisme n’est pas un ordre naturel mais une configuration '
                  'institutionnelle : le mode de partage des gains de productivité fait partie '
                  'de ce qui définit un régime de croissance.'}],
       faits=[{'f': 'Coût horaire du travail : environ 44,2 € en Allemagne, 44,4 € en France, '
                    '38 € en zone euro, 30,6 € en Italie, 25,9 € en Espagne.',
               'p': 'Des coûts horaires quasi identiques entre France et Allemagne interdisent '
                    'd’expliquer les écarts de performance par le seul niveau des salaires.'},
              {'f': 'Entre 2010 et 2025, le coût unitaire du travail allemand augmente davantage '
                    'que celui de la zone euro.',
               'p': 'L’avantage-coût obtenu par la modération salariale n’est pas permanent : il '
                    's’érode dès que le partage se rééquilibre.'}],
       termes=['syndicats', 'salaire minimum', 'moderation salariale',
               'cotisations sociales'],
       dos=['n10-salaire-minimum', 'n19-productivite-csu']),

    nd('concurrence', 'Ce qui décide aussi : l’intensité de la concurrence', 'detail',
       'Sur un marché concurrentiel, le gain passe dans les prix ; là où le pouvoir de marché '
       'est fort, il reste dans la marge.',
       grp=4,
       defi='La structure du marché décide de la destination d’un gain de coût. En concurrence '
            'vive, une entreprise qui ne répercute pas sa baisse de coût perd des parts de '
            'marché : le gain va aux acheteurs. Dès qu’une entreprise devient price maker, elle '
            'peut conserver l’écart entre le prix et le coût marginal : le gain alimente la '
            'rente. C’est pourquoi la politique de la concurrence et l’ouverture commerciale '
            'pèsent directement sur le partage des gains de productivité.',
       mec=[('Le canal concurrentiel',
             'Baisse du coût unitaire, puis pression des concurrents, puis répercussion sur les '
             'prix : le consommateur capte le gain que l’entreprise aurait préféré conserver.'),
            ('Le canal de la rente',
             'Barrières à l’entrée, puis pouvoir de fixation des prix, puis maintien du prix '
             'malgré la baisse du coût : le gain se transforme en marge durable plutôt qu’en '
             'pouvoir d’achat.'),
            ('L’ouverture comme aiguillon',
             'La pression concurrentielle internationale pousse les entreprises à chercher des '
             'gains de productivité, à innover et à monter en gamme, puisqu’elles ne peuvent plus '
             'compter sur des prix élevés protégés.')],
       faits=[{'f': 'Les politiques structurelles de la désinflation compétitive visaient à '
                    'introduire davantage de concurrence et à limiter le pouvoir de fixation des '
                    'prix.',
               'p': 'La concurrence est mobilisée comme instrument de partage : elle force la '
                    'répercussion des gains sur les prix.'}],
       termes=['concurrence', 'pouvoir de marche', 'rente', 'ouverture'],
       dos=['n5-pouvoir-marche', 'n27-concurrence']),

    nd('competitivite', 'L’effet extérieur', 'pilier',
       'Ce qui compte à l’international n’est pas le salaire horaire mais le coût salarial '
       'unitaire : le salaire rapporté à la productivité.',
       grp=5,
       defi='Le coût pertinent pour comparer la compétitivité du travail entre pays n’est pas le '
            'salaire horaire mais le coût salarial unitaire, c’est-à-dire le coût du travail '
            'rapporté à la productivité. Un salaire horaire deux fois plus élevé peut '
            'correspondre au même coût unitaire si la productivité est deux fois plus forte. '
            'C’est ce rapport qui explique qu’un pays à hauts salaires puisse rester compétitif, '
            'et qu’un pays à bas salaires ne le soit pas nécessairement.',
       mec=[('Le calcul qui dissout le paradoxe',
             'Coût salarial unitaire égal au coût du travail divisé par la productivité : deux '
             'économies aux salaires très différents peuvent produire au même coût, et c’est ce '
             'coût qui s’échange sur les marchés mondiaux.'),
            ('Le partage comme choix de compétitivité',
             'Orienter les gains vers la modération des coûts plutôt que vers les salaires '
             'améliore la compétitivité-prix à court terme ; orienter vers l’investissement '
             'améliore la compétitivité hors prix à plus long terme.'),
            ('La limite du raisonnement par les coûts',
             'Le redressement allemand ne s’explique pas uniquement par la modération salariale : '
             'la spécialisation industrielle, l’intégration productive avec l’Europe centrale et '
             'la qualité des produits y contribuent largement.')],
       faits=[{'f': 'Le cours écarte l’explication des difficultés françaises par un coût du '
                    'travail exceptionnellement élevé.',
               'p': 'Les coûts horaires français et allemands sont très proches : l’écart de '
                    'performance se joue sur la gamme et la spécialisation, pas sur le niveau des '
                    'salaires.'}],
       termes=['cout salarial unitaire', 'competitivite', 'montee en gamme',
               'specialisation'],
       dos=['n19-productivite-csu', 'n19-montee-en-gamme']),

    nd('demande', 'L’effet intérieur', 'limite',
       'Si les salaires décrochent durablement de la productivité, les débouchés manquent — et '
       'le crédit prend le relais.',
       grp=5,
       defi='Le salaire est un coût pour l’entreprise et un revenu pour l’économie : ce qui est '
            'économisé d’un côté peut manquer de l’autre. Lorsque les salaires d’une partie des '
            'ménages progressent moins vite que la productivité, la consommation se fragilise et '
            'les débouchés deviennent insuffisants ; il faut alors chercher un autre soutien à la '
            'demande. Le cours en identifie deux : le crédit aux ménages aux États-Unis, les '
            'revenus de transfert en France.',
       mec=[('Le décrochage et ses conséquences',
             'Salaires progressant moins vite que la productivité, puis consommation fragilisée, '
             'puis risque de débouchés insuffisants, puis recherche d’un autre soutien à la '
             'demande : le partage devient un problème macroéconomique.'),
            ('Le crédit comme substitut',
             'Développement du crédit aux ménages, puis consommation maintenue malgré des revenus '
             'stagnants, puis endettement croissant de ménages fragiles : le soutien tient tant '
             'que le crédit tient.'),
            ('La portée pour l’entreprise',
             'Le même arbitrage se pose à l’échelle de la firme : comprimer les coûts améliore la '
             'marge, mais si toutes les entreprises le font, elles réduisent ensemble la demande '
             'qui leur est adressée.')],
       opp=[{'t': 'Modérer les salaires améliore la compétitivité et finit toujours par profiter '
                  'à l’emploi.',
             'qui': 'Lecture par les coûts',
             'rep': 'Le salaire est aussi un revenu : la modération généralisée réduit les '
                    'débouchés intérieurs, et le soutien par le crédit a montré en 2008 qu’il '
                    'déplace le problème vers la stabilité financière.'}],
       faits=[{'f': 'En France, les revenus de transfert jouent un rôle important dans le soutien '
                    'du revenu disponible et de la consommation.',
               'p': 'Lorsque le partage primaire se déforme, la redistribution prend le relais : '
                    'le débat sur les salaires devient un débat sur la protection sociale.'}],
       termes=['demande globale', 'consommation', 'credit aux menages',
               'revenus de transfert'],
       dos=['n22-partage-valeur-ajoutee', 'n7-consommation']),

    nd('bilan', 'À quelles conditions un gain profite à tous', 'sortie',
       'Un gain de productivité n’est ni une bonne ni une mauvaise nouvelle en soi : son effet '
       'dépend de qui le capte et de ce qu’il en fait.',
       grp=6,
       defi='La même hausse de productivité peut élever le pouvoir d’achat, financer '
            'l’investissement, restaurer la compétitivité ou simplement gonfler des dividendes. '
            'Trois conditions séparent les trajectoires : que la concurrence ou la négociation '
            'oblige à répercuter le gain quelque part plutôt qu’à le laisser en rente ; que la '
            'main-d’œuvre libérée trouve des emplois et la formation pour s’y adapter ; et que la '
            'part conservée par les entreprises finance effectivement l’investissement plutôt que '
            'la seule distribution.',
       mec=[('Première condition : que le gain soit effectivement partagé',
             'Sans concurrence ni contre-pouvoir, le gain reste dans la marge sans financer '
             'l’investissement : il devient rente, et aucun des canaux de diffusion ne '
             'fonctionne.'),
            ('Deuxième condition : que le déversement s’opère',
             'Le bilan en emploi n’est positif que si les secteurs d’accueil existent et si la '
             'formation permet d’y entrer : le chômage vient des difficultés d’adaptation, non '
             'des machines.'),
            ('Troisième condition : que le profit retourne à la production',
             'Si la part conservée alimente surtout les dividendes et les rachats d’actions, les '
             'gains futurs ne sont pas préparés : le circuit se referme sur lui-même.')],
       args=[{'a': 'Poser la question du partage plutôt que du niveau des gains permet de relier '
                   'des chapitres habituellement traités séparément : la croissance, le marché du '
                   'travail, la compétitivité internationale et la gouvernance des entreprises '
                   'parlent en réalité du même surplus.',
              'lim': 'Le partage observé résulte aussi de rapports de force et de choix '
                     'politiques que l’analyse économique décrit mieux qu’elle ne les prédit.'}],
       faits=[{'f': 'Le capitalisme fordiste associe compromis salarial et partage des gains de '
                    'productivité ; le capitalisme financier, individualisation et pouvoir '
                    'actionnarial.',
               'p': 'Deux régimes successifs ont donné deux réponses opposées à la même question, '
                    'avec des conséquences différentes sur la demande et sur l’investissement.'}],
       termes=['repartition', 'croissance', 'investissement', 'inegalites'],
       dos=['n27-repartition', 'n22-partage-valeur-ajoutee']),
]

L = [
    ln('source', 'partage', 'dégage un surplus', 'Produire davantage avec les mêmes facteurs crée '
       'une valeur ajoutée supplémentaire : c’est ce surplus, et lui seul, qui va devoir être '
       'réparti entre les acteurs de la production.'),
    ln('partage', 'prix', 'première destination', 'Répercuter le gain sur le prix de vente le '
       'transfère aux acheteurs : le pouvoir d’achat réel augmente sans qu’aucun salaire nominal '
       'n’ait été relevé.', 'conditionne'),
    ln('partage', 'salaires', 'deuxième destination', 'Partager le gain avec les salariés élève '
       'le pouvoir d’achat et la demande : c’est le ressort du compromis fordiste, qui fait de la '
       'hausse des salaires une condition des débouchés.', 'conditionne'),
    ln('partage', 'profits', 'troisième destination', 'Conserver le gain élève l’excédent brut '
       'd’exploitation : il peut alors financer l’investissement ou être distribué, et ce second '
       'partage est aussi décisif que le premier.', 'conditionne'),
    ln('partage', 'emploi', 'quatrième destination', 'Produire autant avec moins de travail '
       'libère de la main-d’œuvre : le gain prend la forme d’un temps de travail disponible '
       'ailleurs, et non d’un revenu supplémentaire immédiat.', 'conditionne'),
    ln('rapport', 'salaires', 'arbitre', 'Négociation collective, salaire minimum et règles du '
       'marché du travail décident de la part qui revient aux salariés : le partage est un '
       'résultat institutionnel, pas une donnée technique.', 'conditionne'),
    ln('rapport', 'profits', 'arbitre aussi', 'Les allègements de cotisations et la modération '
       'salariale orientent le gain vers les marges : l’État participe donc directement à la '
       'répartition du surplus.', 'conditionne'),
    ln('concurrence', 'prix', 'force la répercussion', 'Une entreprise qui ne baisse pas son prix '
       'alors que son coût a baissé perd des parts de marché : la concurrence transforme une '
       'possibilité en obligation.', 'conditionne'),
    ln('concurrence', 'profits', 'limite la rente', 'Là où les barrières à l’entrée sont fortes, '
       'l’entreprise conserve l’écart entre le prix et le coût : le gain devient rente au lieu de '
       'se diffuser.', 'limite'),
    ln('prix', 'competitivite', 'améliore', 'Des prix contenus grâce aux gains de productivité '
       'restaurent la compétitivité-prix sans dévaluation : c’est la logique même de la '
       'désinflation compétitive.'),
    ln('salaires', 'competitivite', 'pèse sur', 'Des salaires progressant plus vite que la '
       'productivité élèvent le coût salarial unitaire : le partage interne se lit immédiatement '
       'dans la position extérieure du pays.', 'limite'),
    ln('salaires', 'demande', 'soutient', 'Le salaire est un revenu autant qu’un coût : partagé, '
       'le gain de productivité alimente la consommation et assure les débouchés de la production '
       'supplémentaire.'),
    ln('profits', 'source', 'prépare les gains suivants', 'La part conservée et investie finance '
       'les équipements, la recherche et la montée en gamme : le profit d’aujourd’hui est la '
       'productivité de demain — s’il est investi.', 'renforce'),
    ln('profits', 'demande', 'peut assécher', 'Si la part conservée alimente surtout les '
       'dividendes et les rachats d’actions, elle ne revient ni en salaires ni en investissement : '
       'la demande intérieure en est privée deux fois.', 'limite'),
    ln('emploi', 'demande', 'conditionne', 'Le déversement n’est favorable que si la main-d’œuvre '
       'libérée retrouve un emploi : sinon, le gain de productivité se traduit par une perte de '
       'revenu et de débouchés.', 'conditionne'),
    ln('competitivite', 'bilan', 'un critère parmi d’autres', 'La compétitivité mesure l’effet '
       'extérieur du partage, mais elle ne dit rien de sa soutenabilité intérieure : un coût '
       'unitaire maîtrisé peut coexister avec une demande atone.'),
    ln('demande', 'bilan', 'impose la condition macroéconomique', 'Un partage durablement '
       'défavorable aux salaires fragilise la demande et pousse à lui substituer le crédit : le '
       'bilan du gain de productivité dépend donc de ce bouclage.'),
    ln('emploi', 'bilan', 'impose la condition sociale', 'Le bilan en emploi dépend de la capacité '
       'd’adaptation de l’économie — formation, mobilité, secteurs d’accueil — et non du rythme '
       'du progrès technique lui-même.'),
]

v('vz-productivite',
  'Que deviennent les gains de productivité ?',
  'Chapitres 1, 6, 8 et 2ᵉ année, chapitre 2 · du surplus à son partage',
  'flux',
  'Un gain de productivité crée un surplus, et ce surplus doit aller quelque part : dans les '
  'prix, dans les salaires, dans les profits ou dans du temps de travail libéré. Cette '
  'visualisation suit le trajet complet, des sources du gain jusqu’à ses effets intérieurs et '
  'extérieurs, en montrant au centre ce qui décide réellement du partage — les institutions du '
  'travail et l’intensité de la concurrence — et en terminant par les conditions auxquelles un '
  'gain de productivité profite à l’ensemble de l’économie.',
  [('Le partage est le cœur du sujet',
    'La colonne centrale n’est pas une étape parmi d’autres : c’est là que tout se joue. Une '
    'copie qui traite la productivité sans poser la question de sa répartition se prive de '
    'l’essentiel du raisonnement.'),
   ('Quatre destinations, un seul surplus',
    'Prix, salaires, profits, emploi libéré : ce que reçoit l’un, les autres ne le reçoivent pas. '
    'Suivre les quatre flèches qui partent du partage permet de construire un plan complet sur '
    'n’importe quel sujet touchant à la productivité.'),
   ('Salaire horaire et coût salarial unitaire',
    'La comparaison internationale ne porte pas sur le salaire mais sur le coût du travail '
    'rapporté à la productivité. Des coûts horaires français et allemands quasi identiques '
    'interdisent d’expliquer les écarts de performance par le seul niveau des salaires.'),
   ('Le même surplus relie quatre chapitres',
    'La croissance, le marché du travail, la compétitivité internationale et la gouvernance '
    'd’entreprise parlent en réalité du même objet : ce que devient la valeur ajoutée '
    'supplémentaire créée par les gains de productivité.')],
  N, L,
  bandes=[(1, 'D’où viennent les gains'), (2, 'Le partage'),
          (3, 'Quatre destinations'), (4, 'Ce qui décide'),
          (5, 'Les effets'), (6, 'Les conditions')],
  fam='Innovation, travail et entreprise')
