# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 8 (clé 28)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('28',
          'Constitution et fonctionnement du marché mondial des capitaux',
          'Le chapitre suit un même fil : qui finance qui, par quel circuit, et avec '
          'quelles conséquences. On part des deux circuits de financement, on observe '
          'leur bascule historique vers les marchés, on examine les projets que ces '
          'marchés financent mal — innovation, transition — puis l’instabilité que la '
          'globalisation engendre et les dispositifs qui tentent de la contenir.',
          'Le marché mondial des capitaux')

# ============================================ 1. système financier
C.zone('LE SYSTEME FINANCIER RELIE LES CAPACITES AUX BESOINS')
C.branche(
    'Le système financier et les circuits de financement',
    partie(
        'Le système financier met en relation ceux qui disposent d’une épargne '
        'excédentaire et ceux qui doivent investir plus qu’ils n’épargnent. Deux '
        'circuits assurent cette mise en relation, et un débat théorique ancien porte '
        'sur le sens de la causalité : faut-il épargner d’abord pour investir ensuite, '
        'ou l’investissement engendre-t-il l’épargne ?',
        ['On commence par les deux circuits, parce que toute la suite du chapitre '
         'décrit un déplacement de l’un vers l’autre.',
         'Les soldes financiers viennent ensuite : ils disent qui a besoin de '
         'financement et qui en offre, à l’échelle des secteurs puis des nations.',
         'Le débat sur l’épargne clôt la partie, car il détermine ce qu’on attend du '
         'système financier : transférer une épargne existante, ou créer les moyens de '
         'la dépense.']),
    'Deux circuits permettent aux agents de se financer',
    schemas=['s1', 's6'],
    sous=(
        C.sous('Finance directe et finance indirecte',
               notion('La finance directe met en relation l’agent qui cherche des fonds '
                      'et celui qui en apporte : l’emprunteur émet des titres — actions ou '
                      'obligations — que l’investisseur achète, et la créance reste entre '
                      'leurs mains. La finance indirecte fait intervenir une banque qui '
                      's’interpose : elle collecte des ressources et accorde un crédit, '
                      'portant elle-même la créance à son bilan.',
                      dist=('La présence d’un intermédiaire',
                            'Un intermédiaire peut participer à une émission de titres — '
                            'placement, garantie — sans que le circuit cesse d’être '
                            'direct : ce qui compte est de savoir qui porte la créance '
                            'au final, non qui organise l’opération.'),
                      ex='Une entreprise qui émet une obligation souscrite par un fonds de '
                         'pension relève de la finance directe, même si une banque a '
                         'organisé le placement ; la même entreprise qui obtient un crédit '
                         'relève de la finance indirecte.'),
               'finance directe',
               schemas=['s1']),
        C.sous('Capacité et besoin de financement',
               notion('Un agent dégage une capacité de financement lorsque son épargne '
                      'excède son investissement, et présente un besoin de financement '
                      'dans le cas inverse. À l’échelle de la nation, l’identité CC = S − I '
                      'traduit la même chose : le solde courant est l’écart entre épargne '
                      'et investissement nationaux. Le haut de la balance des paiements '
                      'regroupe le compte courant et le compte de capital, le bas le compte '
                      'financier.',
                      dist=('Le patrimoine ou l’encours de dette',
                            'La capacité de financement est un flux, mesuré sur une '
                            'période ; la dette est un stock, un encours à une date '
                            'donnée. Un agent peut dégager une capacité de financement '
                            'tout en restant très endetté.'),
                      ex='Le taux d’épargne des ménages français se situe autour de '
                         '14-15 % avant la crise sanitaire, dépasse 20 % pendant, et '
                         'revient vers 17 % ensuite : la capacité de financement du '
                         'secteur varie donc fortement avec la conjoncture.',
                      note='Le fléchage de l’épargne est une question distincte du volume : '
                           'il s’agit d’orienter des fonds souvent liquides vers des '
                           'emplois longs.'),
               'capacite de financement',
               schemas=['s6']),
        C.sous('L’épargne finance-t-elle l’investissement ?',
               auteur('Pour la tradition classique et néoclassique, l’épargne préalable '
                      'finance l’investissement : le taux d’intérêt rapproche les projets '
                      'des uns et des autres sur le marché des fonds prêtables. Pour '
                      'Keynes, la causalité s’inverse au niveau macroéconomique : le crédit '
                      'finance la dépense, et c’est l’investissement qui engendre '
                      'l’épargne correspondante.',
                      'Le raisonnement classique s’appuie sur la loi des débouchés de Say '
                      'et sur la neutralité de la monnaie : l’épargne remise en circulation '
                      'n’est pas une fuite, la monnaie n’est qu’un véhicule. Le théorème de '
                      'Schmidt en est la version appliquée — les profits d’aujourd’hui font '
                      'les investissements de demain et les emplois d’après-demain. '
                      'Keynes part au contraire de la dépense : le crédit bancaire crée la '
                      'monnaie, la dépense engendre des revenus, et l’épargne '
                      'supplémentaire finit par correspondre à l’investissement initial par '
                      'l’effet multiplicateur. L’égalité est réalisée ex post, et le '
                      'remboursement du principal détruit la monnaie scripturale créée.',
                      'L’opposition n’est pas seulement théorique : elle commande ce que '
                      'l’on attend du système financier, transférer une épargne constituée '
                      'ou créer les moyens d’une dépense qui engendrera cette épargne.',
                      pts=['Classiques : fonds prêtables, loi de Say, neutralité monétaire.',
                            'Théorème de Schmidt : profits aujourd’hui, emplois '
                            'd’après-demain.',
                            'Keynes : le crédit fait le dépôt, l’égalité I = S est ex post.']),
               'theoreme de Schmidt'),
    ))

# ====================================== 2. financement des entreprises
C.zone('LES ENTREPRISES DISPOSENT DE PLUSIEURS MODES DE FINANCEMENT')
C.branche(
    'Les modes de financement des entreprises',
    partie(
        'Une entreprise dispose de trois ressources : ce qu’elle a conservé, ce qu’elle '
        'emprunte, ce qu’elle lève sur les marchés. Chacune a un coût et une contrainte '
        'propres, et le choix entre elles dépend autant de la rentabilité attendue du '
        'projet que du rapport de force avec les apporteurs de capitaux.',
        ['L’autofinancement vient en premier parce qu’il est le plus simple et le plus '
         'contraint : il suppose une épargne déjà constituée.',
         'Le crédit lève cette contrainte et introduit l’effet de levier, donc la '
         'question du rapport entre rendement du projet et coût de la dette.',
         'Le financement de marché élargit encore l’éventail, mais fait entrer des '
         'apporteurs dont les exigences pèsent sur la gestion.']),
    'Le financement interne repose sur l autofinancement',
    schemas=['s1'],
    sous=(
        C.sous('L’autofinancement et sa limite',
               notion('L’autofinancement est le financement d’un investissement par les '
                      'ressources que l’entreprise a dégagées et conservées. Le taux '
                      'd’autofinancement rapporte l’épargne brute à la formation brute de '
                      'capital fixe : il mesure la part de l’investissement couverte sans '
                      'recours extérieur. Ses avantages sont la gratuité apparente — pas '
                      'd’intérêts à verser — et le maintien du contrôle de l’entreprise.',
                      dist=('Le profit',
                            'Le profit est un résultat ; l’autofinancement n’en est que la '
                            'part conservée après distribution de dividendes. Une '
                            'entreprise très profitable qui distribue tout ne s’autofinance '
                            'pas.'),
                      ex='Paul Bairoch rappelle que cinq mois de salaire ouvrier '
                         'suffisaient à financer une entreprise lors de la première '
                         'industrialisation : c’est la montée des besoins de capital, à la '
                         'deuxième révolution industrielle, qui impose l’essor des grandes '
                         'banques commerciales.',
                      note='La limite est explicite dans le cours : un projet peut être '
                           'rentable et rester hors de portée si l’entreprise manque de '
                           'ressources internes. C’est ce qui rend le crédit et les '
                           'marchés nécessaires, et non seulement commodes.'),
               'autofinancement'),
        C.sous('Le crédit et l’effet de levier',
               meca('Une entreprise envisage un investissement dont elle attend une '
                    'rentabilité économique donnée, et peut le financer par fonds propres '
                    'ou en empruntant à un taux d’intérêt connu.',
                    [('Elle compare la rentabilité attendue du projet au coût de la '
                      'dette.',
                      'Parce que l’emprunt n’a de sens que si ce que le capital rapporte '
                      'dépasse ce que la dette coûte.'),
                     ('Si la rentabilité économique dépasse le taux d’intérêt, '
                      'l’endettement augmente la rentabilité des fonds propres.',
                      'Parce que l’écart entre les deux revient aux actionnaires, qui '
                      'n’ont engagé qu’une partie du capital : c’est l’effet de levier.'),
                     ('L’entreprise est incitée à recourir davantage à la dette.',
                      'Parce que chaque euro emprunté améliore le rendement des fonds '
                      'propres tant que l’écart reste positif.'),
                     ('Si le taux d’intérêt passe au-dessus de la rentabilité économique, '
                      'le mécanisme s’inverse.',
                      'Parce que l’écart devient négatif et se retranche cette fois de la '
                      'rentabilité des fonds propres : l’effet de levier devient effet de '
                      'massue.')],
                    'Le recours au crédit n’est donc pas neutre : il amplifie le résultat '
                    'dans les deux sens. Le taux proposé dépend lui-même des taux '
                    'directeurs, des conditions de refinancement de la banque, du risque '
                    'du client et des caractéristiques du prêt.',
                    hyp=['Si les taux restent durablement très bas, trois risques '
                         'apparaissent : maintien d’entreprises non viables, pressions '
                         'inflationnistes et surendettement.',
                         'Si la banque estime le risque du client élevé, la prime exigée '
                         'peut annuler l’avantage du levier avant même que les taux '
                         'directeurs ne bougent.'],
                    pts=['Crédit d’investissement pour les équipements, crédit de '
                         'trésorerie pour un décalage de flux.',
                         'Le crédit fait le dépôt : la banque crée la monnaie qu’elle '
                         'prête.',
                         'Prêt bonifié : taux préférentiel pour une catégorie ou une '
                         'activité.']),
               'effet de levier'),
        C.sous('Actions, obligations et effet d’éviction',
               notion('L’action est un titre de propriété : elle apporte des fonds propres '
                      'sans échéance de remboursement, au prix d’une dilution du capital et '
                      'd’une pression actionnariale. L’obligation est un titre de créance : '
                      'son taux se décompose en un taux souverain de référence augmenté '
                      'd’une prime de risque propre à l’émetteur. Sur le marché des fonds '
                      'prêtables, l’offre et la demande de capitaux déterminent un taux '
                      'd’équilibre.',
                      dist=('L’effet d’éviction par le prix et par les quantités',
                            'L’éviction par le prix joue par la hausse du taux d’intérêt '
                            'qu’entraîne la demande publique de capitaux ; l’éviction par '
                            'les quantités joue par le rationnement, lorsque les fonds '
                            'disponibles sont captés par l’État. Les deux ne se '
                            'corrigent pas de la même façon.'),
                      ex='La lecture keynésienne nuance l’éviction : en situation de '
                         'sous-emploi, la dépense publique peut au contraire entraîner '
                         'l’investissement privé en améliorant les débouchés anticipés.',
                      note='ROE et TSR mesurent deux choses distinctes : le premier la '
                           'rentabilité comptable des fonds propres, le second le '
                           'rendement total pour l’actionnaire, cours et dividendes '
                           'compris.'),
               'effet d eviction'),
    ))

# ================================ 3. de l'endettement à la globalisation
C.zone('DE L ECONOMIE D ENDETTEMENT AU RETOUR DES MARCHES FINANCIERS')
C.branche(
    'De l’économie d’endettement à la globalisation',
    partie(
        'Le poids respectif des deux circuits n’est pas une donnée : il varie dans le '
        'temps. Hicks en propose la typologie, l’histoire française et internationale en '
        'donne la chronologie, et les trois D de Bourguinat décrivent le mouvement qui '
        'aboutit, à partir des années 1980, à un marché mondial des capitaux.',
        ['La typologie de Hicks vient d’abord : elle fournit les deux termes de '
         'l’opposition.',
         'Les trois périodes historiques l’appliquent et montrent que la bascule n’a '
         'rien d’automatique : elle résulte de décisions.',
         'Les trois D nomment enfin les trois mouvements qui, ensemble, font passer de '
         'systèmes financiers nationaux cloisonnés à un marché mondial.']),
    'John Hicks distingue deux configurations financieres',
    schemas=['s2'],
    sous=(
        C.sous('Les deux configurations de Hicks',
               auteur('John Hicks distingue en 1974 l’économie d’endettement, où le '
                      'financement externe est dominé par le crédit bancaire et où les '
                      'marchés de titres restent étroits et cloisonnés, et l’économie de '
                      'marchés de capitaux, où l’émission de titres occupe la place '
                      'centrale.',
                      'Dans l’économie d’endettement, l’épargne est surtout liquide et de '
                      'court terme, et les banques jouent le rôle central : ce sont elles '
                      'qui transforment cette épargne courte en financements longs, en '
                      'comptant sur un refinancement souple auprès de la banque centrale. '
                      'Dans l’économie de marchés de capitaux, l’épargne financière est '
                      'développée, les investisseurs institutionnels y occupent une place '
                      'majeure, et les marchés sont intégrés. Hicks ne décrit pas deux '
                      'mondes exclusifs : toute économie réelle combine les deux circuits, '
                      'et la typologie sert à dire lequel prédomine.',
                      'La typologie de Hicks permet de dater une transformation plutôt que '
                      'de la constater : elle transforme la question « la finance a-t-elle '
                      'changé ? » en une question de prédominance, donc vérifiable.',
                      pts=['Économie d’endettement : crédit bancaire dominant, marchés '
                           'étroits.',
                           'Économie de marchés de capitaux : titres dominants, '
                           'investisseurs institutionnels.',
                           'Les deux circuits coexistent toujours : la typologie dit '
                           'lequel prédomine.']),
               'Hicks',
               schemas=['s2']),
        C.sous('Trois périodes du financement',
               fait('Jusqu’aux années 1930, les marchés occupent une place privilégiée, '
                    'portés par la première mondialisation. De 1945 aux années 1970 '
                    's’impose au contraire une économie d’endettement : bancarisation, '
                    'crédit orienté par l’État, contrôle des mouvements de capitaux — en '
                    'France, près de 90 % du financement est bancaire autour de 1980. '
                    'Depuis les années 1980, la désinflation, des taux réels élevés et la '
                    'déréglementation ramènent les marchés au premier plan.',
                    'Cette chronologie montre que la place des marchés résulte de choix '
                    'politiques, non d’une évolution naturelle. La séparation des métiers '
                    'bancaires en témoigne : le Glass-Steagall Act de 1933 aux États-Unis, '
                    'la doctrine Germain et la loi de 1945 en France organisent une '
                    'spécialisation que la loi bancaire de 1984 puis la levée des '
                    'barrières américaines en 1999 défont. La formule de De Gaulle — « la '
                    'politique de la France ne se fait pas à la corbeille » — résume '
                    'l’esprit de la période intermédiaire.',
                    pts=['France : près de 90 % du financement bancaire autour de 1980.',
                         'Glass-Steagall Act (1933), doctrine Germain, loi de 1945.',
                         'Boucle inflationniste : placements courts, crédits longs, '
                         'refinancement souple.']),
               'Glass Steagall',
               schemas=['s2']),
        C.sous('La globalisation financière : les 3D de Bourguinat',
               notion('Henri Bourguinat décrit en 1987 la globalisation financière par '
                      'trois mouvements simultanés. La désintermédiation est le recul '
                      'relatif du crédit bancaire au profit des titres. La déréglementation '
                      'lève les encadrements — en France, l’encadrement du crédit prend fin '
                      'en 1987. Le décloisonnement relie les compartiments entre eux : '
                      'titres, taux, changes et dérivés d’un côté, places et investisseurs '
                      'de l’autre.',
                      dist=('Décloisonnement interne et décloisonnement externe',
                            'Le décloisonnement interne relie les compartiments d’un même '
                            'marché national ; le décloisonnement externe ouvre ces '
                            'marchés aux non-résidents et relie les places entre elles. '
                            'C’est le second qui produit l’unité de lieu, de temps et de '
                            'produit.'),
                      ex='Le marché des changes traite environ 9 600 milliards de dollars '
                         'par jour, à comparer à un PIB mondial annuel de l’ordre de '
                         '120 000 milliards : l’ordre de grandeur dit à lui seul '
                         'l’autonomie prise par la sphère financière.',
                      note='Le FMI estime que 80 % des pays industrialisés restreignaient '
                           'les flux de capitaux dans les années 1970, contre 20 % dans les '
                           'années 1990 : la globalisation est d’abord une décision '
                           'réglementaire.'),
               'desintermediation'),
    ))

# ============================ 4. innovation et transition écologique
C.zone('L INNOVATION ET LA TRANSITION ECOLOGIQUE EXIGENT DES FINANCEMENTS')
C.branche(
    'Innovation et transition écologique',
    partie(
        'Deux ensembles de projets résistent au financement de marché, pour des raisons '
        'voisines : des montants élevés, des délais longs, et des bénéfices dont une '
        'partie échappe à celui qui investit. Cette partie montre pourquoi l’abondance '
        'de l’épargne ne suffit pas, et quels dispositifs corrigent l’allocation.',
        ['L’innovation vient d’abord, parce qu’elle fournit la grille : incertitude, '
         'délais, absence de garanties, externalités.',
         'La transition écologique applique la même grille à une échelle plus grande, en '
         'ajoutant la question de la répartition des efforts entre pays.',
         'Les deux cas convergent sur une conclusion : le problème est d’allocation '
         'autant que de volume.']),
    'Le financement de l innovation exige du capital risque et patient',
    schemas=['s1'],
    sous=(
        C.sous('Pourquoi l’innovation est difficile à financer',
               meca('Un entrepreneur veut introduire une nouvelle combinaison productive. '
                    'Schumpeter en fait la condition même du développement : le crédit lui '
                    'donne les moyens d’agir avant d’avoir dégagé le moindre revenu, ce qui '
                    'fait de la monnaie un facteur de production et non un simple voile.',
                    [('L’entreprise innovante ne dispose ni de revenus établis ni de '
                      'garanties à présenter.',
                      'Parce que son actif principal est un projet, et non un patrimoine '
                      'que le prêteur pourrait saisir en cas de défaut.'),
                     ('Les innovations radicales demandent parfois plusieurs années avant '
                      'de dégager un rendement.',
                      'Parce que la mise au point, la production et la diffusion '
                      's’étalent, alors que le prêteur supporte le risque dès le premier '
                      'jour.'),
                     ('La banque, qui supporte le risque de défaut et doit respecter des '
                      'règles prudentielles, se montre prudente.',
                      'Parce que son modèle repose sur des engagements à rendement limité '
                      'et à risque maîtrisé, ce qui est l’inverse du profil d’un projet '
                      'innovant.'),
                     ('Une partie des bénéfices revient à la collectivité sans être '
                      'rémunérée par le marché.',
                      'Parce que les connaissances produites profitent aussi aux '
                      'concurrents et aux secteurs voisins : le rendement privé est '
                      'inférieur au rendement social.')],
                    'Des projets socialement rentables restent donc sans financement '
                    'privé. Deux ressources y répondent : le capital-risque, qui prend des '
                    'participations dans de jeunes entreprises en comptant sur les '
                    'réussites pour compenser les échecs, et le financement public, dont '
                    'l’horizon est long et qui prend en compte les retombées collectives.',
                    hyp=['Si les marchés de fonds propres sont profonds, le capital-risque '
                         'peut accompagner l’entreprise de l’amorçage à la cotation : '
                         'c’est l’écart transatlantique, avec une capitalisation '
                         'américaine d’environ 200 % du PIB contre 60 à 70 % en Europe.',
                         'Si la sortie en Bourse est difficile, l’investisseur initial '
                         'hésite à entrer : on compte 374 introductions aux États-Unis en '
                         '2025 contre 55 dans l’Union européenne.'],
                    pts=['Capital-risque 13 fois plus élevé aux États-Unis en 2014-2018, '
                         '11 fois en 2019-2023.',
                         'Ratio cours/bénéfice plus élevé pour le S&P 500 que pour '
                         'l’Euro Stoxx 50.']),
               'Schumpeter'),
        C.sous('Financer la transition : volume ou allocation',
               notion('Les besoins sont considérables — de l’ordre de 2 à 3 % du PIB, 3 à '
                      '4 % en intégrant la biodiversité, soit environ 2 500 milliards de '
                      'dollars par an dans le monde et 70 à 100 milliards d’euros par an '
                      'en France selon Pisani-Ferry et Mahfouz. Mais la difficulté n’est '
                      'pas seulement de trouver ces montants : il faut aussi réorienter '
                      'des flux existants, entre postes de dépense, entre pays et entre '
                      'activités brunes et vertes.',
                      dist=('La procrastination écologique',
                            'La procrastination écologique ne désigne pas un manque de '
                            'moyens mais un problème de calendrier : les coûts sont '
                            'immédiats et concentrés, les bénéfices futurs et diffus, ce '
                            'qui décourage l’engagement même lorsque le financement est '
                            'disponible.'),
                      ex='La France émet en 2017 une obligation souveraine verte d’environ '
                         '7 milliards d’euros. La Banque de France souligne l’importance '
                         'de critères transparents et de la traçabilité des fonds : faute '
                         'de classification commune, le risque d’écoblanchiment demeure.',
                      note='Jézabel Couppey-Soubeyran souligne que deux tiers des '
                           'investissements verts sont peu rentables au sens du marché : '
                           'l’épargne privée ne s’y portera qu’au prix de moins de '
                           'liquidité ou de plus de risque, ce qui renvoie aux ressources '
                           'publiques et à la question de la justice climatique.'),
               'procrastination ecologique'),
    ))

# ======================= 5. marché mondial et déséquilibres
C.zone('LE MARCHE MONDIAL DES CAPITAUX EST COMPOSE DE SEGMENTS')
C.branche(
    'Le marché mondial des capitaux et ses déséquilibres',
    partie(
        'Le marché mondial n’est pas un bloc : il se compose de compartiments reliés par '
        'le décloisonnement. Cette architecture promet une meilleure allocation du '
        'capital, mais elle transmet aussi les chocs. La partie confronte donc les '
        'avantages attendus aux déséquilibres observés, puis aux crises qui les '
        'sanctionnent.',
        ['On commence par les compartiments, car sans eux les mécanismes de '
         'propagation restent abstraits.',
         'Les avantages attendus viennent ensuite : c’est l’argumentaire en faveur de '
         'la globalisation, qu’il faut connaître avant de le discuter.',
         'Les déséquilibres extérieurs fournissent le premier démenti partiel, en '
         'montrant que les capitaux ne vont pas là où la théorie les attendait.',
         'Les crises de change et de dette souveraine concluent : elles sont le prix '
         'des trois éléments précédents mal combinés.']),
    'Les marches des capitaux regroupent plusieurs compartiments',
    schemas=['s3', 's4', 's6'],
    sous=(
        C.sous('Les compartiments du marché',
               notion('Le marché monétaire regroupe l’interbancaire, les titres de court '
                      'terme et le marché des changes. Le marché des valeurs mobilières se '
                      'divise en marché primaire, où les titres sont émis, et marché '
                      'secondaire, où ils s’échangent. Les produits dérivés — swaps de taux, '
                      'swaps de devises — permettent de se couvrir ou de s’exposer.',
                      dist=('La liquidité et la maturité',
                            'La maturité est la durée du titre, la liquidité la facilité '
                            'avec laquelle on peut le céder. Une obligation à dix ans peut '
                            'être très liquide, un prêt à deux ans très illiquide : les '
                            'deux caractéristiques sont indépendantes.'),
                      ex='La liquidité du marché secondaire facilite l’accès au '
                         'financement primaire : un investisseur accepte un rendement '
                         'moindre s’il sait pouvoir sortir avant l’échéance.',
                      note='Sur un marché organisé, une chambre de compensation s’interpose '
                           'et demande des garanties ; sur un marché de gré à gré, le '
                           'risque de contrepartie dépend de la solidité des parties.'),
               'marche monetaire'),
        C.sous('Les avantages attendus de la globalisation',
               notion('La globalisation financière est censée produire quatre avantages. '
                      'Elle permet d’investir au-delà de son épargne propre. Elle fournit '
                      'de l’information par les prix : au sens de Fama, un marché '
                      'informationnellement efficient intègre l’information disponible. '
                      'Elle permet de diversifier en combinant des actifs imparfaitement '
                      'corrélés. Elle élargit enfin la base des créanciers des États — 55 % '
                      'de la dette publique française est détenue par des non-résidents.',
                      dist=('L’efficience informationnelle et l’allocation optimale',
                            'L’efficience porte sur l’information contenue dans les prix, '
                            'non sur l’utilité sociale des projets financés. Un marché '
                            'peut être efficient et orienter l’épargne vers les actifs les '
                            'plus liquides plutôt que vers les projets les plus '
                            'productifs.'),
                      ex='La Corée du Sud des années 1960 illustre l’allocation '
                         'internationale attendue : avec une épargne domestique inférieure '
                         'à 10 % du PIB, elle emprunte chaque année l’équivalent d’environ '
                         '10 % de son PIB et finance ainsi son décollage.',
                      note='Le paradoxe de Lucas (1990) vient démentir partiellement cette '
                           'promesse : les flux observés vers les pays pauvres sont bien '
                           'inférieurs à ceux que prédisent les rendements marginaux '
                           'décroissants, en raison du risque, du capital humain et des '
                           'infrastructures.'),
               'efficience informationnelle'),
        C.sous('Les déséquilibres extérieurs et leur lecture',
               meca('Un pays présente un déficit courant durable. Avant d’y voir un '
                    'problème, le cours impose trois examens successifs, car le signe du '
                    'solde ne dit rien à lui seul.',
                    [('On identifie l’origine du solde.',
                      'Parce qu’une faible compétitivité, une dépendance aux importations '
                      'difficilement substituables ou un investissement productif supérieur '
                      'à l’épargne disponible n’appellent pas le même diagnostic.'),
                     ('On compare le solde observé à la norme estimée à partir des '
                      'fondamentaux.',
                      'Parce que le FMI corrige des effets conjoncturels et tient compte '
                      'de la démographie et du niveau de développement : l’écart à la '
                      'norme est informatif, le niveau brut ne l’est pas.'),
                     ('On regarde ce que financent les capitaux entrés.',
                      'Parce qu’un investissement productif crée les revenus du '
                      'remboursement, tandis qu’une consommation financée à crédit '
                      'comprime les dépenses futures — l’avertissement d’Atif Mian.'),
                     ('On examine enfin la devise, la maturité et la stabilité des '
                      'créanciers.',
                      'Parce que c’est la structure du financement, et non son montant, '
                      'qui détermine ce qui se passe en cas de retournement.')],
                    'Le même déficit est donc soutenable pour un pays endetté dans sa '
                    'propre monnaie auprès de créanciers stables, et destructeur pour une '
                    'économie émergente endettée à court terme en devises. La position '
                    'extérieure nette complète le tableau en mesurant un stock, que la '
                    'valorisation des actifs modifie indépendamment des flux.',
                    hyp=['Si les flux entrants sont surtout des investissements directs, '
                         'le retournement est lent ; s’ils sont surtout de portefeuille, '
                         'il peut être brutal.',
                         'Si le pays émet dans sa propre monnaie, une dépréciation '
                         'n’alourdit pas sa dette : l’exposition dépend de la devise avant '
                         'de dépendre du montant.'],
                    pts=['CC = S − I et décomposition X − M = (S − I) + (T − G).',
                         'À l’échelle mondiale, les excédents ont pour contrepartie les '
                         'déficits, aux écarts statistiques près.']),
               'norme de solde courant',
               schemas=['s6']),
        C.sous('Crises de change et de dette souveraine',
               meca('Une économie a accumulé pendant l’expansion des engagements courts '
                    'libellés en devises. Le retournement suit alors un enchaînement que '
                    'l’accélérateur financier amplifie.',
                    [('Les entrées de capitaux s’arrêtent brutalement, et une partie des '
                      'fonds déjà placés quitte le pays.',
                      'Parce que la confiance se retourne plus vite que les engagements ne '
                      'peuvent être dénoués : c’est le sudden stop.'),
                     ('La monnaie se déprécie, ou les réserves s’épuisent à la défendre.',
                      'Parce que la demande de devises excède l’offre au taux en vigueur, '
                      'et que la banque centrale doit choisir entre vendre ses réserves et '
                      'laisser filer la parité.'),
                     ('La dépréciation alourdit en monnaie nationale les dettes libellées '
                      'en devises.',
                      'Parce que le débiteur gagne ses revenus en monnaie nationale et '
                      'rembourse en devise : c’est l’effet de bilan.'),
                     ('La solvabilité se dégrade, le crédit se contracte et la récession '
                      's’installe.',
                      'Parce que les prêteurs durcissent leurs conditions au moment précis '
                      'où le besoin est le plus grand : la finance est procyclique.')],
                    'La crise de change peut ainsi se transformer en crise bancaire puis '
                    'en crise souveraine. Le coût est durable : on recense environ 250 '
                    'défauts souverains au XXe siècle, pour une perte moyenne de l’ordre '
                    'de 40 % des créanciers, et la production par habitant reste '
                    'inférieure d’environ 17 % à sa trajectoire dix ans après.',
                    hyp=['Si la dette est libellée en monnaie nationale, l’effet de bilan '
                         'disparaît et la dépréciation redevient un instrument plutôt '
                         'qu’un danger.',
                         'Si les réserves de change sont calibrées sur l’exposition à un '
                         'retrait brutal, le sudden stop peut être absorbé sans crise de '
                         'solvabilité.'],
                    pts=['Sri Lanka 2022 : les intérêts absorbent plus de 70 % des '
                         'recettes publiques.',
                         'Ghana fin 2022 ; environ neuf défauts entre 2020 et 2023.',
                         'Atif Mian (2024) : briser le supercycle de la dette.']),
               'sudden stop',
               schemas=['s3', 's4']),
    ))

# ================================= 6. régulation et stabilité
C.zone('LA STABILITE HEGEMONIQUE')
C.branche(
    'Régulation et stabilité financière',
    partie(
        'Si l’instabilité est un produit du système, qui la contient ? Trois réponses se '
        'superposent : une puissance qui assume le rôle, un filet de sécurité organisé en '
        'quatre niveaux, et des instruments nationaux de prévention. Aucune ne suffit '
        'seule, et c’est leur articulation qui fait l’objet du débat contemporain.',
        ['La stabilité hégémonique vient d’abord : elle pose la question en termes de '
         'bien public mondial et de leader.',
         'Le filet de sécurité décrit ensuite l’architecture effective, des réserves '
         'nationales aux prêts du FMI.',
         'La prévention conclut, en déplaçant l’effort de la guérison vers l’amont : '
         'encadrer les entrées plutôt que freiner les sorties.']),
    'Kindleberger',
    schemas=['s5'],
    sous=(
        C.sous('La stabilité hégémonique',
               auteur('Charles Kindleberger soutient en 1973 que la stabilité économique et '
                      'financière internationale est un bien public mondial : elle profite '
                      'à tous, nul ne peut en être exclu, et personne n’a donc intérêt à en '
                      'supporter seul le coût. Sa production suppose qu’une puissance '
                      'accepte d’assumer ce rôle.',
                      'Kindleberger énumère les fonctions que doit remplir l’hégémon, parmi '
                      'lesquelles ouvrir son marché aux produits en détresse, fournir des '
                      'capitaux stables et surtout prêter en dernier ressort. Il explique '
                      'l’ampleur de la crise des années 1930 par un vide hégémonique : le '
                      'Royaume-Uni ne pouvait plus assumer ces fonctions, les États-Unis ne '
                      'le voulaient pas encore. Aujourd’hui, les États-Unis les remplissent '
                      'de deux façons : comme assureur en dernier ressort, en émettant les '
                      'actifs sûrs vers lesquels se porte la fuite vers la qualité, et '
                      'comme prêteur en dernier ressort, par les lignes de swap de la '
                      'Réserve fédérale — 583 milliards de dollars en 2008, 449 en 2020.',
                      'La stabilité financière est un bien public mondial, et sa production '
                      'dépend aujourd’hui encore de la décision discrétionnaire d’une '
                      'puissance : c’est la fragilité centrale du système.',
                      pts=['Vide hégémonique de l’entre-deux-guerres : personne n’assume '
                           'le rôle.',
                           'Swaps de la Fed : 583 milliards en 2008, 449 en 2020.',
                           'Risques : dévalorisation des Treasuries, accès sélectif aux '
                           'swaps.']),
               'Kindleberger'),
        C.sous('Le filet de sécurité mondial',
               notion('Le filet de sécurité financier mondial s’organise en quatre niveaux. '
                      'National : les réserves de change, dont le niveau optimal dépend de '
                      'l’exposition à un retrait brutal. Bilatéral : prêts entre États et '
                      'swaps entre banques centrales. Régional : initiative de Chiang Mai, '
                      'Fonds monétaire arabe, Mécanisme européen de stabilité. '
                      'Multilatéral : prêts du FMI et allocations de droits de tirage '
                      'spéciaux.',
                      dist=('Un problème de liquidité et un problème de solvabilité',
                            'Un manque temporaire de devises appelle un prêt ; une dette '
                            'insoutenable appelle une restructuration. Prêter à un '
                            'débiteur insolvable ne fait que reporter le problème, '
                            'puisque la solvabilité dépend du coût du nouveau financement '
                            'et du traitement de la dette existante.'),
                      ex='La Chine est devenue un créancier public majeur : plus de 170 '
                         'milliards de dollars de liquidités d’urgence liées aux swaps '
                         'entre 2000 et 2021, environ 181 milliards d’engagements envers '
                         'l’Afrique entre 2000 et 2024, et des créances supérieures à '
                         'celles du Club de Paris depuis le milieu des années 2010.',
                      note='Le recyclage des droits de tirage spéciaux illustre '
                           'l’asymétrie du dispositif : le G7 reçoit 282 milliards '
                           'd’allocation, l’Afrique environ 33.'),
               'filet de securite',
               schemas=['s5']),
        C.sous('Prévenir plutôt que guérir',
               meca('Une économie émergente est exposée à des entrées de capitaux '
                    'abondantes et volatiles. Hélène Rey montre en 2015 que le trilemme se '
                    'réduit en pratique à un dilemme : même en changes flottants, le cycle '
                    'financier mondial se transmet. La prévention consiste alors à agir sur '
                    'la composition des engagements avant le retournement.',
                    [('On impose une réserve obligatoire non rémunérée sur les capitaux '
                      'entrants.',
                      'Parce qu’immobiliser une fraction des fonds sans les rémunérer '
                      'réduit le rendement des placements les plus courts, donc leur '
                      'attrait.'),
                     ('On taxe certains flux entrants de portefeuille.',
                      'Parce que renchérir l’entrée décourage les capitaux les plus mobiles '
                      'sans pénaliser l’investissement direct, dont l’horizon est long.'),
                     ('On plafonne par des outils macroprudentiels les dettes en devises '
                      'des agents qui gagnent en monnaie nationale.',
                      'Parce que c’est exactement ce décalage de devise qui transforme un '
                      'retournement de change en crise de solvabilité.'),
                     ('On développe le financement en monnaie nationale.',
                      'Parce qu’une dépréciation n’augmente alors pas mécaniquement le '
                      'montant dû, et que les paiements dépendent moins des réserves de '
                      'devises.')],
                    'La logique est temporelle, et c’est ce qui en fait l’efficacité : '
                    'encadrer les entrées limite le stock à refinancer, alors que freiner '
                    'les sorties pendant la crise ne fait que gagner du temps sur une dette '
                    'déjà contractée. Gita Gopinath reconnaît en 2019 à ces contrôles '
                    'ciblés le statut d’instrument prudentiel.',
                    hyp=['Si le marché obligataire intérieur reste étroit, l’emprunt en '
                         'monnaie nationale se heurte au cercle vicieux de Nurkse : '
                         'l’épargne est trop faible pour financer l’investissement qui '
                         'l’augmenterait.',
                         'Si les banques nationales concentrent la dette de leur État, le '
                         'risque de change cède la place à un risque de concentration '
                         'bancaire : le danger est déplacé, non supprimé.'],
                    pts=['Réserve obligatoire non rémunérée : Chili, Colombie.',
                         'Taxation des flux entrants : Brésil à partir de 2009.',
                         'Peur du flottement : l’appréciation pénalise, la dépréciation '
                         'alourdit.']),
               'reserve obligatoire non remuneree'),
    ))

# ============================================================== schémas
C.schema('s1', 'Qui finance qui ? Deux parcours', 'flux',
         flux([
             ('Parcours bancaire : la banque s’interpose et porte la créance',
              [('Ménages épargnants', 'dépôts', 'Banque'),
               ('Banque', 'crédit — la banque crée la monnaie', 'Entreprise'),
               ('Entreprise', 'remboursement du principal et intérêts', 'Banque'),
               ('Banque', 'rémunération des dépôts', 'Ménages épargnants')]),
             ('Parcours de marché : l’épargnant détient directement le titre',
              [('Entreprise', 'émission d’actions ou d’obligations', 'Marché primaire'),
               ('Investisseurs institutionnels', 'souscription', 'Marché primaire'),
               ('Investisseurs institutionnels', 'revente avant échéance',
                'Marché secondaire'),
               ('Entreprise', 'dividendes ou coupons', 'Investisseurs institutionnels')]),
             ('Ce que change l’intermédiaire',
              [('Circuit bancaire', 'la banque porte le risque de défaut', 'Risque '
                'concentré au bilan de la banque'),
               ('Circuit de marché', 'le risque reste chez le détenteur du titre',
                'Risque dispersé entre investisseurs')]),
         ]),
         'Suivez d’abord le parcours bancaire, puis celui de marché, et comparez la '
         'dernière ligne : les deux circuits acheminent la même épargne vers le même '
         'investissement, mais ils ne logent pas le risque au même endroit. C’est cette '
         'différence qui explique pourquoi la bascule vers les marchés déplace la '
         'question de la régulation.',
         'Deux circuits permettent aux agents de se financer')

C.schema('s2', 'Économie d’endettement et économie de marchés de capitaux', 'compare',
         compare(['Économie d’endettement', 'Économie de marchés de capitaux'],
                 [('Financement externe dominant',
                   ['Le crédit bancaire', 'L’émission de titres']),
                  ('Profil de l’épargne',
                   ['Surtout liquide et de court terme',
                    'Épargne financière développée, horizon plus long']),
                  ('Acteur central',
                   ['La banque, qui transforme les maturités',
                    'L’investisseur institutionnel']),
                  ('Rôle de la banque centrale',
                   ['Refinancement souple des banques',
                    'Pilotage par les taux et surveillance des marchés']),
                  ('Période de prédominance',
                   ['France, 1945-1980 : près de 90 % de financement bancaire',
                    'Avant 1930, puis de nouveau depuis les années 1980']),
                  ('Risque principal',
                   ['Boucle inflationniste du crédit',
                    'Volatilité des prix d’actifs et contagion']),
                  ]),
         'Lisez la dernière ligne en premier : chaque configuration a son risque propre, '
         'et le passage de l’une à l’autre ne supprime pas le danger, il en change la '
         'nature. Les quatre premières lignes donnent les critères à mobiliser pour '
         'qualifier une économie donnée.',
         'John Hicks distingue deux configurations financieres')

C.schema('s3', 'L’accélérateur financier', 'chaine',
         chaine([
             ('Expansion : la croissance augmente les revenus et la valeur des garanties',
              'Les emprunteurs paraissent plus solides, ce qui n’est que le reflet de la '
              'conjoncture.'),
             ('Le crédit et les entrées de capitaux augmentent',
              'Les prêteurs desserrent leurs conditions parce que le risque leur semble '
              'faible.'),
             ('L’investissement et la demande augmentent, l’expansion se renforce',
              'La hausse valide a posteriori l’optimisme initial : la boucle se referme.'),
             ('Retournement : la confiance recule et les entrées de capitaux se tarissent',
              'Le même raisonnement joue en sens inverse dès que la conjoncture se '
              'retourne.'),
             ('La monnaie est sous pression et les garanties se dévalorisent',
              'Les actifs apportés en garantie valent moins au moment où ils sont '
              'appelés.'),
             ('La solvabilité se dégrade, les retraits reprennent, la récession s’aggrave',
              'Le crédit se raréfie exactement quand il serait le plus utile : c’est la '
              'procyclicité.'),
         ]),
         'Le schéma se lit en deux moitiés symétriques : les trois premiers maillons '
         'décrivent l’expansion, les trois suivants le retournement. Retenez que c’est le '
         'même mécanisme qui produit les deux, ce qui interdit d’attribuer la crise à une '
         'erreur ponctuelle des prêteurs.',
         'accelerateur financier')

C.schema('s4', 'Les trois générations de crises de change', 'compare',
         compare(['Première génération', 'Deuxième génération', 'Troisième génération'],
                 [('Référence',
                   ['Krugman, 1979', 'Obstfeld, 1994', 'Krugman, 1998']),
                  ('Point de départ',
                   ['Une parité fixe devient incompatible avec la politique économique',
                    'Les marchés anticipent que les autorités préféreront l’activité à la '
                    'parité',
                    'Banques et entreprises accumulent des dettes courtes en devises']),
                  ('Mécanisme',
                   ['Les réserves s’épuisent, la dévaluation devient inévitable',
                    'L’attaque est autoréalisatrice : défendre devient trop coûteux',
                    'La dépréciation dégrade les bilans : effet de bilan']),
                  ('Cas type',
                   ['Mexique, 1994-1995 : formation brute de capital en recul de 30,9 %',
                    'Livre sterling, septembre 1992',
                    'Thaïlande, 1997-1998 : crise jumelle']),
                  ('Ce que la prévention doit viser',
                   ['La cohérence entre la parité et la politique menée',
                    'La crédibilité de l’engagement et le coût politique de la défense',
                    'La devise et la maturité des engagements privés']),
                  ]),
         'Comparez la première ligne et la dernière : le déclencheur change d’une '
         'génération à l’autre, mais chaque génération désigne une vulnérabilité '
         'accumulée en amont. C’est l’argument qui fonde une politique de prévention '
         'plutôt que de traitement.',
         'trois generations')

C.schema('s5', 'Quel problème, quelle réponse ?', 'arbre',
         arbre('Un pays ne parvient plus à honorer ses paiements extérieurs : de quoi '
               'souffre-t-il exactement ?',
               [('Manque temporaire de devises, dette soutenable',
                 'Une liquidité de court terme suffit : réserves de change, swap entre '
                 'banques centrales, prêt bilatéral ou accord régional comme le '
                 'Mécanisme européen de stabilité.'),
                ('Dette insoutenable au regard des revenus futurs',
                 'Aucun prêt ne résout le problème : il faut une restructuration — '
                 'réduction des intérêts, rééchelonnement ou décote — et la coordination '
                 'des créanciers devient le point difficile.'),
                ('Fragilité persistante de la structure de financement',
                 'La réponse est structurelle : développer le marché obligataire '
                 'intérieur, allonger les maturités, plafonner les dettes en devises, '
                 'diversifier les créanciers.'),
                ('Crise de confiance généralisée, plusieurs pays touchés',
                 'La réponse relève du prêteur en dernier ressort international : lignes '
                 'de swap de la Réserve fédérale, allocation de droits de tirage spéciaux '
                 'par le FMI.')]),
         'Parcourez les quatre branches dans l’ordre : elles vont du plus réversible au '
         'plus structurel. La faute à éviter est de traiter la deuxième situation avec '
         'l’instrument de la première, c’est-à-dire de prêter à un débiteur insolvable.',
         'filet de securite')

C.schema('s6', 'Du besoin de financement au solde courant', 'chaine',
         chaine([
             ('Chaque agent compare son épargne et son investissement',
              'L’épargne supérieure à l’investissement donne une capacité de financement, '
              'l’inverse un besoin.'),
             ('Les soldes des secteurs s’additionnent : X − M = (S − I) + (T − G)',
              'Le solde de la nation est la somme de celui des agents privés et de celui '
              'des administrations publiques.'),
             ('Le solde courant mesure l’écart entre épargne et investissement nationaux',
              'Dans le cadre simplifié, CC = S − I : un déficit signifie que le pays '
              'investit plus qu’il n’épargne.'),
             ('Le compte financier enregistre la contrepartie de ce solde',
              'Le haut de la balance des paiements donne le besoin, le bas dit comment il '
              'est couvert.'),
             ('À l’échelle mondiale, les excédents ont pour contrepartie les déficits',
              'Aux écarts statistiques près : un pays ne peut se désendetter vis-à-vis du '
              'monde que si un autre accepte la position inverse.'),
         ]),
         'Lisez la chaîne comme une suite d’agrégations : on part d’un agent, on monte au '
         'secteur, puis à la nation, puis au monde. Le dernier maillon est celui qu’on '
         'oublie le plus souvent, et c’est lui qui interdit de réclamer un excédent '
         'général.',
         'capacite de financement')
