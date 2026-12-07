# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 1 (clé 21)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('21',
          'L’ouverture internationale et la mondialisation',
          'Le chapitre distingue d’abord trois ouvertures — commerciale, productive, '
          'financière et monétaire — puis montre comment leur combinaison forme un '
          'processus, la mondialisation. Il en examine ensuite les asymétries, en donne '
          'la traduction comptable dans la balance des paiements, et termine par les '
          'instruments qui permettent de la mesurer sans se tromper.',
          'L’ouverture internationale')

# ================================================ 1. dimensions
C.zone()
C.branche(
    'Les trois dimensions de l’ouverture',
    partie(
        'Parler d’« ouverture » sans préciser laquelle est la première imprécision à '
        'éviter : une économie peut être très ouverte au commerce et fermée aux '
        'capitaux, ou l’inverse. Le chapitre distingue donc trois dimensions, qui ne '
        'progressent ni au même rythme ni pour les mêmes raisons.',
        ['L’ouverture commerciale vient d’abord : c’est la plus ancienne et la plus '
         'visible, celle des biens et des services.',
         'L’ouverture productive s’y ajoute lorsque ce sont les facteurs eux-mêmes — '
         'capital productif et travail — qui franchissent les frontières.',
         'L’ouverture financière et monétaire achève le mouvement : elle fait circuler '
         'les placements, et impose le passage par le marché des changes.']),
    'ouverture commerciale les echanges de biens',
    schemas=['s1'],
    sous=(
        C.sous('L’ouverture commerciale',
               notion('L’ouverture commerciale désigne la participation d’une économie aux '
                      'échanges internationaux de biens et de services. Elle se mesure par '
                      'le taux d’ouverture, qui rapporte la demi-somme des exportations et '
                      'des importations au produit intérieur brut.',
                      dist=('Le libre-échange',
                            'Le libre-échange est une politique — l’absence d’entraves aux '
                            'échanges ; l’ouverture commerciale est un fait mesurable. Un '
                            'pays peut être très ouvert sans avoir choisi le libre-échange, '
                            'et inversement.'),
                      ex='Les services occupent une place croissante dans ces échanges, ce '
                         'qui complique la mesure : un service est consommé là où il est '
                         'produit dans certains cas, exporté sans franchir physiquement de '
                         'frontière dans d’autres.'),
               'ouverture commerciale les echanges de biens'),
        C.sous('L’ouverture productive',
               notion('L’ouverture productive désigne la circulation internationale des '
                      'facteurs de production : le capital productif, par les '
                      'investissements directs à l’étranger, et le travail, par les '
                      'migrations internationales. Ce ne sont plus les produits qui se '
                      'déplacent, mais les moyens de les produire.',
                      dist=('Le capital productif et le capital financier',
                            'L’investissement direct vise une influence durable sur la '
                            'gestion d’une entreprise ; l’investissement de portefeuille '
                            'est un placement financier, sans intention de contrôle. La '
                            'même somme de capital relève de l’ouverture productive dans '
                            'le premier cas, de l’ouverture financière dans le second.'),
                      ex='Une entreprise qui construit une usine à l’étranger réalise un '
                         'investissement direct ; la même entreprise qui achète 2 % des '
                         'actions d’une société étrangère réalise un investissement de '
                         'portefeuille.'),
               'ouverture productive la circulation'),
        C.sous('L’ouverture financière et monétaire',
               notion('L’ouverture financière désigne la circulation internationale des '
                      'placements : achats de titres, prêts, dépôts. Elle est aussi '
                      'monétaire, parce que toute opération entre deux espaces monétaires '
                      'suppose une conversion : l’acheteur doit se procurer la devise du '
                      'vendeur sur le marché des changes.',
                      dist=('L’ouverture commerciale',
                            'L’ouverture commerciale porte sur des flux de biens et de '
                            'services, enregistrés au compte courant ; l’ouverture '
                            'financière porte sur des flux d’actifs, enregistrés au '
                            'compte financier. Les deux se répondent dans la balance des '
                            'paiements.'),
                      ex='L’achat d’un bon du Trésor américain par un résident français '
                         'suppose de vendre des euros contre des dollars : l’opération '
                         'financière engendre mécaniquement une opération de change.'),
               'ouverture financiere devient aussi une ouverture monetaire',
               schemas=['s1']),
    ))

# =========================================== 2. processus de mondialisation
C.zone('Definir la mondialisation et comprendre ses premiers enjeux')
C.branche(
    'Le processus de mondialisation',
    partie(
        'La mondialisation n’est pas un état mais un processus : elle progresse, ralentit '
        'et peut se renverser. Cette partie en donne la définition, la décomposition par '
        'Michalet en trois configurations successives, et la chronologie en vagues '
        'historiques.',
        ['On part de la définition, pour fixer les deux termes qu’elle met en jeu : '
         'interdépendance et intégration, qui ne disent pas la même chose.',
         'Les trois configurations de Michalet donnent ensuite la logique du processus : '
         'chacune prépare la suivante.',
         'Les vagues historiques fournissent enfin la chronologie, et montrent que le '
         'mouvement est réversible.']),
    'La mondialisation un processus d interdependance',
    schemas=['s2'],
    sous=(
        C.sous('Interdépendance et intégration',
               notion('La mondialisation désigne un processus d’interdépendance et '
                      'd’intégration croissantes des économies nationales. Les deux termes '
                      'ne sont pas équivalents : l’interdépendance décrit le fait que ce '
                      'qui se passe dans un pays affecte les autres ; l’intégration décrit '
                      'la constitution d’un espace économique unifié, où les prix tendent à '
                      'converger.',
                      dist=('L’internationalisation',
                            'L’internationalisation désigne simplement l’extension des '
                            'activités au-delà des frontières. La mondialisation suppose '
                            'davantage : une organisation à l’échelle mondiale, où les '
                            'décisions sont prises en fonction d’un espace devenu unique.'),
                      ex='Deux pays peuvent être très interdépendants — un choc chez l’un '
                         'frappe l’autre — sans être intégrés, si leurs marchés restent '
                         'séparés et leurs prix très différents.',
                      note='Insister sur le mot « processus » est décisif en dissertation : '
                           'il autorise à parler de ralentissement et de réversibilité, '
                           'donc de démondialisation ou de fragmentation.'),
               'definition a retenir'),
        C.sous('Les trois configurations de Michalet',
               auteur('Charles-Albert Michalet décrit la mondialisation comme un processus '
                      'multidimensionnel qui franchit trois configurations successives : '
                      'une dimension internationale, portée par le commerce ; une dimension '
                      'multinationale, portée par les firmes et leur production ; une '
                      'dimension globale, portée par la finance.',
                      'Le raisonnement est cumulatif : chaque configuration ne remplace pas '
                      'la précédente, elle s’y ajoute et en modifie le fonctionnement. La '
                      'dimension internationale relie des économies qui restent distinctes, '
                      'et les échanges y portent sur des produits finis. La dimension '
                      'multinationale déplace la production elle-même : la firme organise '
                      'ses implantations à l’échelle du monde, et une part croissante des '
                      'échanges devient intra-firme. La dimension globale, enfin, unifie '
                      'les marchés de capitaux : c’est elle qui donne à l’ensemble son '
                      'caractère mondial et non plus seulement international.',
                      'La mondialisation se lit comme une superposition de configurations : '
                      'c’est pourquoi on ne peut pas la réduire au commerce, ni la dater '
                      'd’une seule rupture.',
                      pts=['Dimension internationale : le commerce de produits finis.',
                           'Dimension multinationale : les firmes multinationales et la '
                           'production.',
                           'Dimension globale : la finance et l’unification des marchés de '
                           'capitaux.']),
               'Michalet',
               schemas=['s2']),
        C.sous('Les vagues historiques',
               fait('Trois vagues scandent le processus. La première mondialisation, de '
                    '1870 à 1913, repose sur la baisse des coûts de transport, l’étalon-or '
                    'et la domination européenne. Après 1945 s’ouvre une remondialisation, '
                    'organisée par des institutions multilatérales et longtemps limitée aux '
                    'pays développés. L’hypermondialisation, de 1990 à 2008, voit une '
                    'ouverture quantitativement sans précédent, portée par l’entrée des '
                    'économies émergentes.',
                    'Cette chronologie établit la réversibilité : l’entre-deux-guerres a '
                    'défait la première mondialisation, et le ralentissement observé depuis '
                    '2008 montre que l’hypermondialisation n’est pas un point d’arrivée. '
                    'C’est l’argument central contre toute lecture de la mondialisation '
                    'comme un mouvement naturel et irréversible.',
                    pts=['1870-1913 : première mondialisation, domination européenne.',
                         'Après 1945 : remondialisation encadrée par le multilatéralisme.',
                         '1990-2008 : hypermondialisation, puis ralentissement.']),
               'hypermondialisation',
               schemas=['s3']),
    ))

# ============================================ 3. asymétries
C.zone('Une mondialisation asymetrique rapports de force')
C.branche(
    'Une mondialisation asymétrique',
    partie(
        'La mondialisation ne distribue pas ses gains également : elle met en relation des '
        'économies dont les positions diffèrent, et elle redessine les inégalités à '
        'l’intérieur de chaque pays autant qu’entre eux. Cette partie examine les rapports '
        'de force, puis les gagnants et les perdants, puis la mesure des inégalités.',
        ['Les rapports de force viennent d’abord : la spécialisation n’est pas choisie '
         'librement par tous.',
         'Les gagnants et les perdants en découlent, et la même personne peut être les '
         'deux selon qu’on la considère comme consommateur, travailleur ou épargnant.',
         'La mesure des inégalités conclut : Milanovic montre que la mondialisation a '
         'réduit certains écarts entre pays tout en en creusant d’autres à l’intérieur '
         'des pays.']),
    'Prebisch',
    schemas=['s4'],
    sous=(
        C.sous('Centre, périphérie et institutions',
               auteur('Raúl Prebisch oppose un centre, qui exporte des produits '
                      'manufacturés, et une périphérie, spécialisée dans les produits '
                      'primaires. Cette division internationale du travail n’est pas '
                      'neutre : elle fige les positions et transmet les gains de '
                      'productivité de façon asymétrique.',
                      'Le raisonnement part de la dégradation des termes de l’échange : les '
                      'prix des produits primaires progressent moins vite que ceux des '
                      'produits manufacturés, de sorte que la périphérie doit exporter '
                      'toujours davantage pour importer autant. S’y ajoute un argument '
                      'institutionnel, développé par Acemoglu et Robinson : des '
                      'institutions extractives, héritées de la colonisation, organisent '
                      'le prélèvement des ressources au profit d’une minorité et '
                      'découragent l’investissement productif. Les deux explications se '
                      'complètent : l’une porte sur les prix, l’autre sur les règles.',
                      'La spécialisation internationale n’est pas un choix libre : elle '
                      'résulte d’un rapport de force et d’un héritage institutionnel, ce '
                      'qui justifie de parler de mondialisation asymétrique plutôt que '
                      'd’échange mutuellement avantageux.',
                      pts=['Prebisch : centre industriel contre périphérie primaire.',
                           'Dégradation des termes de l’échange de la périphérie.',
                           'Acemoglu et Robinson : les institutions extractives bloquent '
                           'l’investissement.']),
               'Prebisch'),
        C.sous('Gagnants et perdants de la mondialisation',
               notion('La question « qui gagne à la mondialisation ? » n’admet pas de '
                      'réponse par catégorie sociale, parce qu’un même individu occupe '
                      'plusieurs positions. Comme consommateur, il bénéficie de prix plus '
                      'bas et d’une variété accrue. Comme travailleur, il gagne ou perd '
                      'selon que son activité est exposée ou abritée de la concurrence '
                      'internationale. Comme épargnant, il peut profiter de la '
                      'diversification permise par la globalisation financière.',
                      dist=('Le théorème de Stolper-Samuelson',
                            'Le théorème prédit que l’ouverture profite au facteur '
                            'abondant et pénalise le facteur rare : dans un pays développé, '
                            'le travail peu qualifié est le facteur relativement rare, donc '
                            'perdant. C’est une prédiction théorique, qui suppose la '
                            'mobilité des facteurs entre secteurs — ce que l’observation '
                            'dément en partie.'),
                      ex='La malédiction des ressources illustre un cas limite : une '
                         'dotation abondante en matières premières peut freiner le '
                         'développement, en concentrant les revenus, en décourageant la '
                         'diversification et en exposant le pays aux variations des cours '
                         'mondiaux.',
                      note='La montée en gamme est la stratégie inverse : déplacer la '
                           'spécialisation vers des produits dont la demande est moins '
                           'sensible au prix et davantage à la qualité.'),
               'Stolper Samuelson'),
        C.sous('Milanovic et la mesure des inégalités',
               auteur('Branko Milanovic montre que l’hypermondialisation produit un « big '
                      'bang » des inégalités mondiales : elle réduit fortement les écarts '
                      'entre certains pays, tout en laissant stagner les classes populaires '
                      'des pays développés.',
                      'La courbe de l’éléphant en donne la représentation : les gains de '
                      'revenu les plus forts se concentrent sur les classes moyennes des '
                      'pays émergents, notamment chinoises, et sur le sommet de la '
                      'distribution mondiale ; les classes populaires des pays riches '
                      'occupent le creux de la courbe. L’indice de Theil complète la '
                      'lecture, parce qu’il se décompose en inégalités entre pays et '
                      'inégalités à l’intérieur des pays : il permet ainsi de montrer que '
                      'les premières reculent pendant que les secondes progressent.',
                      'La mondialisation n’augmente ni ne réduit « les » inégalités : elle '
                      'les redistribue, en réduisant celles qui séparent les pays et en '
                      'creusant celles qui traversent chaque société.',
                      pts=['Courbe de l’éléphant : gains des classes moyennes émergentes et '
                           'du sommet mondial.',
                           'Theil : décomposition entre inégalités interpays et '
                           'intrapays.',
                           'Divergence croissante entre les pays en développement '
                           'eux-mêmes.']),
               'Milanovic', schemas=['s4'], depuis=0),
    ))

# ============================================ 4. analyse macroéconomique
C.zone('balance des paiements')
C.branche(
    'La traduction comptable : balance des paiements',
    partie(
        'L’ouverture a une traduction comptable rigoureuse. La balance des paiements '
        'enregistre tous les flux entre résidents et non-résidents ; une identité relie '
        'le solde extérieur aux comportements d’épargne et d’investissement ; et la '
        'position extérieure nette mesure le stock qui en résulte.',
        ['La balance des paiements vient d’abord : elle fournit le cadre d’enregistrement '
         'et la distinction entre haut et bas de balance.',
         'L’identité X − M = (S − I) + (T − G) donne ensuite la lecture économique de ce '
         'solde : il n’est pas un résultat du commerce seul.',
         'La position extérieure nette conclut en passant du flux au stock, et introduit '
         'le risque d’arrêt brutal des financements.']),
    'balance des paiements',
    schemas=['s5'],
    sous=(
        C.sous('La balance des paiements',
               notion('La balance des paiements enregistre l’ensemble des opérations entre '
                      'les résidents d’un pays et le reste du monde sur une période. Le '
                      'haut de la balance regroupe le compte courant — biens, services, '
                      'revenus, transferts — et le compte de capital ; le bas enregistre '
                      'le compte financier, c’est-à-dire les mouvements d’actifs qui '
                      'financent le solde précédent.',
                      dist=('La balance commerciale',
                            'La balance commerciale ne retient que les biens, parfois les '
                            'biens et services : elle n’est qu’une composante du compte '
                            'courant, lequel intègre aussi les revenus du travail et du '
                            'capital et les transferts.'),
                      ex='Un déficit courant signifie que le pays a dépensé plus qu’il n’a '
                         'reçu : il présente un besoin de financement, nécessairement '
                         'couvert au bas de la balance par des entrées nettes de '
                         'capitaux.'),
               'balance des paiements'),
        C.sous('L’identité épargne-investissement',
               meca('On part de l’équilibre emplois-ressources d’une économie ouverte et '
                    'l’on cherche à relier le solde extérieur aux comportements internes.',
                    [('On écrit que la production se partage entre consommation, '
                      'investissement, dépenses publiques et exportations nettes.',
                      'Parce que toute production est soit absorbée à l’intérieur, soit '
                      'vendue à l’extérieur : c’est une identité comptable, pas une '
                      'hypothèse.'),
                     ('On remplace le revenu par ses emplois : consommation, épargne '
                      'privée et impôts.',
                      'Parce que le revenu distribué est nécessairement consommé, épargné '
                      'ou prélevé.'),
                     ('On obtient X − M = (S − I) + (T − G).',
                      'Parce qu’en égalisant les deux écritures, la consommation '
                      's’élimine et le solde extérieur apparaît comme la somme de deux '
                      'soldes internes.'),
                     ('On lit le résultat : le solde extérieur est la somme du solde des '
                      'agents privés et de celui des administrations publiques.',
                      'Parce que (S − I) mesure la capacité de financement privée et '
                      '(T − G) celle des administrations.')],
                    'Un déficit extérieur ne traduit donc pas nécessairement un problème de '
                    'compétitivité : il peut venir d’un déficit public, d’un '
                    'investissement privé dynamique ou d’une épargne insuffisante. '
                    'Inversement, un excédent peut signaler une demande intérieure '
                    'déprimée plutôt qu’une réussite exportatrice.',
                    hyp=['Si le déficit public se creuse sans que l’épargne privée '
                         'augmente, le déficit extérieur suit : c’est la configuration des '
                         'déficits jumeaux observée aux États-Unis.',
                         'Si l’épargne privée excède durablement l’investissement, le pays '
                         'dégage un excédent extérieur même avec un déficit public : '
                         'l’Allemagne et la Chine en fournissent les exemples.'],
                    pts=['(S − I) : capacité ou besoin de financement des agents privés.',
                         '(T − G) : solde des administrations publiques.',
                         'Surépargne et sous-investissement expliquent certains excédents '
                         'durables.']),
               'deficits jumeaux',
               schemas=['s5']),
        C.sous('La position extérieure nette',
               notion('La position extérieure nette mesure un stock : les avoirs détenus '
                      'par les résidents sur le reste du monde, moins les engagements '
                      'envers les non-résidents, à une date donnée. Elle dit si le pays est '
                      'créancier ou débiteur net vis-à-vis de l’extérieur.',
                      dist=('Le cumul des soldes courants',
                            'La position extérieure nette ne se réduit pas au cumul des '
                            'soldes courants : la valorisation la modifie, puisqu’une '
                            'variation du prix des titres ou du taux de change change la '
                            'valeur des actifs détenus sans qu’aucun flux n’ait eu lieu.'),
                      ex='Un pays durablement débiteur dépend de la reconduction de ses '
                         'financements extérieurs : il est exposé au sudden stop, l’arrêt '
                         'brutal des entrées de capitaux, qui peut s’accompagner d’une '
                         'fuite des fonds déjà placés.'),
               'position exterieure nette'),
    ))

# ============================================ 5. mesures
C.zone('taux de couverture')
C.branche(
    'Mesurer l’ouverture sans se tromper',
    partie(
        'Les indicateurs traditionnels de l’ouverture ont été conçus pour un commerce de '
        'produits finis. Dès lors que la production est fragmentée entre plusieurs pays, '
        'ils surestiment les flux et masquent les dépendances réelles. Cette partie '
        'confronte donc les indicateurs classiques à la mesure en valeur ajoutée.',
        ['Les indicateurs traditionnels viennent d’abord, parce qu’ils restent la base du '
         'vocabulaire : taux d’ouverture, de couverture, de pénétration.',
         'Le commerce en valeur ajoutée vient ensuite corriger leur biais, en suivant la '
         'valeur réellement créée dans chaque pays.',
         'Les deux lectures se complètent : la première dit l’intensité des flux, la '
         'seconde dit qui en tire la valeur.']),
    'taux de couverture',
    schemas=['s6'],
    sous=(
        C.sous('Les indicateurs traditionnels',
               notion('Le taux d’ouverture rapporte la demi-somme des exportations et des '
                      'importations au PIB et mesure l’intensité des échanges. Le taux de '
                      'couverture rapporte les exportations aux importations d’un produit '
                      'ou d’une branche : au-dessus de 100 %, le pays est excédentaire. Le '
                      'taux de pénétration rapporte les importations à la demande '
                      'intérieure et mesure la part du marché national servie par '
                      'l’étranger.',
                      dist=('Le taux de couverture et le solde commercial',
                            'Le solde est une différence, exprimée en valeur ; le taux de '
                            'couverture est un rapport, exprimé en pourcentage. Un même '
                            'solde négatif correspond à des taux de couverture très '
                            'différents selon le volume des échanges concernés.'),
                      ex='L’élasticité-prix complète la panoplie : elle mesure la '
                         'sensibilité des volumes échangés à une variation des prix, et '
                         'conditionne l’effet d’une dévaluation sur le solde commercial.'),
               'taux de couverture'),
        C.sous('Le commerce en valeur ajoutée',
               meca('Un bien est désormais produit par étapes réparties entre plusieurs '
                    'pays — c’est la décomposition internationale des processus productifs. '
                    'Les statistiques douanières, elles, enregistrent la valeur totale du '
                    'bien à chaque passage de frontière.',
                    [('Un composant franchit plusieurs frontières avant l’assemblage '
                      'final.',
                      'Parce que les chaînes de valeur mondiales répartissent les étapes '
                      'là où chacune est la moins coûteuse.'),
                     ('Chaque passage est comptabilisé pour la valeur totale du bien, et '
                      'non pour la valeur ajoutée à cette étape.',
                      'Parce que la douane enregistre ce qui entre et sort, sans savoir '
                      'quelle part de la valeur a été créée sur place.'),
                     ('Les flux bruts sont donc gonflés par des doubles comptages.',
                      'Parce que la même valeur est enregistrée autant de fois qu’elle '
                      'traverse une frontière.'),
                     ('Le pays d’assemblage apparaît comme l’exportateur principal, alors '
                      'qu’il ne capte qu’une faible part de la valeur.',
                      'Parce que la statistique attribue au dernier maillon l’intégralité '
                      'du prix du produit fini.')],
                    'La mesure en valeur ajoutée corrige ce biais en n’attribuant à chaque '
                    'pays que la valeur qu’il a effectivement créée. Elle change la lecture '
                    'des déséquilibres bilatéraux et révèle des dépendances que les flux '
                    'bruts masquaient, notamment sur les intrants critiques.',
                    hyp=['Si la production restait intégrée dans un seul pays, les deux '
                         'mesures coïncideraient : c’est la fragmentation qui crée '
                         'l’écart.',
                         'Si l’on raisonne en dépendance plutôt qu’en solde, l’indicateur '
                         'pertinent n’est plus le montant échangé mais la substituabilité '
                         'de l’intrant importé.'],
                    pts=['L’exemple de l’iPhone : la valeur attribuée au pays d’assemblage '
                         'dépasse de loin la valeur qu’il crée.',
                         'DIPP : décomposition internationale des processus productifs.']),
               'iphone',
               schemas=['s6']),
    ))

# ============================================ 6. auteurs et débats
C.zone('Bhagwati')
C.branche(
    'Gains, divergences et grands débats',
    partie(
        'Cette dernière partie rassemble les auteurs qui permettent de discuter la '
        'mondialisation plutôt que de la décrire : la possibilité d’une croissance '
        'appauvrissante, la légitimité d’un protectionnisme industriel, l’ampleur '
        'historique de la divergence, et la question de savoir si une mondialisation peut '
        'échouer.',
        ['Bhagwati ouvre la discussion en montrant qu’une spécialisation peut appauvrir '
         'celui qui la poursuit.',
         'Hamilton fournit l’argument opposé au libre-échange immédiat, repris par toutes '
         'les stratégies d’industrialisation.',
         'Maddison donne la mesure historique de la divergence, et Berger la conclusion : '
         'une mondialisation n’est pas garantie de réussir.']),
    'Bhagwati',
    schemas=['s3'],
    transversal=True,
    sous=(
        C.sous('Bhagwati : la croissance appauvrissante',
               auteur('Jagdish Bhagwati montre qu’un pays peut s’appauvrir en augmentant sa '
                      'production dans sa spécialisation, lorsque l’effet sur les prix '
                      'l’emporte sur l’effet sur les volumes.',
                      'Le raisonnement suppose que le pays pèse assez lourd sur le marché '
                      'de son produit d’exportation. En augmentant son offre, il fait '
                      'baisser le prix mondial de ce produit ; si cette baisse est plus '
                      'forte que la hausse des quantités vendues, ses recettes '
                      'd’exportation diminuent, et ses termes de l’échange se dégradent. Le '
                      'pays produit donc davantage et peut importer moins : c’est la '
                      'croissance appauvrissante.',
                      'Se spécialiser selon son avantage comparatif ne garantit pas de '
                      'gagner à l’échange : il faut encore que la spécialisation choisie ne '
                      'se retourne pas contre les termes de l’échange.',
                      pts=['Condition : le pays pèse assez pour influencer le prix '
                           'mondial.',
                           'Effet prix supérieur à l’effet volume.',
                           'Argument classique en faveur de la diversification et de la '
                           'montée en gamme.']),
               'Bhagwati'),
        C.sous('Hamilton : le protectionnisme éducateur',
               auteur('Alexander Hamilton soutient dès 1791 qu’une industrie naissante doit '
                      'être protégée le temps d’atteindre la taille et l’expérience '
                      'nécessaires pour affronter la concurrence internationale.',
                      'L’argument n’est pas une négation de l’avantage comparatif mais une '
                      'objection sur le calendrier : l’avantage comparatif n’est pas donné '
                      'une fois pour toutes, il se construit. Une industrie naissante '
                      'supporte des coûts unitaires élevés tant qu’elle n’a pas accumulé de '
                      'production ; exposée immédiatement, elle disparaît avant d’avoir pu '
                      'les abaisser. La protection doit donc être temporaire et '
                      'conditionnelle, faute de quoi elle entretient une rente.',
                      'Le protectionnisme éducateur n’est pas un refus de l’échange mais '
                      'un argument sur son calendrier : il faut construire l’avantage '
                      'comparatif avant de s’y soumettre.',
                      pts=['Hamilton (1791), repris par Friedrich List.',
                           'Protection temporaire et conditionnelle.',
                           'Risque : transformer la protection en rente durable.']),
               'Hamilton'),
        C.sous('Maddison : la Grande Divergence',
               fait('Les travaux d’Angus Maddison fournissent les séries longues qui '
                    'permettent de dater et de mesurer la Grande Divergence : jusqu’au '
                    'XVIIIe siècle, les niveaux de vie des grandes régions du monde sont '
                    'comparables ; l’industrialisation européenne ouvre ensuite un écart '
                    'considérable, que le rattrapage asiatique ne commence à réduire qu’à '
                    'la fin du XXe siècle.',
                    'Ces séries servent à deux choses en dissertation. Elles donnent '
                    'l’ordre de grandeur historique, qui interdit de traiter les écarts '
                    'actuels comme éternels. Elles permettent surtout de situer '
                    'l’hypermondialisation : le rattrapage des émergents y apparaît comme '
                    'le retour à une répartition plus ancienne, et non comme une nouveauté '
                    'absolue.',
                    pts=['Niveaux de vie comparables avant le XVIIIe siècle.',
                         'Divergence ouverte par l’industrialisation européenne.',
                         'Rattrapage asiatique à partir de la fin du XXe siècle.']),
               'Maddison', schemas=['s3'], depuis=0),
        C.sous('Theil : décomposer les inégalités',
               notion('L’indice de Theil mesure les inégalités de revenu avec une propriété '
                      'décisive : il est décomposable. On peut donc répartir l’inégalité '
                      'mondiale totale entre une composante « entre pays » et une '
                      'composante « à l’intérieur des pays ».',
                      dist=('Le coefficient de Gini',
                            'Le Gini mesure aussi l’inégalité, mais il ne se décompose pas '
                            'de façon additive : il ne permet pas de dire quelle part de '
                            'l’inégalité mondiale tient aux écarts entre pays et quelle '
                            'part aux écarts internes.'),
                      ex='La décomposition montre que l’hypermondialisation réduit la '
                         'composante interpays, portée par le rattrapage asiatique, tout '
                         'en augmentant la composante intrapays : c’est la traduction '
                         'statistique de la courbe de l’éléphant.'),
               'Theil', depuis=0),
        C.sous('Berger : une mondialisation peut échouer',
               auteur('Suzanne Berger rappelle que la première mondialisation s’est '
                      'défaite : elle n’a pas été ralentie, elle a été détruite par la '
                      'guerre, le protectionnisme et les désordres monétaires de '
                      'l’entre-deux-guerres.',
                      'Le raisonnement tire de ce précédent un avertissement sur la '
                      'période actuelle. Une mondialisation repose sur des équilibres '
                      'politiques internes : tant que les perdants de l’ouverture sont '
                      'compensés, le processus tient ; lorsqu’ils ne le sont plus, la '
                      'contestation politique se retourne contre l’ouverture elle-même. '
                      'Ce n’est donc pas l’économie qui défait la mondialisation, mais la '
                      'politique qu’elle engendre.',
                      'La mondialisation n’est pas un processus irréversible : la première '
                      'a échoué, et la question posée à la seconde est celle de la '
                      'compensation de ses perdants.',
                      pts=['La première mondialisation a été détruite, non ralentie.',
                           'Le facteur décisif est politique : la compensation des '
                           'perdants.',
                           'Argument central pour discuter la démondialisation '
                           'contemporaine.']),
               'Suzanne Berger'),
    ))

# ============================================================== schémas
C.schema('s1', 'Les trois ouvertures et ce qui circule', 'compare',
         compare(['Ouverture commerciale', 'Ouverture productive',
                  'Ouverture financière et monétaire'],
                 [('Ce qui franchit la frontière',
                   ['Des biens et des services', 'Des facteurs : capital productif, '
                    'travail', 'Des placements et des devises']),
                  ('Opération type',
                   ['Exportation, importation',
                    'Investissement direct à l’étranger, migration',
                    'Investissement de portefeuille, prêt, dépôt']),
                  ('Enregistrement',
                   ['Compte courant', 'Compte financier, ligne des investissements '
                    'directs', 'Compte financier, ligne des investissements de '
                    'portefeuille']),
                  ('Indicateur usuel',
                   ['Taux d’ouverture, taux de couverture',
                    'Stocks et flux d’IDE',
                    'Volumes du marché des changes, détention par les non-résidents']),
                  ('Intention de l’opérateur',
                   ['Vendre ou acheter un produit',
                    'Exercer une influence durable sur la gestion',
                    'Obtenir un rendement, sans contrôle']),
                  ]),
         'La dernière ligne est le critère décisif : c’est l’intention — contrôler ou '
         'placer — qui sépare un investissement direct d’un investissement de '
         'portefeuille, et donc l’ouverture productive de l’ouverture financière. Les '
         'montants, eux, ne permettent pas de trancher.',
         'Il faut distinguer capital productif et capital financier')

C.schema('s2', 'Les trois configurations de Michalet', 'chaine',
         chaine([
             ('Dimension internationale : les économies échangent des produits finis',
              'Les économies restent distinctes ; seul le résultat de la production '
              'traverse les frontières.'),
             ('Les firmes cherchent des marchés et des ressources à l’étranger',
              'Exporter ne suffit plus : il faut produire sur place pour servir le marché '
              'ou accéder à la ressource.'),
             ('Dimension multinationale : la production elle-même est répartie',
              'La firme organise ses implantations à l’échelle du monde, et une part des '
              'échanges devient intra-firme.'),
             ('Le financement de ces implantations appelle des capitaux mobiles',
              'Une production mondiale ne peut être financée par des marchés de capitaux '
              'cloisonnés.'),
             ('Dimension globale : les marchés de capitaux s’unifient',
              'C’est cette unification qui donne au processus son caractère mondial, et '
              'non plus seulement international.'),
         ]),
         'Lisez la chaîne comme un enchaînement de nécessités : chaque configuration '
         'crée le besoin qui appelle la suivante. Retenez que les configurations '
         's’additionnent au lieu de se remplacer, ce qui interdit de dater la '
         'mondialisation d’une rupture unique.',
         'Michalet')

C.schema('s3', 'Les vagues de la mondialisation', 'frise',
         frise([
             ('1870-1913', 'Première mondialisation : baisse des coûts de transport, '
                           'étalon-or, domination européenne.'),
             ('1914-1945', 'Rupture : guerres, protectionnisme et désordres monétaires '
                           'défont le processus.'),
             ('1945-1970', 'Remondialisation encadrée par les institutions '
                           'multilatérales, d’abord entre pays développés.'),
             ('1980', 'Déréglementation financière et retour des marchés de capitaux.'),
             ('1990-2008', 'Hypermondialisation : ouverture quantitativement sans '
                           'précédent, entrée des émergents.'),
             ('2001', 'Entrée de la Chine à l’OMC : accélération du déplacement du centre '
                      'de gravité vers l’Asie.'),
             ('Depuis 2008', 'Ralentissement, fragmentation et régionalisation des '
                             'échanges.'),
         ]),
         'La rupture de 1914-1945 est la plus utile en dissertation : elle démontre que '
         'le processus est réversible. Comparez-la au ralentissement actuel pour discuter '
         'la démondialisation sans confondre un fléchissement avec un effondrement.',
         'hypermondialisation')

C.schema('s4', 'La courbe de l’éléphant, lue par groupes', 'compare',
         compare(['Classes populaires des pays riches',
                  'Classes moyennes des émergents', 'Sommet de la distribution mondiale'],
                 [('Position sur la courbe',
                   ['Le creux', 'La bosse', 'La trompe relevée']),
                  ('Évolution du revenu',
                   ['Stagnation', 'Forte progression', 'Forte progression']),
                  ('Explication avancée',
                   ['Concurrence des productions importées sur les emplois exposés',
                    'Industrialisation et insertion dans les chaînes de valeur',
                    'Rendements du capital et mobilité internationale des revenus']),
                  ('Effet sur les inégalités',
                   ['Creuse les inégalités internes aux pays riches',
                    'Réduit les inégalités entre pays',
                    'Creuse les inégalités au sommet']),
                  ('Lecture politique',
                   ['Soutien à la contestation de l’ouverture',
                    'Adhésion à l’insertion internationale',
                    'Faible exposition au débat national']),
                  ]),
         'Lisez la quatrième ligne pour comprendre le paradoxe central : les mêmes années '
         'réduisent les inégalités entre pays et les creusent à l’intérieur des pays. '
         'C’est ce double mouvement que l’indice de Theil permet de mesurer séparément.',
         'courbe de l elephant')

C.schema('s5', 'Du solde extérieur aux comportements internes', 'chaine',
         chaine([
             ('On part de l’équilibre emplois-ressources en économie ouverte',
              'Toute production est absorbée à l’intérieur ou vendue à l’extérieur.'),
             ('On décompose le revenu en consommation, épargne et impôts',
              'Le revenu distribué est nécessairement consommé, épargné ou prélevé.'),
             ('On obtient X − M = (S − I) + (T − G)',
              'La consommation s’élimine : le solde extérieur devient la somme de deux '
              'soldes internes.'),
             ('Un déficit extérieur peut venir du privé ou du public',
              'D’un investissement supérieur à l’épargne, ou d’un déficit des '
              'administrations.'),
             ('Le compte financier enregistre la contrepartie du solde',
              'Le besoin de financement est couvert par des entrées nettes de capitaux.'),
             ('La position extérieure nette accumule ces soldes, corrigés des '
              'valorisations',
              'Le stock final dépend aussi des prix des actifs et du taux de change.'),
         ]),
         'Cette chaîne interdit l’erreur la plus courante en dissertation : lire un '
         'déficit extérieur comme un pur problème de compétitivité. Les quatrième et '
         'cinquième maillons rappellent qu’il peut traduire un choix d’investissement ou '
         'un déficit public.',
         'deficits jumeaux')

C.schema('s6', 'Flux bruts ou valeur ajoutée : que mesure-t-on ?', 'flux',
         flux([
             ('Mesure en flux bruts : chaque passage de frontière compte pour le tout',
              [('Pays A — composants', 'valeur totale enregistrée', 'Pays B — assemblage'),
               ('Pays B — assemblage', 'valeur totale enregistrée', 'Pays C — '
                'consommation'),
               ('Statistique', 'double comptage', 'Flux apparents gonflés')]),
             ('Mesure en valeur ajoutée : chaque pays compte pour ce qu’il crée',
              [('Pays A — composants', 'valeur ajoutée du pays A', 'Produit final'),
               ('Pays B — assemblage', 'valeur ajoutée du pays B, souvent faible',
                'Produit final'),
               ('Statistique', 'pas de double comptage', 'Déséquilibres bilatéraux '
                'corrigés')]),
             ('Ce que cela change',
              [('Lecture en flux bruts', 'surestime le pays d’assemblage',
                'Déséquilibre bilatéral exagéré'),
               ('Lecture en valeur ajoutée', 'révèle la dépendance aux intrants',
                'Vulnérabilité mieux identifiée')]),
         ]),
         'Comparez les deux premiers parcours sur le même bien : ils décrivent la même '
         'production et donnent deux images opposées. Le troisième dit à quoi sert la '
         'correction : identifier une dépendance plutôt que dénoncer un déséquilibre '
         'bilatéral.',
         'iphone')
