# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 4."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('4',
          'Microéconomie : le consommateur et le producteur',
          'Le chapitre donne les outils de la microéconomie — utilité, courbes '
          'd’indifférence, élasticités, fonction de production, coûts — puis les met à '
          'l’épreuve : jusqu’où les mathématiques rendent-elles compte des comportements '
          'humains, et quel regard critique porter sur cette vision ?',
          'Le consommateur et le producteur')

# ======================================== 1. consommateur
C.zone()
C.branche(
    'La théorie du consommateur',
    partie(
        'Il n’y a plus de classes sociales en microéconomie : le consommateur se définit '
        'par ses préférences et par les ressources dont il dispose. Cette partie construit '
        'pas à pas son programme : maximiser une utilité sous contrainte de budget.',
        ['L’utilité et les courbes d’indifférence posent la représentation des '
         'préférences.',
         'Les quatre hypothèses précisent ce qu’il faut supposer pour que cette '
         'représentation fonctionne.',
         'Le taux marginal de substitution mesure l’arbitrage, et l’utilité marginale '
         'décroissante l’explique.',
         'L’équilibre du consommateur conclut, avec les effets de substitution et de '
         'revenu qu’une variation de prix déclenche.']),
    'La theorie du consommateur',
    schemas=['s1'],
    sous=(
        C.sous('Utilité et courbes d’indifférence',
               notion('L’utilité est le résultat de la combinaison de deux biens X et Y : '
                      'le consommateur cherche à maximiser la satisfaction liée à sa '
                      'consommation, et arbitre pour savoir quelle combinaison consommer. '
                      'Une courbe d’indifférence regroupe toutes les combinaisons qui '
                      'procurent le même niveau de satisfaction — on dit indifférence parce '
                      'que le consommateur est indifférent entre les paniers situés sur une '
                      'même courbe.',
                      dist=('Courbe d’indifférence et courbe d’utilité',
                            'La courbe d’indifférence a deux biens en axes : elle est '
                            'bidimensionnelle, montre l’arbitrage entre X et Y, et c’est '
                            'sur elle que le TMS est défini. La courbe d’utilité a en '
                            'abscisse la quantité d’un seul bien et en ordonnée l’utilité : '
                            'elle est unidimensionnelle. Les confondre revient à prendre un '
                            'arbitrage pour une satisfaction.'),
                      ex='Sur une même courbe, si l’on diminue X il faut augmenter Y — ou '
                         'l’inverse — pour rester au même niveau d’utilité. L’ensemble de '
                         'toutes les courbes d’indifférence constitue la carte du '
                         'consommateur.',
                      note='Le consommateur arbitre entre deux biens, et les économistes '
                           'appliquent ce schéma à tous les cas : le cours souligne lui-même '
                           'qu’il s’agit d’une vision simplifiée.'),
               'Courbe d indifference'),
        C.sous('Les quatre hypothèses sur les préférences',
               notion('Quatre hypothèses sont nécessaires. La complétude : tout individu '
                      'peut se prononcer sur n’importe quelle combinaison de biens, '
                      'présents et futurs, ce qui donne une dimension intertemporelle. La '
                      'transitivité : les choix sont logiquement cohérents, donc les courbes '
                      'ne peuvent pas se croiser. La non-satiété : on préfère toujours plus '
                      'de biens à moins. La continuité : les biens sont divisibles.',
                      dist=('Hypothèse descriptive et hypothèse instrumentale',
                            'Le cours est explicite sur la continuité : elle est faite pour '
                            'résoudre des problèmes mathématiques, non pour décrire '
                            'parfaitement les comportements réels. Sans elle, les courbes '
                            'seraient discontinues, en marches d’escalier, et l’on ne '
                            'pourrait plus dériver ni optimiser.'),
                      ex='La transitivité signifie que si un consommateur préfère D à C et '
                         'C à B, alors il préfère D à B. Mais d’après les vérifications '
                         'empiriques, les gens ne sont pas transitifs : leurs préférences '
                         'varient.',
                      note='Steve Keen, dans L’imposture économique (2014), est très '
                           'critique à l’égard de l’approche microéconomique et de ces '
                           'hypothèses. Le problème de la divisibilité est réel : tous les '
                           'biens ne sont pas divisibles, les médicaments par exemple.'),
               '4 hypotheses pour le consommateur'),
        C.sous('Le taux marginal de substitution',
               notion('Le consommateur ne peut pas tout avoir : s’il consomme plus de X, il '
                      'doit renoncer à une partie de Y. Cet arbitrage est au cœur de la '
                      'microéconomie, et le taux marginal de substitution le mesure : c’est '
                      'le nombre d’unités de Y auxquelles il faut renoncer pour obtenir une '
                      'unité supplémentaire de X, à satisfaction constante. C’est la pente '
                      'en un point de la courbe d’indifférence.',
                      dist=('TMS et rapport des prix',
                            'Le TMS exprime une préférence : ce que le consommateur est '
                            'prêt à céder. Le rapport des prix exprime une contrainte : ce '
                            'que le marché exige. À l’équilibre, les deux sont égaux — '
                            'c’est la condition de maximisation de l’utilité sous '
                            'contrainte de budget.'),
                      ex='Le TMS est négatif, parce que les courbes d’indifférence sont '
                         'décroissantes et convexes : consommer plus de X implique de '
                         'consommer moins de Y. Le signe négatif traduit le renoncement.',
                      note='On raisonne sur des variations infinitésimales lorsque les '
                           'biens sont parfaitement divisibles, d’où l’usage de la '
                           'différentielle plutôt que de la variation finie.'),
               'Le renoncement entre deux biens le Taux Marginal de Substitution'),
        C.sous('L’utilité marginale et la loi de Gossen',
               notion('L’utilité marginale mesure l’utilité supplémentaire apportée par la '
                      'consommation d’une unité supplémentaire d’un bien. Sa propriété '
                      'fondamentale est d’être décroissante : chaque unité supplémentaire '
                      'apporte moins de satisfaction que la précédente. C’est la loi de '
                      'Gossen.',
                      dist=('Utilité totale et utilité marginale',
                            'L’utilité totale augmente toujours tant que l’on consomme '
                            'davantage ; l’utilité marginale diminue. L’utilité marginale '
                            'est la pente de la courbe d’utilité totale, et comme cette '
                            'pente diminue, la courbe d’utilité totale est croissante mais '
                            'concave.'),
                      ex='L’exemple du cours est celui de l’eau : le premier verre procure '
                         'une forte satisfaction, le cinquième presque aucune. L’utilité '
                         'totale a pourtant continué d’augmenter.'),
               'L utilite marginale loi de Gossen'),
        C.sous('Effet de substitution et effet de revenu',
               meca('Une variation de prix produit deux effets simultanés, qu’il faut '
                    'séparer pour comprendre la réaction du consommateur. Le cours raisonne '
                    'en termes réels, comme les néoclassiques.',
                    [('Le prix du bien X baisse, celui de Y reste inchangé.',
                      'Point de départ : un seul prix relatif a changé.'),
                     ('Le consommateur substitue X à Y : il consomme plus de X et moins '
                      'de Y.',
                      'Parce que X est devenu relativement moins cher : c’est l’effet de '
                      'substitution, qui modifie la répartition entre les deux biens.'),
                     ('Mais son revenu réel a augmenté.',
                      'Parce qu’avec le même revenu nominal il peut acheter davantage : '
                      'son pouvoir d’achat s’est accru.'),
                     ('Il consomme donc davantage des deux biens.',
                      'C’est l’effet de revenu : il ne joue pas entre les biens mais sur '
                      'le niveau global de consommation.')],
                    'La variation d’un prix provoque donc toujours ces deux effets à la '
                    'fois, et la réaction observée est leur somme. À l’équilibre, le TMS '
                    'est égal au rapport des prix des deux biens consommés : c’est la '
                    'condition de maximisation de l’utilité sous contrainte de budget.',
                    hyp=['Si le bien est inférieur, l’effet de revenu joue en sens inverse '
                         'de l’effet de substitution : la demande peut baisser quand le '
                         'revenu monte.',
                         'Si l’effet de revenu l’emporte sur l’effet de substitution, on '
                         'obtient un bien de Giffen : la demande augmente quand le prix '
                         'augmente.'],
                    pts=['Effet de substitution : la répartition entre X et Y change.',
                         'Effet de revenu : le niveau global de consommation change.',
                         'À l’équilibre : TMS égal au rapport des prix.']),
               'Effet de substitution',
               schemas=['s1']),
    ))

# ======================================== 2. élasticités
C.zone('B L elasticite de la demande')
C.branche(
    'Les élasticités et la typologie des biens',
    partie(
        'L’élasticité mesure la sensibilité de la demande à une variation. Elle sert à '
        'deux choses : décider d’une politique de prix, et classer les biens. « Dire le nom '
        'du bien, c’est déjà dire comment sa demande réagit. »',
        ['L’élasticité-prix vient d’abord : elle décide de la stratégie du producteur.',
         'L’élasticité-revenu permet ensuite de distinguer biens inférieurs, normaux et '
         'supérieurs, et de retrouver la loi d’Engel.',
         'L’élasticité croisée conclut en disant si deux biens sont complémentaires ou '
         'substituables.']),
    'B L elasticite de la demande',
    schemas=['s2'],
    sous=(
        C.sous('L’élasticité-prix de la demande',
               notion('L’élasticité-prix mesure la variation de la demande d’un bien '
                      'lorsque son prix varie. Un bien est élastique quand la demande '
                      'réagit fortement au prix, inélastique quand elle réagit peu. '
                      'L’élasticité dépend de plusieurs facteurs, le principal étant '
                      'l’existence de substituts.',
                      dist=('Point de vue du producteur et du consommateur',
                            'Pour le producteur, l’enjeu est le chiffre d’affaires : si le '
                            'bien est inélastique, une hausse de prix augmente la recette ; '
                            's’il est élastique, elle la réduit. Pour le consommateur, '
                            'l’enjeu est la contrainte : un bien inélastique est un bien '
                            'auquel il ne peut pas renoncer.'),
                      ex='La règle fondamentale donnée par le cours tient aux substituts : '
                         's’il n’y a pas de substitut, la demande est rigide ; s’il existe '
                         'des substituts proches, elle est élastique. L’exemple du pétrole '
                         'est développé : les consommateurs et les entreprises ne peuvent '
                         'pas s’adapter immédiatement, donc la demande est peu élastique à '
                         'court terme.',
                      note='L’élasticité dépend aussi du périmètre retenu : le skyr d’une '
                           'marque a de nombreux substituts, les yaourts en général moins, '
                           'et les produits laitiers encore moins. Plus la catégorie est '
                           'large, plus la demande est rigide.'),
               'B L elasticite de la demande'),
        C.sous('L’élasticité-revenu et la typologie des biens',
               notion('L’élasticité-revenu mesure la variation de la demande d’un bien '
                      'lorsque le revenu varie. Elle permet de distinguer les biens '
                      'inférieurs, dont la demande baisse quand le revenu augmente — '
                      'élasticité négative — et les biens normaux puis supérieurs, dont la '
                      'demande augmente, fortement pour les seconds.',
                      dist=('Bien de Giffen et bien de Veblen',
                            'Le cours met explicitement en garde contre cette confusion. '
                            'Le bien de Giffen est un bien inférieur dans un contexte de '
                            'pauvreté extrême : on en consomme plus par contrainte. Le '
                            'bien de Veblen est un bien supérieur, de luxe, dans un '
                            'contexte de richesse : on en consomme plus par affichage '
                            'social. Les deux ont une réaction paradoxale au prix, pour des '
                            'raisons opposées.'),
                      ex='L’élasticité-revenu permet de retrouver la loi d’Engel : quand le '
                         'revenu augmente, la structure de la consommation change. C’est '
                         'exactement une question d’élasticité-revenu, même si elle n’avait '
                         'pas été nommée ainsi à l’époque.',
                      note='Parmi les biens inférieurs on trouve les biens de Giffen ; '
                           'parmi les biens supérieurs, souvent les biens de Veblen.'),
               'Les elasticites servent a faire une typologie des biens',
               schemas=['s2']),
        C.sous('L’élasticité croisée',
               notion('L’élasticité-prix croisée mesure l’effet d’une variation du prix du '
                      'bien Y sur la demande du bien X. Elle permet de savoir si les biens '
                      'sont complémentaires, substituables, ou indépendants dans le cas '
                      'neutre.',
                      dist=('Élasticité croisée négative et positive',
                            'Négative, elle signale des biens complémentaires : le prix de '
                            'l’un monte, la demande de l’autre baisse, parce qu’on les '
                            'consomme ensemble. Positive, elle signale des biens '
                            'substituables : le prix de l’un monte, la demande de l’autre '
                            'augmente, parce qu’on le remplace.'),
                      ex='Si le prix des céréales augmente, la consommation de lait change, '
                         'parce que les deux sont consommés ensemble : l’élasticité croisée '
                         'est négative et les biens sont complémentaires.'),
               'elasticite prix croisee', depuis=214),
    ))

# ======================================== 3. producteur
C.zone('La theorie du Producteur')
C.branche(
    'La théorie du producteur',
    partie(
        'Le producteur résout un problème de même forme que le consommateur, avec un '
        'vocabulaire différent : il combine deux facteurs pour obtenir un niveau de '
        'production au moindre coût. Cette partie suit la fonction de production, les '
        'productivités, les rendements, puis le programme du producteur.',
        ['La fonction de production pose le cadre : Q = f(K, L), avec le capital fixe à '
         'court terme.',
         'La productivité et sa loi de décroissance en découlent.',
         'Les rendements factoriels et les rendements d’échelle distinguent les deux '
         'horizons temporels.',
         'Le programme du producteur conclut avec les isoquantes, les isocoûts et le TMST, '
         'symétriques des outils du consommateur.']),
    'La theorie du Producteur',
    schemas=['s3'],
    sous=(
        C.sous('La fonction de production',
               notion('Produire, en microéconomie, c’est créer un output en combinant des '
                      'inputs : le travail L et le capital K. La fonction de production '
                      'relie la quantité produite à la combinaison des facteurs : '
                      'Q = f(K, L). L’hypothèse centrale est qu’à court terme un seul '
                      'facteur est variable, en général le travail, le capital étant fixe.',
                      dist=('Court terme et long terme',
                            'Pour les néoclassiques, le temps n’est pas chronologique mais '
                            'logique : le court terme est la situation où au moins un '
                            'facteur est fixe, le long terme celle où tous sont variables. '
                            'Ce n’est donc pas une durée en années, et cela dépend du '
                            'secteur, de la technologie et de l’organisation de la '
                            'production.'),
                      ex='L’hypothèse est réaliste : face à plus de commandes, une '
                         'entreprise augmente les heures de travail et embauche '
                         'éventuellement, mais n’achète pas immédiatement de nouvelles '
                         'machines. Le travail est flexible, le capital prend du temps à '
                         'être modifié.'),
               'La fonction de production'),
        C.sous('Productivité moyenne et productivité marginale',
               notion('La productivité mesure l’efficacité des facteurs. La productivité '
                      'moyenne du travail est la production par unité de travail : combien '
                      'produit un travailleur en moyenne. La productivité marginale est la '
                      'variation de la production quand on ajoute une unité de travail : ce '
                      'que rapporte le dernier travailleur embauché.',
                      dist=('Moyenne et marginale',
                            'La moyenne décrit l’état général de l’efficacité, la marginale '
                            'la conséquence d’une décision. C’est la marginale qui guide '
                            'l’embauche, et la relation entre les deux est précise : la '
                            'productivité marginale coupe la productivité moyenne en son '
                            'maximum.'),
                      ex='La loi de la productivité marginale décroissante énonce que, le '
                         'capital étant fixe, l’augmentation du travail entraîne à terme '
                         'une baisse de la productivité marginale : au début ajouter du '
                         'travail augmente fortement la production, puis chaque travailleur '
                         'supplémentaire apporte de moins en moins.',
                      note='Le lien avec les coûts est inverse et systématique : le coût '
                           'marginal varie en sens inverse de la productivité marginale, et '
                           'le coût moyen en sens inverse de la productivité moyenne.'),
               'Loi de la productivite marginale decroissante'),
        C.sous('Rendements factoriels et rendements d’échelle',
               notion('On parle de rendements factoriels lorsqu’un seul facteur varie, les '
                      'autres étant fixes : on raisonne à court terme, et l’on mesure la '
                      'productivité marginale d’un facteur. On parle de rendements '
                      'd’échelle lorsque tous les facteurs varient dans les mêmes '
                      'proportions : on raisonne à long terme, et l’on regarde ce qui se '
                      'passe quand l’entreprise change d’échelle.',
                      dist=('Rendement factoriel et rendement d’échelle',
                            'Le premier répond à « que se passe-t-il si j’ajoute un '
                            'travailleur ? », le second à « que se passe-t-il si je double '
                            'tout ? ». Le second suppose une intensité capitalistique '
                            'constante : le rapport K/L ne change pas.'),
                      ex='Trois cas sont possibles. Rendements constants : + 10 % de K et '
                         'de L donnent + 10 % de Q. Croissants : + 10 % donnent + 15 %, '
                         'souvent par économies d’échelle, meilleure organisation et '
                         'spécialisation du travail — le lien avec Smith est explicite. '
                         'Décroissants : + 10 % ne donnent que + 5 %, du fait d’une '
                         'mauvaise coordination, d’une gestion plus complexe ou d’une '
                         'taille excessive.',
                      note='L’intensité capitalistique, rapport du capital au travail, '
                           'mesure la quantité de capital utilisée par unité de travail : '
                           'elle est importante pour la croissance et pour les comparaisons '
                           'entre pays ou secteurs.'),
               'Les rendements d echelle long terme',
               schemas=['s3']),
        C.sous('Le programme du producteur : isoquantes et isocoûts',
               notion('Le producteur se demande quelle combinaison de travail et de capital '
                      'choisir. Contrairement au consommateur, il ne maximise pas une '
                      'utilité : il cherche à produire un certain niveau de production au '
                      'moindre coût, compte tenu de son budget. L’isoquante est '
                      'l’équivalent de la courbe d’indifférence : l’ensemble des '
                      'combinaisons de facteurs donnant le même niveau de production.',
                      dist=('Isoquante et isocoût',
                            'L’isoquante représente ce qui est techniquement équivalent — '
                            'même production — et la droite d’isocoût ce qui est '
                            'financièrement équivalent — même dépense. L’optimum se trouve '
                            'au point où l’isocoût touche l’isoquante visée.'),
                      ex='Le taux marginal de substitution technique est égal au rapport '
                         'des productivités marginales des facteurs : le producteur compare '
                         'ce que rapporte une unité supplémentaire de travail à ce que '
                         'rapporte une unité supplémentaire de capital.',
                      note='L’application donnée par le cours est directe : une hausse des '
                           'cotisations sociales augmente le prix du travail, donc produit '
                           'un effet de substitution du travail par le capital ; et comme '
                           'le budget réel diminue, l’entreprise réduit aussi ses deux '
                           'facteurs.'),
               'Le programme du producteur'),
    ))

# ======================================== 4. coûts
C.zone('LES COUTS DE PRODUCTION')
C.branche(
    'Les coûts et la rentabilité',
    partie(
        'Les coûts font le lien entre la production et la décision : ils déterminent ce '
        'qu’il est rentable de produire. Cette partie distingue les types de coûts, passe '
        'au coût unitaire, puis au coût de la dernière unité, et aboutit au seuil de '
        'rentabilité.',
        ['Les coûts fixes et variables donnent la décomposition de départ.',
         'Les coûts moyens répondent à la question du coût unitaire.',
         'Le coût marginal répond à celle de l’unité supplémentaire, et c’est lui qui '
         'commande la décision.',
         'La rentabilité et le seuil de rentabilité concluent, en distinguant le court et '
         'le long terme.']),
    'LES COUTS DE PRODUCTION',
    schemas=['s4'],
    sous=(
        C.sous('Coûts fixes, coûts variables, coût total',
               notion('Les coûts fixes ne dépendent pas du niveau de production : ils '
                      'existent même si la production est nulle — loyers, machines déjà '
                      'achetées, assurances, salaires administratifs. Les coûts variables '
                      'dépendent de la quantité produite et augmentent avec elle — matières '
                      'premières, énergie, main-d’œuvre productive. Le coût total est leur '
                      'somme.',
                      dist=('Coût fixe et coût irrécupérable à court terme',
                            'Le coût fixe est précisément ce que l’entreprise supporte '
                            'quoi qu’elle fasse à court terme : c’est pourquoi une '
                            'entreprise peut continuer à produire sans le couvrir, du '
                            'moment qu’elle couvre ses coûts variables.'),
                      ex='Le cours note que les coûts fixes varient par palier : ils ne '
                         'sont fixes que dans un intervalle de production donné, et une '
                         'nouvelle machine fait monter le palier.'),
               'LES COUTS DE PRODUCTION'),
        C.sous('Les coûts moyens',
               notion('Le coût moyen est le coût unitaire de la production : coût total '
                      'divisé par la quantité produite. Le coût fixe moyen est strictement '
                      'décroissant, puisque le coût fixe est constant et la quantité '
                      'augmente. Le coût variable moyen a une forme de U : il diminue '
                      'd’abord grâce à une meilleure organisation, puis augmente du fait '
                      'des rendements décroissants.',
                      dist=('Coût moyen et coût variable moyen',
                            'Le coût moyen inclut les coûts fixes, le coût variable moyen '
                            'non. L’écart entre les deux est le coût fixe moyen, qui '
                            'diminue avec la production : c’est pourquoi les deux courbes '
                            'se rapprochent quand la quantité augmente.'),
                      ex='Le coût moyen décroissant est l’expression des économies '
                         'd’échelle : plus je produis, plus je réduis mes coûts. À '
                         'l’inverse, être en déséconomie d’échelle signifie que les coûts '
                         'augmentent plus vite que la production.'),
               'Les couts moyens'),
        C.sous('Le coût marginal',
               notion('Le coût marginal est le coût de la dernière unité produite : il '
                      'répond à la question « combien me coûte une unité supplémentaire de '
                      'production ? ». Il a une forme de U, et coupe le coût moyen en son '
                      'minimum ainsi que le coût variable moyen en son minimum.',
                      dist=('Coût moyen et coût marginal',
                            'Le coût moyen donne une vision globale, rétrospective ; le '
                            'coût marginal éclaire une décision, prospective. C’est le '
                            'second qui commande la décision de produire une unité de '
                            'plus, et c’est pourquoi la courbe d’offre du producteur se '
                            'déduit du coût marginal.'),
                      ex='Les intersections ne sont pas des coïncidences graphiques : tant '
                         'que le coût marginal est inférieur au coût moyen, il tire la '
                         'moyenne vers le bas ; dès qu’il la dépasse, il la tire vers le '
                         'haut. Le croisement se fait donc nécessairement au minimum.'),
               'Le cout marginal',
               schemas=['s4']),
        C.sous('Rentabilité et seuil de rentabilité',
               notion('Une entreprise est rentable lorsque le prix est supérieur ou égal au '
                      'coût moyen ; l’égalité définit le seuil de rentabilité. À court '
                      'terme cependant, elle peut continuer tant que le prix couvre le coût '
                      'variable moyen : même si elle ne couvre pas ses coûts fixes, elle '
                      'couvre au moins ses coûts variables.',
                      dist=('Rentabilité de long terme et survie de court terme',
                            'À long terme, il faut couvrir le coût moyen, donc l’ensemble '
                            'des coûts. À court terme, il suffit de couvrir le coût '
                            'variable moyen : les coûts fixes étant engagés, mieux vaut '
                            'produire à perte partielle que ne pas produire. C’est '
                            'pourquoi une entreprise en début d’activité peut se contenter '
                            'de couvrir ses coûts variables.'),
                      ex='Sur le long terme, la courbe de longue période est celle qui '
                         'enveloppe les courbes de courte période : à court terme on choisit '
                         'le minimum d’une courbe donnée, à long terme on choisit la courbe '
                         'qui permet de minimiser le coût.',
                      note='Dans la logique néoclassique, le producteur ne fixe pas les '
                           'prix : c’est le marché qui les fixe, du fait des hypothèses de '
                           'la concurrence pure et parfaite. Le producteur est price '
                           'taker.'),
               'Rentabilite et seuil de rentabilite'),
    ))

# ======================================== 5. équilibre général
C.zone('Equilibre partiel raisonner sur un marche')
C.branche(
    'De l’équilibre partiel à l’équilibre général',
    partie(
        'La microéconomie commence par isoler un marché, puis doit affronter leur '
        'interdépendance. Cette partie suit la montée en généralité — Marshall, Say, '
        'Walras, Arrow-Debreu — et la série de critiques qui en fragilise chaque étape.',
        ['L’équilibre partiel et sa critique viennent d’abord : l’hypothèse ceteris '
         'paribus ne tient pas.',
         'La loi de Say puis Walras construisent l’équilibre général.',
         'Arrow et Debreu en posent les conditions d’existence, qui se révèlent très '
         'restrictives.',
         'Sonnenschein, Mantel et Debreu concluent sur la stabilité, et Pareto sur ce que '
         'l’optimalité signifie exactement.']),
    'Equilibre partiel raisonner sur un marche',
    schemas=['s5', 's6'],
    sous=(
        C.sous('L’équilibre partiel et sa critique',
               notion('L’approche de Marshall raisonne ceteris paribus, toutes choses '
                      'égales par ailleurs : l’équilibre partiel consiste à raisonner sur '
                      'un marché indépendamment de ce qui se passe sur les autres. La '
                      'grande critique est que cette hypothèse ne tient pas, et les effets '
                      'de substitution et de revenu suffisent à le montrer.',
                      dist=('Un outil et une description de la réalité',
                            'Le cours tranche : l’analyse d’un marché isolé est un outil, '
                            'pas la réalité complète. Dès qu’on relâche l’hypothèse '
                            'ceteris paribus, on entre dans une vision plus globale — '
                            'interdépendances, rétroactions, et incertitude sur des '
                            'relations qu’on croyait simples.'),
                      ex='La boucle est la suivante : un choc sur un marché modifie les '
                         'coûts, les revenus et les demandes des autres biens, puis revient '
                         'affecter la demande du bien initial. Steve Keen, reprenant Hugo '
                         'Sonnenschein (1972-1974), critique sur cette base la forme même '
                         'des courbes : on ne sait pas réellement comment elles sont, et '
                         'l’on continue pourtant d’utiliser une courbe décroissante.'),
               'Equilibre partiel raisonner sur un marche'),
        C.sous('La loi de Say et l’équilibre général de Walras',
               auteur('Jean-Baptiste Say énonce que l’offre crée sa propre demande : '
                      'produire distribue nécessairement des revenus — salaires, profits, '
                      'rentes — et ces revenus servent à acheter les biens produits. Il n’y '
                      'a donc pas de manque de débouchés global. Walras transforme cette '
                      'intuition en système mathématique.',
                      'Walras avance deux propositions. À l’échelle de l’économie entière, '
                      'la valeur de l’offre globale est égale à celle de la demande '
                      'globale : les producteurs vendent, utilisent cet argent pour payer '
                      'travail et capital, et les ménages achètent avec ces revenus — '
                      'comptablement, il n’y a pas de fuite possible hors du système. Et '
                      'chaque marché a son équilibre propre, avec une courbe d’offre, une '
                      'courbe de demande, donc un prix et une quantité d’équilibre. D’où '
                      'l’analogie : une économie est un système d’équations, avec autant '
                      'd’équations que d’inconnues — tous les prix, toutes les quantités — '
                      'donc une solution existe. C’est l’équilibre général walrasien, très '
                      'optimiste : l’économie est fondamentalement stable et autorégulée.',
                      'Le point faible est précis, et le cours le nomme : pour qu’il y ait '
                      'équilibre, il faut que les courbes se croisent, et Walras suppose '
                      'implicitement que l’offre et la demande se rencontrent toujours. '
                      'Rien ne le garantit : on peut avoir une offre toujours au-dessus de '
                      'la demande, donc aucun prix d’équilibre.',
                      pts=['Say : l’offre crée sa propre demande, les crises sont '
                           'sectorielles.',
                           'Walras : autant d’équations que d’inconnues.',
                           'Faiblesse : rien ne garantit que les courbes se croisent.'],
                      note='Dans le contexte historique de Say — économie agricole, besoins '
                           'vitaux, peu de biens inutiles — l’argument paraît logique : on '
                           'ne fabrique pas ce que personne ne veut acheter.'),
               'La loi de Say l offre cree sa propre demande'),
        C.sous('Les sept conditions d’Arrow-Debreu',
               auteur('Arrow et Debreu posent la question que Walras avait laissée '
                      'ouverte : sous quelles conditions les courbes d’offre et de demande '
                      'se croisent-elles forcément sur tous les marchés en même temps ? '
                      'Avoir autant d’équations que d’inconnues ne suffit pas — deux droites '
                      'peuvent ne jamais se croiser.',
                      'Ils utilisent un théorème mathématique : un système admet une '
                      'solution si les fonctions sont continues et bornées, ce qui signifie '
                      'économiquement qu’il n’y a pas de comportements extrêmes, pas de '
                      'coûts ou de demandes infinies, pas de marchés qui disparaissent. '
                      'Sept conditions en découlent. La rationalité : les individus '
                      'maximisent leur utilité, les entreprises leur profit. La concurrence '
                      'pure et parfaite, qui garantit que les prix sont donnés et acceptés '
                      'par tous. Les marchés complets : il existe un marché pour chaque '
                      'bien présent et futur, chaque service, chaque facteur. La dotation de '
                      'survie : chaque agent possède un minimum de ressources au départ, '
                      'sans quoi aucun échange n’est possible. La convexité des courbes '
                      'd’indifférence, qui garantit qu’aucun marché ne s’effondre. Les '
                      'rendements d’échelle décroissants, qui garantissent une courbe '
                      'd’offre croissante, donc une intersection. L’absence de coûts fixes, '
                      'cruciale pour la continuité des fonctions.',
                      'Le théorème ne dit pas que l’économie réelle est en équilibre '
                      'général : il dit que si toutes ces conditions très strictes sont '
                      'réunies, alors un équilibre existe. Son intérêt est là — il montre '
                      'que l’équilibre général est une construction théorique fragile.',
                      pts=['Sept conditions, dont marchés complets et dotation de survie.',
                           'La dotation de survie suppose une intervention extérieure au '
                           'marché : État, charité, institutions.',
                           'L’absence de coûts fixes est irréaliste : industrie, numérique, '
                           'infrastructures.'],
                      note='La dotation de survie est une contradiction interne relevée par '
                           'le cours : elle suppose État, Église ou institutions, ce qui '
                           'contredit l’idée que le marché se suffit à lui-même. Deux '
                           'démarches en découlent : la positive, qui cherche à comprendre '
                           'pourquoi les conditions ne sont pas remplies et pourquoi '
                           'l’économie ne sombre pas pour autant ; la normative, qui tient '
                           'l’équilibre général pour un idéal à atteindre.'),
               'Les 7 conditions d Arrow Debreu',
               schemas=['s5']),
        C.sous('Sonnenschein, Mantel, Debreu : l’instabilité',
               auteur('La question change de nature : il ne s’agit plus de savoir si '
                      'l’équilibre existe, mais si le système y converge et s’il y est '
                      'stable. Debreu, Sonnenschein et Mantel montrent mathématiquement que '
                      'même si un équilibre existe, rien ne garantit que le système y '
                      'arrive, ni qu’il y reste, ni qu’il y retourne après un choc.',
                      'La vision standard supposait qu’en cas de déséquilibre les prix '
                      's’ajustent et que le marché revient automatiquement à l’équilibre : '
                      'c’est l’idée de stabilité. Ce que les trois auteurs prouvent, c’est '
                      'qu’une fonction de demande globale peut avoir n’importe quelle '
                      'forme — être croissante, être chaotique, ne pas réagir normalement '
                      'aux prix. Même si chaque agent est rationnel et chaque marché bien '
                      'modélisé, l’ensemble du système peut devenir imprévisible. '
                      'Autrement dit, la microéconomie « propre » ne garantit plus une '
                      'macroéconomie « propre ».',
                      'La superposition des deux critiques est la formulation la plus forte '
                      'à retenir : Arrow-Debreu montrent que l’équilibre existe sous des '
                      'hypothèses irréalistes ; Sonnenschein-Mantel-Debreu montrent que '
                      'même s’il existe, il n’y a aucune raison qu’on y arrive ni qu’on y '
                      'reste. On obtient un équilibre théoriquement possible, pratiquement '
                      'inaccessible et mathématiquement instable.',
                      pts=['Le choc des années 1970 : pas de convergence garantie.',
                           'Une fonction de demande globale peut avoir n’importe quelle '
                           'forme.',
                           'Ce qui est détruit, c’est l’idée que le marché se régule tout '
                           'seul.']),
               'Le choc des annees 1970 pas de convergence garantie',
               schemas=['s6']),
        C.sous('Walras, Pareto et l’optimum',
               notion('Pareto formalise l’idée que l’équilibre général est optimal : une '
                      'situation est Pareto-optimale si l’on ne peut pas améliorer la '
                      'situation de quelqu’un sans détériorer celle d’un autre. Tout le '
                      'monde est donc au mieux compte tenu des autres.',
                      dist=('Efficacité et justice',
                            'C’est un critère d’efficacité, pas de justice : il ne dit rien '
                            'sur l’égalité ni sur la morale. Il dit seulement qu’on ne peut '
                            'plus améliorer sans coût. Une situation très inégalitaire peut '
                            'donc être Pareto-optimale.'),
                      ex='C’est pourquoi l’optimum de Pareto ne clôt aucun débat normatif : '
                         'il existe une infinité de situations Pareto-optimales, et choisir '
                         'entre elles suppose un critère de justice que le modèle ne '
                         'fournit pas.'),
               'Walras Pareto et l optimum'),
    ))

# ======================================== 6. regard critique
C.zone('Les agents economiques quelle rationalite')
C.branche(
    'Regard critique : quelle rationalité ?',
    partie(
        'La dernière partie éprouve l’hypothèse centrale du chapitre. Quatre lignes '
        'd’attaque se succèdent : les limites cognitives, l’information cachée, les biais '
        'systématiques, et les situations stratégiques.',
        ['Simon vient d’abord : la rationalité est limitée, les agents ne maximisent pas '
         'mais se satisfont.',
         'Akerlof ajoute l’asymétrie d’information, qui peut détruire un marché.',
         'Kahneman et Thaler montrent que les biais sont systématiques et les préférences '
         'manipulables.',
         'La théorie des jeux conclut : la rationalité individuelle ne conduit pas à la '
         'rationalité collective.']),
    'Les agents economiques quelle rationalite',
    schemas=['s7'],
    sous=(
        C.sous('Simon : la rationalité limitée',
               auteur('Herbert Simon — économiste, sociologue, psychologue et informaticien, '
                      'lauréat du prix Turing — attaque la rationalité du modèle '
                      'néoclassique. Dans le modèle standard, l’individu a une information '
                      'parfaite, connaît tous les prix et toutes les conséquences de ses '
                      'choix, sait exactement ce qu’il préfère, et maximise toujours : '
                      'c’est la rationalité parfaite, ou substantielle.',
                      'Simon oppose trois arguments. L’information est limitée : dans la '
                      'vraie vie on ne connaît pas toutes les options, et l’on ne peut pas '
                      'comparer tous les choix — l’exemple de Parcoursup est éloquent, '
                      'personne ne compare des milliers de formations, on regarde celles de '
                      'sa région et de son niveau. Les capacités de calcul sont limitées : '
                      'même avec toute l’information, le cerveau ne peut pas traiter une '
                      'infinité de données. Et les préférences ne sont pas toujours '
                      'claires : on hésite, on change d’avis, on se décide par '
                      'approximation, par habitude, par imitation.',
                      'La conclusion est la rationalité limitée, bounded rationality : les '
                      'individus sont rationnels, mais dans les limites de leur information, '
                      'de leur temps, de leurs capacités de calcul et de leur '
                      'compréhension. Ils ne cherchent donc pas le meilleur choix possible '
                      'mais un choix satisfaisant : ils ne maximisent pas, ils satisfont — '
                      'c’est le satisficing.',
                      pts=['Rationalité substantielle contre rationalité limitée.',
                           'Trois limites : information, calcul, clarté des préférences.',
                           'Satisficing : un choix satisfaisant, non optimal.']),
               'la rationalite limitee bounded rationality'),
        C.sous('Akerlof : l’asymétrie d’information',
               auteur('George Akerlof montre, avec le marché des voitures d’occasion, que '
                      'l’asymétrie d’information peut détruire un marché. La théorie de la '
                      'concurrence parfaite repose sur l’hypothèse de transparence : or '
                      'certains agents disposent d’informations que les autres n’ont pas.',
                      'Le mécanisme est cumulatif. L’acheteur, ne pouvant distinguer les '
                      'bonnes des mauvaises voitures, propose un prix moyen. Ce prix est '
                      'trop bas pour les bonnes voitures, dont les vendeurs quittent donc '
                      'le marché. Il ne reste que des mauvaises voitures, la qualité moyenne '
                      'baisse, la confiance disparaît, et le marché peut s’effondrer. Le '
                      'cours en donne d’autres exemples : l’achat d’un appartement, où l’on '
                      'ignore les nuisances et les défauts réels ; le marché du travail, où '
                      'l’asymétrie est bilatérale, l’employeur ignorant la motivation et le '
                      'salarié ignorant l’ambiance et la charge réelle.',
                      'Simon et Akerlof sont complémentaires : Simon identifie une limite '
                      'cognitive, Akerlof une asymétrie stratégique. D’où la formule la '
                      'plus forte du passage : la transparence de l’information est une '
                      'hypothèse théorique, l’asymétrie d’information est une réalité '
                      'économique.',
                      pts=['Le marché des voitures d’occasion : la qualité moyenne '
                           'baisse.',
                           'Simon : limite cognitive ; Akerlof : asymétrie stratégique.',
                           'Transparence n’est pas compréhension.'],
                      note='Le cours ajoute un point décisif : même quand l’information est '
                           'disponible, légale, écrite et accessible, on ne la lit pas '
                           'forcément. L’exemple des CDO est parfait — les informations '
                           'existaient, parfois sur cent ou deux cents pages, mais personne '
                           'ne les lisait, parce que c’était trop long, trop technique, '
                           'trop coûteux en temps. Le problème n’est pas seulement qu’on ne '
                           'nous donne pas l’information, c’est qu’on ne la traite pas.'),
               'asymetries d information'),
        C.sous('Kahneman : système 1, système 2 et biais cognitifs',
               auteur('Daniel Kahneman, dans Système 1 / Système 2 : les deux vitesses de '
                      'la pensée (2011), montre que le cerveau fonctionne selon deux '
                      'systèmes. Le système 1 est rapide, intuitif, automatique, émotionnel, '
                      'et fait des erreurs. Le système 2 est lent, réfléchi, rationnel, '
                      'calculateur, mais fatigant.',
                      'La thèse est que, la plupart du temps, nous utilisons le système 1 : '
                      'même quand nous pourrions raisonner rationnellement, nous ne le '
                      'faisons pas. La rationalité parfaite n’est donc pas humaine. De là '
                      'naissent les biais cognitifs, erreurs systématiques de jugement qui '
                      'éloignent les individus de la décision rationnelle du modèle '
                      'standard. Le biais de confirmation consiste à ne retenir que les '
                      'informations qui confirment ce que l’on croit déjà : après un '
                      'accident d’avion, on remarque les autres accidents aériens en '
                      'oubliant que la voiture est statistiquement plus dangereuse. Le biais '
                      'd’ancrage (Prelec, 2003) tient à ce qu’un chiffre initial, même '
                      'arbitraire, influence les décisions ultérieures : dans '
                      'l’expérience rapportée, le prix proposé pour une bouteille de vin est '
                      'proche des deux derniers chiffres du numéro de sécurité sociale des '
                      'participants.',
                      'Ces biais montrent que l’individu ne maximise pas toujours son '
                      'intérêt, que ses choix dépendent du contexte, et qu’ils sont '
                      'influencés par la manière dont l’information est présentée. Les prix '
                      'et les décisions ne sont donc pas uniquement rationnels : ils sont '
                      'influencés par des références arbitraires, ce qui contredit la '
                      'théorie standard.',
                      pts=['Système 1 rapide et émotionnel, système 2 lent et '
                           'calculateur.',
                           'Biais de confirmation : on ne retient que ce qui confirme.',
                           'Biais d’ancrage (Prelec, 2003) : un chiffre arbitraire oriente '
                           'le prix.']),
               'Kahneman Systeme 1 Systeme 2'),
        C.sous('Thaler : des préférences manipulables, le nudge',
               notion('Richard Thaler montre que nos préférences ne sont pas fixes : elles '
                      'dépendent de la manière dont un choix est formulé. C’est le principe '
                      'du nudge : influencer les comportements sans interdire ni obliger, '
                      'simplement en modifiant la présentation des options.',
                      dist=('Interdire et orienter',
                            'Une interdiction supprime une option ; un nudge la laisse '
                            'ouverte mais en change la saillance ou le réglage par défaut. '
                            'Ce n’est donc pas la rationalité qui change, c’est la '
                            'formulation qui guide le choix.'),
                      ex='L’exemple du don d’organes est le plus net : selon que le '
                         'consentement est présumé ou doit être déclaré, les taux de don '
                         'changent radicalement, sans que les préférences profondes des '
                         'individus aient varié.',
                      note='Le bilan du cours est explicite : l’homo œconomicus n’existe pas '
                           'dans la réalité, la rationalité est limitée (Simon), et les '
                           'décisions sont influencées par l’émotion, la formulation, les '
                           'habitudes et l’information imparfaite. Cela ne détruit pas la '
                           'théorie économique : cela l’enrichit en la rendant plus '
                           'réaliste.'),
               'Thaler preferences manipulables et Nudge'),
        C.sous('Économie expérimentale et théorie des jeux',
               meca('L’économie expérimentale place des individus réels dans des situations '
                    'contrôlées pour comparer leurs décisions aux prédictions de l’homo '
                    'œconomicus. Elle conduit à la théorie des jeux, et le dilemme du '
                    'prisonnier en fournit la structure décisive.',
                    [('On recrée en laboratoire des situations de marché, de négociation, '
                      'de coopération ou de conflit.',
                      'Parce que la théorie décrit comment les individus devraient se '
                      'comporter s’ils étaient parfaitement rationnels : il faut observer '
                      'comment ils se comportent réellement.'),
                     ('On observe de l’altruisme, une recherche d’équité et une volonté de '
                      'punir l’injustice.',
                      'Parce que les individus ne se comportent pas comme des agents '
                      'strictement égoïstes et calculateurs.'),
                     ('Dans le dilemme du prisonnier, chaque joueur a intérêt '
                      'individuellement à trahir.',
                      'Parce que trahir est la meilleure réponse quel que soit le choix de '
                      'l’autre : c’est le calcul rationnel individuel.'),
                     ('Mais si les deux trahissent, le résultat est pire que s’ils '
                      'coopéraient.',
                      'Parce que la somme des décisions rationnelles produit un résultat '
                      'collectivement inefficace.')],
                    'La conclusion centrale est que la rationalité individuelle ne conduit '
                    'pas nécessairement à la rationalité collective : sans coopération, la '
                    'décision collective est sous-optimale. Cela remet directement en cause '
                    'l’idée néoclassique selon laquelle la somme des comportements '
                    'rationnels individuels conduit automatiquement à une situation '
                    'optimale pour la société.',
                    hyp=['Si les joueurs peuvent se coordonner et se faire confiance, la '
                         'coopération devient possible : c’est pourquoi le problème est un '
                         'problème de coordination, non de rationalité.',
                         'Si le jeu est répété, la réputation entre en ligne de compte et '
                         'la défection devient plus coûteuse.'],
                    pts=['La rationalité individuelle n’implique pas la rationalité '
                         'collective.',
                         'Sans coopération, la décision collective est sous-optimale.',
                         'L’homo œconomicus est une abstraction utile mais insuffisante.'],
                    note='La logique se retrouve dans les oligopoles : la concurrence '
                         'entraîne une guerre des prix et des profits faibles, la collusion '
                         'permet des prix et des profits plus élevés, mais chaque entreprise '
                         'a intérêt à tricher — l’entente est donc instable. Le cours '
                         'ajoute les prophéties autoréalisatrices de Merton : croire qu’une '
                         'banque va faire faillite pousse les déposants à retirer leur '
                         'argent, ce qui provoque la faillite.'),
               'Economie experimentale et theorie des jeux',
               schemas=['s7']),
    ))

# ============================================================== schémas
C.schema('s1', 'Une baisse de prix : deux effets à séparer', 'chaine',
         chaine([
             ('Le prix du bien X baisse, celui de Y est inchangé',
              'Point de départ : un seul prix relatif a changé.'),
             ('X devient relativement moins cher que Y',
              'Le rapport des prix se modifie, donc la condition d’équilibre TMS égal au '
              'rapport des prix est rompue.'),
             ('Effet de substitution : plus de X, moins de Y',
              'Le consommateur remplace le bien devenu cher par le bien devenu bon '
              'marché, à satisfaction constante.'),
             ('Le revenu réel augmente : le même revenu nominal achète plus',
              'La baisse de prix accroît le pouvoir d’achat sans que le revenu nominal '
              'ait bougé.'),
             ('Effet de revenu : plus de X et plus de Y',
              'Cet effet ne joue pas entre les biens mais sur le niveau global de '
              'consommation.'),
             ('La réaction observée est la somme des deux effets',
              'C’est pourquoi un même changement de prix peut produire des réactions '
              'opposées selon la nature du bien.'),
         ]),
         'Les maillons 3 et 5 sont les deux effets, le maillon 6 la raison pour laquelle '
         'il faut les séparer. Si l’effet de revenu joue en sens inverse et l’emporte, on '
         'obtient un bien de Giffen : la demande monte quand le prix monte.',
         'Effet de substitution')

C.schema('s2', 'La typologie des biens par les élasticités', 'compare',
         compare(['Bien inférieur', 'Bien normal', 'Bien supérieur (Veblen)',
                  'Bien de Giffen'],
                 [('Élasticité-revenu',
                   ['Négative : la demande baisse quand le revenu monte',
                    'Positive', 'Fortement positive',
                    'Négative : c’est un cas de bien inférieur']),
                  ('Contexte',
                   ['Revenus modestes', 'Cas général', 'Richesse',
                    'Pauvreté extrême']),
                  ('Logique de la demande',
                   ['On s’en détourne dès qu’on peut', 'Demande ordinaire',
                    'Par affichage social', 'Par contrainte']),
                  ('Réaction au prix',
                   ['Ordinaire', 'Ordinaire',
                    'La demande peut monter avec le prix : le prix fait le prestige',
                    'La demande monte avec le prix : l’effet de revenu domine']),
                  ('À ne pas confondre',
                   ['Un bien inférieur n’est pas un bien de mauvaise qualité',
                    'Normal ne veut pas dire élastique',
                    'Veblen : richesse et affichage',
                    'Giffen : pauvreté et contrainte']),
                  ]),
         'Comparez les deux dernières colonnes : Giffen et Veblen ont la même anomalie — '
         'la demande augmente avec le prix — pour des raisons rigoureusement opposées. '
         'C’est la confusion contre laquelle le cours met explicitement en garde.',
         'Les elasticites servent a faire une typologie des biens')

C.schema('s3', 'Consommateur et producteur : la même logique, deux vocabulaires',
         'compare',
         compare(['Consommateur', 'Producteur'],
                 [('Ce qu’il maximise',
                   ['Son utilité', 'Sa production, au moindre coût']),
                  ('Variables en axes',
                   ['Deux biens X et Y', 'Travail L et capital K']),
                  ('Courbe des équivalences',
                   ['Courbe d’indifférence : même satisfaction',
                    'Isoquante : même niveau de production']),
                  ('Contrainte',
                   ['Droite de budget : revenu et prix',
                    'Droite d’isocoût : budget et prix des facteurs']),
                  ('Taux d’arbitrage',
                   ['TMS : combien de Y pour une unité de X',
                    'TMST : rapport des productivités marginales']),
                  ('Condition d’optimum',
                   ['TMS égal au rapport des prix des biens',
                    'TMST égal au rapport des prix des facteurs']),
                  ('Loi décroissante en jeu',
                   ['Utilité marginale décroissante (Gossen)',
                    'Productivité marginale décroissante']),
                  ]),
         'Lisez le tableau ligne à ligne : c’est exactement le même programme '
         'mathématique avec un vocabulaire différent. Savoir passer d’une colonne à '
         'l’autre dispense d’apprendre deux fois les mêmes raisonnements.',
         'Le programme du producteur')

C.schema('s4', 'Productivités et coûts : des courbes liées', 'chaine',
         chaine([
             ('Le capital est fixe, seul le travail varie',
              'On raisonne à court terme, au sens logique des néoclassiques.'),
             ('La productivité marginale augmente d’abord',
              'Les premiers travailleurs ajoutés se spécialisent et s’organisent.'),
             ('Puis elle diminue : loi de la productivité marginale décroissante',
              'Le capital étant fixe, chaque travailleur supplémentaire dispose de moins '
              'd’équipement.'),
             ('Le coût marginal varie en sens inverse de la productivité marginale',
              'Si la productivité marginale baisse, produire une unité de plus coûte '
              'davantage : le coût marginal monte.'),
             ('Le coût marginal coupe le coût moyen en son minimum',
              'Tant qu’il est en dessous, il tire la moyenne vers le bas ; dès qu’il la '
              'dépasse, il la tire vers le haut.'),
             ('Le seuil de rentabilité est atteint quand le prix égale le coût moyen',
              'Au-dessus, l’entreprise est rentable ; en dessous, elle peut survivre à '
              'court terme si le prix couvre le coût variable moyen.'),
         ]),
         'Les maillons 4 et 5 sont les deux relations à ne jamais confondre : l’une lie '
         'coûts et productivités, l’autre lie les coûts entre eux. Le maillon 6 est la '
         'seule chose que le producteur décide vraiment, puisqu’en concurrence pure et '
         'parfaite il est price taker.',
         'Lien entre productivite et couts')

C.schema('s5', 'La montée en généralité : de Marshall à Arrow-Debreu', 'chaine',
         chaine([
             ('Marshall : équilibre partiel, ceteris paribus',
              'On étudie un marché indépendamment des autres : c’est un outil, pas la '
              'réalité complète.'),
             ('Premier problème : les marchés sont interdépendants',
              'Un choc sur un marché modifie coûts, revenus et demandes ailleurs, puis '
              'revient sur le marché initial.'),
             ('Say : l’offre crée sa propre demande',
              'Produire distribue des revenus qui servent à acheter : pas de manque de '
              'débouchés global.'),
             ('Walras : autant d’équations que d’inconnues, donc une solution',
              'L’économie est un système d’équations : tous les prix, toutes les '
              'quantités.'),
             ('Deuxième problème : rien ne garantit que les courbes se croisent',
              'Walras suppose implicitement que l’offre et la demande se rencontrent '
              'toujours.'),
             ('Arrow-Debreu : sept conditions pour que l’équilibre existe',
              'Rationalité, CPP, marchés complets, dotation de survie, convexité, '
              'rendements décroissants, absence de coûts fixes.'),
             ('Troisième problème : ces conditions sont irréalistes',
              'Marchés futurs quasi inexistants, dotation de survie extérieure au marché, '
              'coûts fixes partout.'),
         ]),
         'Chaque étape résout le problème de la précédente et en crée un nouveau. Le '
         'maillon 7 est la conclusion du cours : le théorème ne démontre pas que '
         'l’économie est en équilibre, il montre à quel point cette idée est fragile.',
         'Les 7 conditions d Arrow Debreu')

C.schema('s6', 'Trois questions sur l’équilibre général, trois réponses', 'compare',
         compare(['Existe-t-il ?', 'Y converge-t-on ?', 'Est-il juste ?'],
                 [('Auteurs',
                   ['Walras, puis Arrow et Debreu',
                    'Debreu, Sonnenschein et Mantel',
                    'Pareto']),
                  ('Réponse',
                   ['Oui, sous sept conditions très strictes',
                    'Rien ne le garantit, ni la convergence ni la stabilité',
                    'Question hors du modèle : c’est un critère d’efficacité']),
                  ('Démonstration',
                   ['Continuité et bornitude des fonctions',
                    'Une demande globale peut avoir n’importe quelle forme',
                    'On ne peut améliorer la situation de l’un sans détériorer celle de '
                    'l’autre']),
                  ('Ce qui est atteint',
                   ['Le modèle tient, mais loin du réel',
                    'L’idée que le marché se régule tout seul',
                    'L’idée que l’optimum économique est un optimum social']),
                  ('Formulation à retenir',
                   ['Un équilibre théoriquement possible',
                    'Pratiquement inaccessible et mathématiquement instable',
                    'Efficace ne veut pas dire équitable']),
                  ]),
         'Les trois colonnes se lisent comme une superposition de critiques, et c’est '
         'ainsi que le cours les présente. La dernière ligne, lue de gauche à droite, '
         'donne le bilan complet de la partie en une phrase.',
         'Le probleme profond')

C.schema('s7', 'Quatre critiques de l’homo œconomicus', 'compare',
         compare(['Simon', 'Akerlof', 'Kahneman et Thaler', 'Théorie des jeux'],
                 [('Hypothèse attaquée',
                   ['La rationalité parfaite', 'La transparence de l’information',
                    'La cohérence des préférences',
                    'L’agrégation des choix rationnels']),
                  ('Mécanisme identifié',
                   ['Information, calcul et préférences limités',
                    'Certains savent ce que d’autres ignorent',
                    'Système 1 dominant et biais systématiques',
                    'L’intérêt individuel conduit à la défection']),
                  ('Conséquence',
                   ['On satisfait au lieu de maximiser',
                    'La qualité moyenne baisse et le marché peut s’effondrer',
                    'Les choix dépendent du contexte et de la formulation',
                    'Le résultat collectif est sous-optimal']),
                  ('Terme à retenir',
                   ['Rationalité limitée (satisficing)',
                    'Asymétrie d’information', 'Biais cognitif, nudge',
                    'Dilemme du prisonnier']),
                  ('Portée',
                   ['Limite cognitive de l’agent',
                    'Limite stratégique du marché',
                    'Limite psychologique de la décision',
                    'Limite de l’agrégation : micro n’implique pas macro']),
                  ]),
         'La dernière ligne est la plus utile en dissertation : les quatre critiques ne '
         'visent pas le même niveau. Les trois premières portent sur l’agent, la '
         'quatrième sur le passage de l’individuel au collectif — c’est elle qui touche '
         'directement la main invisible.',
         'Les agents economiques quelle rationalite')
