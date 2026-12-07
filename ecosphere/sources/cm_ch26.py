# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 6 (clé 26)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('26',
          'Taux de change et systèmes de change',
          'Le taux de change est un prix, mais un prix particulier : il relie deux '
          'économies entières. Le chapitre en donne d’abord la mesure, puis le marché où '
          'il se forme et les théories qui tentent de l’expliquer ; il examine ensuite le '
          'choix d’un régime de change, et termine par les deux grandes stratégies '
          'opposées — dévaluation compétitive et monnaie forte.',
          'Taux de change et systèmes de change')

# ======================================== 1. mesurer
C.zone()
C.branche(
    'Nature et mesure des taux de change',
    partie(
        'Avant d’analyser les variations d’un taux de change, il faut savoir ce qu’on '
        'mesure. Cette partie distingue monnaie et devise, situe le dollar, et donne les '
        'trois indicateurs — nominal bilatéral, effectif, réel — dont la confusion est '
        'la source d’erreur la plus fréquente.',
        ['On part de la distinction entre monnaie et devise, qui est relative au point '
         'de vue adopté.',
         'La position particulière du dollar vient ensuite : elle explique pourquoi un '
         'taux bilatéral contre dollar ne suffit pas à juger d’une compétitivité.',
         'Les trois indicateurs de change fournissent alors les outils de mesure.',
         'Les fluctuations et la volatilité concluent, en reliant ces mesures au risque '
         'supporté par les agents.']),
    'La nature et la mesure des taux de change',
    schemas=['s1'],
    sous=(
        C.sous('Monnaie, devise et convertibilité',
               notion('Une monnaie est une créance dotée d’un pouvoir libératoire général '
                      'sur un territoire, et remplit trois fonctions : moyen d’échange, '
                      'unité de compte, réserve de valeur. Une devise est une monnaie '
                      'étrangère utilisée dans les transactions internationales : la même '
                      'monnaie est donc nationale pour les uns et devise pour les autres.',
                      dist=('Convertibilité courante et convertibilité financière',
                            'La convertibilité courante autorise l’échange pour régler des '
                            'opérations commerciales ; la convertibilité financière '
                            'l’autorise pour les mouvements de capitaux. Un pays peut '
                            'accorder la première et refuser la seconde — c’est '
                            'longtemps le cas du yuan.'),
                      ex='Cette distinction explique qu’une monnaie puisse être largement '
                         'utilisée dans le commerce sans devenir une monnaie de réserve : '
                         'la première condition d’Aglietta et Coudert, la pleine '
                         'convertibilité, n’est pas remplie.'),
               'devise', depuis=43),
        C.sous('La position internationale du dollar',
               notion('Le dollar occupe les trois fonctions monétaires à l’échelle '
                      'internationale. Comme monnaie véhiculaire, il sert d’intermédiaire '
                      'entre deux monnaies tierces. Comme unité de compte, il sert à '
                      'facturer, notamment les matières premières. Comme réserve de '
                      'valeur, il est détenu par les banques centrales, appuyé sur les '
                      'titres du Trésor américain.',
                      dist=('Les trois fonctions prises séparément',
                            'Une monnaie peut remplir l’une sans les autres. Ce qui '
                            'distingue le dollar est qu’elles se renforcent mutuellement : '
                            'être facturé en dollars crée un besoin de dollars, qui '
                            'alimente les réserves, qui renforcent la liquidité du '
                            'marché.'),
                      ex='Les effets de réseau expliquent l’inertie : plus le dollar est '
                         'utilisé, plus son usage est avantageux, et plus il devient '
                         'coûteux d’en changer — même lorsque les fondamentaux se '
                         'dégradent.'),
               'monnaie vehiculaire'),
        C.sous('Les trois indicateurs de change',
               notion('Le taux de change nominal bilatéral est le prix d’une monnaie dans '
                      'une autre. Le taux effectif nominal mesure la valeur d’une monnaie '
                      'face à un panier de devises pondéré par les échanges. Le taux de '
                      'change réel corrige le taux effectif des écarts d’inflation : c’est '
                      'lui qui mesure la compétitivité-prix.',
                      dist=('Cotation au certain et à l’incertain',
                            'Au certain, on exprime une unité de monnaie nationale en '
                            'devises — 1 € = 1,20 dollar — et une hausse du chiffre '
                            'signifie une appréciation. À l’incertain, c’est l’inverse. '
                            'Confondre les deux conduit à lire une appréciation là où il '
                            'y a dépréciation.'),
                      ex='Une monnaie peut se déprécier face au dollar tout en '
                         's’appréciant en taux effectif, si elle monte face à ses '
                         'principaux partenaires commerciaux : seul le taux effectif réel '
                         'permet de conclure sur la compétitivité.'),
               'cotation au certain',
               schemas=['s1']),
        C.sous('Fluctuations, volatilité et risque de change',
               notion('Les variations d’un taux de change portent des noms différents '
                      'selon le régime : appréciation et dépréciation en régime flottant, '
                      'où le marché décide ; réévaluation et dévaluation en régime '
                      'administré, où l’autorité monétaire décide. La volatilité mesure '
                      'l’ampleur de ces variations.',
                      dist=('Dépréciation et dévaluation',
                            'Les deux désignent une baisse de la valeur externe de la '
                            'monnaie, mais la dépréciation est un mouvement de marché et '
                            'la dévaluation une décision officielle. Employer l’un pour '
                            'l’autre revient à attribuer à un gouvernement ce que fait le '
                            'marché, ou l’inverse.'),
                      ex='Une entreprise qui facturera un million de dollars dans six mois '
                         'supporte un risque de change : si le dollar se déprécie d’ici '
                         'là, sa recette en euros diminue sans qu’aucune donnée '
                         'commerciale n’ait changé.'),
               'volatilite'),
    ))

# ======================================== 2. marché des changes
C.zone('Le fonctionnement du marche des changes')
C.branche(
    'Le marché des changes et ses opérations',
    partie(
        'Le taux de change se forme sur un marché aux caractéristiques singulières : '
        'mondial, dématérialisé, ouvert presque en continu, et dominé par un petit nombre '
        'd’acteurs. Cette partie en décrit le fonctionnement, les instruments, et '
        'l’opposition entre couverture et spéculation.',
        ['Le fonctionnement du Forex vient d’abord : sa taille et sa structure '
         'conditionnent tout le reste.',
         'Les instruments permettent ensuite de comprendre ce qui s’y échange réellement, '
         'et pourquoi les opérations au comptant y sont minoritaires.',
         'La couverture et la spéculation concluent : les mêmes instruments servent à '
         'réduire un risque ou à en prendre un.']),
    'Le fonctionnement du marche des changes',
    schemas=['s2'],
    sous=(
        C.sous('Le Forex, un marché-réseau',
               fait('Dominique Plihon décrit le marché des changes comme un marché-réseau '
                    'mondial et dématérialisé. Il fonctionne de façon quasi continue, les '
                    'places se relayant de Tokyo et Singapour à Londres puis New York. '
                    'L’arbitrage y fait converger les cotations entre places. Le dollar '
                    'intervient dans 89,2 % des transactions en 2025, l’euro dans 28,9 % '
                    'et le yen dans 16,8 % — le total atteint 200 % puisque chaque '
                    'opération met en jeu deux monnaies.',
                    'La structure du marché explique sa dynamique : quelques grandes '
                    'banques en font l’essentiel, les autres banques et les investisseurs '
                    'institutionnels complétant. Cette concentration rend possibles des '
                    'mouvements de grande ampleur, et le volume quotidien est passé de '
                    '880 milliards de dollars en 1992 à 9 600 milliards en 2025. C’est '
                    'cet ordre de grandeur qui rend la défense d’une parité si coûteuse '
                    'pour une banque centrale isolée.',
                    pts=['Dollar : 89,2 % des transactions en 2025.',
                         'Volume quotidien : de 880 milliards en 1992 à 9 600 en 2025.',
                         'Total de 200 % : deux monnaies par transaction.']),
               'Forex'),
        C.sous('Les instruments du marché',
               notion('Quatre familles d’opérations se partagent le marché. Les opérations '
                      'au comptant, réglées généralement sous deux jours ouvrés, '
                      'représentent environ 31 % du total. Les opérations à terme, qui '
                      'fixent aujourd’hui un taux pour une date future, environ 19 %. Les '
                      'options de change, qui donnent un droit et non une obligation '
                      'contre le paiement d’une prime, environ 7 %. Les swaps de change et '
                      'de devises, échanges temporaires, environ 44 %.',
                      dist=('Le contrat à terme et l’option',
                            'Le contrat à terme engage : le taux est fixé et devra être '
                            'appliqué. L’option laisse le choix : on ne l’exerce que si '
                            'elle est avantageuse, ce que l’on paie par une prime. La '
                            'première supprime le risque, la seconde n’en supprime que le '
                            'mauvais côté.'),
                      ex='La prédominance des swaps — 44 % — montre que le marché des '
                         'changes sert surtout à gérer des positions et de la liquidité, '
                         'et non à régler des échanges de marchandises.'),
               'swaps de change'),
        C.sous('Couverture et spéculation',
               meca('Les mêmes instruments servent deux intentions opposées. La '
                    'couverture vise à réduire l’exposition au risque de change ; la '
                    'spéculation consiste à prendre une position ouverte dans l’espoir '
                    'd’un gain. Le passage de l’une à l’autre éclaire la dynamique des '
                    'crises de change.',
                    [('Un agent exposé à une recette future en devises cherche à se '
                      'couvrir.',
                      'Parce qu’une variation du change modifierait sa recette sans '
                      'qu’aucune donnée commerciale n’ait changé.'),
                     ('Sa couverture suppose une contrepartie qui accepte le risque.',
                      'Parce qu’un risque ne disparaît pas : il se transfère à qui '
                      'l’accepte, en général contre rémunération.'),
                     ('Lorsque les écarts au niveau jugé normal sont perçus comme '
                      'temporaires, la spéculation ramène le change vers ce niveau.',
                      'Parce que les spéculateurs achètent une monnaie jugée sous-évaluée '
                      'et vendent celle qu’ils jugent surévaluée : c’est la spéculation '
                      'stabilisatrice de Friedman.'),
                     ('Mais lorsque chacun anticipe la baisse et vend, la baisse se '
                      'produit.',
                      'Parce que l’anticipation devient la cause du mouvement : c’est '
                      'l’anticipation autoréalisatrice, nourrie par les comportements '
                      'mimétiques.')],
                    'La spéculation n’est donc stabilisatrice que sous condition. Lorsque '
                    'les opérateurs se déterminent les uns par rapport aux autres plutôt '
                    'que par rapport à un niveau d’équilibre, elle devient '
                    'déstabilisatrice, et le marché cesse de corriger les écarts : il les '
                    'amplifie.',
                    hyp=['Si les opérateurs se réfèrent à une valeur d’équilibre partagée, '
                         'la spéculation ramène le change vers elle : c’est l’hypothèse '
                         'de Friedman.',
                         'Si les opérateurs se réfèrent aux anticipations des autres, la '
                         'dynamique devient autoréférentielle et le niveau d’équilibre '
                         'cesse de jouer le rôle d’ancrage.'],
                    pts=['Couverture : transfert du risque, pas disparition.',
                         'Spéculation stabilisatrice : les écarts sont jugés '
                         'temporaires.',
                         'Anticipations autoréalisatrices : l’attente produit le '
                         'résultat.']),
               'speculation stabilisatrice', depuis=278,
               schemas=['s2']),
    ))

# ======================================== 3. déterminants
C.zone('Les determinants des taux de change')
C.branche(
    'Qu’est-ce qui détermine un taux de change ?',
    partie(
        'Trois familles d’explications se succèdent, de la plus immédiate à la plus '
        'théorique : les flux enregistrés dans la balance des paiements, la parité des '
        'pouvoirs d’achat qui prétend donner le niveau de long terme, et les mouvements '
        'de capitaux qui dominent le court terme.',
        ['La balance des paiements vient d’abord : elle donne la mécanique élémentaire '
         'de l’offre et de la demande de monnaie.',
         'La parité des pouvoirs d’achat propose ensuite une ancre de long terme, et '
         'ses limites désignent précisément ce qu’elle ne peut pas expliquer.',
         'Les mouvements de capitaux concluent : ils expliquent pourquoi le change '
         's’écarte durablement de cette ancre.']),
    'Les determinants des taux de change',
    schemas=['s3'],
    sous=(
        C.sous('Les flux de la balance des paiements',
               notion('La première explication est mécanique : les exportations créent une '
                      'demande de monnaie nationale, puisque l’acheteur étranger doit s’en '
                      'procurer ; les importations créent une offre, puisque '
                      'l’importateur doit vendre sa monnaie pour acheter des devises.',
                      dist=('Le solde commercial et le taux de change',
                            'Un excédent ne fait pas mécaniquement monter la monnaie. '
                            'Deux raisons : la monnaie de facturation peut être une '
                            'devise tierce, ce qui neutralise l’effet ; et les mouvements '
                            'de capitaux, beaucoup plus volumineux, peuvent dominer les '
                            'flux commerciaux.'),
                      ex='Le volume quotidien du marché des changes — 9 600 milliards de '
                         'dollars — est sans commune mesure avec les flux commerciaux : '
                         'c’est ce qui rend l’explication par le commerce insuffisante à '
                         'court terme.'),
               'balance des paiements'),
        C.sous('La parité des pouvoirs d’achat',
               meca('Gustav Cassel formule en 1918 l’idée que le taux de change doit, à '
                    'long terme, refléter les niveaux de prix relatifs des deux économies. '
                    'Le raisonnement repose sur l’arbitrage international sur les biens.',
                    [('Un même bien ne peut durablement valoir deux prix différents '
                      'exprimés dans la même monnaie.',
                      'Parce qu’il serait rentable de l’acheter là où il est bon marché '
                      'pour le revendre ailleurs : c’est la loi du prix unique.'),
                     ('L’arbitrage fait converger les prix exprimés dans une monnaie '
                      'commune.',
                      'Parce que la demande monte là où le bien est bon marché et l’offre '
                      'là où il est cher.'),
                     ('Appliqué à un panier de biens, cet arbitrage détermine le taux de '
                      'change : e = P* / P.',
                      'C’est la parité des pouvoirs d’achat absolue : le taux égalise le '
                      'prix des paniers.'),
                     ('En variation, le change doit compenser les écarts d’inflation.',
                      'C’est la parité des pouvoirs d’achat relative : une inflation plus '
                      'forte entraîne une dépréciation équivalente.')],
                    'La parité des pouvoirs d’achat fournit ainsi une ancre de long terme, '
                    'et explique pourquoi un pays à forte inflation voit sa monnaie se '
                    'déprécier. Elle est régulièrement démentie à court terme.',
                    hyp=['Si les coûts de transaction sont élevés ou si les biens ne sont '
                         'pas échangeables — services, logement — l’arbitrage ne joue '
                         'pas : la loi du prix unique ne s’applique qu’aux biens '
                         'échangeables.',
                         'Si les gains de productivité diffèrent entre secteurs exposé et '
                         'abrité, les niveaux de prix divergent durablement : c’est '
                         'l’effet Balassa-Samuelson (1964), qui explique qu’un pays en '
                         'rattrapage ait une monnaie structurellement appréciée en termes '
                         'réels.',
                         'Si les mouvements de capitaux dominent, le change s’écarte de la '
                         'parité pendant des années : la PPA est une ancre de long terme, '
                         'pas une prévision.']),
               'Cassel', depuis=583,
               schemas=['s3']),
    ))

# ======================================== 4. régimes de change
C.zone('Les regimes de change et leur typologie')
C.branche(
    'Choisir un régime de change',
    partie(
        'Le choix d’un régime de change relève de la souveraineté monétaire, et se '
        'déclare au FMI. Il s’agit d’un continuum plutôt que d’une alternative, et le '
        'choix se fait sous la contrainte du triangle de Mundell. L’histoire montre que '
        'toutes les combinaisons ont été essayées.',
        ['La typologie vient d’abord : elle gradue les régimes de l’ancrage le plus '
         'strict au flottement le plus libre.',
         'Le triangle de Mundell donne ensuite la contrainte qui pèse sur ce choix, et '
         'la peur du flottement montre pourquoi les régimes déclarés diffèrent des '
         'régimes pratiqués.',
         'La diversité historique conclut : le système monétaire européen puis l’euro '
         'illustrent une trajectoire parmi d’autres.']),
    'Les regimes de change et leur typologie',
    schemas=['s4'],
    sous=(
        C.sous('La typologie des régimes',
               notion('Les régimes de change forment un continuum, de l’ancrage le plus '
                      'strict au flottement le plus libre. L’ancrage ferme comprend la '
                      'dollarisation — l’Équateur en 2000 — et l’union monétaire. La '
                      'caisse d’émission impose que toute émission soit couverte par les '
                      'réserves : Hong Kong depuis 1983, l’Argentine de 1991 à 2002. '
                      'Viennent ensuite les changes fixes conventionnels, les bandes de '
                      'fluctuation, puis les régimes flottants.',
                      dist=('Le régime de jure et le régime de facto',
                            'Le régime de jure est celui que le pays déclare ; le régime '
                            'de facto celui qu’il pratique réellement. L’écart entre les '
                            'deux est fréquent et systématique : beaucoup de pays '
                            'officiellement flottants interviennent en réalité.'),
                      ex='Le système monétaire européen, de 1979 à 1993, illustre les '
                         'bandes de fluctuation : les crises de 1992-1993 conduisent à '
                         'élargir les marges à ± 15 %, ce qui revient presque à un '
                         'flottement encadré.'),
               'de jure'),
        C.sous('Le triangle de Mundell et la peur du flottement',
               meca('Le choix d’un régime n’est pas libre : il est contraint par le '
                    'triangle des incompatibilités, et par une asymétrie que Calvo et '
                    'Reinhart ont nommée la peur du flottement.',
                    [('Un pays ne peut tenir simultanément fixité du change, mobilité des '
                      'capitaux et autonomie monétaire.',
                      'Parce que défendre une parité avec des capitaux libres oblige à '
                      'aligner les taux d’intérêt sur l’extérieur : l’autonomie '
                      'disparaît.'),
                     ('Beaucoup de pays déclarent donc un régime flottant.',
                      'Parce que le flottement est la seule façon de conserver '
                      'l’autonomie monétaire sans fermer le compte financier.'),
                     ('Mais ils interviennent en pratique pour limiter les variations.',
                      'Parce qu’une appréciation pénalise leurs exportations et qu’une '
                      'dépréciation alourdit leurs dettes libellées en devises.'),
                     ('Le régime pratiqué s’écarte donc du régime déclaré.',
                      'Parce que l’asymétrie des coûts rend le flottement pur trop '
                      'risqué : c’est la peur du flottement.')],
                    'Le choix d’un régime relève ainsi moins d’une doctrine que d’un '
                    'arbitrage sous contrainte, dont les termes dépendent de la structure '
                    'de l’économie : degré d’ouverture, composition des dettes, '
                    'crédibilité de la banque centrale.',
                    hyp=['Si la dette extérieure est libellée en monnaie nationale, la '
                         'dépréciation cesse d’être un danger : la peur du flottement '
                         'disparaît en grande partie.',
                         'Si le compte financier est fermé, la fixité et l’autonomie '
                         'redeviennent compatibles : c’est le choix de Bretton Woods.'],
                    pts=['Calvo et Reinhart : la peur du flottement.',
                         'Régime de jure et régime de facto divergent systématiquement.']),
               'peur du flottement',
               schemas=['s4']),
        C.sous('La diversité historique des régimes',
               fait('L’histoire monétaire a essayé toutes les combinaisons : étalon-or, '
                    'étalon de change-or, parités fixes ajustables de Bretton Woods, '
                    'flottement généralisé depuis 1973, serpent puis système monétaire '
                    'européen à partir de 1979, enfin l’euro — monnaie unique en 1999, '
                    'billets en 2002. Jean-Marc Daniel résume en 2015 : le monde a tout '
                    'essayé.',
                    'Cette diversité sert d’argument décisif en dissertation : elle '
                    'interdit de présenter un régime comme supérieur dans l’absolu. Chaque '
                    'régime a été adopté parce qu’il répondait aux contraintes de son '
                    'époque, et abandonné lorsque ces contraintes ont changé. La question '
                    'pertinente n’est donc pas « quel est le bon régime ? » mais « quel '
                    'régime pour quelle économie et quelle période ? ».',
                    pts=['SME de 1979 à 1993, crises de 1992-1993, marges élargies à '
                         '± 15 %.',
                         'Euro : monnaie unique en 1999, billets en 2002.',
                         'Jean-Marc Daniel (2015) : le monde a essayé toutes les '
                         'combinaisons.']),
               'Jean Marc Daniel', depuis=1690),
    ))

# ======================================== 5. politique de change
C.zone('La politique de change et ses instruments')
C.branche(
    'La politique de change et ses deux stratégies',
    partie(
        'Un État peut agir sur son taux de change, et deux stratégies opposées s’offrent '
        'à lui : rechercher une monnaie faible pour la compétitivité-prix, ou une monnaie '
        'forte pour la désinflation et le pouvoir d’achat. La France a successivement '
        'essayé les deux, ce qui en fait un cas d’école.',
        ['Les instruments viennent d’abord : intervenir, jouer sur les taux, contrôler '
         'les changes.',
         'La dévaluation compétitive est examinée ensuite, avec ses conditions '
         'd’efficacité qui sont rarement toutes réunies.',
         'La désinflation compétitive expose la stratégie inverse, son cercle vertueux '
         'annoncé et ses effets réels.',
         'Le dollar et l’avenir du système concluent sur les débats contemporains.']),
    'La politique de change et ses instruments',
    schemas=['s5', 's6'],
    sous=(
        C.sous('Les instruments de la politique de change',
               notion('Trois instruments permettent d’agir sur le change. '
                      'L’intervention directe : la banque centrale achète ou vend des '
                      'devises. Le taux d’intérêt : le relever attire les capitaux et '
                      'soutient la monnaie. Le contrôle des changes : des restrictions '
                      'quantitatives limitent les mouvements — la Chine plafonne par '
                      'exemple les sorties individuelles à 50 000 dollars par an.',
                      dist=('Défendre contre la hausse et contre la baisse',
                            'Empêcher une appréciation consiste à vendre sa propre '
                            'monnaie, que l’on peut créer sans limite. Empêcher une '
                            'dépréciation suppose de vendre des devises, dont le stock '
                            'est fini : la défense contre la baisse est donc beaucoup plus '
                            'contraignante, et c’est elle qui échoue dans les crises.'),
                      ex='Les politiques conjoncturelles agissent aussi indirectement sur '
                         'le change : une relance budgétaire qui fait monter les taux '
                         'attire des capitaux et apprécie la monnaie, comme le montre le '
                         'modèle Mundell-Fleming.'),
               'La politique de change et ses instruments'),
        C.sous('La dévaluation compétitive et ses conditions',
               meca('Un pays déprécie volontairement sa monnaie pour améliorer sa '
                    'compétitivité-prix. L’effet attendu est une hausse des exportations '
                    'et une baisse des importations, mais il est soumis à des conditions '
                    'exigeantes.',
                    [('La dévaluation rend les produits nationaux moins chers en devises '
                      'et les produits étrangers plus chers en monnaie nationale.',
                      'Parce que les prix sont fixés dans la monnaie du producteur : le '
                      'changement de parité se répercute mécaniquement.'),
                     ('Dans un premier temps, le solde commercial se dégrade.',
                      'Parce que les volumes ne réagissent pas immédiatement, alors que la '
                      'facture des importations déjà engagées augmente aussitôt : c’est la '
                      'courbe en J.'),
                     ('Les volumes s’ajustent ensuite, à la hausse pour les exportations, '
                      'à la baisse pour les importations.',
                      'Parce que les acheteurs mettent du temps à changer de fournisseur, '
                      'et que les contrats en cours doivent arriver à échéance.'),
                     ('Le solde s’améliore si la réaction des volumes l’emporte sur '
                      'l’effet prix.',
                      'C’est la condition de Marshall-Lerner : la somme des élasticités-'
                      'prix des exportations et des importations doit dépasser 1.')],
                    'L’effet dépend donc entièrement des élasticités. Avec des élasticités '
                    'fortes, le solde s’améliore de 4,6 dans l’exemple du cours ; avec des '
                    'élasticités faibles, il se dégrade de 4,8. La dévaluation n’est pas '
                    'un instrument sûr : c’est un pari sur la réaction des volumes.',
                    hyp=['Si les producteurs adoptent un comportement de marge, ils '
                         'conservent la hausse en devises au lieu de baisser leurs prix : '
                         'l’effet compétitivité ne se produit pas.',
                         'Si l’appareil productif est désindustrialisé, on ne peut pas '
                         'substituer des productions nationales aux importations : le '
                         'volume des importations ne baisse pas.',
                         'Si tous les pays dévaluent simultanément, les effets se '
                         'neutralisent : les taux de change sont des prix relatifs, d’où '
                         'la guerre des monnaies.'],
                    pts=['Courbe en J : dégradation initiale, puis redressement.',
                         'Marshall-Lerner : somme des élasticités supérieure à 1.',
                         'Dévaluations du franc : octobre 1981, juin 1982, mars 1983.']),
               'devaluation competitive',
               schemas=['s5']),
        C.sous('La désinflation compétitive',
               meca('À partir de mars 1983, la France choisit la stratégie inverse : le '
                    'franc fort. L’objectif n’est plus la compétitivité-prix immédiate '
                    'mais la désinflation, par un cercle vertueux annoncé en huit étapes.',
                    [('La monnaie est maintenue forte, appuyée sur une politique monétaire '
                      'restrictive.',
                      'Parce que des taux d’intérêt réels élevés attirent les capitaux et '
                      'soutiennent la parité.'),
                     ('Les importations deviennent moins chères, ce qui freine '
                      'l’inflation.',
                      'Parce que l’inflation importée recule, notamment sur l’énergie et '
                      'les intrants.'),
                     ('La modération de l’inflation freine la boucle prix-salaires.',
                      'Parce que les revendications salariales se forment sur l’inflation '
                      'anticipée.'),
                     ('Les entreprises reconstituent leurs marges.',
                      'Parce que les coûts progressent moins vite que les prix de vente : '
                      'le taux de marge passe de 25 % en 1985 à 32 % en 1989.'),
                     ('Ces marges doivent financer l’investissement, puis l’emploi.',
                      'C’est le théorème de Schmidt : les profits d’aujourd’hui font les '
                      'investissements de demain et les emplois d’après-demain.')],
                    'Le premier résultat est atteint : l’inflation passe d’environ 14 % à '
                    'environ 2 %, et le compte courant devient excédentaire de 1992 à '
                    '2003. Mais le dernier maillon ne se vérifie pas : la croissance reste '
                    'faible et le chômage passe de 8 % en 1982 à 12 % en 1998.',
                    hyp=['Si les taux d’intérêt réels sont élevés, les entreprises '
                         'privilégient le désendettement sur l’investissement : l’effet de '
                         'levier devient effet de massue, et le théorème de Schmidt est '
                         'interrompu à son troisième terme.',
                         'Si les capitaux sont mobiles, les profits peuvent être placés '
                         'financièrement plutôt qu’investis : la globalisation financière '
                         'rompt le lien entre marges et investissement.'],
                    note='Désinflation n’est pas déflation : la première est un '
                         'ralentissement de la hausse des prix, la seconde une baisse du '
                         'niveau général des prix.',
                    pts=['Inflation de 14 % à environ 2 %.',
                         'Taux de marge de 25 % en 1985 à 32 % en 1989.',
                         'Chômage de 8 % en 1982 à 12 % en 1998.']),
               'desinflation competitive',
               schemas=['s6']),
        C.sous('Le dollar et l’avenir du système monétaire',
               notion('La doctrine Miran, formulée en novembre 2024, soutient que le '
                      'dollar est structurellement trop fort du fait de son statut de '
                      'monnaie de réserve, et que cette surévaluation pénalise l’industrie '
                      'américaine. Elle propose une dépréciation coordonnée, parfois '
                      'appelée accords de Mar-a-Lago.',
                      dist=('Le solde courant et le taux de change',
                            'L’identité rappelle que le solde courant égale l’épargne '
                            'nationale moins l’investissement national. Agir sur le change '
                            'sans modifier ces comportements ne peut donc pas corriger '
                            'durablement le déficit : c’est l’objection principale à la '
                            'doctrine.'),
                      ex='Le projet comporte une contradiction interne : les droits de '
                         'douane qu’il accompagne sont inflationnistes et tendent à '
                         'apprécier le dollar, à rebours de l’objectif affiché.',
                      note='Le paradoxe du dollar reste entier : déprécier la monnaie de '
                           'réserve mondiale suppose d’en affaiblir l’attrait, donc de '
                           'renoncer au privilège qui permet de financer le déficit. Les '
                           'stablecoins adossés au dollar et le GENIUS Act de juillet 2025 '
                           'ajoutent une dimension nouvelle, de même que les monnaies '
                           'numériques de banque centrale.'),
               'Miran'),
    ))

# ============================================================== schémas
C.schema('s1', 'Trois façons de mesurer un taux de change', 'compare',
         compare(['Taux nominal bilatéral', 'Taux effectif nominal',
                  'Taux de change réel'],
                 [('Ce qu’il mesure',
                   ['Le prix d’une monnaie dans une autre',
                    'La valeur face à un panier pondéré de devises',
                    'La compétitivité-prix relative']),
                  ('Correction de l’inflation',
                   ['Aucune', 'Aucune', 'Oui, par les niveaux de prix']),
                  ('Nombre de partenaires',
                   ['Un seul', 'Tous les partenaires commerciaux',
                    'Tous les partenaires commerciaux']),
                  ('Usage pertinent',
                   ['Une transaction précise',
                    'Apprécier un mouvement d’ensemble',
                    'Juger d’un gain ou d’une perte de compétitivité']),
                  ('Erreur à éviter',
                   ['Conclure sur la compétitivité à partir d’un seul taux',
                    'Oublier l’inflation différentielle',
                    'Le confondre avec le taux nominal']),
                  ]),
         'La dernière ligne est la plus utile : une monnaie peut baisser face au dollar '
         'et monter en taux effectif réel. Avant toute conclusion sur la compétitivité, '
         'vérifiez lequel des trois indicateurs vous avez sous les yeux.',
         'taux de change reel')

C.schema('s2', 'Couverture ou spéculation : le même instrument, deux intentions',
         'compare',
         compare(['Couverture', 'Spéculation'],
                 [('Position de départ',
                   ['L’agent est déjà exposé par son activité',
                    'L’agent n’est pas exposé : il choisit de l’être']),
                  ('Objectif',
                   ['Supprimer l’incertitude sur une recette ou une dépense',
                    'Tirer un gain d’une variation anticipée']),
                  ('Instrument employé',
                   ['Terme, option, swap', 'Terme, option, swap — les mêmes']),
                  ('Effet sur le marché',
                   ['Transfert du risque vers une contrepartie',
                    'Stabilisateur si l’écart est jugé temporaire, déstabilisateur '
                    'sinon']),
                  ('Limite',
                   ['Un coût : prime ou renoncement à un gain favorable',
                    'Les anticipations peuvent devenir autoréalisatrices']),
                  ]),
         'La troisième ligne est le point essentiel : rien dans l’instrument ne distingue '
         'les deux usages, seule l’intention et la position initiale les séparent. C’est '
         'ce qui rend toute réglementation du marché des changes si difficile à cibler.',
         'speculation stabilisatrice', depuis=278)

C.schema('s3', 'La parité des pouvoirs d’achat et ses limites', 'chaine',
         chaine([
             ('Un même bien ne peut durablement avoir deux prix dans la même monnaie',
              'Sinon l’arbitrage serait rentable : c’est la loi du prix unique.'),
             ('L’arbitrage international fait converger les prix',
              'La demande monte là où le bien est bon marché, l’offre là où il est '
              'cher.'),
             ('Appliqué à un panier, cela détermine le taux : e = P* / P',
              'C’est la parité des pouvoirs d’achat absolue.'),
             ('En variation, le change compense les écarts d’inflation',
              'C’est la parité relative : plus d’inflation, donc dépréciation.'),
             ('Mais les biens non échangeables échappent à l’arbitrage',
              'Services et logement ne circulent pas : la loi du prix unique ne les '
              'atteint pas.'),
             ('Et les écarts de productivité creusent les niveaux de prix',
              'Effet Balassa-Samuelson : un pays en rattrapage a une monnaie '
              'structurellement appréciée en termes réels.'),
             ('Les mouvements de capitaux dominent enfin le court terme',
              'Le change peut s’écarter de la parité pendant des années.'),
         ]),
         'Les quatre premiers maillons établissent la théorie, les trois derniers la '
         'limitent. Retenez la conclusion opératoire : la parité des pouvoirs d’achat est '
         'une ancre de long terme, jamais une prévision de court terme.',
         'Cassel', depuis=583)

C.schema('s4', 'Quel régime de change choisir ?', 'arbre',
         arbre('Une économie doit choisir son régime de change : qu’est-ce qui commande '
               'la décision ?',
               [('L’économie est très ouverte et peu diversifiée',
                 'L’ancrage réduit l’incertitude sur les prix des échanges : caisse '
                 'd’émission, dollarisation ou union monétaire, au prix de l’autonomie '
                 'monétaire.'),
                ('La dette extérieure est largement libellée en devises',
                 'La dépréciation alourdirait les bilans : le pays déclare souvent un '
                 'flottement mais intervient en réalité — c’est la peur du flottement '
                 'de Calvo et Reinhart.'),
                ('La banque centrale manque de crédibilité anti-inflationniste',
                 'L’ancrage sur une monnaie stable importe cette crédibilité : c’est '
                 'l’argument du franc fort après 1983.'),
                ('L’économie est grande, diversifiée et endettée dans sa monnaie',
                 'Le flottement devient soutenable : la politique monétaire garde son '
                 'autonomie et le change absorbe les chocs.')]),
         'Les quatre branches correspondent à quatre structures d’économie, pas à quatre '
         'doctrines. C’est la façon la plus sûre de traiter un sujet du type « comment un '
         'pays choisit-il son régime de change ? » sans tomber dans l’opposition '
         'abstraite entre fixité et flottement.',
         'peur du flottement')

C.schema('s5', 'À quelles conditions une dévaluation réussit-elle ?', 'chaine',
         chaine([
             ('La monnaie est dévaluée : les prix relatifs changent',
              'Les produits nationaux deviennent moins chers en devises, les produits '
              'étrangers plus chers en monnaie nationale.'),
             ('Le solde commercial se dégrade d’abord',
              'Les volumes ne réagissent pas immédiatement alors que la facture des '
              'importations augmente : c’est la courbe en J.'),
             ('Les volumes commencent à s’ajuster',
              'Les contrats en cours arrivent à échéance et les acheteurs changent de '
              'fournisseur.'),
             ('Le solde s’améliore si les élasticités le permettent',
              'Condition de Marshall-Lerner : la somme des élasticités-prix doit '
              'dépasser 1.'),
             ('Trois obstacles peuvent tout annuler',
              'Comportement de marge des producteurs, désindustrialisation qui empêche '
              'de substituer, dévaluations simultanées des partenaires.'),
         ]),
         'Le quatrième maillon est la condition formelle, mais c’est le cinquième qui '
         'explique les échecs observés. Dans l’exemple du cours, des élasticités fortes '
         'donnent + 4,6 et des élasticités faibles − 4,8 : le même instrument produit '
         'deux résultats opposés.',
         'Marshall Lerner')

C.schema('s6', 'Monnaie faible ou monnaie forte : deux stratégies', 'compare',
         compare(['Dévaluation compétitive', 'Désinflation compétitive'],
                 [('Objectif visé',
                   ['Compétitivité-prix immédiate',
                    'Désinflation, puis compétitivité hors prix']),
                  ('Canal principal',
                   ['Prix relatifs des exportations et des importations',
                    'Inflation importée, puis boucle prix-salaires']),
                  ('Condition de réussite',
                   ['Marshall-Lerner : élasticités suffisantes',
                    'Théorème de Schmidt : les marges doivent devenir '
                    'investissement']),
                  ('Résultat observé en France',
                   ['Trois dévaluations en 1981-1983, sans redressement durable',
                    'Inflation de 14 % à 2 %, excédent courant de 1992 à 2003']),
                  ('Coût constaté',
                   ['Inflation importée, cercle vicieux de la monnaie faible',
                    'Taux réels élevés, chômage de 8 % en 1982 à 12 % en 1998']),
                  ]),
         'Lisez les deux dernières lignes ensemble : chaque stratégie a partiellement '
         'atteint son objectif annoncé et payé un prix ailleurs. C’est la comparaison la '
         'plus directe pour traiter un sujet du type « faut-il une monnaie forte ? ».',
         'desinflation competitive')
