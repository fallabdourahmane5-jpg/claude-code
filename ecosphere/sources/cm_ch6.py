# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 6."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('6',
          'La croissance économique',
          'Le chapitre part des définitions et des faits, puis cherche les mécanismes : '
          'd’où vient la croissance, pourquoi ralentit-elle, comment la décomposer, '
          'quelles trajectoires suivent les pays, et à quelles conditions elle peut durer '
          'sans détruire ce dont elle dépend.',
          'La croissance économique')

# ======================================== 1. définitions
C.zone()
C.branche(
    'Définir la croissance',
    partie(
        'Avant tout mécanisme, le chapitre fixe le vocabulaire. Deux définitions '
        'd’auteurs, une distinction décisive avec le développement, et une propriété '
        'mathématique — la cumulativité — qui commande toute la suite.',
        ['Perroux donne la définition quantitative de référence.',
         'Arrous ajoute la dimension dynamique : la croissance est un processus '
         'cumulatif.',
         'La distinction entre croissance et développement sépare le quantitatif du '
         'qualitatif.',
         'La cumulativité conclut : elle explique pourquoi des écarts faibles deviennent '
         'énormes.']),
    'Les grandes definitions d auteurs',
    schemas=['s1'],
    sous=(
        C.sous('Perroux et Arrous : deux définitions',
               auteur('François Perroux définit la croissance comme l’augmentation '
                      'soutenue, pendant une ou plusieurs périodes longues, d’un '
                      'indicateur de dimension. Jean Arrous la définit comme un processus '
                      'cumulatif d’interactions qui se traduit par une hausse continue de '
                      'la productivité.',
                      'Les deux définitions sont complémentaires et se lisent comme deux '
                      'niveaux. Perroux fixe les critères de mesure : augmentation '
                      'soutenue, longue période, mesure quantitative, en termes réels — la '
                      'croissance est donc un phénomène durable et mesurable, ce qui exclut '
                      'une bonne année isolée. Arrous déplace l’attention sur le '
                      'mécanisme : processus dynamique, mécanisme cumulatif, rôle central '
                      'de la productivité. La croissance n’est donc pas seulement une '
                      'hausse mécanique du PIB, elle repose sur des transformations '
                      'profondes de l’économie.',
                      'Mobiliser les deux définitions ensemble permet d’éviter le piège le '
                      'plus courant : réduire la croissance à une variation de PIB. Perroux '
                      'donne ce qu’on mesure, Arrous ce qui se transforme.',
                      pts=['Perroux : augmentation soutenue, longue période, en termes '
                           'réels.',
                           'Arrous : processus cumulatif, hausse continue de la '
                           'productivité.',
                           'Croissance : augmentation durable du PIB réel, mesurée en '
                           'volume.']),
               'Francois Perroux'),
        C.sous('Croissance et développement',
               notion('La croissance est l’augmentation quantitative du PIB : c’est une '
                      'mesure comptable, de dimension économique. Le développement est '
                      'l’amélioration des conditions de vie : santé, éducation, réduction '
                      'de la pauvreté, réduction des inégalités.',
                      dist=('Croissance et développement',
                            'La croissance est quantitative et mesurable par un seul '
                            'indicateur ; le développement est qualitatif et '
                            'multidimensionnel. Une croissance forte peut s’accompagner '
                            'd’un développement faible si ses fruits ne sont ni répartis ni '
                            'traduits en santé et en éducation.'),
                      ex='C’est pourquoi le chapitre se termine sur l’IDH, qui combine le '
                         'revenu, la santé mesurée par l’espérance de vie, et '
                         'l’éducation : il mesure le développement là où le PIB mesure la '
                         'croissance.'),
               'Croissance Developpement'),
        C.sous('La cumulativité de la croissance',
               meca('La croissance est cumulative : elle fonctionne selon une logique '
                    'exponentielle et non linéaire. Cette propriété mathématique a des '
                    'conséquences économiques majeures, et le cours en fait une loi — la '
                    'loi de la croissance cumulée.',
                    [('Une économie connaît un taux de croissance constant.',
                      'Point de départ : on suppose seulement la régularité, pas '
                      'l’intensité.'),
                     ('La production ne progresse pas par addition simple mais par '
                      'multiplication.',
                      'Parce que chaque année s’applique au niveau atteint l’année '
                      'précédente, non au niveau initial.'),
                     ('Un taux faible maintenu longtemps produit des effets considérables.',
                      'Parce que 1 % par an pendant cent ans ne donne pas une hausse de '
                      '100 %, mais bien davantage, du fait du mécanisme exponentiel.'),
                     ('Un écart faible entre deux taux creuse un écart énorme entre deux '
                      'pays.',
                      'Parce que l’écart est lui aussi multiplicatif : un taux de 2 % par '
                      'an double la production en trente-cinq ans environ.')],
                    'Le temps est donc un facteur essentiel : la croissance agit lentement '
                    'mais puissamment, et ses effets sont d’autant plus importants qu’elle '
                    'est régulière. C’est cette loi qui explique que les écarts entre pays '
                    'puissent devenir très importants sur longue période, et qui éclaire '
                    'les transformations observées depuis la Révolution industrielle.',
                    hyp=['Si la croissance est irrégulière, le taux moyen reste le même mais '
                         'les crises détruisent une partie du capital accumulé : la '
                         'régularité compte autant que le niveau.',
                         'Si la population croît au même rythme que la production, le niveau '
                         'de vie ne progresse pas : la cumulativité ne joue que sur le PIB '
                         'par habitant.'],
                    pts=['Logique exponentielle, non linéaire.',
                         '2 % par an : doublement en trente-cinq ans environ.',
                         'Le temps est un facteur essentiel de la dynamique.']),
               'Le caractere cumulatif de la croissance',
               schemas=['s1']),
    ))

# ======================================== 2. faits stylisés
C.zone('Les faits stylises de la croissance Kaldor')
C.branche(
    'Les faits stylisés : une croissance récente et inégale',
    partie(
        'Les faits stylisés sont des régularités statistiques observées sur longue période '
        'et communes à plusieurs pays. Ils permettent de passer de la définition '
        'théorique à l’observation historique, et trois constats s’en dégagent : la '
        'croissance est récente, instable, et inégalement répartie.',
        ['Le premier fait stylisé est que la croissance durable est un phénomène récent.',
         'La Révolution industrielle en est la rupture : c’est là qu’apparaît la '
         'croissance moderne.',
         'La croissance est ensuite inégale dans le temps : accélérations, '
         'ralentissements, crises.',
         'Elle est enfin inégale selon les pays, et la convergence n’est pas '
         'automatique.']),
    'Les faits stylises de la croissance Kaldor',
    schemas=['s2'],
    sous=(
        C.sous('Avant la Révolution industrielle : le régime malthusien',
               fait('Pendant des siècles, les économies sont principalement agricoles, la '
                    'productivité est faible, les techniques évoluent lentement, et le '
                    'niveau de vie reste globalement stable. Toute hausse de production est '
                    'absorbée par la croissance démographique : on parle de régime '
                    'malthusien.',
                    'Le mécanisme est décisif pour comprendre ce que la croissance moderne '
                    'change. La production augmente, mais la population aussi, ce qui '
                    'empêche toute amélioration durable du niveau de vie. Autrement dit, le '
                    'PIB total pouvait croître sans que le PIB par habitant progresse — '
                    'exactement la distinction que la partie suivante du chapitre va '
                    'formaliser. La croissance durable est donc un phénomène récent à '
                    'l’échelle de l’histoire humaine, ce qui interdit de la traiter comme '
                    'un état naturel de l’économie.',
                    pts=['Économies agricoles, productivité faible, techniques stables.',
                         'Toute hausse de production absorbée par la démographie.',
                         'La croissance moderne est historiquement située.']),
               'Une croissance historiquement situee'),
        C.sous('La rupture : la Révolution industrielle',
               fait('À la fin du XVIIIᵉ siècle, au Royaume-Uni, quatre transformations se '
                    'conjuguent : des innovations techniques dont la machine à vapeur, la '
                    'mécanisation, le développement de l’industrie, et la division du '
                    'travail. Elles permettent des gains de productivité durables, une '
                    'hausse soutenue de la production, et une amélioration progressive du '
                    'niveau de vie.',
                    'La croissance moderne apparaît à ce moment précis, et c’est pourquoi '
                    'elle est dite historiquement située. Ce qui change n’est pas le niveau '
                    'de production mais sa dynamique : pour la première fois, les gains de '
                    'productivité dépassent durablement la croissance démographique, ce qui '
                    'fait sortir l’économie du régime malthusien. Toute la suite du '
                    'chapitre — Rostow, Gerschenkron, les modèles de croissance — part de '
                    'cette rupture et cherche à savoir si elle est reproductible.',
                    pts=['Fin du XVIIIᵉ siècle, Royaume-Uni.',
                         'Quatre leviers : innovations, mécanisation, industrie, division '
                         'du travail.',
                         'Pour la première fois, la productivité dépasse durablement la '
                         'démographie.']),
               'La rupture la Revolution industrielle'),
        C.sous('Une croissance inégale dans le temps et dans l’espace',
               fait('La croissance n’est ni linéaire ni constante : elle connaît des phases '
                    'd’accélération, des ralentissements et des crises. Le XIXᵉ siècle voit '
                    'la diffusion progressive de l’industrialisation, 1945-1975 une forte '
                    'croissance dans les pays développés — les Trente Glorieuses — et '
                    'depuis les années 1970 un ralentissement des pays développés.',
                    'La dimension géographique est tout aussi marquée. Les premiers pays '
                    'industrialisés sont le Royaume-Uni à la fin du XVIIIᵉ siècle, '
                    'l’Europe occidentale et les États-Unis ; les pays en rattrapage sont '
                    'le Japon après 1945, les pays d’Asie de l’Est, la Chine à la fin du '
                    'XXᵉ siècle. Certains pays connaissent donc des phases de rattrapage '
                    'rapide. Mais les écarts de PIB par habitant restent importants, la '
                    'convergence n’est pas automatique, et certains pays restent durablement '
                    'en retard.',
                    pts=['Trente Glorieuses : 1945-1975, forte croissance.',
                         'Ralentissement des pays développés depuis les années 1970.',
                         'La convergence n’est pas automatique.'],
                    note='Les trois constats des faits stylisés sont donc que la croissance '
                         'est récente, instable et inégalement répartie. Ils conduisent '
                         'directement à la question suivante : la croissance du PIB total '
                         'correspond-elle à une amélioration du niveau de vie ?'),
               'Une croissance inegale dans le temps',
               schemas=['s2']),
    ))

# ======================================== 3. PIB par habitant
C.zone('Croissance du PIB et niveau de vie')
C.branche(
    'PIB par habitant et niveau de vie',
    partie(
        'Constater une croissance du PIB ne suffit pas : il faut savoir si elle enrichit '
        'la population. Cette partie décompose la croissance du PIB en deux composantes, '
        'puis montre que seule la productivité améliore durablement le niveau de vie.',
        ['La distinction entre PIB total et PIB par habitant vient d’abord.',
         'La relation fondamentale décompose la croissance du PIB.',
         'La productivité apparaît alors comme le seul moteur d’un enrichissement '
         'durable.']),
    'Croissance du PIB et niveau de vie',
    schemas=['s1'],
    sous=(
        C.sous('PIB total et PIB par habitant',
               notion('Le PIB total mesure la valeur de l’ensemble des biens et services '
                      'produits dans un pays, mais ne tient pas compte de la population. '
                      'Pour apprécier le niveau de vie moyen, l’indicateur pertinent est le '
                      'PIB par habitant. La relation fondamentale est que la croissance du '
                      'PIB égale la croissance de la population plus la croissance du PIB '
                      'par habitant.',
                      dist=('Croissance du PIB total et croissance du PIB par habitant',
                            'La première mesure l’augmentation globale de la production, la '
                            'seconde l’évolution moyenne du niveau de vie. Un pays peut '
                            'connaître une forte croissance du PIB total sans amélioration '
                            'du niveau de vie si sa population augmente rapidement : la '
                            'richesse totale augmente, mais elle est répartie entre '
                            'davantage d’habitants.'),
                      ex='C’est exactement le régime malthusien décrit plus haut : la '
                         'production augmentait, le niveau de vie non. Le PIB par habitant '
                         'est donc l’indicateur central pour mesurer l’enrichissement réel '
                         'd’une population.'),
               'PIB total et PIB par habitant', depuis=115),
        C.sous('La productivité, seul moteur durable',
               meca('La croissance économique repose sur deux grands moteurs : '
                    'l’augmentation de la quantité de travail, liée à la population active, '
                    'et l’augmentation de la productivité. Mais ces deux moteurs n’ont pas '
                    'le même effet sur le niveau de vie.',
                    [('La croissance démographique accroît la quantité de travail '
                      'disponible.',
                      'Parce que davantage d’actifs produisent davantage, à productivité '
                      'inchangée.'),
                     ('Elle accroît donc le PIB total.',
                      'Parce que la production globale augmente avec le nombre de '
                      'producteurs.'),
                     ('Mais elle n’accroît pas le PIB par habitant.',
                      'Parce que la richesse supplémentaire est répartie entre les nouveaux '
                      'habitants : le ratio reste inchangé.'),
                     ('Seuls les gains de productivité élèvent le PIB par habitant.',
                      'Parce qu’on produit alors davantage avec la même quantité de '
                      'travail : le revenu par habitant peut augmenter.')],
                    'La croissance du niveau de vie est donc avant tout une croissance de '
                    'la productivité. C’est la conclusion la plus importante de cette '
                    'partie, et elle commande la suite : si la productivité est le moteur, '
                    'alors expliquer la croissance revient à expliquer la productivité — ce '
                    'que fera la comptabilité de la croissance avec la PGF.',
                    hyp=['Si la population active augmente plus vite que la population '
                         'totale, le PIB par habitant peut progresser sans gains de '
                         'productivité : c’est l’effet du taux d’activité, étudié plus loin '
                         'dans le chapitre.',
                         'Si les gains de productivité se traduisent en réduction du temps '
                         'de travail plutôt qu’en production supplémentaire, le PIB par '
                         'habitant progresse moins que la productivité.'],
                    pts=['Croissance du PIB = croissance de la population + croissance du '
                         'PIB par habitant.',
                         'Seuls les gains de productivité enrichissent durablement.',
                         'Produire davantage avec la même quantité de travail.']),
               'Croissance demographique et productivite'),
    ))

# ======================================== 4. Rostow et Gerschenkron
C.zone('Le projet intellectuel de Rostow')
C.branche(
    'Rostow et Gerschenkron : une ou plusieurs voies ?',
    partie(
        'Les deux auteurs répondent à la même question — tous les pays suivent-ils le même '
        'chemin de développement ? — et donnent des réponses opposées. Mais ils convergent '
        'sur un point essentiel : l’industrialisation est le moteur historique de la '
        'croissance.',
        ['Rostow propose cinq étapes universelles, dans un contexte de guerre froide.',
         'Les critiques adressées à son modèle en montrent les limites.',
         'Gerschenkron oppose des trajectoires multiples, où le retard peut devenir un '
         'avantage.',
         'La comparaison conclut : opposition sur l’universalité, accord sur '
         'l’industrialisation et sur la possibilité du rattrapage.']),
    'Le projet intellectuel de Rostow',
    schemas=['s3'],
    sous=(
        C.sous('Rostow : les cinq étapes de la croissance',
               auteur('Walt Whitman Rostow publie Les étapes de la croissance économique '
                      'en 1960, sous-titré « un manifeste non communiste ». Son objectif '
                      'est double : montrer que le développement n’est pas réservé aux pays '
                      'socialistes, et affirmer que le capitalisme permet lui aussi une '
                      'trajectoire de croissance durable.',
                      'Rostow s’appuie sur l’exemple du Royaume-Uni, premier pays à '
                      's’industrialiser, et cherche à en généraliser la trajectoire : la '
                      'croissance est pour lui un phénomène à vocation universelle, même si '
                      'les dates et la durée des étapes varient. Il distingue cinq étapes '
                      'successives que tous les pays sont appelés à traverser. La société '
                      'traditionnelle, d’organisation féodale ou autarcique, fondée sur '
                      'l’agriculture, à faible progrès technique et sans mobilité sociale. '
                      'Les conditions préalables au décollage. Le décollage, ou take-off. '
                      'La marche vers la maturité. Enfin l’ère de la consommation de masse, '
                      'avec transformation profonde du système productif et accélération du '
                      'progrès technique.',
                      'Pour Rostow, une société pleinement développée est une société où la '
                      'consommation est de masse, où la croissance est durablement '
                      'supérieure à environ 2 % par an, et où les besoins matériels '
                      'essentiels sont largement satisfaits. Cette vision reflète l’état '
                      'd’esprit de l’après-guerre, où le progrès technique est considéré '
                      'comme intrinsèquement positif.',
                      pts=['Les étapes de la croissance économique (1960), « manifeste non '
                           'communiste ».',
                           'Cinq étapes, de la société traditionnelle à la consommation de '
                           'masse.',
                           'Seuil de la croissance soutenue : environ 2 % par an.']),
               'Le projet intellectuel de Rostow'),
        C.sous('Les critiques adressées à Rostow',
               notion('Cinq critiques sont adressées au modèle. Son analyse est descriptive '
                      'et linéaire, et ne différencie ni les formes de développement ni les '
                      'spécificités nationales. Il n’intègre pas certains facteurs '
                      'cruciaux, notamment démographiques. Il suppose l’absence de blocage '
                      'du développement, ce que contestent les économistes tiers-mondistes. '
                      'Son modèle est jugé trop optimiste. Et il existe un risque '
                      'd’ethnocentrisme, le modèle étant calqué sur l’expérience '
                      'occidentale.',
                      dist=('Modèle puissant et modèle simplificateur',
                            'Le cours tranche : Rostow propose un modèle puissant mais '
                            'simplificateur. Sa force est de donner une trajectoire '
                            'lisible et comparable ; sa faiblesse est de transformer une '
                            'expérience particulière — britannique — en loi générale.'),
                      ex='La critique la plus forte est celle du blocage : si certains pays '
                         'ne peuvent pas franchir une étape, le modèle linéaire perd sa '
                         'valeur prédictive. C’est exactement ce que Gerschenkron va '
                         'exploiter en montrant que les trajectoires divergent.'),
               'Les critiques adressees a Rostow'),
        C.sous('Gerschenkron : le retard comme avantage',
               auteur('Alexander Gerschenkron, dans Economic Backwardness in Historical '
                      'Perspective (1962), répond non à la question de Rostow : la '
                      'croissance ne suit pas un modèle unique, car les pays ne '
                      's’industrialisent pas dans les mêmes conditions. Il distingue les '
                      'early starters comme le Royaume-Uni, les followers, et les late '
                      'comers, industrialisés tardivement.',
                      'Son idée centrale est que plus un pays est en retard, plus sa '
                      'trajectoire est spécifique : un pays qui s’industrialise tard ne '
                      'peut pas reproduire exactement le modèle britannique. Les pays '
                      'tardifs ne copient donc pas mécaniquement, ils s’appuient sur des '
                      'institutions particulières, et peuvent connaître des '
                      'industrialisations plus brutales et plus rapides. Il appelle '
                      'déviations graduelles l’écartement progressif des trajectoires. '
                      'L’idée la plus contre-intuitive est que le retard peut devenir un '
                      'avantage : un pays tardif adopte directement les technologies '
                      'modernes, substitue plus vite le capital au travail, et met en place '
                      'de grandes entreprises capables d’économies d’échelle. Mais cette '
                      'accélération suppose des institutions adaptées : des banques '
                      'puissantes pour financer l’industrie — l’Allemagne en est l’exemple '
                      '— un État fort pour coordonner, et de grandes entreprises capables '
                      'd’investir massivement.',
                      'L’opposition se résume en une ligne : Rostow explique la croissance '
                      'comme une succession d’étapes, Gerschenkron comme une trajectoire '
                      'dépendante du retard et du contexte. La croissance n’est donc pas '
                      'seulement une histoire d’étapes, c’est aussi une histoire '
                      'd’organisation et d’institutions.',
                      pts=['Economic Backwardness in Historical Perspective (1962).',
                           'Early starters, followers, late comers.',
                           'Trois appuis institutionnels : banques, État, grandes '
                           'entreprises.']),
               'Le retard comme avantage rattrapage rapide',
               schemas=['s3']),
        C.sous('Opposition et points communs',
               notion('Rostow propose un modèle linéaire, des étapes universelles et une '
                      'vision optimiste et cumulative ; Gerschenkron des trajectoires '
                      'multiples, la possibilité de sauter des étapes et un rôle central '
                      'des institutions. Mais trois points communs les réunissent.',
                      dist=('Opposés et articulables',
                            'Ils s’opposent sur l’universalité du modèle — modèle unique '
                            'contre modèles pluriels — mais s’articulent autour d’un point '
                            'fondamental : l’industrialisation comme moteur historique de '
                            'la croissance. Les présenter comme simplement contradictoires '
                            'fait perdre cet accord décisif.'),
                      ex='Les trois convergences sont précises. L’industrialisation est le '
                         'moteur central, et tous deux partent de la Révolution '
                         'industrielle anglaise. La croissance est une transformation '
                         'structurelle, qui implique urbanisation, modification de la '
                         'population active et changement des mentalités. Et la dynamique '
                         'est cumulative : décollage auto-entretenu chez Rostow, '
                         'rattrapage accéléré chez Gerschenkron.',
                      note='Les deux croient enfin à la possibilité du rattrapage, et aucun '
                           'ne défend une vision fataliste du sous-développement : c’est ce '
                           'que la stagnation séculaire viendra nuancer.'),
               'Rostow et Gerschenkron opposition et complementarite'),
    ))

# ======================================== 5. stagnation séculaire
C.zone('La stagnation seculaire remise en cause')
C.branche(
    'La stagnation séculaire',
    partie(
        'L’évolution récente des économies développées nuance fortement l’optimisme des '
        'théories du rattrapage. La stagnation séculaire désigne une croissance '
        'durablement faible, et le débat porte sur sa cause : l’offre ou la demande ?',
        ['Hansen formule le concept en 1938, puis il tombe dans l’oubli.',
         'Summers le réactive après 2008, et la crise fournit le tournant empirique.',
         'Gordon donne l’explication par l’offre : le ralentissement de la '
         'productivité.',
         'Summers et Krugman donnent celle par la demande : l’excès d’épargne. Le choix '
         'entre les deux commande la politique économique.']),
    'La stagnation seculaire remise en cause',
    schemas=['s4'],
    sous=(
        C.sous('Hansen, Summers et la généalogie du concept',
               auteur('L’expression stagnation séculaire est introduite en 1938 par Alvin '
                      'Hansen. Elle désigne une situation dans laquelle une économie '
                      'connaît une croissance durablement faible, et elle remet en cause la '
                      'croyance des Trente Glorieuses en un lien automatique entre progrès '
                      'technique et croissance forte.',
                      'Hansen observe à la fin des années 1930 un ralentissement de la '
                      'croissance démographique américaine, une insuffisance de '
                      'l’investissement privé, et une baisse des opportunités d’innovation '
                      'comparables à celles du XIXᵉ siècle. Le terme séculaire signifie que '
                      'la faiblesse serait durable, non conjoncturelle. La forte croissance '
                      'de l’après-guerre semble pourtant le démentir et le concept tombe '
                      'dans l’oubli. Le débat renaît au début des années 2010 avec Larry '
                      'Summers, qui constate après 2008 une croissance faible malgré des '
                      'taux d’intérêt très bas, un recours massif aux politiques monétaires '
                      'expansionnistes, et une difficulté persistante à relancer '
                      'l’investissement. En France, Daniel Cohen diffuse le concept et '
                      'souligne un paradoxe : les innovations numériques transforment nos '
                      'modes de vie sans générer de forte croissance — il parle d’une '
                      '« révolution industrielle sans croissance ».',
                      'L’idée centrale est donc que la croissance n’est ni automatique ni '
                      'éternelle. L’héritage est plus ancien encore : Ricardo avait déjà '
                      'envisagé un état stationnaire au début du XIXᵉ siècle, et malgré un '
                      'contexte différent on retrouve la même intuition.',
                      pts=['Hansen (1938) : le concept naît avec la crainte d’une croissance '
                           'durablement faible.',
                           'Summers (années 2010) : réactivation après la crise de 2008.',
                           'Daniel Cohen : une révolution industrielle sans croissance.'],
                      note='La crise de 2008 est le tournant : crise financière devenue '
                           'bancaire, boursière puis récession mondiale, elle marque une '
                           'rupture nette dans les trajectoires. Même lorsque la reprise '
                           'intervient, elle reste plus faible que lors des cycles '
                           'précédents, et les économies développées ne retrouvent pas leurs '
                           'rythmes d’avant-crise. Elle remet aussi en cause le modèle des '
                           'NTIC, auxquelles on prêtait une nouvelle phase d’expansion.'),
               'Alvin Hansen la naissance du concept'),
        C.sous('Gordon : l’explication par l’offre',
               auteur('Robert J. Gordon est l’auteur central de l’approche par l’offre : '
                      'pour lui, la faiblesse de la croissance s’explique par un '
                      'ralentissement des gains de productivité et par des faiblesses '
                      'structurelles de l’appareil productif.',
                      'Trois éléments composent son diagnostic. Une baisse de la '
                      'productivité, malgré la révolution numérique. Une faiblesse de '
                      'l’investissement productif. Et un ralentissement de l’innovation : '
                      'les innovations actuelles seraient moins transformatrices que celles '
                      'des grandes vagues passées. Gordon soutient que les technologies '
                      'numériques sont souvent économes en capital et en travail : elles '
                      'améliorent le confort et modifient les usages, mais génèrent peu de '
                      'gains de productivité comparables aux innovations antérieures — '
                      'électricité, moteur à combustion, assainissement. La croissance '
                      'potentielle des économies développées serait donc structurellement '
                      'plus faible.',
                      'Le résultat est qu’en l’absence même de choc conjoncturel, '
                      'l’économie serait condamnée à une croissance faible : baisse de '
                      'l’emploi, baisse de l’investissement et faiblesse de l’innovation '
                      'forment un cercle vicieux. Le problème ne viendrait donc pas d’un '
                      'manque de demande, mais de l’incapacité du système productif à '
                      'générer des gains de productivité.',
                      pts=['Approche par l’offre : la productivité ralentit.',
                           'Les innovations numériques sont moins transformatrices.',
                           'Cercle vicieux : emploi, investissement, innovation.']),
               'Robert Gordon le ralentissement de la productivite'),
        C.sous('Summers et Krugman : l’explication par la demande',
               meca('Pour Larry Summers et Paul Krugman, la faiblesse de la croissance '
                    's’explique par une insuffisance chronique de la demande, et notamment '
                    'par un excès d’épargne. Cinq mécanismes sont avancés, qui aboutissent '
                    'à un paradoxe.',
                    [('Les inégalités montent, ce qui accroît la part du revenu épargnée.',
                      'Parce que les ménages les plus riches épargnent une fraction plus '
                      'élevée de leur revenu.'),
                     ('L’épargne mondiale devient excédentaire, notamment dans certains '
                      'pays.',
                      'Parce que des pays à fort excédent courant placent leur épargne à '
                      'l’étranger.'),
                     ('L’investissement privé reste faible malgré des taux très bas.',
                      'Parce que les débouchés anticipés sont insuffisants : les ménages '
                      'consomment moins, et l’incertitude sur l’emploi favorise l’épargne '
                      'de précaution.'),
                     ('L’épargne abondante ne finance pas l’investissement productif.',
                      'Parce qu’elle alimente les marchés financiers et parfois des bulles '
                      'spéculatives, sans gains de croissance réels.')],
                    'Contrairement à la vision classique où l’épargne finance '
                    'l’investissement, l’excès d’épargne devient ici un frein à la '
                    'croissance. Même avec des taux d’intérêt très bas, l’investissement ne '
                    'repart pas fortement, ce qui traduit un déséquilibre durable entre '
                    'épargne désirée et investissement réalisé.',
                    hyp=['Si le problème est du côté de l’offre, il faut relancer la '
                         'recherche et développement, investir dans l’éducation et '
                         'favoriser l’innovation.',
                         'Si le problème est du côté de la demande, les politiques '
                         'monétaires seules sont insuffisantes et des politiques budgétaires '
                         'actives deviennent nécessaires.'],
                    pts=['Excès d’épargne, insuffisance de la demande.',
                         'L’épargne nourrit les marchés plutôt que l’investissement.',
                         'Le diagnostic commande le remède : offre ou demande.']),
               'La stagnation seculaire comme probleme de demande',
               schemas=['s4']),
        C.sous('Croissance potentielle, croissance effective et output gap',
               notion('La croissance potentielle est le rythme soutenable qu’une économie '
                      'peut atteindre lorsque ses facteurs de production sont pleinement '
                      'utilisés, sans générer d’inflation : sur 2009-2018, elle est estimée '
                      'à environ 0,8 % en France. La croissance effective est le taux '
                      'réellement constaté dans les statistiques, mesuré en volume. '
                      'L’output gap est leur différence.',
                      dist=('Croissance potentielle et croissance effective',
                            'La potentielle dépend de facteurs structurels — population '
                            'active, stock de capital, progrès technique — et évolue '
                            'lentement. L’effective dépend de facteurs conjoncturels — '
                            'demande, confiance, investissement, politiques, chocs '
                            'extérieurs — et est donc beaucoup plus volatile.'),
                      ex='Trois situations sont possibles. Output gap nul : l’économie est à '
                         'l’équilibre. Output gap positif : l’économie produit plus qu’elle '
                         'ne peut soutenir durablement, d’où pénuries de capacités, hausse '
                         'des salaires et risque d’inflation — c’est la surchauffe. Output '
                         'gap négatif : l’économie est en sous-activité, avec chômage et '
                         'capacités inutilisées.',
                      note='C’est cette notion qui permet de relier croissance, chômage et '
                           'inflation, et donc de distinguer un ralentissement conjoncturel '
                           'd’une stagnation structurelle.'),
               'La croissance effective la croissance observee'),
    ))

# ======================================== 6. comptabilité de la croissance
C.zone('Une approche macroeconomique heritee de Solow')
C.branche(
    'Décomposer la croissance : la PGF',
    partie(
        'Expliquer la croissance suppose de la décomposer. La méthode, héritée de Solow, '
        'consiste à mesurer ce qu’apportent le travail et le capital, puis à appeler PGF '
        'ce qui reste inexpliqué. Appliquée à la France des Trente Glorieuses, elle donne '
        'un résultat spectaculaire.',
        ['La méthode et ses auteurs viennent d’abord : Solow, puis Carré, Dubois et '
         'Malinvaud.',
         'La fonction de Cobb-Douglas et ses deux hypothèses fournissent l’outil.',
         'La décomposition de 1951-1973 livre le résultat : 60 % de la croissance vient '
         'de la PGF.',
         'Le résidu de Solow conclut sur ce que cette mesure dit — et ne dit pas.']),
    'Une approche macroeconomique heritee de Solow',
    schemas=['s5'],
    sous=(
        C.sous('La méthode : Solow, Carré, Dubois et Malinvaud',
               fait('À partir de 1945, la macroéconomie se développe et Robert Solow est '
                    'l’un des premiers à chercher à mesurer ce qui explique la croissance. '
                    'En France, Jean Carré, Paul Dubois et Edmond Malinvaud reprennent sa '
                    'méthode et publient en 1972 La croissance française, avec un objectif '
                    'précis : expliquer la forte croissance française des Trente '
                    'Glorieuses.',
                    'L’outil central est la fonction de production macroéconomique, qui '
                    'relie la production aux deux facteurs — travail et capital. '
                    'L’intérêt de la méthode est d’être soustractive : on mesure ce qu’on '
                    'peut attribuer à chaque facteur, puis on isole ce qui reste. Cela '
                    'permet de mesurer la contribution du capital, celle du travail, et '
                    'surtout d’isoler ce qui demeure inexpliqué — c’est ce résidu qui va '
                    'devenir le cœur de l’analyse de la croissance.',
                    pts=['La croissance française (1972), de Carré, Dubois et Malinvaud.',
                         'Période étudiée : 1951-1973, l’essentiel des Trente Glorieuses.',
                         'La méthode isole un résidu, elle ne l’explique pas.']),
               'Une approche macroeconomique heritee de Solow'),
        C.sous('La fonction de Cobb-Douglas',
               notion('Carré, Dubois et Malinvaud utilisent la fonction de Cobb-Douglas, '
                      'dans laquelle un paramètre représente l’efficacité globale de '
                      'l’économie. Elle repose sur deux hypothèses fondamentales : les '
                      'facteurs de production sont substituables, et les rendements '
                      'd’échelle sont constants.',
                      dist=('Substituabilité et complémentarité',
                            'La substituabilité signifie qu’on peut remplacer du travail '
                            'par du capital, ou l’inverse, ce qui reflète la possibilité de '
                            'modifier la combinaison productive. Cette hypothèse est '
                            'contestée : pour d’autres économistes, les facteurs sont '
                            'plutôt complémentaires — une machine sans travailleur ne '
                            'produit rien, un travailleur sans équipement produit peu, et '
                            'leur combinaison augmente la production plus que chacun '
                            'isolément.'),
                      ex='Les rendements d’échelle constants signifient que multiplier le '
                         'capital et le travail par deux multiplie la production par deux : '
                         'cette hypothèse permet de raisonner proprement sur la croissance '
                         'globale, sans effet de taille parasite.',
                      note='L’hypothèse de substituabilité est précisément celle que Solow '
                           'adoptera contre Harrod-Domar, où les facteurs sont '
                           'complémentaires et le coefficient de capital fixe.'),
               'Le choix de la fonction de Cobb Douglas'),
        C.sous('La décomposition et le résidu de Solow',
               meca('Appliquée à la France de 1951 à 1973, la méthode part d’un taux de '
                    'croissance annuel moyen de 5,2 % — un niveau exceptionnel, jamais '
                    'atteint avant ni retrouvé après — et le décompose en trois parts.',
                    [('L’augmentation du facteur travail explique 0,5 point de croissance.',
                      'Parce que la population active et l’emploi n’ont pas augmenté '
                      'massivement : la croissance ne vient pas du nombre de '
                      'travailleurs.'),
                     ('L’accumulation de capital fixe explique 1,5 point.',
                      'Parce que machines, infrastructures et équipements ont été '
                      'massivement accumulés pendant la reconstruction.'),
                     ('Il reste 3,1 points inexpliqués, appelés productivité globale des '
                      'facteurs.',
                      'Parce que c’est ce qui ne s’explique ni par le travail ni par le '
                      'capital : la productivité est toujours un rapport entre la '
                      'production et les facteurs.'),
                     ('Ces 3,1 points sont interprétés comme le progrès technique.',
                      'Parce qu’ils recouvrent une meilleure organisation du travail, des '
                      'innovations, des gains d’efficacité, l’apprentissage et la diffusion '
                      'des technologies.')],
                    'Le résultat est spectaculaire : environ 60 % de la croissance française '
                    'des Trente Glorieuses s’explique par la PGF — 3,1 sur 5,2. La '
                    'croissance ne vient donc pas principalement de l’accumulation des '
                    'facteurs, mais de l’efficacité avec laquelle ils sont employés.',
                    hyp=['Si l’on attribue correctement à la qualité du travail ce que la '
                         'méthode met dans le résidu, la part de la PGF diminue : c’est ce '
                         'que fera Lucas avec le capital humain.',
                         'Si les facteurs ne sont pas substituables, la décomposition '
                         'elle-même perd son fondement : la mesure dépend de la fonction '
                         'retenue.'],
                    pts=['5,2 % de croissance annuelle moyenne de 1951 à 1973.',
                         'Travail 0,5 ; capital 1,5 ; PGF 3,1.',
                         'Environ 60 % de la croissance vient de la PGF.'],
                    note='Solow parlait du progrès technique comme d’une manne tombée du '
                         'ciel : une richesse qui apparaît sans qu’on sache d’où elle '
                         'vient. D’autres diront plutôt que la PGF mesure surtout notre '
                         'ignorance — on sait qu’il y a de l’organisation, des compétences, '
                         'de la technologie et des institutions, mais on ne sait pas les '
                         'décomposer.'),
               'La productivite globale ou totale des facteurs',
               schemas=['s5']),
        C.sous('Croissance extensive et croissance intensive',
               notion('La croissance extensive résulte d’une augmentation quantitative des '
                      'facteurs de production : plus de travail, plus de capital. La '
                      'croissance intensive résulte d’une meilleure efficacité de ces '
                      'facteurs, c’est-à-dire de gains de productivité.',
                      dist=('Extensive et intensive',
                            'L’extensive ajoute des facteurs, l’intensive les emploie '
                            'mieux. La distinction est décisive parce que seule la seconde '
                            'améliore durablement le niveau de vie : ajouter des '
                            'travailleurs augmente le PIB total, augmenter la productivité '
                            'augmente le PIB par habitant.'),
                      ex='Le cours compare les pays sur 2010-2021 : croissance plutôt '
                         'intensive au Danemark et en Allemagne, plutôt extensive en France '
                         'et aux États-Unis. La nature de la croissance, et non seulement '
                         'son niveau, distingue donc les trajectoires nationales.'),
               'La croissance extensive quand le PIB augmente'),
    ))

# ======================================== 7. déterminants
C.zone('Le role cle de l investissement FBCF')
C.branche(
    'Les déterminants : capital, travail, productivité',
    partie(
        'Si la croissance vient surtout de la productivité, il faut savoir ce qui la '
        'produit. Cette partie examine l’investissement et l’intensité capitalistique, la '
        'quantité de travail et sa durée, puis la PGF elle-même et son effet sur les prix.',
        ['L’investissement et l’intensité capitalistique viennent d’abord.',
         'La quantité d’heures travaillées et la durée du travail complètent le facteur '
         'travail.',
         'La PGF est ensuite examinée pour elle-même : comment la mesurer, où vont ses '
         'gains.',
         'Les prix réels relatifs concluent, avec l’exemple de la bicyclette, en montrant '
         'où se voient réellement les gains de productivité.']),
    'Le role cle de l investissement FBCF',
    schemas=['s6'],
    sous=(
        C.sous('Investissement et intensité capitalistique',
               notion('La formation brute de capital fixe est le canal par lequel le '
                      'capital s’accumule. L’intensité capitalistique, rapport du capital '
                      'au travail, mesure la quantité de capital dont dispose chaque '
                      'travailleur : c’est le deuxième déterminant de la productivité du '
                      'travail.',
                      dist=('Investissement de capacité et investissement de productivité',
                            'Un investissement peut ajouter des capacités à technique '
                            'inchangée, ce qui relève de la croissance extensive ; ou '
                            'incorporer une technique nouvelle, ce qui élève l’intensité '
                            'capitalistique et la productivité. Le même montant de FBCF n’a '
                            'donc pas le même effet selon ce qu’il achète.'),
                      ex='La productivité horaire du travail dépend de trois déterminants '
                         'que le cours énumère : la quantité d’heures travaillées, '
                         'l’intensité capitalistique, et le progrès technique mesuré par la '
                         'PGF, auxquels s’ajoutent la qualification et l’organisation du '
                         'travail.'),
               'Intensite capitalistique et croissance'),
        C.sous('La quantité de travail et sa durée',
               fait('La contribution du facteur travail se décompose en deux éléments : le '
                    'nombre de personnes en emploi, et le nombre d’heures travaillées par '
                    'personne. L’évolution historique en France et en Occident montre une '
                    'baisse continue de la durée du travail — les congés payés passant à '
                    'cinq semaines depuis 1982.',
                    'Le cours illustre la mesure du facteur travail par le cas de '
                    'l’apprentissage, qui montre à quel point les statistiques d’emploi '
                    'doivent être maniées avec prudence. Le nombre d’apprentis passe '
                    'd’environ 400 000 à plus d’un million en 2024, sous l’effet de primes '
                    'massives aux entreprises, d’exonérations de cotisations et d’un '
                    'élargissement des conditions, dans un contexte de chômage élevé des '
                    'jeunes. Or l’apprenti est comptabilisé dans l’emploi, travaille moins '
                    'qu’un salarié classique et est encore en formation : la hausse de '
                    'l’emploi mesurée n’équivaut donc pas à une hausse équivalente du '
                    'volume de travail. S’ouvre alors un débat budgétaire, autour de '
                    'l’effet d’aubaine : lorsque l’aide finance une embauche qui aurait eu '
                    'lieu de toute façon, elle constitue un simple transfert financier.',
                    pts=['Apprentis : d’environ 400 000 à plus d’un million en 2024.',
                         'Trois leviers : primes, exonérations, élargissement des '
                         'conditions.',
                         'Effet d’aubaine : un problème de ciblage, pas de principe.'],
                    note='Le débat se tient entre deux lectures : aides mal ciblées et coût '
                         'budgétaire important d’un côté ; investissement en capital '
                         'humain, meilleure insertion des jeunes et réduction future du '
                         'chômage de l’autre.'),
               'Le nombre d heures travaillees'),
        C.sous('La PGF et le partage de ses gains',
               notion('La PGF mesure le progrès technique, mais par résidu : c’est ce que '
                      'la croissance doit à autre chose qu’au volume des facteurs. La '
                      'question économiquement décisive est celle du partage de ses gains, '
                      'qui peuvent prendre quatre destinations.',
                      dist=('Mesurer et expliquer',
                            'La PGF est une mesure par soustraction : elle enregistre un '
                            'écart sans en identifier la source. C’est précisément ce que '
                            'les théories de la croissance endogène chercheront à corriger '
                            'en endogénéisant le progrès technique.'),
                      ex='Les gains de productivité peuvent aller à la hausse des salaires, '
                         'à la hausse des profits, à la baisse des prix et des coûts, ou '
                         'aux recettes de l’État. Le partage n’est donc pas technique mais '
                         'social, et il détermine qui bénéficie de la croissance.',
                      note='La croissance intensive repose largement sur ces gains, dont le '
                           'cours relève aussi les contreparties : certaines professions '
                           'sont particulièrement concernées par l’intensification, avec '
                           'des effets sur la santé au travail.'),
               'La PGF mesurer le progres technique'),
        C.sous('Prix réels relatifs : l’exemple de la bicyclette',
               notion('Pour mesurer ce que le progrès technique change réellement, il faut '
                      'raisonner en prix réel relatif et non en prix nominal. Le prix réel '
                      'relatif d’un bien est son prix rapporté au niveau général des prix '
                      'ou au pouvoir d’achat : il dit combien de temps de travail il faut '
                      'pour l’acquérir.',
                      dist=('Prix nominal et prix réel relatif',
                            'Le prix nominal d’un bien peut augmenter alors que son prix '
                            'réel relatif s’effondre, parce que les revenus ont augmenté '
                            'davantage. Le cours relève que les ménages raisonnent souvent '
                            'en prix nominaux, ce qui les conduit à sous-estimer les gains '
                            'de pouvoir d’achat.'),
                      ex='L’exemple de la bicyclette, repris de Thomas Piketty, est le plus '
                         'parlant : le prix nominal d’un vélo a monté, mais le nombre '
                         'd’heures de travail nécessaires pour l’acheter s’est effondré. '
                         'C’est là que se lit la PGF : dans l’accessibilité des biens, non '
                         'dans l’étiquette.',
                      note='Le double effet du progrès technique explique pourquoi la baisse '
                           'des prix n’est pas immédiate : à court terme, le brevet place '
                           'l’innovateur en monopole temporaire et le prix de lancement est '
                           'élevé ; la baisse n’intervient qu’avec la diffusion massive et '
                           'les économies d’échelle.'),
               'Prix nominaux prix reels et prix relatifs',
               schemas=['s6']),
    ))

# ======================================== 8. Draghi, brevet, concurrence
C.zone('Un retard face aux grandes puissances')
C.branche(
    'Productivité, compétitivité et innovation',
    partie(
        'Le ralentissement européen de la productivité pose un problème de compétitivité, '
        'que le rapport Draghi diagnostique et cherche à traiter. La partie examine '
        'ensuite ce qui bloque l’innovation : le brevet, mal employé, et l’insuffisance de '
        'concurrence.',
        ['Le retard européen est d’abord établi, et son lien avec la compétitivité.',
         'Le rapport Draghi en donne le diagnostic et les trois leviers.',
         'Le brevet montre que l’innovation ne fait pas baisser les prix immédiatement.',
         'Les brevets défensifs et les coûts de transaction concluent : le droit de '
         'propriété peut freiner l’innovation qu’il devait encourager.']),
    'Un retard face aux grandes puissances',
    schemas=['s7'],
    sous=(
        C.sous('Le retard européen de productivité',
               fait('Depuis les années 2010, les États-Unis enregistrent des gains de '
                    'productivité plus élevés, la Chine progresse rapidement grâce à '
                    'l’investissement massif et à la montée en gamme, et l’Europe connaît '
                    'un ralentissement durable. Ce différentiel se traduit par un risque de '
                    'perte de compétitivité.',
                    'Le lien est direct, et le cours le détaille. La compétitivité est la '
                    'capacité d’un pays à gagner des parts de marché et à maintenir son '
                    'niveau de vie ; elle peut être compétitivité-prix, par la production à '
                    'moindre coût, ou compétitivité hors prix, par la qualité, '
                    'l’innovation et la technologie. Or une hausse de productivité permet '
                    'de réduire les coûts unitaires ou d’améliorer la qualité à prix '
                    'constant : elle agit donc sur les deux formes de compétitivité à la '
                    'fois. La productivité est pour cette raison un déterminant central de '
                    'la compétitivité, et son ralentissement une menace stratégique.',
                    pts=['États-Unis : gains de productivité plus élevés.',
                         'Chine : investissement massif et montée en gamme.',
                         'La productivité agit sur la compétitivité-prix et hors prix.']),
               'Un retard face aux grandes puissances'),
        C.sous('Le rapport Draghi (2024)',
               auteur('Face au décrochage, la Commission européenne demande une analyse '
                      'approfondie : c’est le rapport Draghi de 2024. Mario Draghi '
                      'identifie trois problèmes majeurs — une demande insuffisante, des '
                      'structures trop rigides, un déficit d’investissement — et propose '
                      'une stratégie mixte.',
                      'Le diagnostic s’enchaîne logiquement. Les marchés sont fragmentés et '
                      'les débouchés limités à l’échelle nationale : sans perspective de '
                      'marché élargi, les entreprises investissent moins, innovent moins et '
                      'voient leur productivité stagner. La complexité réglementaire, la '
                      'superposition des normes nationales et européennes et la bureaucratie '
                      'freinent l’initiative et la prise de risque. Et le retard en '
                      'recherche et développement, le sous-investissement technologique et '
                      'la fragmentation des marchés de capitaux privent l’innovation de son '
                      'financement. Les trois leviers proposés y répondent terme à terme : '
                      'construire un véritable marché européen des capitaux, l’Europe ayant '
                      'une monnaie unique mais pas un marché des capitaux intégré ; '
                      'simplifier la réglementation, dans une logique plutôt libérale ; et '
                      'lancer un plan massif d’investissement européen d’environ '
                      '800 milliards d’euros par an, ciblé sur l’innovation, la transition '
                      'énergétique et les technologies — dimension nettement keynésienne.',
                      'Le raisonnement rejoint une intuition d’Adam Smith : plus le marché '
                      'est vaste, plus la spécialisation est poussée, plus la productivité '
                      'augmente. Draghi la transpose à l’échelle européenne, et '
                      'l’intégration devient ainsi un levier direct de productivité.',
                      pts=['Trois problèmes : demande, rigidités, investissement.',
                           'Plan d’investissement d’environ 800 milliards d’euros par an.',
                           'Marché élargi, donc économies d’échelle et productivité '
                           'accrue.']),
               'Le rapport Draghi',
               schemas=['s7']),
        C.sous('Innovation, brevet et prix',
               meca('Innover ne fait pas baisser les prix immédiatement : le cours établit '
                    'le contraire, et en tire un enchaînement en quatre temps qui explique '
                    'pourquoi la baisse n’intervient que plus tard.',
                    [('L’entreprise engage des coûts importants pour innover.',
                      'Parce que la recherche et développement et l’investissement '
                      'précèdent toute recette.'),
                     ('Elle protège son innovation par un brevet.',
                      'Parce que sans protection, l’imitation lui retirerait le bénéfice de '
                      'son investissement.'),
                     ('Le brevet la place temporairement en situation de monopole.',
                      'Parce qu’il lui donne l’exclusivité d’exploitation : elle peut '
                      'répercuter le coût du brevet sur le prix.'),
                     ('Le nouveau produit est donc cher au lancement.',
                      'Parce que le prix reflète à la fois le coût de la R&D et '
                      'l’absence de concurrence.'),
                     ('La diffusion fait ensuite baisser le coût unitaire.',
                      'Parce que la production augmente, la taille des unités s’élargit et '
                      'les rendements croissent : ce sont les économies d’échelle.')],
                    'La baisse des prix intervient donc après la diffusion massive, et non '
                    'au moment de l’invention. Le progrès technique a ainsi un double '
                    'effet : hausse possible des prix à court terme, du fait du brevet et '
                    'du monopole, puis baisse à mesure que l’innovation se diffuse. Les '
                    'exemples historiques sont constants : premiers téléviseurs, premiers '
                    'téléphones, premières automobiles.',
                    hyp=['Si la taille critique de production n’est jamais atteinte, '
                         'l’innovation reste chère et ne se diffuse pas : atteindre cette '
                         'taille est indispensable pour la rentabiliser.',
                         'Si le brevet est prolongé ou contourné pour durer, la phase de '
                         'baisse des prix est reportée : la durée de la protection est le '
                         'paramètre décisif.'],
                    pts=['Innovation n’égale pas baisse immédiate des prix.',
                         'Le brevet crée un monopole temporaire.',
                         'La baisse vient de la diffusion et des économies d’échelle.']),
               'Innovation brevet et prix pourquoi innover ne fait pas toujours'),
        C.sous('Brevets défensifs et coûts de transaction',
               notion('La fonction économique normale du brevet est de rendre rentable '
                      'l’investissement en recherche. Mais certaines entreprises déposent '
                      'des brevets défensifs, non pour exploiter une invention mais pour '
                      'empêcher les autres de le faire. S’y ajoutent des coûts de '
                      'transaction élevés, liés à la nécessité d’obtenir des autorisations '
                      'multiples.',
                      dist=('Brevet offensif et brevet défensif',
                            'Le premier protège une exploitation réelle et rémunère une '
                            'innovation ; le second bloque un terrain sans l’exploiter. '
                            'L’instrument est le même, la fonction économique est '
                            'opposée — dans un cas il encourage l’innovation, dans l’autre '
                            'il la freine.'),
                      ex='L’importance de la concurrence est le corollaire : les positions '
                         'dominantes engendrent des rentes, et une firme installée peut '
                         'préférer protéger sa rente plutôt qu’innover. C’est l’argument '
                         'qu’Aghion développera avec la destruction créatrice.'),
               'Les brevets defensifs'),
    ))

# ======================================== 9. trois secteurs
C.zone('L intuition centrale de Clark et Fourastie')
C.branche(
    'Des trois secteurs à l’hyper-industrie',
    partie(
        'Les gains de productivité ne transforment pas seulement le niveau de production : '
        'ils déplacent les emplois d’un secteur à l’autre. Cette partie suit ce '
        'déplacement — loi des trois secteurs, déversement, désindustrialisation — jusqu’à '
        'la thèse de Veltz sur la société hyper-industrielle.',
        ['Clark et Fourastié posent le principe : la productivité transforme la structure '
         'de l’emploi.',
         'La loi des trois secteurs l’applique secteur par secteur.',
         'Sauvy formule le mécanisme de déversement, et sa limite contemporaine.',
         'La désindustrialisation est ensuite précisée statistiquement, et Veltz en '
         'propose une relecture.']),
    'L intuition centrale de Clark et Fourastie',
    schemas=['s8'],
    sous=(
        C.sous('Clark, Fourastié et la loi des trois secteurs',
               auteur('Colin Clark, dans Les conditions du progrès économique (1941), et '
                      'Jean Fourastié, dans Le grand espoir du XXᵉ siècle (1949), partagent '
                      'la même idée : la productivité progresse à des rythmes différents '
                      'selon les secteurs, et ces écarts expliquent la transformation de '
                      'la structure de l’emploi.',
                      'Le mécanisme logique tient en trois propositions. Si la productivité '
                      'augmente très vite dans un secteur, on peut produire autant ou plus '
                      'avec moins de travailleurs. Si, en plus, la demande pour ce secteur '
                      'n’augmente pas fortement, l’emploi y baisse. La main-d’œuvre libérée '
                      'se déplace alors vers d’autres secteurs. Appliqué aux trois secteurs, '
                      'ce raisonnement donne la loi des trois secteurs. Dans l’agriculture, '
                      'les gains de productivité sont très élevés tandis que la demande '
                      'alimentaire est peu élastique : la production augmente mais l’emploi '
                      'chute, d’où l’exode rural. Dans l’industrie, deux phases se '
                      'succèdent : industrialisation, où productivité et demande élevées '
                      'créent massivement des emplois ; puis automatisation, où la '
                      'productivité continue de croître avec moins de travailleurs, d’où le '
                      'recul de l’emploi industriel. Dans les services, la productivité est '
                      'structurellement faible — un coiffeur ne peut pas coiffer deux têtes '
                      'à la fois, le temps relationnel du soin et de l’éducation est '
                      'incompressible — tandis que la demande croît avec le niveau de vie : '
                      'l’emploi tertiaire augmente donc mécaniquement.',
                      'La croissance moderne ne modifie donc pas seulement le niveau de '
                      'production, elle transforme la répartition des actifs entre secteurs. '
                      'C’est la formulation à retenir, parce qu’elle fait du changement '
                      'structurel une conséquence de la productivité, et non un phénomène '
                      'séparé.',
                      pts=['Clark (1941) et Fourastié (1949).',
                           'Trois variables : productivité, demande, emploi.',
                           'Tertiarisation : productivité faible et demande croissante.']),
               'La loi des trois secteurs'),
        C.sous('Sauvy et la théorie du déversement',
               auteur('Alfred Sauvy, dans La machine et le chômage (1980), explique la '
                      'transformation sectorielle par le déversement : les gains de '
                      'productivité dans un secteur libèrent de la main-d’œuvre, qui se '
                      'déverse vers un autre secteur. La chaîne historique est double — '
                      'de l’agriculture vers l’industrie, puis de l’industrie vers les '
                      'services.',
                      'Sauvy répond à une idée répandue : les machines détruisent l’emploi. '
                      'Il montre au contraire que le progrès technique détruit des emplois '
                      'dans certains secteurs mais en crée dans d’autres. Le chômage ne '
                      'vient donc pas mécaniquement des machines, mais des difficultés '
                      'd’adaptation de l’économie : délais de reconversion, inadéquation '
                      'des qualifications, immobilité géographique. La tertiarisation est '
                      'dans cette lecture la conséquence logique de gains de productivité '
                      'inégaux et de la réallocation de la main-d’œuvre.',
                      'La grande limite de la théorie aujourd’hui est une question '
                      'nouvelle que le cours formule explicitement : après le tertiaire, où '
                      'va l’emploi ? Le déversement supposait un secteur d’accueil à faible '
                      'productivité et forte demande ; si l’automatisation atteint les '
                      'services, le mécanisme perd sa destination.',
                      pts=['La machine et le chômage (1980).',
                           'Deux déversements : agriculture vers industrie, industrie vers '
                           'services.',
                           'Le chômage vient des difficultés d’adaptation, non des '
                           'machines.']),
               'Sauvy La machine et le chomage'),
        C.sous('Désindustrialisation : le faux déclin',
               fait('Depuis les années 1980, on observe une baisse de la part de l’emploi '
                    'industriel et une hausse continue de l’emploi tertiaire. En France, '
                    'les ordres de grandeur à connaître sont 2 à 3 % de la population '
                    'active dans l’agriculture, 19 à 20 % dans l’industrie et la '
                    'construction — environ 18 % pour l’industrie seule — et 77 % dans le '
                    'tertiaire.',
                    'Le cours insiste sur la précision du vocabulaire. '
                    'L’industrialisation est la place croissante de l’industrie dans '
                    'l’économie ; la tertiarisation, la montée des services dans l’emploi '
                    'et la valeur ajoutée ; la désindustrialisation, la baisse de la part de '
                    'l’industrie dans l’emploi total — ce qui ne signifie pas la '
                    'disparition de la production industrielle ni l’effondrement des '
                    'capacités productives. Deux mécanismes expliquent d’ailleurs un faux '
                    'déclin statistique. Les gains de productivité industriels réduisent '
                    'l’emploi à production constante. Et l’externalisation transfère au '
                    'tertiaire des activités qui servent l’industrie : comptabilité, '
                    'ressources humaines, informatique, maintenance, centres d’appels, '
                    'logistique, services administratifs. S’y ajoute la mondialisation avec '
                    'les délocalisations, qu’il faut distinguer de l’externalisation.',
                    pts=['France : environ 18 % dans l’industrie, 77 % dans le '
                         'tertiaire.',
                         'Trois causes : productivité, externalisation, délocalisation.',
                         'Désindustrialisation ne veut pas dire fin de la production '
                         'industrielle.']),
               'Desindustrialisation externalisation et tertiarisation',
               schemas=['s8']),
        C.sous('Veltz : la société hyper-industrielle',
               auteur('Pierre Veltz, dans La société hyper-industrielle (2017), critique '
                      'l’idée dominante selon laquelle nous serions entrés dans une société '
                      'post-industrielle. Selon lui, l’industrie n’a pas disparu : elle '
                      's’est transformée, intégrée au numérique, et renforcée.',
                      'La thèse qu’il conteste s’appuie sur trois constats réels — montée '
                      'du tertiaire à 70-80 % de l’emploi en France, recul de l’emploi '
                      'industriel, développement massif du numérique — dont on tire '
                      'l’idée de dématérialisation et de fin de l’industrie. Veltz répond '
                      'que le numérique n’est pas immatériel : il repose sur des câbles '
                      'sous-marins qui portent environ 98 % des flux mondiaux, des data '
                      'centers énergivores, des métaux rares et des infrastructures '
                      'électriques massives. La dématérialisation cache donc une matérialité '
                      'renforcée. D’où son concept : plus l’économie semble immatérielle, '
                      'plus elle dépend d’infrastructures industrielles lourdes — '
                      'l’industrie structure les flux mondiaux, fournit les équipements du '
                      'numérique et organise les réseaux logistiques. Le numérique est une '
                      'industrie cachée.',
                      'La conséquence est un brouillage des frontières. L’industrie devient '
                      'servicielle : Michelin vend des kilomètres parcourus, Airbus des '
                      'heures de vol, les industriels vendent maintenance, contrats d’usage '
                      'et solutions globales. Et les services deviennent industriels, '
                      'standardisés et organisés en systèmes intégrés. La part de '
                      'l’industrie dans la valeur ajoutée mondiale reste d’ailleurs stable.',
                      pts=['La société hyper-industrielle (2017).',
                           'Câbles sous-marins : environ 98 % des flux mondiaux.',
                           'Industrie servicielle et services industriels.']),
               'La societe hyper industrielle'),
    ))

# ======================================== 10. inégalités
C.zone('Les outils de mesure des inegalites')
C.branche(
    'Croissance et inégalités',
    partie(
        'La croissance se répartit, et sa répartition se mesure. Cette partie passe en '
        'revue les instruments — rapport interdécile, coefficient de Palma, coefficient de '
        'Gini — puis les deux grandes thèses : la courbe de Kuznets et la courbe de '
        'l’éléphant de Milanovic.',
        ['Le rapport interdécile vient d’abord : simple, mais aveugle au sommet.',
         'Le coefficient de Palma corrige ce défaut en isolant les extrêmes.',
         'Le coefficient de Gini et la courbe de Lorenz donnent une mesure synthétique.',
         'Kuznets propose ensuite une trajectoire en U inversé, et Milanovic la '
         'géographie mondiale des gains.']),
    'Les outils de mesure des inegalites',
    schemas=['s9'],
    sous=(
        C.sous('Le rapport interdécile',
               notion('Le rapport interdécile D9/D1 compare le niveau de vie au-dessus '
                      'duquel se situent les 10 % les plus aisés à celui en dessous duquel '
                      'se situent les 10 % les plus modestes. Les déciles partagent la '
                      'population en dix groupes de taille égale, classés par niveau de '
                      'vie.',
                      dist=('Rapport interdécile et coefficient de Gini',
                            'Le rapport interdécile compare deux points de la '
                            'distribution ; le Gini résume toute la distribution en un '
                            'nombre. Le premier est plus intuitif et plus facile à '
                            'interpréter politiquement, le second plus complet.'),
                      ex='Trois limites sont relevées. Il ignore les inégalités '
                         'intermédiaires, entre D2 et D8. Il ne saisit pas l’explosion du '
                         'sommet, puisqu’il s’arrête au neuvième décile et laisse de côté '
                         'le top 1 %. Et c’est un indicateur partiel, qui ne dit rien de la '
                         'forme générale de la distribution.',
                      note='Son intérêt reste double : outil de suivi temporel, parce qu’il '
                           'se calcule de la même façon année après année, et pertinence '
                           'politique, parce qu’il est immédiatement compréhensible.'),
               'Le rapport interdecile'),
        C.sous('Le coefficient de Palma',
               notion('Le coefficient de Palma rapporte la part du revenu détenue par les '
                      '10 % les plus riches à celle détenue par les 40 % les plus pauvres. '
                      'Son idée centrale est que la classe moyenne — les cinq déciles '
                      'intermédiaires — capte une part relativement stable du revenu, de '
                      'sorte que les variations d’inégalité se jouent aux extrêmes.',
                      dist=('Palma et interdécile',
                            'Le rapport interdécile compare deux seuils, le Palma compare '
                            'deux masses de revenu. Il est donc plus sensible aux '
                            'inégalités contemporaines, qui se concentrent au sommet, et le '
                            'cours le juge plus pertinent que D9/D1 aujourd’hui.'),
                      ex='Sa lecture politique est immédiate : il dit combien de fois le '
                         'dixième le plus riche pèse autant que les quatre dixièmes les '
                         'plus pauvres. Sa limite est de rester un rapport entre deux '
                         'groupes, qui ne décrit pas la distribution entière.'),
               'Le coefficient de Palma'),
        C.sous('Gini, Lorenz et leurs limites',
               notion('La courbe de Lorenz représente la part cumulée du revenu détenue par '
                      'la part cumulée de la population : la diagonale correspond à '
                      'l’égalité parfaite, et plus la courbe s’en écarte, plus les '
                      'inégalités sont fortes. Le coefficient de Gini mesure cet écart, '
                      'entre 0 — égalité parfaite — et 1 — inégalité maximale.',
                      dist=('Inégalités de revenus et de patrimoine',
                            'Le cours souligne que le Gini des patrimoines est '
                            'systématiquement plus élevé que celui des revenus : le '
                            'patrimoine se transmet et s’accumule, le revenu se '
                            'redistribue. Comparer deux Gini sans préciser l’assiette n’a '
                            'donc pas de sens.'),
                      ex='Trois limites sont relevées : il est peu intuitif, puisqu’un '
                         'chiffre entre 0 et 1 ne se traduit pas spontanément en réalité '
                         'sociale ; il ne montre pas où se situent les écarts dans la '
                         'distribution ; et il est insensible aux dynamiques internes '
                         'fines, deux distributions différentes pouvant donner le même '
                         'Gini.'),
               'Le coefficient de Gini'),
        C.sous('La courbe de Kuznets',
               auteur('Simon Kuznets formule en 1955 l’hypothèse d’une relation en U '
                      'inversé entre développement et inégalités : au début du '
                      'développement les inégalités augmentent, puis elles finissent par '
                      'diminuer.',
                      'Les mécanismes explicatifs se succèdent. Dans la phase de hausse, '
                      'l’industrialisation concentre les revenus : les écarts se creusent '
                      'entre secteurs — agriculture et industrie — et entre qualifications. '
                      'Dans la phase de baisse, plusieurs forces jouent en sens inverse : '
                      'la généralisation de l’éducation, l’extension de la protection '
                      'sociale, la fiscalité redistributive et la réduction des écarts '
                      'sectoriels. La courbe suggère donc que les inégalités sont un coût '
                      'transitoire du développement.',
                      'Les limites sont décisives. La période de baisse correspond à des '
                      'choix politiques — fiscalité, protection sociale — et non à une loi '
                      'économique : c’est le rôle décisif des choix politiques que relève le '
                      'cours. Et les faits contemporains démentent la trajectoire : hausse '
                      'des inégalités de revenus, forte concentration des patrimoines, '
                      'explosion du top 1 %.',
                      pts=['Hypothèse de 1955 : une courbe en U inversé.',
                           'Hausse par l’industrialisation, baisse par l’éducation et la '
                           'redistribution.',
                           'Démenti contemporain : le top 1 % explose.']),
               'La theorie de la courbe de Kuznets'),
        C.sous('Milanovic et la courbe de l’éléphant',
               auteur('Branko Milanovic, dans Global Inequality (2016), met en évidence un '
                      'paradoxe : les inégalités entre pays diminuent, mais les inégalités '
                      'à l’intérieur des pays augmentent. Convergence entre pays développés '
                      'et émergents, divergence au sein des sociétés nationales.',
                      'La courbe de l’éléphant porte en abscisse la population mondiale '
                      'classée par revenu initial, et en ordonnée le taux de croissance du '
                      'revenu réel, mesuré en termes réels et en parité de pouvoir '
                      'd’achat — les résultats ne sont donc biaisés ni par l’inflation ni '
                      'par les taux de change. Trois groupes apparaissent. Les plus pauvres '
                      'du monde, point A, avec une croissance d’environ 15 % : ils '
                      'bénéficient peu de la mondialisation. La classe moyenne des pays '
                      'émergents, point B, avec 70 à 80 % de croissance, essentiellement en '
                      'Chine, en Inde et en Asie : ce sont les grands gagnants, et cela '
                      'explique la réduction des inégalités entre pays. Le top 1 % mondial, '
                      'point C, avec environ 60 % : la moitié de cette élite est '
                      'américaine, et l’on voit monter une ploutocratie mondiale. Entre '
                      'les deux, les classes moyennes occidentales, autour du 80ᵉ percentile '
                      'mondial, connaissent une croissance proche de zéro, d’où un '
                      'sentiment de déclassement qui explique la montée des tensions '
                      'sociales et politiques.',
                      'Milanovic ajoute une inégalité plus fondamentale encore : la rente de '
                      'citoyenneté. L’inégalité majeure provient aujourd’hui du lieu de '
                      'naissance, naître dans un pays riche procurant un revenu '
                      'structurellement plus élevé et un meilleur accès aux opportunités. '
                      'La nationalité devient ainsi un facteur central d’inégalité '
                      'mondiale.',
                      pts=['Global Inequality (2016).',
                           'A : + 15 % ; B : + 70 à 80 % ; C : environ + 60 %.',
                           'Classes moyennes occidentales : croissance proche de zéro.'],
                      note='La distinction entre gains relatifs et gains absolus nuance le '
                           'tableau : en pourcentage les classes moyennes émergentes '
                           'gagnent le plus, mais en valeur absolue le top 1 % capte la plus '
                           'grande part du surplus mondial.'),
               'La these centrale de Milanovic',
               schemas=['s9']),
    ))

# ======================================== 11. modèles
C.zone('HARROD DOMAR')
C.branche(
    'Les modèles de la croissance',
    partie(
        'Quatre générations de modèles se succèdent, et chacun répond au précédent : la '
        'croissance est-elle instable, auto-équilibrante, ou produite par l’économie '
        'elle-même ? La question décisive est le statut du progrès technique — exogène ou '
        'endogène.',
        ['Harrod-Domar posent une croissance instable, sur le fil du rasoir.',
         'Solow y répond par la substituabilité et obtient une convergence vers un état '
         'stationnaire.',
         'Lucas, Barro et Romer endogénéisent le progrès technique : capital humain, '
         'capital public, idées.',
         'Aghion conclut avec la destruction créatrice, et Banerjee et Duflo avec la '
         'mauvaise allocation des ressources.']),
    'HARROD DOMAR',
    schemas=['s10'],
    sous=(
        C.sous('Harrod-Domar : la croissance sur le fil du rasoir',
               auteur('Roy Harrod, dans un article de 1939 repris en 1948, et Evsey Domar, '
                      'dans un article de 1947, proposent un modèle post-keynésien. Ayant '
                      'vécu la crise de 1929, ils contestent l’idée néoclassique selon '
                      'laquelle les marchés sont naturellement à l’équilibre, et veulent '
                      'montrer que la croissance est structurellement instable.',
                      'Pour eux, la croissance est une question de demande plutôt que '
                      'd’offre : les entreprises produisent si elles anticipent vendre, et '
                      'l’investissement dépend des débouchés. La variable centrale est donc '
                      'l’investissement, qui a un double effet. Un effet revenu, par le '
                      'multiplicateur d’investissement, qui agit sur la demande. Et un effet '
                      'de capacité, qui accroît la capacité de production. Pour qu’il y ait '
                      'croissance équilibrée, il faut que ces deux effets se compensent '
                      'exactement. Or le coefficient de capital — la quantité de capital '
                      'nécessaire pour produire une unité — est supposé constant à court '
                      'terme, les facteurs étant complémentaires et non substituables : '
                      'pour produire plus, il faut proportionnellement plus de capital, et '
                      'l’on ne peut pas compenser un manque de capital par plus de travail. '
                      'L’économie est donc structurellement rigide.',
                      'Le chemin de la croissance équilibrée est pour cette raison très '
                      'étroit et relève du hasard : c’est l’image du fil du rasoir. La '
                      'croissance n’est pas auto-stabilisatrice, et elle dépend de variables '
                      'exogènes.',
                      pts=['Harrod (1939) et Domar (1947), approche post-keynésienne.',
                           'Double effet de l’investissement : revenu et capacité.',
                           'Coefficient de capital constant, facteurs complémentaires.'],
                      note='Les impasses relevées par le cours sont de trois types : un '
                           'taux d’épargne trop élevé, un taux d’épargne trop faible, ou un '
                           'désalignement démographique. Dans tous les cas, l’économie '
                           's’écarte du sentier équilibré sans y revenir seule, d’où la '
                           'nécessité d’une intervention de l’État.'),
               'HARROD DOMAR'),
        C.sous('Solow : convergence et état stationnaire',
               auteur('Robert Solow, dans A Contribution to the Theory of Economic Growth '
                      '(1956), propose une réponse néoclassique : il cherche une théorie où '
                      'la croissance de long terme est stable et équilibrée, contrairement '
                      'au fil du rasoir de Harrod-Domar. Pour l’obtenir, il change les '
                      'hypothèses.',
                      'Là où Harrod-Domar supposaient des facteurs complémentaires et un '
                      'coefficient de capital fixe, Solow suppose des facteurs '
                      'substituables, une productivité marginale décroissante du capital, '
                      'des rendements d’échelle constants, la concurrence pure et parfaite, '
                      'l’égalité de l’épargne et de l’investissement, un progrès technique '
                      'exogène et des prix flexibles. Il raisonne par tête : la production '
                      'par travailleur croît avec le capital par travailleur, mais de moins '
                      'en moins vite, puisque la fonction est concave. L’épargne finance '
                      'l’investissement, mais une partie de celui-ci sert seulement à '
                      'remplacer le capital usé — l’amortissement, qui croît '
                      'proportionnellement au stock. L’état stationnaire est le niveau de '
                      'capital par tête où l’investissement compense exactement l’usure : '
                      'si l’investissement est insuffisant, le capital par tête diminue et '
                      'l’on y revient. L’économie converge donc naturellement vers cet '
                      'état, où la croissance du niveau de vie par tête s’éteint si rien ne '
                      'change.',
                      'On peut repousser l’état stationnaire — par un taux d’épargne plus '
                      'élevé, par le progrès technique — et le modèle implique une '
                      'convergence conditionnelle : les pays à faible capital par tête ont '
                      'un rendement du capital plus élevé, donc rattrapent plus vite. La '
                      'limite centrale est que le moteur ultime est le progrès technique, '
                      'mais qu’il reste exogène : le modèle le mesure sans l’expliquer.',
                      pts=['A Contribution to the Theory of Economic Growth (1956).',
                           'Facteurs substituables, rendements décroissants du capital.',
                           'Convergence conditionnelle, progrès technique exogène.'],
                      note='Chez Solow, la croissance de long terme ne dépend pas '
                           'structurellement de l’État : les mécanismes de marché assurent '
                           'la coordination. C’est précisément ce que la croissance endogène '
                           'va remettre en cause.'),
               'Robert Solow A Contribution to the Theory',
               schemas=['s10']),
        C.sous('Lucas, Barro, Romer : la croissance endogène',
               auteur('Dans les années 1980, le progrès technique exogène de Solow devient '
                      'le problème central : d’où vient la croissance durable ? Trois '
                      'réponses l’endogénéisent. Lucas (1988) par le capital humain, Barro '
                      'par le capital public, Romer par les idées.',
                      'Lucas fait de l’accumulation du capital humain le moteur de la '
                      'croissance. La notion, popularisée par Gary Becker dans les années '
                      '1960, désigne le stock de caractéristiques physiques et '
                      'intellectuelles incorporées aux individus : il ne s’agit plus de la '
                      'quantité de travail mais de sa qualité, mesurée notamment par la '
                      'formation et l’allongement de la durée des études. Le capital humain '
                      'produit des externalités positives, ce qui rend la croissance '
                      'cumulative et auto-entretenue. Barro ajoute le capital public — '
                      'infrastructures, dépenses d’éducation — qui engendre lui aussi des '
                      'externalités positives, d’où une réhabilitation du rôle de l’État, '
                      'sous condition d’efficacité de la dépense. Romer fait porter '
                      'l’analyse sur les connaissances : là où le capital physique subit '
                      'des rendements décroissants, les idées engendrent des rendements '
                      'croissants, puisque plus il y a de connaissances, plus il est facile '
                      'd’innover. Il formalise les spillovers : une innovation bénéficie à '
                      'l’innovateur mais aussi à toute l’économie, de sorte que le '
                      'rendement social dépasse le rendement privé.',
                      'C’est cet écart entre rendement social et rendement privé qui fonde '
                      'l’intervention publique : si le rendement social est supérieur, le '
                      'marché seul investit insuffisamment en recherche et en éducation. '
                      'L’État retrouve donc un rôle structurel, et non conjoncturel.',
                      pts=['Lucas (1988) : le capital humain.',
                           'Barro : le capital public et les infrastructures.',
                           'Romer : les idées, les rendements croissants, les '
                           'spillovers.']),
               'Robert Lucas 1988 Le capital humain'),
        C.sous('Aghion : destruction créatrice et politique différenciée',
               auteur('Philippe Aghion, avec Peter Howitt, propose une théorie '
                      'néo-schumpétérienne : le taux de croissance dépend d’un processus '
                      'd’innovations successives, chaque innovation rendant l’ancienne '
                      'obsolète. Le tissu productif se renouvelle donc au gré des '
                      'innovations.',
                      'Ce processus dépend de deux déterminants. L’intensité de la '
                      'recherche et développement : plus l’économie y investit, plus elle '
                      'augmente la probabilité d’innovations — avec cette nuance que toutes '
                      'les dépenses de R&D ne débouchent pas sur des innovations. Et la '
                      'concurrence, qui stimule l’innovation en poussant les firmes à se '
                      'dépasser pour rester leaders, mais que les firmes leaders cherchent '
                      'précisément à limiter en érigeant des barrières à l’entrée. D’où un '
                      'rôle multiple de l’État : investisseur dans l’innovation, protecteur '
                      'des droits de propriété pour rendre la R&D rentable, garant de la '
                      'concurrence pour empêcher les leaders d’étouffer l’entrée, '
                      'amortisseur des effets négatifs de la destruction créatrice — '
                      'chômage, reconversions, chocs locaux — et orienteur de l’innovation '
                      'vers de nouvelles directions, les entreprises restant souvent '
                      'prisonnières de leurs trajectoires passées par dépendance au '
                      'sentier.',
                      'La notion clé est celle de frontière technologique, le niveau le plus '
                      'avancé de technologie à un moment donné : la politique industrielle '
                      'doit être différenciée selon la distance des firmes à cette '
                      'frontière. Proches de la frontière, il faut libéraliser le marché '
                      'pour financer les projets risqués, investir dans l’enseignement '
                      'supérieur et protéger la propriété intellectuelle. Éloignées, il faut '
                      'aider à adopter et améliorer les innovations existantes, et mener une '
                      'politique de R&D permettant le rattrapage par l’imitation.',
                      pts=['Croissance par innovations successives et destruction '
                           'créatrice.',
                           'Deux déterminants : intensité de la R&D et concurrence.',
                           'Politique différenciée selon la distance à la frontière '
                           'technologique.'],
                      note='Après Aghion, une question s’impose : si la croissance repose '
                           'sur l’innovation, encore faut-il que les ressources aillent aux '
                           'projets les plus productifs. C’est l’objet de Banerjee et Duflo, '
                           'pour qui le capital et les talents existent mais sont mal '
                           'alloués — mauvaise allocation du capital matériel, mauvaise '
                           'allocation du capital humain, finance dominée par la banque, '
                           'entreprises trop petites, gouvernance familiale — d’où '
                           'l’objectif d’une croissance inclusive, qui profite au plus grand '
                           'nombre et mobilise mieux les talents disponibles.'),
               'Frontiere technologique'),
    ))

# ======================================== 12. institutions
C.zone('Institutions et trajectoires de developpement')
C.branche(
    'Les institutions et la croissance de long terme',
    partie(
        'Si les ressources sont mal allouées, c’est que les règles du jeu le permettent. '
        'Cette partie remonte des marchés aux institutions, avec North puis Acemoglu et '
        'Robinson, et confronte la thèse à ses objections.',
        ['North fournit la définition : les institutions sont les règles formelles et '
         'informelles.',
         'L’opposition entre institutions inclusives et extractives donne le mécanisme.',
         'Les débats concluent : le cas chinois et la double causalité.']),
    'Institutions et trajectoires de developpement',
    schemas=['s11'],
    sous=(
        C.sous('North : les institutions comme règles du jeu',
               auteur('La question laissée ouverte était : pourquoi les ressources '
                      'sont-elles mal allouées ? Si le marché était parfaitement efficace, '
                      'le capital irait vers les projets les plus productifs. Or dans de '
                      'nombreux pays le capital est mal distribué, l’innovation est '
                      'freinée, les élites captent les rentes et les droits de propriété '
                      'sont fragiles. Le problème dépasse donc le marché : il faut examiner '
                      'les règles du jeu.',
                      'Pour Douglass North, les institutions sont les règles formelles et '
                      'informelles qui structurent les interactions humaines : les lois, la '
                      'justice, les droits de propriété, les normes sociales, les '
                      'constitutions, les organisations publiques. Elles ne sont pas un '
                      'décor mais un déterminant : elles créent des incitations, orientent '
                      'les choix et réduisent ou augmentent l’incertitude. Les individus '
                      'restent rationnels, mais leur rationalité s’exerce dans un cadre '
                      'institutionnel donné — ce qui explique que des agents également '
                      'rationnels produisent des résultats très différents selon le pays.',
                      'Passer des marchés aux institutions est le déplacement décisif : il '
                      'permet d’expliquer les différences durables de développement que ni '
                      'l’accumulation de capital ni le progrès technique ne suffisent à '
                      'rendre compte.',
                      pts=['Institutions : règles formelles et informelles.',
                           'Elles créent des incitations et orientent les choix.',
                           'La rationalité s’exerce dans un cadre institutionnel donné.']),
               'Institutions et trajectoires de developpement'),
        C.sous('Institutions inclusives et extractives',
               meca('Acemoglu et Robinson opposent deux familles d’institutions, dont les '
                    'effets s’enchaînent de façon cumulative et opposée. L’enchaînement est '
                    'le cœur de la thèse.',
                    [('Des institutions inclusives protègent les droits de propriété et '
                      'garantissent l’État de droit.',
                      'Parce qu’elles associent pluralisme politique, contre-pouvoirs et '
                      'concurrence ouverte.'),
                     ('Les agents investissent alors, puisqu’ils peuvent conserver le '
                      'fruit de leur effort.',
                      'Parce que la sécurité juridique rend le calcul économique de long '
                      'terme possible.'),
                     ('L’investissement nourrit l’innovation et la destruction créatrice.',
                      'Parce que l’entrée est ouverte : les nouveaux venus peuvent '
                      'contester les positions établies.'),
                     ('La croissance devient durable.',
                      'Parce que le mécanisme s’auto-entretient : la croissance renforce '
                      'les contre-pouvoirs qui protègent les institutions.'),
                     ('À l’inverse, des institutions extractives concentrent le pouvoir et '
                      'la richesse.',
                      'Parce qu’une élite capte les richesses, l’insécurité juridique '
                      'règne et la concurrence est bloquée : on obtient sous-investissement, '
                      'protection des rentes, frein à l’innovation et stagnation de long '
                      'terme.')],
                    'Le mécanisme clé est donc double et symétrique : institutions '
                    'inclusives, puis investissement, puis innovation, puis croissance '
                    'durable ; institutions extractives, puis captation des rentes, puis '
                    'stagnation. L’exemple historique mobilisé est celui de la limitation du '
                    'pouvoir royal et du renforcement du Parlement en Angleterre, qui '
                    'installe l’État de droit et la stabilité institutionnelle.',
                    hyp=['Si la croissance renforce l’élite au pouvoir plutôt que les '
                         'contre-pouvoirs, les institutions extractives peuvent survivre à '
                         'une phase de croissance rapide : c’est l’objection du cas '
                         'chinois.',
                         'Si la causalité va aussi de la croissance vers les institutions, '
                         'la thèse perd son caractère explicatif univoque : c’est la '
                         'critique de la double causalité.'],
                    pts=['Inclusives : droits protégés, pluralisme, concurrence ouverte.',
                         'Extractives : pouvoir concentré, rentes, insécurité juridique.',
                         'Mécanisme cumulatif dans les deux sens.']),
               'Institutions inclusives',
               schemas=['s11']),
        C.sous('Les débats : la Chine et la double causalité',
               notion('Deux objections majeures sont adressées à la thèse. Le cas chinois : '
                      'centralisation politique, parti unique et absence de pluralisme vont '
                      'de pair avec quarante ans de croissance rapide, une '
                      'industrialisation massive et une montée technologique. La double '
                      'causalité : les institutions favorisent la croissance, mais la '
                      'croissance transforme aussi les institutions.',
                      dist=('Cause et condition',
                            'Si la causalité est réciproque, les institutions cessent '
                            'd’être la cause première pour devenir une condition '
                            'd’entretien. La thèse garde sa valeur descriptive mais perd '
                            'une partie de sa force explicative : on ne peut plus dire que '
                            'les institutions expliquent seules les trajectoires.'),
                      ex='Le cours mentionne les institutions concrètes qui stabilisent une '
                         'économie développée : État providence, prud’hommes, autorité de '
                         'la concurrence, régulation financière. Ce sont elles qui '
                         'incarnent, dans les faits, le caractère inclusif.'),
               'Les limites et debats'),
    ))

# ======================================== 13. soutenabilité
C.zone('Les enjeux contemporains de la croissance')
C.branche(
    'Soutenabilité : la croissance peut-elle durer ?',
    partie(
        'La dernière partie demande à quelles conditions la croissance peut se poursuivre '
        'sans détruire ce dont elle dépend. Tout tient à une question : les différentes '
        'formes de capital sont-elles substituables ?',
        ['La notion de capital élargie vient d’abord : cinq formes de capital, dont le '
         'capital naturel.',
         'La question de la substituabilité partage ensuite le débat en deux.',
         'La soutenabilité faible mise sur le progrès technique ; la forte le refuse.',
         'La courbe environnementale de Kuznets conclut cette opposition en lui donnant '
         'une forme empirique.']),
    'Les enjeux contemporains de la croissance',
    schemas=['s12'],
    sous=(
        C.sous('La notion de capital élargie',
               notion('La croissance est une mesure quantitative, et l’IDH lui ajoute '
                      'd’autres dimensions : le revenu, la santé mesurée par l’espérance de '
                      'vie, et l’éducation. Pour analyser la soutenabilité, le cours élargit '
                      'de même la notion de capital, et en distingue cinq formes.',
                      dist=('Capital physique et capital naturel',
                            'Le capital physique est produit et reproductible : il s’use et '
                            'se remplace. Le capital naturel est donné et parfois '
                            'irremplaçable : une espèce disparue, un climat déréglé, une '
                            'forêt primaire ou un stock minier épuisé ne se reconstituent '
                            'pas. C’est cette asymétrie qui fonde tout le débat.'),
                      ex='Les cinq formes énumérées sont le capital physique ou technique, '
                         'le capital humain, le capital naturel, le capital technologique, '
                         'le capital social et le capital institutionnel : la croissance '
                         'consomme et produit simultanément plusieurs de ces capitaux.'),
               'La notion de capital elargie'),
        C.sous('Soutenabilité faible et soutenabilité forte',
               meca('La question centrale est celle de la substituabilité des capitaux, et '
                    'deux visions s’opposent terme à terme. Le raisonnement de chacune est '
                    'parfaitement cohérent : tout dépend de l’hypothèse de départ.',
                    [('La soutenabilité faible pose que les formes de capital sont '
                      'globalement substituables.',
                      'Parce que si le capital naturel diminue, on peut le compenser par '
                      'plus de capital technologique et plus d’innovation.'),
                     ('Le progrès technique devient alors le levier central.',
                      'Parce qu’il permet de réduire l’intensité énergétique, d’améliorer '
                      'l’efficacité, de produire autant avec moins de ressources, de '
                      'trouver des substituts et de dépolluer.'),
                     ('La croissance n’est donc pas le problème, elle peut être la '
                      'solution.',
                      'Parce qu’elle finance les technologies propres, la transition '
                      'énergétique et les politiques publiques adaptées.'),
                     ('La soutenabilité forte pose au contraire que le capital naturel '
                      'n’est pas substituable.',
                      'Parce que certaines ressources et certains équilibres écologiques '
                      'sont irremplaçables, non reproductibles, parfois irréversiblement '
                      'détruits.'),
                     ('Il faut alors limiter l’extraction et la consommation matérielle.',
                      'Parce qu’aucune quantité de capital technologique ne remplace une '
                      'espèce disparue ou un climat stabilisé.')],
                    'Les deux visions ne diffèrent donc pas par leur rigueur mais par une '
                    'hypothèse : la substituabilité. C’est pourquoi le débat n’est pas '
                    'tranchable par la seule théorie, et pourquoi il se déplace vers les '
                    'faits — ce que tente la courbe environnementale de Kuznets.',
                    hyp=['Si une ressource a un substitut technique accessible, la '
                         'soutenabilité faible s’applique à elle : le débat se décide '
                         'ressource par ressource, non en bloc.',
                         'Si un seuil d’irréversibilité est franchi, la substituabilité '
                         'cesse par construction : c’est l’argument décisif de la '
                         'soutenabilité forte.'],
                    pts=['Faible : capitaux substituables, vision néoclassique.',
                         'Forte : capital naturel irremplaçable, vision écologique.',
                         'Tout repose sur l’hypothèse de substituabilité.']),
               'La question centrale les capitaux sont ils substituables',
               schemas=['s12']),
        C.sous('La courbe environnementale de Kuznets',
               auteur('La courbe environnementale de Kuznets donne une forme empirique à la '
                      'soutenabilité faible : la croissance dégraderait d’abord '
                      'l’environnement, puis contribuerait à sa protection. La transposition '
                      'est associée à Grossman et Krueger, dans le Quarterly Journal of '
                      'Economics en 1995.',
                      'À l’origine, Simon Kuznets ne travaille pas sur l’écologie mais sur '
                      'le lien entre développement et inégalités, et observe une courbe en U '
                      'inversé : les inégalités augmentent d’abord, puis diminuent. '
                      'Grossman et Krueger reprennent cette logique pour certaines '
                      'pollutions et montrent que, pour certains indicateurs, la dégradation '
                      'augmente avec le revenu puis décroît au-delà d’un seuil. '
                      'L’interprétation est nettement optimiste : on peut croître, polluer '
                      'd’abord, puis dépolluer grâce à la richesse, à la technologie et à '
                      'la régulation.',
                      'La courbe est donc l’argument central de la croissance verte, et '
                      'elle appartient explicitement à la famille de la soutenabilité '
                      'faible. Sa limite est la même que celle de la courbe de Kuznets '
                      'originelle : la phase descendante résulte de choix politiques et de '
                      'réglementations, non d’une loi économique — et elle ne vaut que pour '
                      'certaines pollutions locales, non pour les émissions globales.',
                      pts=['Grossman et Krueger (1995) : la transposition à '
                           'l’environnement.',
                           'Une courbe en U inversé : polluer d’abord, dépolluer ensuite.',
                           'Argument central de la croissance verte.']),
               'La courbe environnementale de Kuznets'),
    ))

# ======================================== 14. transition
C.zone('L economie circulaire')
C.branche(
    'Les voies de la transition',
    partie(
        'Si la croissance doit changer de contenu, quatre voies s’offrent, du plus '
        'technique au plus politique : l’économie circulaire, l’efficacité énergétique, la '
        'sobriété, et une politique publique d’ensemble. Chacune a sa limite propre.',
        ['L’économie circulaire vient d’abord : boucler les flux de matière.',
         'L’efficacité énergétique améliore le rendement sans changer les usages.',
         'La sobriété modifie les usages eux-mêmes, et se distingue nettement de '
         'l’efficacité.',
         'L’effet rebond, puis le Green Deal et la critique de Fressoz concluent sur ce '
         'qui limite ces voies.']),
    'L economie circulaire',
    schemas=['s13'],
    sous=(
        C.sous('Économie circulaire, efficacité, sobriété',
               notion('Trois leviers techniques et comportementaux se distinguent. '
                      'L’économie circulaire boucle les flux de matière plutôt que de les '
                      'laisser linéaires. L’efficacité énergétique améliore le rendement : '
                      'moteurs plus efficaces, bâtiments mieux isolés, appareils moins '
                      'énergivores, procédés industriels plus performants. La sobriété '
                      'énergétique réduit les usages : moins se déplacer, privilégier les '
                      'transports collectifs, réduire la taille des véhicules, baisser le '
                      'chauffage, mutualiser les équipements.',
                      dist=('Efficacité et sobriété',
                            'Le cours oppose les deux avec précision. Avec l’efficacité, on '
                            'garde globalement le même modèle et on l’améliore '
                            'techniquement : on consomme mieux. Avec la sobriété, on '
                            'modifie les usages et l’on accepte certaines limites. La '
                            'première est compatible avec la soutenabilité faible, la '
                            'seconde l’est avec la soutenabilité forte.'),
                      ex='L’intérêt théorique de l’économie circulaire est de rompre avec le '
                         'modèle linéaire extraire-produire-jeter : elle fait du déchet une '
                         'ressource, ce qui réduit la dépendance aux matières premières '
                         'primaires.'),
               'L economie circulaire'),
        C.sous('L’effet rebond',
               meca('L’effet rebond, ou effet Jevons, est la limite commune aux solutions '
                    'd’efficacité : un gain technique peut être annulé par une hausse des '
                    'usages. L’enchaînement est simple et robuste.',
                    [('Une amélioration technique réduit la consommation unitaire.',
                      'Parce qu’une voiture, par exemple, consomme moins au kilomètre.'),
                     ('L’usage devient donc moins coûteux.',
                      'Parce que le coût par kilomètre parcouru diminue.'),
                     ('La demande d’usage augmente.',
                      'Parce qu’à prix plus bas, on roule davantage : c’est une réaction '
                      'économique ordinaire.'),
                     ('La consommation totale peut ne pas baisser, voire augmenter.',
                      'Parce que la baisse de consommation unitaire est réelle mais '
                      'compensée par la hausse du volume.')],
                    'L’effet rebond n’annule donc pas le gain technique : il annule son '
                    'effet agrégé. C’est pourquoi l’efficacité ne suffit pas et pourquoi la '
                    'sobriété, qui agit sur les usages, en est le complément logique et non '
                    'une alternative concurrente.',
                    hyp=['Si le prix de l’usage est maintenu par une taxe, l’effet rebond '
                         'est neutralisé : l’efficacité retrouve son plein effet.',
                         'Si la demande d’usage est saturée, l’effet rebond est faible : il '
                         'dépend de l’élasticité de la demande.'],
                    pts=['Effet Jevons : le gain unitaire est compensé par le volume.',
                         'La baisse de consommation unitaire existe, mais pas forcément la '
                         'baisse totale.']),
               'Le risque d effet rebond'),
        C.sous('Le Green Deal européen',
               fait('Le Green Deal européen traduit la transition en politique publique : '
                    'des objectifs chiffrés, un calendrier et une trajectoire de '
                    'transformation. L’objectif intermédiaire porte sur 2030, par rapport à '
                    'un point de référence historique commun servant de base statistique au '
                    'niveau européen, et l’objectif final sur 2050.',
                    'Les grands leviers sont concrets. La rénovation thermique des '
                    'bâtiments doit réduire la consommation énergétique et les émissions, '
                    'améliorer l’efficacité et abaisser les factures, en mobilisant le '
                    'bâtiment, l’isolation, la rénovation et l’ingénierie thermique. Le '
                    'développement des énergies renouvelables — solaire, éolien et autres — '
                    'doit réduire l’usage du pétrole, du gaz et du charbon. Mais la '
                    'transition reconfigure l’emploi : certaines activités reculent, '
                    'd’autres émergent, certains métiers deviennent fragiles et d’autres '
                    'sont créés — d’où la nécessité d’un accompagnement. Le cours relève '
                    'enfin deux reculs sur l’obligation de publication extra-financière : '
                    'un report dans le temps, la règle étant maintenue dans son principe '
                    'mais son application retardée ; et un relèvement des seuils, de 50 à '
                    '550 millions d’euros de chiffre d’affaires, ce qui réduit le nombre '
                    'd’acteurs concernés.',
                    pts=['Objectif intermédiaire 2030, objectif final 2050.',
                         'Leviers : rénovation thermique et énergies renouvelables.',
                         'Seuil de publication relevé de 50 à 550 millions d’euros.'],
                    note='L’obligation de publier, de mesurer et de rendre visible visait '
                         'plus de transparence, plus de comparabilité et à éviter le '
                         'greenwashing : relever les seuils limite donc mécaniquement la '
                         'portée de la transformation.'),
               'Le Green Deal europeen'),
        C.sous('Fressoz : les transitions n’en sont pas',
               auteur('Jean-Baptiste Fressoz, dans Sans transition (2024), conteste le '
                      'récit même de la transition énergétique. L’histoire est généralement '
                      'racontée comme une succession de substitutions — du bois au charbon, '
                      'du charbon au pétrole — et il montre que ce n’est pas ce qui s’est '
                      'passé.',
                      'Sa thèse centrale est que les énergies ne se remplacent pas : elles '
                      's’additionnent, et les nouvelles s’appuient souvent sur les '
                      'anciennes. Le pétrole ne supprime pas le charbon, dont la '
                      'consommation mondiale n’a jamais cessé de croître ; et le solaire, '
                      'l’éolien, les batteries et l’électrification reposent eux-mêmes sur '
                      'des infrastructures industrielles qui consomment massivement des '
                      'énergies fossiles. Il en tire une critique de l’optimisme '
                      'technologique, résumé par la succession de formules — on va innover, '
                      'on va électrifier, on va mettre des renouvelables, le problème sera '
                      'réglé — et, implicitement, une critique de la soutenabilité faible : '
                      'la substituabilité des capitaux, la confiance dans le progrès '
                      'technique, l’amélioration de l’efficacité et la croissance verte '
                      'reposent toutes sur l’hypothèse qu’il récuse.',
                      'La critique de Fressoz est donc la contrepartie exacte de la courbe '
                      'environnementale de Kuznets : si les énergies s’additionnent au lieu '
                      'de se substituer, la phase descendante de la courbe n’a aucune raison '
                      'de se produire à l’échelle globale.',
                      pts=['Jean-Baptiste Fressoz, Sans transition (2024).',
                           'Les énergies s’additionnent, elles ne se remplacent pas.',
                           'Critique implicite de la soutenabilité faible.'],
                      note='La transition est enfin géopolitique : bornes, réseaux, '
                           'production d’électricité et capacités supplémentaires exigent '
                           'des métaux rares, stratégiques et inégalement répartis, d’où la '
                           'nécessité de sécuriser les approvisionnements, et les enjeux de '
                           'recyclage et de fin de vie des batteries.'),
               'La these centrale de Fressoz',
               schemas=['s13']),
    ))

# ============================================================== schémas
C.schema('s1', 'De la croissance du PIB au niveau de vie', 'chaine',
         chaine([
             ('La production augmente : le PIB total croît',
              'Premier constat, celui que mesure la comptabilité nationale.'),
             ('On retire la croissance de la population',
              'Croissance du PIB = croissance de la population + croissance du PIB par '
              'habitant.'),
             ('Reste la croissance du PIB par habitant',
              'C’est elle, et elle seule, qui mesure l’enrichissement moyen.'),
             ('Elle vient principalement des gains de productivité',
              'On produit davantage avec la même quantité de travail.'),
             ('Maintenue dans le temps, elle devient cumulative',
              'La croissance fonctionne de façon exponentielle : 2 % par an doublent la '
              'production en trente-cinq ans environ.'),
             ('Les écarts entre pays deviennent considérables',
              'Un écart faible de taux produit, sur plusieurs décennies, un écart énorme '
              'de niveau.'),
         ]),
         'Les maillons 2 et 3 sont le filtre à ne jamais oublier : sans eux, le régime '
         'malthusien ressemble à de la croissance. Les maillons 5 et 6 expliquent pourquoi '
         'un dixième de point de croissance compte autant dans un débat de politique '
         'économique.',
         'La loi de la croissance cumulee')

C.schema('s2', 'Les faits stylisés de la croissance', 'frise',
         frise([('avant la fin du XVIIIᵉ siècle', 'Régime malthusien : la production '
                                                  'augmente mais la population aussi, le '
                                                  'niveau de vie reste stable.'),
                ('fin du XVIIIᵉ siècle', 'Révolution industrielle au Royaume-Uni : machine '
                                         'à vapeur, mécanisation, division du travail. La '
                                         'croissance moderne apparaît.'),
                ('XIXᵉ siècle', 'Diffusion progressive de l’industrialisation à l’Europe '
                                'occidentale et aux États-Unis.'),
                ('1945-1975', 'Trente Glorieuses : forte croissance dans les pays '
                              'développés, 5,2 % par an en moyenne en France.'),
                ('après 1945', 'Rattrapage du Japon, puis des pays d’Asie de l’Est.'),
                ('depuis les années 1970', 'Ralentissement durable des pays développés : '
                                           'la croissance ne revient pas à son rythme '
                                           'antérieur.'),
                ('fin du XXᵉ siècle', 'Entrée de la Chine dans la croissance rapide, par '
                                      'l’investissement massif et la montée en gamme.'),
                ('2008', 'Crise financière puis récession mondiale : rupture dans les '
                         'trajectoires et réactivation de la stagnation séculaire.'),
                ]),
         'La frise donne les trois faits stylisés d’un seul regard : la croissance est '
         'récente — rien avant la fin du XVIIIᵉ siècle — instable, puisque les phases '
         'alternent, et inégalement répartie, puisque chaque pays entre dans la croissance '
         'à une date différente.',
         'Une croissance historiquement situee')

C.schema('s3', 'Rostow et Gerschenkron : une ou plusieurs voies ?', 'compare',
         compare(['Rostow (1960)', 'Gerschenkron (1962)'],
                 [('Réponse à la question',
                   ['Une seule voie, universelle',
                    'Plusieurs trajectoires, selon le retard']),
                  ('Structure du modèle',
                   ['Cinq étapes successives, de la société traditionnelle à la '
                    'consommation de masse',
                    'Early starters, followers, late comers']),
                  ('Rôle du retard',
                   ['Un simple décalage dans le temps',
                    'Un avantage possible : adoption directe des technologies modernes']),
                  ('Rôle des institutions',
                   ['Peu analysé',
                    'Central : banques puissantes, État fort, grandes entreprises']),
                  ('Contexte et intention',
                   ['« Manifeste non communiste » : montrer que le capitalisme développe',
                    'Comparer les industrialisations européennes réellement observées']),
                  ('Critique principale',
                   ['Linéaire, ethnocentrique, suppose l’absence de blocage',
                    'Moins prédictif : chaque trajectoire est singulière']),
                  ('Point commun',
                   ['L’industrialisation est le moteur de la croissance',
                    'L’industrialisation est le moteur de la croissance']),
                  ]),
         'La dernière ligne est la plus utile en dissertation : les opposer sur '
         'l’universalité est juste, mais s’arrêter là fait perdre leur accord — '
         'l’industrialisation comme moteur, la croissance comme transformation '
         'structurelle, et la possibilité du rattrapage.',
         'Rostow et Gerschenkron opposition et complementarite')

C.schema('s4', 'La stagnation séculaire : offre ou demande ?', 'compare',
         compare(['Explication par l’offre (Gordon)',
                  'Explication par la demande (Summers, Krugman)'],
                 [('Cause du ralentissement',
                   ['Les gains de productivité ralentissent',
                    'La demande est chroniquement insuffisante']),
                  ('Mécanisme central',
                   ['Les innovations actuelles sont moins transformatrices',
                    'Excès d’épargne, notamment lié aux inégalités']),
                  ('Rôle de l’investissement',
                   ['Faible parce que les opportunités manquent',
                    'Faible parce que les débouchés manquent']),
                  ('Place du numérique',
                   ['Économe en capital et en travail, peu productif',
                    'Non central : le problème n’est pas technologique']),
                  ('Remède préconisé',
                   ['R&D, éducation, innovation : agir sur l’offre',
                    'Politiques budgétaires actives : soutenir la demande']),
                  ('Diagnostic sur les taux bas',
                   ['Symptôme d’un faible rendement du capital',
                    'Preuve que l’épargne excède l’investissement désiré']),
                  ]),
         'La ligne des remèdes est celle qui compte : les deux lectures observent les '
         'mêmes faits — croissance faible, taux bas, investissement atone — et en tirent '
         'des politiques opposées. Trancher le diagnostic, c’est déjà choisir la '
         'politique.',
         'La stagnation seculaire comme probleme de demande')

C.schema('s5', 'Décomposer 5,2 % de croissance française (1951-1973)', 'chaine',
         chaine([
             ('On part du taux observé : 5,2 % par an en moyenne',
              'Un niveau exceptionnel, jamais atteint avant ni retrouvé après.'),
             ('On mesure la contribution du facteur travail : 0,5 point',
              'La croissance ne vient donc pas du nombre de travailleurs.'),
             ('On mesure la contribution du capital fixe : 1,5 point',
              'Machines, infrastructures et équipements accumulés pendant la '
              'reconstruction.'),
             ('Il reste 3,1 points inexpliqués',
              'C’est la productivité globale des facteurs, mesurée par soustraction.'),
             ('On les interprète comme du progrès technique',
              'Organisation du travail, innovations, apprentissage, diffusion des '
              'technologies.'),
             ('Soit environ 60 % de la croissance totale',
              '3,1 sur 5,2 : l’efficacité compte plus que le volume des facteurs.'),
             ('Mais la PGF est un résidu, non une explication',
              'Solow parlait d’une manne tombée du ciel ; d’autres disent qu’elle mesure '
              'notre ignorance.'),
         ]),
         'Le maillon 6 est le résultat spectaculaire, le maillon 7 l’avertissement. C’est '
         'ce résidu inexpliqué qui motive toute la croissance endogène : Lucas, Barro et '
         'Romer cherchent précisément à mettre un contenu dans ces 3,1 points.',
         'La productivite globale ou totale des facteurs')

C.schema('s6', 'Où vont les gains de productivité ?', 'arbre',
         arbre('Une économie réalise des gains de productivité : à qui profitent-ils, et '
               'comment les voit-on ?',
               [('Aux salariés, par la hausse des salaires',
                 'La valeur ajoutée supplémentaire est partagée au profit du travail : le '
                 'pouvoir d’achat progresse.'),
                ('Aux entreprises, par la hausse des profits',
                 'Les marges s’améliorent, ce qui peut financer l’investissement ou être '
                 'distribué aux actionnaires.'),
                ('Aux consommateurs, par la baisse des prix',
                 'La baisse des coûts se répercute sur les prix de vente, mais seulement '
                 'après la diffusion de l’innovation et les économies d’échelle.'),
                ('À l’État, par les recettes publiques',
                 'L’élargissement de l’assiette fiscale accompagne la hausse de la '
                 'production et des revenus.'),
                ('Aux salariés, par la réduction du temps de travail',
                 'Les gains sont pris en temps libre plutôt qu’en production : les congés '
                 'payés sont à cinq semaines depuis 1982.'),
                ('Nulle part visiblement, si l’on regarde les prix nominaux',
                 'Il faut raisonner en prix réel relatif : l’exemple de la bicyclette, chez '
                 'Piketty, montre un prix nominal en hausse et un coût en heures de travail '
                 'effondré.')]),
         'Les cinq premières branches sont les destinations possibles du même gain : le '
         'partage est social, non technique. La sixième est une mise en garde de méthode, '
         'et le cours relève que les ménages raisonnent souvent en prix nominaux, ce qui '
         'les conduit à sous-estimer les gains obtenus.',
         'La PGF mesurer le progres technique')

C.schema('s7', 'Le diagnostic Draghi et ses trois leviers', 'chaine',
         chaine([
             ('Les marchés européens sont fragmentés',
              'Les débouchés restent limités à l’échelle nationale.'),
             ('Les entreprises investissent et innovent moins',
              'Sans perspective de marché élargi, le retour sur investissement est '
              'incertain.'),
             ('La productivité stagne, donc la compétitivité se dégrade',
              'Une hausse de productivité aurait permis de réduire les coûts unitaires ou '
              'd’améliorer la qualité.'),
             ('Premier levier : un véritable marché européen des capitaux',
              'L’Europe a une monnaie unique mais pas un marché des capitaux intégré : les '
              'PME et ETI ne peuvent pas grandir.'),
             ('Deuxième levier : simplifier la réglementation',
              'Réduire la complexité administrative et alléger les normes excessives — '
              'orientation plutôt libérale.'),
             ('Troisième levier : un plan d’investissement de 800 milliards par an',
              'Ciblé sur l’innovation, la transition énergétique et les technologies — '
              'dimension keynésienne.'),
             ('L’intégration devient un levier direct de productivité',
              'Transposition d’Adam Smith : marché plus vaste, spécialisation plus poussée, '
              'productivité plus élevée.'),
         ]),
         'Les trois premiers maillons sont le diagnostic, les trois suivants les remèdes, '
         'et chacun répond au problème de même rang. Le maillon 7 donne le fondement '
         'théorique : la taille du marché commande la division du travail, donc la '
         'productivité.',
         'Le rapport Draghi')

C.schema('s8', 'La loi des trois secteurs', 'compare',
         compare(['Primaire (agriculture)', 'Secondaire (industrie)',
                  'Tertiaire (services)'],
                 [('Gains de productivité',
                   ['Très élevés sur longue période',
                    'Très forts : machines, énergie, automatisation',
                    'Structurellement faibles ou stagnants']),
                  ('Évolution de la demande',
                   ['Peu élastique : on ne mange pas proportionnellement plus',
                    'Très dynamique, puis saturée',
                    'Croissante avec le niveau de vie']),
                  ('Effet sur l’emploi',
                   ['Chute de l’emploi malgré la hausse de production',
                    'Création massive, puis recul',
                    'Hausse mécanique']),
                  ('Phénomène observé',
                   ['Exode rural', 'Industrialisation puis désindustrialisation',
                    'Tertiarisation']),
                  ('Exemple du cours',
                   ['Mécanisation, engrais, irrigation',
                    'Production de masse puis robotisation',
                    'Le coiffeur ne peut pas coiffer deux têtes à la fois']),
                  ('Part de l’emploi en France',
                   ['2 à 3 %', '19 à 20 % avec la construction', '77 %']),
                  ]),
         'Lisez les deux premières lignes ensemble : c’est l’écart entre productivité et '
         'demande qui détermine l’emploi, non la productivité seule. C’est pourquoi '
         'l’agriculture perd des emplois en produisant plus, et pourquoi les services en '
         'gagnent en produisant peu par tête.',
         'La loi des trois secteurs')

C.schema('s9', 'La courbe de l’éléphant : qui a gagné de la mondialisation ?', 'compare',
         compare(['A — les plus pauvres', 'B — classes moyennes émergentes',
                  '80ᵉ percentile — classes moyennes occidentales', 'C — top 1 % mondial'],
                 [('Croissance du revenu réel (1988-2008)',
                   ['Environ + 15 %', '+ 70 à 80 %', 'Proche de 0 %',
                    'Environ + 60 %']),
                  ('Qui est concerné',
                   ['Les populations les plus pauvres du monde',
                    'Chine, Inde, Asie',
                    'Salariés des pays développés',
                    'Environ 50 % d’Américains']),
                  ('Effet sur les inégalités',
                   ['Amélioration limitée',
                    'Réduit les inégalités entre pays',
                    'Accroît les inégalités au sein des pays',
                    'Concentration des gains au sommet']),
                  ('Conséquence politique',
                   ['Peu de voix dans le débat mondial',
                    'Émergence d’une classe moyenne mondiale',
                    'Sentiment de déclassement, tensions sociales',
                    'Montée d’une ploutocratie mondiale']),
                  ('Gains absolus',
                   ['Très faibles en valeur',
                    'Importants mais partis de bas',
                    'Quasi nuls',
                    'La plus grande part du surplus mondial']),
                  ]),
         'Comparez la première et la dernière ligne : en pourcentage, les gagnants sont '
         'les classes moyennes émergentes ; en valeur absolue, c’est le sommet. Le '
         'paradoxe de Milanovic tient entièrement là — les inégalités baissent entre pays '
         'et montent à l’intérieur.',
         'La courbe de l elephant')

C.schema('s10', 'Quatre modèles, un même point de désaccord', 'compare',
         compare(['Harrod-Domar', 'Solow', 'Lucas, Barro, Romer', 'Aghion'],
                 [('Courant',
                   ['Post-keynésien', 'Néoclassique', 'Croissance endogène',
                    'Néo-schumpétérien']),
                  ('Hypothèse sur les facteurs',
                   ['Complémentaires, coefficient de capital fixe',
                    'Substituables, rendements décroissants du capital',
                    'Rendements croissants des idées et du capital humain',
                    'Innovations successives qui se remplacent']),
                  ('Statut du progrès technique',
                   ['Exogène', 'Exogène : une manne tombée du ciel',
                    'Endogène : produit par l’éducation, l’État, la recherche',
                    'Endogène : produit par la R&D sous régime de concurrence']),
                  ('Nature de la croissance',
                   ['Instable : le fil du rasoir',
                    'Stable, convergente vers un état stationnaire',
                    'Cumulative et auto-entretenue',
                    'Cumulative mais traversée de destructions']),
                  ('Rôle de l’État',
                   ['Nécessaire : rien ne stabilise la croissance',
                    'Non structurel : les marchés coordonnent à long terme',
                    'Structurel : le rendement social excède le rendement privé',
                    'Multiple : financer, protéger, arbitrer, amortir, orienter']),
                  ]),
         'La troisième ligne est l’axe du tableau : tout le débat porte sur le statut du '
         'progrès technique. Tant qu’il est exogène, l’État n’a pas de rôle structurel ; '
         'dès qu’il est endogène, il en retrouve un — et la ligne suivante le montre '
         'immédiatement.',
         'Robert Solow A Contribution to the Theory')

C.schema('s11', 'Institutions inclusives et extractives', 'chaine',
         chaine([
             ('Des institutions protègent les droits de propriété et l’État de droit',
              'Pluralisme politique, contre-pouvoirs, concurrence ouverte.'),
             ('Les agents peuvent conserver le fruit de leur effort',
              'La sécurité juridique rend possible le calcul économique de long terme.'),
             ('Ils investissent, donc ils innovent',
              'L’entrée étant ouverte, les nouveaux venus contestent les positions '
              'établies.'),
             ('La destruction créatrice renouvelle le tissu productif',
              'Les rentes ne sont pas protégées : la croissance devient durable.'),
             ('À l’inverse, le pouvoir et la richesse peuvent se concentrer',
              'Une élite capte les richesses, l’insécurité juridique règne, la concurrence '
              'est bloquée.'),
             ('L’investissement recule et les rentes sont protégées',
              'Les détenteurs de rentes ont intérêt à empêcher l’innovation qui les '
              'menacerait.'),
             ('La stagnation s’installe durablement',
              'Mécanisme cumulatif en sens inverse : l’absence de croissance renforce '
              'l’élite en place.'),
         ]),
         'Les deux moitiés de la chaîne sont symétriques, et c’est ce qui fait la force de '
         'la thèse. Sa fragilité est dans le sens de la flèche : le cas chinois et la '
         'double causalité suggèrent que la croissance transforme aussi les institutions, '
         'et pas seulement l’inverse.',
         'Institutions inclusives')

C.schema('s12', 'Soutenabilité faible et soutenabilité forte', 'compare',
         compare(['Soutenabilité faible', 'Soutenabilité forte'],
                 [('Hypothèse sur les capitaux',
                   ['Globalement substituables',
                    'Le capital naturel n’est pas substituable']),
                  ('Filiation',
                   ['Vision néoclassique', 'Vision écologique']),
                  ('Rôle du progrès technique',
                   ['Central : il compense les contraintes environnementales',
                    'Insuffisant : il ne recrée pas ce qui est détruit']),
                  ('Statut de la croissance',
                   ['Elle peut être la solution, si elle est verte',
                    'Elle doit être limitée dans son contenu matériel']),
                  ('Politique privilégiée',
                   ['Efficacité énergétique, innovation, technologies propres',
                    'Sobriété, limitation de l’extraction, protection des écosystèmes']),
                  ('Argument empirique mobilisé',
                   ['Courbe environnementale de Kuznets (Grossman et Krueger, 1995)',
                    'Irréversibilités : espèce disparue, climat déréglé, stock épuisé']),
                  ('Objection reçue',
                   ['Fressoz : les énergies s’additionnent, elles ne se substituent pas',
                    'Comment financer la transition sans croissance ?']),
                  ]),
         'La première ligne contient tout le reste : chaque case en découle logiquement. '
         'La dernière ligne donne l’objection symétrique de chaque camp, et c’est là que '
         'se joue une dissertation sur la croissance verte.',
         'La question centrale les capitaux sont ils substituables')

C.schema('s13', 'Quatre voies pour la transition, quatre limites', 'arbre',
         arbre('La croissance doit changer de contenu : par où commencer, et sur quoi cela '
               'bute-t-il ?',
               [('Boucler les flux : l’économie circulaire',
                 'Faire du déchet une ressource plutôt que de suivre le modèle linéaire. '
                 'Limite : la boucle n’est jamais complète et le recyclage consomme de '
                 'l’énergie.'),
                ('Améliorer le rendement : l’efficacité énergétique',
                 'Moteurs, isolation, appareils, procédés. Limite : l’effet rebond, '
                 'puisqu’un usage moins coûteux devient plus fréquent.'),
                ('Modifier les usages : la sobriété',
                 'Moins se déplacer, mutualiser, baisser le chauffage. Limite : elle '
                 'suppose d’accepter des limites, donc un arbitrage politique et non '
                 'technique.'),
                ('Fixer des objectifs publics : le Green Deal',
                 'Objectifs chiffrés pour 2030 et 2050, rénovation thermique, énergies '
                 'renouvelables. Limite : les reculs observés, report dans le temps et '
                 'seuils relevés de 50 à 550 millions d’euros.'),
                ('Sécuriser les moyens : la dimension géopolitique',
                 'Métaux rares, stratégiques et inégalement répartis ; batteries, recyclage '
                 'et fin de vie. Limite : la transition crée de nouvelles dépendances.')]),
         'Les deux premières branches relèvent de la soutenabilité faible, la troisième de '
         'la soutenabilité forte, les deux dernières des conditions politiques et '
         'matérielles. La critique de Fressoz les traverse toutes : si les énergies '
         's’additionnent, améliorer le rendement ne suffit jamais.',
         'La sobriete energetique')
