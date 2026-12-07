# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 5 (clé 25)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('25',
          'L’équilibre macroéconomique : IS-LM, IS-LM-BP et OG-DG',
          'Le chapitre construit un modèle par étapes. On part du marché des biens seul, '
          'on y ajoute le marché de la monnaie — c’est IS-LM — puis l’ouverture — c’est '
          'IS-LM-BP. Chaque ajout change les conclusions de politique économique, et les '
          'critiques du modèle conduisent enfin à OG-DG, qui réintroduit les prix.',
          'L’équilibre macroéconomique')

# ======================================== 1. modéliser
C.zone()
C.branche(
    'Modéliser : ce qu’un modèle peut et ne peut pas dire',
    partie(
        'Avant de construire un modèle, il faut savoir ce qu’on en attend. Un modèle '
        'n’est pas une description : c’est une représentation abstraite, dont les '
        'conclusions dépendent des hypothèses retenues. Cette partie installe cette '
        'exigence méthodologique, que tout le chapitre mettra à l’épreuve.',
        ['On commence par la notion de modèle et par l’idéal-type de Weber, car ils '
         'fixent le critère de jugement : la cohérence, non le réalisme.',
         'Deux modèles de croissance servent de démonstration : Harrod-Domar et Solow '
         'traitent le même objet et concluent différemment.',
         'La coordination par les marchés rassemble enfin les auteurs qui ont construit '
         'le cadre d’analyse dans lequel Keynes viendra faire rupture.']),
    'Comprendre l equilibre macroeconomique a travers les modeles',
    schemas=['s1'],
    sous=(
        C.sous('Qu’est-ce qu’un modèle ?',
               notion('Un modèle est une représentation abstraite et simplifiée du réel, '
                      'construite sur des hypothèses explicites. Celles-ci fixent les '
                      'comportements des agents, les modalités de coordination et les '
                      'conditions d’équilibre. La pertinence d’un modèle ne se juge donc '
                      'pas à son réalisme descriptif mais à sa capacité d’expliquer dans '
                      'le cadre de ses hypothèses.',
                      dist=('Un modèle et une description',
                            'Une description vise la fidélité ; un modèle vise la '
                            'cohérence. Reprocher à un modèle de simplifier, c’est lui '
                            'reprocher ce qui le constitue — la critique utile porte sur '
                            'le choix des hypothèses, pas sur leur existence.'),
                      ex='Max Weber nomme idéal-type cette construction qui accentue '
                         'certains traits du réel pour les rendre analysables. La '
                         'concurrence pure et parfaite comme le monopole pur sont deux '
                         'idéaux-types : aucun n’existe à l’état pur, les deux servent à '
                         'penser les situations intermédiaires.'),
               'ideal type'),
        C.sous('Deux modèles, deux conclusions',
               fait('Harrod et Domar d’une part, Solow d’autre part, modélisent la même '
                    'chose — la croissance — et aboutissent à des conclusions opposées. '
                    'Chez les premiers, l’investissement stimule la demande et accroît les '
                    'capacités, mais rien ne garantit que les deux progressent au même '
                    'rythme : la croissance est instable et les déséquilibres cumulatifs. '
                    'Chez Solow (1956), les rendements décroissants du capital font '
                    'converger l’économie vers un état stationnaire.',
                    'Cette comparaison est la meilleure démonstration du propos précédent. '
                    'Les deux modèles ne divergent pas parce que l’un serait faux : ils '
                    'divergent parce qu’ils ne font pas les mêmes hypothèses sur la '
                    'substituabilité des facteurs et sur l’ajustement. En dissertation, '
                    'elle permet de répondre à « les économistes sont-ils condamnés au '
                    'désaccord ? » autrement que par une banalité.',
                    pts=['Harrod-Domar : croissance sur le fil du rasoir.',
                         'Solow (1956) : convergence vers un état stationnaire.',
                         'Les hypothèses décident des conclusions, pas les faits.']),
               'Harrod',
               schemas=['s1']),
        C.sous('La coordination par les marchés',
               auteur('Avant Keynes, l’analyse de la coordination repose sur la révolution '
                      'marginaliste des années 1870 : les agents effectuent des choix '
                      'rationnels sous contrainte, et les prix assurent l’ajustement.',
                      'Quatre auteurs structurent ce cadre. Alfred Marshall construit en '
                      '1890 l’équilibre partiel, qui étudie un marché en supposant les '
                      'autres donnés, et décrit les districts industriels et les économies '
                      'externes que Krugman prolongera. Léon Walras propose dès 1874 '
                      'l’équilibre général, avec son commissaire-priseur et son '
                      'tâtonnement : aucun échange n’a lieu tant que le système de prix '
                      'd’équilibre n’est pas trouvé. Vilfredo Pareto définit l’optimum qui '
                      'porte son nom, efficacité allocative muette sur la répartition. '
                      'Arthur Pigou enfin étudie les externalités en 1920, puis explique '
                      'en 1933 le chômage par la rigidité du salaire réel.',
                      'Dans ce cadre, un déséquilibre durable est impossible : il révèle '
                      'une entrave à l’ajustement des prix. C’est exactement cette '
                      'conclusion que Keynes va contester.',
                      pts=['Marshall (1890) : équilibre partiel, districts industriels.',
                           'Walras (1874) : équilibre général, tâtonnement.',
                           'Pigou (1933) : le chômage vient de la rigidité du salaire '
                           'réel.']),
               'Walras'),
    ))

# ======================================== 2. révolution keynésienne
C.zone('Say')
C.branche(
    'La révolution keynésienne et le circuit',
    partie(
        'Keynes renverse la causalité héritée de Say : ce n’est plus l’offre qui crée sa '
        'demande, c’est la demande anticipée qui commande la production. Cette partie '
        'expose la position initiale, la rupture, et la représentation en circuit qui en '
        'découle.',
        ['La loi des débouchés vient d’abord : elle énonce ce que Keynes va renverser.',
         'La rupture de 1936 introduit les deux concepts décisifs : la demande effective '
         'et la préférence pour la liquidité.',
         'Le circuit économique donne enfin la représentation d’ensemble, qui servira de '
         'support à toute la comptabilité nationale.']),
    'Say',
    schemas=['s2'],
    sous=(
        C.sous('La loi des débouchés de Say',
               notion('Jean-Baptiste Say formule en 1803, dans son Traité d’économie '
                      'politique, la loi des débouchés : toute offre crée sa propre '
                      'demande. L’argument est que la production distribue des revenus — '
                      'salaires, profits, rentes — exactement égaux à la valeur produite, '
                      'de sorte que les moyens d’acheter la production existent par '
                      'construction.',
                      dist=('Une identité comptable et un comportement',
                            'Les revenus distribués égalent bien la production : c’est une '
                            'identité. Mais rien ne garantit que ces revenus soient '
                            'dépensés : la loi de Say suppose en plus que la monnaie n’est '
                            'pas demandée pour elle-même.'),
                      ex='C’est pourquoi, dans ce cadre, une insuffisance durable de la '
                         'demande globale devient difficile à expliquer : une crise ne '
                         'peut être que sectorielle ou transitoire.'),
               'Say'),
        C.sous('La rupture de Keynes (1936)',
               meca('Keynes publie en 1936 la Théorie générale de l’emploi, de l’intérêt '
                    'et de la monnaie. Il part d’un fait que le cadre antérieur ne sait pas '
                    'expliquer : un chômage massif et durable, qui persiste malgré la '
                    'baisse des salaires.',
                    [('L’entrepreneur décide de produire en fonction des débouchés qu’il '
                      'anticipe.',
                      'Parce qu’il engage ses coûts avant d’avoir vendu : c’est son '
                      'anticipation, et non la demande réalisée, qui commande sa '
                      'décision. C’est la demande effective.'),
                     ('Si les débouchés anticipés sont faibles, il produit peu et embauche '
                      'peu.',
                      'Parce qu’il n’a aucun intérêt à produire ce qu’il pense ne pas '
                      'pouvoir vendre, quel que soit le niveau des salaires.'),
                     ('La monnaie peut être conservée plutôt que dépensée.',
                      'Parce qu’elle est aussi demandée pour elle-même — motifs de '
                      'transaction, de précaution et de spéculation : c’est la préférence '
                      'pour la liquidité, qui rompt avec la neutralité monétaire.'),
                     ('La demande peut rester durablement inférieure à l’offre '
                      'potentielle.',
                      'Parce que rien ne ramène mécaniquement les revenus non dépensés '
                      'dans le circuit.')],
                    'L’économie peut donc se stabiliser à un équilibre de sous-emploi : la '
                    'production est égale à la demande, et pourtant le chômage subsiste. '
                    'Ce chômage est involontaire, puisqu’il ne résulte d’aucun refus de '
                    'travailler au salaire en vigueur.',
                    hyp=['Si les prix et les salaires étaient parfaitement flexibles et si '
                         'la monnaie n’était pas demandée pour elle-même, l’ajustement '
                         'classique jouerait : la rupture tient à ces deux hypothèses.',
                         'Si l’ajustement se fait par les quantités plutôt que par les '
                         'prix — ce qui suppose des rigidités — alors c’est la production '
                         'et l’emploi qui varient, et non les prix.'],
                    pts=['Demande effective : les débouchés anticipés commandent la '
                         'production.',
                         'Préférence pour la liquidité : la monnaie n’est pas neutre.',
                         'Équilibre de sous-emploi et chômage involontaire.']),
               'demande effective',
               schemas=['s2']),
        C.sous('Le circuit économique',
               notion('La représentation en circuit décrit l’économie comme un ensemble de '
                      'flux entre agents. On y distingue les flux réels — biens, services '
                      'et facteurs de production — et les flux monétaires — paiements et '
                      'revenus — qui circulent en sens inverse.',
                      dist=('Le circuit et l’équilibre de marché',
                            'L’analyse en termes de marché raisonne sur l’ajustement d’un '
                            'prix ; l’analyse en circuit raisonne sur l’enchaînement des '
                            'flux : production, revenus, dépenses, demande, production. '
                            'La seconde met l’accent sur les fuites qui interrompent le '
                            'circuit.'),
                      ex='François Quesnay en donne la première formulation dans le '
                         'Tableau économique de 1758, qui représente les flux entre '
                         'classes sociales. La comptabilité nationale moderne en est '
                         'l’héritière directe.'),
               'Quesnay'),
    ))

# ======================================== 3. comptabilité nationale
C.zone('Kuznets')
C.branche(
    'Comptabilité nationale et agrégats',
    partie(
        'Mesurer avant de modéliser : la comptabilité nationale fournit les grandeurs sur '
        'lesquelles le modèle va raisonner. Cette partie en donne la genèse, les trois '
        'approches du PIB et l’équilibre emplois-ressources qui servira de point de '
        'départ au modèle.',
        ['La genèse vient d’abord : c’est la crise de 1929 qui impose de mesurer '
         'l’activité globale.',
         'Les trois approches du PIB montrent ensuite qu’une même grandeur se lit par la '
         'production, par la demande ou par les revenus.',
         'L’équilibre emplois-ressources conclut : il est l’équation de départ du modèle '
         'et conduit à l’égalité I = S.']),
    'Kuznets',
    schemas=['s3'],
    sous=(
        C.sous('Mesurer l’activité : une invention récente',
               fait('La comptabilité nationale naît des années 1930. Simon Kuznets '
                    'construit les premières estimations du revenu national américain, '
                    'parce que la crise de 1929 rend indispensable une mesure de '
                    'l’activité globale : on ne pilote pas ce que l’on ne mesure pas.',
                    'L’ampleur du choc justifie l’effort : le PIB réel américain recule de '
                    '25 à 30 % entre 1929 et 1933 selon les séries. Ce fait a une portée '
                    'au-delà de la statistique : il montre que les outils de mesure '
                    'naissent des problèmes qu’il faut traiter, et que la politique '
                    'économique moderne suppose un appareil statistique.',
                    pts=['Kuznets : premières estimations du revenu national américain.',
                         'PIB réel américain : − 25 à − 30 % entre 1929 et 1933.',
                         'La mesure précède et rend possible la politique économique.']),
               'Kuznets'),
        C.sous('Les trois approches du PIB',
               notion('Le produit intérieur brut se calcule de trois façons, qui donnent '
                      'le même résultat aux ajustements statistiques près. Par la '
                      'production : somme des valeurs ajoutées, augmentée des impôts et '
                      'diminuée des subventions sur les produits. Par la demande : '
                      'PIB = C + I + G + X − M. Par les revenus : rémunérations, excédent '
                      'brut d’exploitation, revenu mixte et impôts nets de subventions.',
                      dist=('Production et valeur ajoutée',
                            'La production est la valeur de ce qui est produit ; la valeur '
                            'ajoutée en retranche les consommations intermédiaires. '
                            'Sommer les productions reviendrait à compter plusieurs fois '
                            'les mêmes biens.'),
                      ex='L’égalité des trois approches n’est pas un résultat empirique '
                         'mais une conséquence de la construction : ce qui est produit est '
                         'nécessairement acheté par quelqu’un et distribué à quelqu’un.'),
               'valeur ajoutee',
               schemas=['s3']),
        C.sous('L’équilibre emplois-ressources',
               notion('L’équilibre emplois-ressources énonce que tout ce qui est '
                      'disponible est utilisé : en économie ouverte, PIB + M = C + I + G + '
                      'X. En économie fermée sans État, il se réduit à Y = C + I ; comme '
                      'le revenu est consommé ou épargné, Y = C + S, d’où I = S.',
                      dist=('L’égalité ex post et l’égalité des grandeurs désirées',
                            'I = S est une identité comptable, vérifiée après coup. Elle '
                            'ne signifie pas que l’investissement désiré égale l’épargne '
                            'désirée : c’est précisément l’écart entre les deux qui met '
                            'l’économie en mouvement.'),
                      ex='Cette distinction est l’enjeu de tout le débat entre classiques '
                         'et keynésiens : pour les premiers, le taux d’intérêt égalise les '
                         'projets ex ante ; pour les seconds, c’est la variation du revenu '
                         'qui réalise l’égalité ex post.'),
               'emplois ressources'),
    ))

# ======================================== 4. le marché des biens
C.zone('L equilibre macroeconomique en economie fermee')
C.branche(
    'Le marché des biens : multiplicateur et courbe IS',
    partie(
        'Première brique du modèle : le marché des biens seul. On y construit le '
        'multiplicateur, on mesure ses fuites, puis on résume l’ensemble par la courbe '
        'IS, qui relie revenu et taux d’intérêt.',
        ['Le multiplicateur vient d’abord : il explique pourquoi une dépense initiale '
         'produit un effet plus que proportionnel.',
         'Les fuites en donnent la limite : épargne, impôts et importations réduisent '
         'l’effet, ce qui ouvre la question de l’ouverture.',
         'La courbe IS résume enfin ces résultats sous une forme graphique, qui pourra '
         'être croisée avec le marché de la monnaie.']),
    'L equilibre macroeconomique en economie fermee',
    schemas=['s4'],
    sous=(
        C.sous('Le multiplicateur et ses fuites',
               meca('Une dépense autonome supplémentaire — investissement, dépense '
                    'publique — est injectée dans le circuit. Le multiplicateur mesure '
                    'l’effet total de cette injection sur le revenu national.',
                    [('La dépense initiale devient un revenu pour ses bénéficiaires.',
                      'Parce que toute dépense de l’un est une recette de l’autre : c’est '
                      'la logique du circuit.'),
                     ('Ces bénéficiaires consomment une fraction de ce revenu '
                      'supplémentaire.',
                      'Parce que la propension marginale à consommer est comprise entre 0 '
                      'et 1 : une partie est dépensée, le reste est épargné.'),
                     ('Cette consommation devient à son tour un revenu pour d’autres.',
                      'Parce que le même mécanisme se répète à chaque tour, avec un '
                      'montant décroissant.'),
                     ('La somme des tours successifs converge.',
                      'Parce que chaque vague est une fraction de la précédente : la série '
                      'géométrique a une limite finie.')],
                    'Le revenu final augmente plus que la dépense initiale : le '
                    'multiplicateur vaut 1 / (1 − c) en économie fermée sans État. Mais '
                    'chaque fuite le réduit : l’épargne, les impôts et surtout les '
                    'importations, qui font sortir une partie de la demande du circuit '
                    'national.',
                    hyp=['Si la propension marginale à importer est forte, le '
                         'multiplicateur devient 1 / (1 − c + m) et peut être fortement '
                         'réduit : l’ouverture est la contrainte majeure d’une relance '
                         'isolée.',
                         'Si l’économie est au plein emploi, la dépense supplémentaire se '
                         'traduit par une hausse des prix et non des quantités : le '
                         'multiplicateur suppose des capacités inemployées.'],
                    pts=['Multiplicateur simple : 1 / (1 − c).',
                         'Fuites : épargne, impôts, importations.',
                         'Une relance isolée en économie ouverte perd une partie de son '
                         'effet.']),
               'multiplicateur',
               schemas=['s4']),
        C.sous('La courbe IS',
               notion('La courbe IS — pour Investment-Saving — rassemble les couples de '
                      'revenu et de taux d’intérêt pour lesquels le marché des biens est '
                      'en équilibre. Sa pente est décroissante : une baisse du taux '
                      'd’intérêt accroît l’investissement, donc la demande, donc le revenu '
                      'd’équilibre.',
                      dist=('Un déplacement le long de la courbe et un déplacement de la '
                            'courbe',
                            'Une variation du taux d’intérêt fait glisser l’économie le '
                            'long d’IS ; une variation d’une dépense autonome — relance '
                            'budgétaire, choc d’investissement — déplace la courbe '
                            'elle-même. Confondre les deux est l’erreur graphique la plus '
                            'fréquente.'),
                      ex='L’ampleur du déplacement d’IS après une relance est donnée par '
                         'le multiplicateur : c’est le lien entre les deux premières '
                         'sous-branches de cette partie.'),
               'courbe IS', depuis=459),
    ))

# ======================================== 5. IS-LM
C.zone('La courbe LM et l equilibre macroeconomique IS LM')
C.branche(
    'IS-LM : l’équilibre des deux sphères',
    partie(
        'Deuxième brique : le marché de la monnaie. Sa représentation par la courbe LM, '
        'croisée avec IS, donne l’équilibre simultané des sphères réelle et monétaire. '
        'C’est le cœur du chapitre, et le cadre dans lequel les politiques économiques '
        'seront évaluées.',
        ['La courbe LM vient d’abord : elle traduit la préférence pour la liquidité en '
         'relation entre revenu et taux d’intérêt.',
         'Ses deux cas extrêmes — trappe à liquidité et zone classique — préparent '
         'l’analyse des politiques, car ils en commandent l’efficacité.',
         'L’équilibre simultané conclut : il détermine le revenu et le taux, sans '
         'garantir le plein emploi.']),
    'La courbe LM et l equilibre macroeconomique IS LM',
    schemas=['s5'],
    sous=(
        C.sous('La courbe LM',
               notion('La courbe LM — pour Liquidity preference-Money supply — rassemble '
                      'les couples de revenu et de taux d’intérêt pour lesquels le marché '
                      'de la monnaie est en équilibre. Sa pente est croissante : les '
                      'motifs de transaction et de précaution font croître la demande de '
                      'monnaie avec le revenu, et le motif de spéculation la fait '
                      'décroître avec le taux d’intérêt.',
                      dist=('La demande de monnaie et l’épargne',
                            'Épargner, c’est renoncer à consommer ; demander de la '
                            'monnaie, c’est choisir sous quelle forme détenir cette '
                            'épargne. On peut épargner beaucoup en détenant peu de '
                            'monnaie, si l’on place en obligations.'),
                      ex='L’effet balançoire éclaire le motif de spéculation : le cours '
                         'des obligations varie en sens inverse du taux d’intérêt. '
                         'Lorsqu’on anticipe une hausse des taux, on préfère la monnaie '
                         'pour éviter la moins-value.'),
               'courbe LM', depuis=1105),
        C.sous('Trappe à liquidité et zone classique',
               notion('La courbe LM comporte deux cas extrêmes. Dans la trappe à '
                      'liquidité, elle est horizontale : le taux d’intérêt est si bas que '
                      'les agents absorbent toute monnaie supplémentaire sans modifier '
                      'leur comportement. Dans la zone classique, elle est verticale : la '
                      'demande spéculative est négligeable, et toute monnaie '
                      'supplémentaire se traduit intégralement en variation du taux.',
                      dist=('Les deux cas extrêmes',
                            'Dans la trappe, la politique monétaire est inefficace et '
                            'l’effet d’éviction nul : la relance budgétaire est maximale. '
                            'Dans la zone classique, c’est l’inverse. Ces deux cas sont '
                            'les clés de toute discussion sur l’efficacité des politiques '
                            'conjoncturelles.'),
                      ex='La crise de 2008 a redonné une actualité à la trappe à '
                         'liquidité, en plaçant les grandes banques centrales près du '
                         'plancher des taux pendant plus d’une décennie.'),
               'trappe a liquidite',
               schemas=['s5']),
        C.sous('L’équilibre simultané',
               notion('L’intersection d’IS et de LM détermine simultanément le revenu '
                      'd’équilibre et le taux d’intérêt d’équilibre. Elle assure la '
                      'compatibilité de la sphère réelle et de la sphère monétaire, le '
                      'taux d’intérêt assurant la transmission entre les deux.',
                      dist=('Équilibre et plein emploi',
                            'L’équilibre IS-LM est un équilibre de marchés, pas un '
                            'équilibre de plein emploi. Le revenu d’équilibre peut être '
                            'durablement inférieur au revenu de plein emploi : c’est la '
                            'traduction graphique de l’équilibre de sous-emploi '
                            'keynésien.'),
                      ex='C’est ce qui donne au modèle sa portée de politique économique : '
                         's’il garantissait le plein emploi, il n’y aurait rien à '
                         'décider.'),
               'intersection'),
    ))

# ======================================== 6. politiques et critiques
C.zone('Les politiques conjoncturelles dans le modele IS LM')
C.branche(
    'Politiques conjoncturelles, policy mix et critiques',
    partie(
        'Le modèle sert maintenant à évaluer les politiques. On examine l’effet d’une '
        'relance budgétaire, celui d’une politique monétaire, leur combinaison, puis les '
        'critiques qui ont conduit à relativiser l’ensemble et à construire OG-DG.',
        ['La politique budgétaire vient d’abord, avec l’effet d’éviction qui en limite la '
         'portée.',
         'La politique monétaire suit, avec ses propres limites.',
         'Le policy mix montre comment les deux se combinent, à partir de deux cas '
         'historiques opposés.',
         'Les critiques monétaristes et nouvelles classiques concluent, et conduisent au '
         'modèle OG-DG qui réintroduit les prix.']),
    'Les politiques conjoncturelles dans le modele IS LM',
    schemas=['s6'],
    sous=(
        C.sous('Politique budgétaire et effet d’éviction',
               meca('Une relance budgétaire déplace la courbe IS vers la droite. Mais le '
                    'revenu n’augmente pas de la totalité du déplacement, et le modèle '
                    'explique pourquoi.',
                    [('La dépense publique accroît la demande et donc le revenu.',
                      'Parce que l’effet multiplicateur joue sur le marché des biens : '
                      'c’est le déplacement d’IS.'),
                     ('La hausse du revenu accroît la demande de monnaie pour motifs de '
                      'transaction.',
                      'Parce qu’un revenu plus élevé exige davantage d’encaisses pour '
                      'régler les échanges.'),
                     ('À offre de monnaie inchangée, le taux d’intérêt augmente.',
                      'Parce que l’équilibre sur le marché de la monnaie ne peut se '
                      'rétablir que par le prix de la liquidité : c’est le déplacement le '
                      'long de LM.'),
                     ('La hausse du taux réduit l’investissement privé.',
                      'Parce que des projets rentables à l’ancien taux ne le sont plus au '
                      'nouveau : c’est l’effet d’éviction.')],
                    'Le revenu s’établit donc en deçà de ce que le seul multiplicateur '
                    'laissait attendre. L’intensité de l’éviction dépend de la pente de '
                    'LM : elle est nulle dans la trappe à liquidité, totale dans la zone '
                    'classique.',
                    hyp=['Si l’économie est dans la trappe à liquidité, LM est horizontale '
                         'et le taux ne monte pas : la relance budgétaire atteint son '
                         'efficacité maximale.',
                         'Si la banque centrale accompagne la relance en augmentant '
                         'l’offre de monnaie, l’éviction est neutralisée : c’est la '
                         'justification théorique du policy mix.'],
                    pts=['Relance : IS vers la droite, par déplacement parallèle.',
                         'Éviction nulle en trappe à liquidité, totale en zone '
                         'classique.']),
               'effet d eviction',
               schemas=['s6']),
        C.sous('Politique monétaire',
               notion('Une politique monétaire expansionniste déplace LM vers la droite : '
                      'le taux d’intérêt baisse, l’investissement augmente, le revenu '
                      's’élève. Une politique restrictive produit le mouvement inverse.',
                      dist=('Le canal du taux et le canal du crédit',
                            'Le modèle ne représente que le canal du taux d’intérêt. Il '
                            'suppose donc que la baisse du taux se transmet effectivement '
                            'au coût du crédit et que les entreprises y répondent — deux '
                            'conditions qui peuvent ne pas être remplies.'),
                      ex='Le modèle à prix fixes ne représente pas directement la '
                         'désinflation : c’est l’une des raisons pour lesquelles il faudra '
                         'passer à OG-DG pour analyser les années 1970.'),
               'Politique monetaire'),
        C.sous('Le policy mix : deux cas historiques',
               fait('Deux épisodes opposés montrent ce que produit la combinaison des deux '
                    'politiques. Aux États-Unis, la consolidation budgétaire conduite sous '
                    'Clinton est accompagnée d’une politique monétaire accommodante de la '
                    'Réserve fédérale présidée par Greenspan : le solde public passe de '
                    '− 4,5 % du PIB en 1992 à + 0,8 % en 1998 sans récession. En '
                    'Allemagne, la réunification de 1990 combine au contraire une relance '
                    'budgétaire massive et une Bundesbank restrictive : les taux courts '
                    'passent de 4,3 % en 1988 à 9,2 % en 1991.',
                    'La comparaison établit que ce n’est pas chaque politique prise '
                    'isolément qui importe, mais leur cohérence. Le second cas montre en '
                    'outre comment un policy mix national se diffuse : les taux allemands '
                    'élevés ont contraint les partenaires du système monétaire européen, '
                    'et contribué aux crises de change de 1992-1993.',
                    pts=['Clinton-Greenspan : solde de − 4,5 % à + 0,8 % du PIB, sans '
                         'récession.',
                         'Réunification : taux courts de 4,3 % en 1988 à 9,2 % en 1991.',
                         'Zone euro : monnaie unique et budgets nationaux encadrés.']),
               'Greenspan'),
        C.sous('Les critiques et le modèle OG-DG',
               auteur('Milton Friedman puis Robert Barro contestent l’efficacité des '
                      'politiques de demande, et leurs arguments conduisent à un autre '
                      'modèle.',
                      'Friedman avance en 1957 l’hypothèse du revenu permanent : la '
                      'consommation dépend du revenu anticipé sur l’ensemble du cycle de '
                      'vie, de sorte qu’un transfert perçu comme temporaire est '
                      'principalement épargné — le multiplicateur s’en trouve réduit. '
                      'Barro formule en 1974 l’équivalence ricardienne : anticipant que la '
                      'dette publique d’aujourd’hui sera remboursée par l’impôt de demain, '
                      'les ménages épargnent la relance. Friedman ajoute le taux de '
                      'chômage naturel, que la demande ne peut abaisser durablement : au '
                      'plein emploi, une relance fait monter les prix, ce qui réduit '
                      'l’offre réelle de monnaie, déplace LM vers la gauche et évince '
                      'l’investissement.',
                      'Ces critiques imposent de réintroduire les prix dans le modèle : '
                      'c’est ce que fait OG-DG, qui détermine simultanément la production '
                      'et le niveau général des prix.',
                      pts=['Friedman (1957) : revenu permanent, multiplicateur réduit.',
                           'Barro (1974) : équivalence ricardienne.',
                           'OG-DG : la courbe de Phillips (1958), reformulée par Lipsey '
                           'puis Samuelson et Solow en 1960.'],
                      note='Le modèle OG-DG permet alors de représenter la stagflation des '
                           'années 1970 : un choc d’offre négatif déplace OG vers la '
                           'gauche, les prix montent et la production recule — en France, '
                           'une croissance de − 1,0 % avec une inflation de 11,7 % en '
                           '1975.'),
               'revenu permanent', depuis=1900),
    ))

# ======================================== 7. IS-LM-BP
C.zone('VI Le modele IS LM BP')
C.branche(
    'IS-LM-BP : l’économie ouverte',
    partie(
        'Troisième brique : l’ouverture. L’ajout de la courbe BP, qui décrit l’équilibre '
        'extérieur, renverse les conclusions précédentes — et ce renversement dépend du '
        'régime de change. C’est le résultat le plus important du chapitre.',
        ['La courbe BP vient d’abord : elle traduit l’équilibre de la balance globale en '
         'relation entre revenu et taux.',
         'Les politiques en changes fixes et en changes flexibles donnent ensuite deux '
         'séries de conclusions exactement inverses.',
         'Le triangle de Mundell généralise enfin le résultat, et débouche sur les '
         'dilemmes interne-externe.']),
    'VI Le modele IS LM BP',
    schemas=['s7'],
    sous=(
        C.sous('La courbe BP',
               notion('La courbe BP rassemble les couples de revenu et de taux d’intérêt '
                      'pour lesquels la balance globale — solde courant plus mouvements '
                      'autonomes de capitaux — est équilibrée. Sa pente est croissante : '
                      'une hausse du revenu accroît les importations, donc le besoin de '
                      'financement, qu’un taux d’intérêt plus élevé doit attirer.',
                      dist=('Au-dessus et au-dessous de BP',
                            'Au-dessus de la courbe, la balance globale est excédentaire ; '
                            'au-dessous, elle est déficitaire. La position de l’équilibre '
                            'IS-LM par rapport à BP indique donc le sens du déséquilibre '
                            'extérieur.'),
                      ex='Plus la mobilité des capitaux est forte, plus BP est plate : à '
                         'la limite, avec une mobilité parfaite, elle devient horizontale '
                         'au niveau du taux mondial. La globalisation financière décrite '
                         'par les trois D de Bourguinat a précisément eu cet effet.'),
               'Fleming', depuis=2303),
        C.sous('Changes fixes et changes flexibles',
               meca('Avec une mobilité parfaite des capitaux, l’efficacité des politiques '
                    'dépend entièrement du régime de change. Le mécanisme est le même dans '
                    'les deux cas, mais la variable d’ajustement diffère.',
                    [('Une relance budgétaire déplace IS vers la droite et fait monter le '
                      'taux d’intérêt intérieur au-dessus du taux mondial.',
                      'Parce que la demande de monnaie augmente avec le revenu, alors que '
                      'l’offre est inchangée.'),
                     ('Des capitaux entrent massivement, attirés par l’écart de taux.',
                      'Parce qu’avec une mobilité parfaite, le moindre écart déclenche des '
                      'mouvements considérables.'),
                     ('En changes fixes, la banque centrale achète les devises entrantes '
                      'et émet de la monnaie : LM se déplace vers la droite.',
                      'Parce qu’elle doit défendre la parité : elle perd le contrôle de '
                      'son offre de monnaie, et la relance budgétaire est amplifiée.'),
                     ('En changes flexibles, la monnaie s’apprécie et les exportations '
                      'nettes reculent : IS revient vers la gauche.',
                      'Parce que l’afflux de capitaux fait monter le change, ce qui évince '
                      'la demande extérieure : la relance budgétaire est annulée.')],
                    'Les conclusions sont donc exactement inverses. En changes fixes avec '
                    'mobilité parfaite, la politique budgétaire est très efficace et la '
                    'politique monétaire inefficace. En changes flexibles, c’est la '
                    'politique monétaire qui devient très efficace et la politique '
                    'budgétaire qui perd son effet.',
                    hyp=['Si la mobilité des capitaux est imparfaite, les conclusions '
                         's’atténuent : les cas extrêmes supposent que le moindre écart de '
                         'taux déclenche des flux illimités.',
                         'Si le pays est assez grand pour influencer le taux mondial, le '
                         'raisonnement change : il est construit pour une petite économie '
                         'ouverte.'],
                    pts=['Changes fixes : l’ajustement passe par LM.',
                         'Changes flexibles : l’ajustement passe par IS, via les '
                         'exportations nettes.',
                         'Effet d’éviction par le taux de change.']),
               'changes fixes',
               schemas=['s7'], depuis=2303),
        C.sous('Le triangle de Mundell et les dilemmes',
               notion('Le triangle des incompatibilités énonce qu’un pays ne peut tenir '
                      'simultanément que deux des trois objectifs suivants : la fixité du '
                      'taux de change, la liberté des mouvements de capitaux et '
                      'l’autonomie de la politique monétaire.',
                      dist=('Le triangle et la règle d’affectation',
                            'Le triangle dit ce qu’on ne peut pas tenir ensemble ; la '
                            'règle d’affectation dit quel instrument affecter à quel '
                            'objectif — en pratique, la politique monétaire à l’équilibre '
                            'extérieur et la politique budgétaire à l’équilibre interne.'),
                      ex='Le tournant de la rigueur de 1983 en est l’illustration '
                         'française : la contrainte extérieure impose d’abandonner la '
                         'relance, ce qui est le cas type d’un dilemme interne-externe '
                         'tranché au profit de l’extérieur.',
                      note='Certaines configurations ne sont pas des dilemmes : quand '
                           'sous-emploi et excédent extérieur coexistent, une même '
                           'orientation expansive corrige les deux. Le dilemme n’apparaît '
                           'que dans deux des quatre configurations possibles.'),
               'triangle des incompatibilites',
               schemas=['s7']),
    ))

# ============================================================== schémas
C.schema('s1', 'Deux modèles du même objet', 'compare',
         compare(['Harrod-Domar', 'Solow (1956)'],
                 [('Hypothèse sur les facteurs',
                   ['Coefficients de capital fixes, facteurs non substituables',
                    'Facteurs substituables, rendements décroissants']),
                  ('Moteur de la croissance',
                   ['L’investissement, qui crée demande et capacités',
                    'L’accumulation du capital, puis le progrès technique']),
                  ('Nature de l’équilibre',
                   ['Instable : rien n’aligne demande et capacités',
                    'Stable : convergence vers un état stationnaire']),
                  ('Conclusion de politique économique',
                   ['L’État doit soutenir la demande pour éviter le déséquilibre',
                    'Le progrès technique, exogène, commande la croissance de long '
                    'terme']),
                  ]),
         'Les deux modèles portent sur le même objet et concluent de façon opposée : ce '
         'n’est pas que l’un soit faux, c’est que leurs hypothèses diffèrent. Utilisez '
         'cette comparaison pour traiter toute question sur la méthode des économistes '
         'sans vous contenter d’un constat de désaccord.',
         'Harrod')

C.schema('s2', 'De la loi de Say à la demande effective', 'chaine',
         chaine([
             ('Chez Say, la production distribue des revenus égaux à sa valeur',
              'Les moyens d’acheter la production existent donc par construction.'),
             ('La monnaie n’est qu’un intermédiaire des échanges',
              'Personne ne la conserve pour elle-même : tout revenu revient au circuit.'),
             ('Une insuffisance durable de la demande est donc impossible',
              'Une crise ne peut être que sectorielle ou transitoire.'),
             ('Keynes conteste la deuxième proposition : la préférence pour la liquidité',
              'La monnaie peut être demandée pour elle-même, par précaution ou '
              'spéculation.'),
             ('L’entrepreneur produit selon les débouchés qu’il anticipe',
              'C’est la demande effective, anticipée, qui commande la production et '
              'l’emploi.'),
             ('L’économie peut s’établir à un équilibre de sous-emploi',
              'La production égale la demande, et pourtant le chômage subsiste : il est '
              'involontaire.'),
         ]),
         'Le point de bascule est le quatrième maillon : toute la rupture keynésienne '
         'tient au refus de la neutralité monétaire. Repérez-le en dissertation, car '
         'c’est lui qui permet d’expliquer un chômage durable sans invoquer une rigidité '
         'du marché du travail.',
         'demande effective')

C.schema('s3', 'Les trois approches du PIB', 'flux',
         flux([
             ('Approche production : ce qui est fabriqué',
              [('Entreprises', 'production moins consommations intermédiaires',
                'Valeur ajoutée'),
               ('Valeur ajoutée', 'plus impôts, moins subventions sur les produits',
                'PIB')]),
             ('Approche demande : ce qui est acheté',
              [('Ménages', 'consommation C', 'PIB'),
               ('Entreprises et administrations', 'investissement I et dépenses G',
                'PIB'),
               ('Reste du monde', 'exportations X moins importations M', 'PIB')]),
             ('Approche revenus : ce qui est distribué',
              [('Travail', 'rémunérations des salariés', 'PIB'),
               ('Capital', 'excédent brut d’exploitation et revenu mixte', 'PIB'),
               ('Administrations', 'impôts nets de subventions sur la production',
                'PIB')]),
         ]),
         'Les trois parcours aboutissent au même agrégat, aux ajustements statistiques '
         'près : c’est une conséquence de la construction comptable, pas un résultat '
         'empirique. Retenez l’approche demande, PIB = C + I + G + X − M, qui sert de '
         'point de départ à tout le modèle.',
         'valeur ajoutee')

C.schema('s4', 'Le multiplicateur et ses fuites', 'chaine',
         chaine([
             ('Une dépense autonome supplémentaire est injectée',
              'Investissement privé ou dépense publique : le point de départ est le '
              'même.'),
             ('Elle devient un revenu pour ses bénéficiaires',
              'Toute dépense de l’un est une recette de l’autre.'),
             ('Une fraction c de ce revenu est consommée',
              'La propension marginale à consommer est comprise entre 0 et 1.'),
             ('Cette consommation devient un revenu pour d’autres, et ainsi de suite',
              'Chaque vague est une fraction de la précédente : la série converge.'),
             ('Le revenu final augmente de 1 / (1 − c) fois la dépense initiale',
              'C’est le multiplicateur en économie fermée sans État.'),
             ('Les fuites réduisent ce coefficient',
              'Épargne, impôts et surtout importations : en économie ouverte, le '
              'multiplicateur devient 1 / (1 − c + m).'),
         ]),
         'Le dernier maillon est celui qui compte pour la politique économique : c’est la '
         'propension à importer qui fait l’essentiel de la différence entre une relance '
         'isolée et une relance coordonnée. Il justifie à lui seul la coordination des '
         'politiques conjoncturelles.',
         'multiplicateur')

C.schema('s5', 'Les trois zones de la courbe LM', 'compare',
         compare(['Trappe à liquidité', 'Zone intermédiaire', 'Zone classique'],
                 [('Forme de LM', ['Horizontale', 'Croissante', 'Verticale']),
                  ('Demande de monnaie',
                   ['Infiniment élastique au taux', 'Sensible au revenu et au taux',
                    'Demande spéculative négligeable']),
                  ('Effet d’une relance budgétaire',
                   ['Maximal : aucune éviction', 'Partiel : éviction partielle',
                    'Nul : éviction totale']),
                  ('Effet d’une expansion monétaire',
                   ['Nul : le taux ne baisse plus', 'Positif sur le revenu',
                    'Maximal sur le taux, nul sur le revenu réel']),
                  ('Illustration',
                   ['Après 2008, près du plancher des taux',
                    'Configuration usuelle', 'Référence théorique des classiques']),
                  ]),
         'Lisez les deux lignes centrales : elles contiennent toute la discussion sur '
         'l’efficacité des politiques. Les deux colonnes extrêmes sont des cas limites, '
         'mais ce sont eux qui donnent les arguments les plus nets en dissertation.',
         'trappe a liquidite')

C.schema('s6', 'Quelle politique conjoncturelle employer ?', 'arbre',
         arbre('L’économie est en sous-emploi : quelle politique mobiliser, et avec quel '
               'effet attendu ?',
               [('Les taux sont proches de leur plancher, LM est quasi horizontale',
                 'La politique budgétaire est maximale et l’effet d’éviction nul ; la '
                 'politique monétaire conventionnelle est au contraire sans effet : '
                 'c’est la trappe à liquidité.'),
                ('L’économie est proche du plein emploi',
                 'La relance se traduit en hausse des prix : l’offre réelle de monnaie '
                 'diminue, LM se déplace vers la gauche et l’investissement est évincé '
                 '— c’est la critique monétariste.'),
                ('L’économie est ouverte, en changes flexibles, capitaux mobiles',
                 'La relance budgétaire fait s’apprécier la monnaie et évince la '
                 'demande extérieure : la politique monétaire devient l’instrument '
                 'efficace.'),
                ('L’économie est ouverte, en changes fixes, capitaux mobiles',
                 'La banque centrale doit accompagner : la politique budgétaire est '
                 'amplifiée, la politique monétaire est neutralisée.')]),
         'Parcourez les quatre branches avant de conclure quoi que ce soit sur '
         'l’efficacité d’une relance : la réponse dépend de la position sur LM et du '
         'régime de change. C’est la façon la plus sûre d’éviter une dissertation qui '
         'tranche dans l’abstrait.',
         'effet d eviction')

C.schema('s7', 'Le triangle de Mundell : trois sommets, deux au plus', 'compare',
         compare(['Ce qu’on retient', 'Ce qu’on abandonne', 'Exemple'],
                 [('Change fixe + mobilité des capitaux',
                   ['Parité stable et capitaux libres',
                    'L’autonomie monétaire : la banque centrale défend la parité',
                    'L’étalon-or, puis la zone euro pour ses membres']),
                  ('Change fixe + autonomie monétaire',
                   ['Parité stable et politique monétaire libre',
                    'La mobilité des capitaux : contrôle des changes',
                    'Le système de Bretton Woods, 1944-1971']),
                  ('Mobilité des capitaux + autonomie monétaire',
                   ['Capitaux libres et politique monétaire libre',
                    'La stabilité du change : le taux flotte',
                    'Le régime en vigueur depuis 1973']),
                  ]),
         'Lisez la colonne du milieu : c’est elle qui dit le prix payé dans chaque '
         'configuration. Croisez ensuite avec le modèle IS-LM-BP : chaque ligne '
         'correspond à un régime où l’efficacité relative des deux politiques est '
         'différente.',
         'triangle des incompatibilites')
