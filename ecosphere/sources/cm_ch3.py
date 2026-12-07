# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 3."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('3',
          'Les grands courants de l’analyse économique',
          'En économie, le savoir ne s’accumule pas simplement : les auteurs s’opposent. '
          'Le chapitre suit cette opposition entre orthodoxes, issus du courant '
          'classique, et hétérodoxes, qui en critiquent les fondements — des '
          'mercantilistes à la théorie du donut.',
          'Les grands courants de l’analyse économique')

# ======================================== 1. mercantilistes
C.zone()
C.branche(
    'Les mercantilistes (XVIᵉ-XVIIIᵉ)',
    partie(
        'Le premier courant fait venir la richesse du commerce et de l’accumulation de '
        'métaux précieux. Il s’achève avec la publication de la Richesse des nations de '
        'Smith en 1776, et il fournit par contraste la position que tous les courants '
        'suivants vont discuter : la richesse est-elle un stock ou un flux ?',
        ['On part de la thèse centrale : le commerce apporte la richesse, et la richesse '
         'est un stock de monnaie métallique.',
         'Colbert en donne l’application politique : manufactures et protectionnisme '
         'sélectif.',
         'Mandeville apporte une inflexion décisive en plaçant la demande au cœur de '
         'l’économie.',
         'L’opposition avec les physiocrates conclut : elle porte précisément sur '
         'l’origine de la richesse.']),
    'Le 1er des courants Les mercantilistes',
    schemas=['s1'],
    sous=(
        C.sous('La richesse comme stock de métaux',
               notion('Tous les mercantilistes sont persuadés que la richesse d’une nation '
                      'provient du commerce et des échanges, et que cette richesse consiste '
                      'en une accumulation de monnaie métallique. Ils sont également '
                      'populationnistes : plus un pays est peuplé, plus il sera fort.',
                      dist=('Richesse comme stock et richesse comme flux',
                            'Pour les mercantilistes, la richesse est un stock de métaux '
                            'que le commerce permet d’accroître. Pour les courants '
                            'suivants, elle est un flux produit chaque année — par la '
                            'terre chez Quesnay, par le travail chez Smith. Tout le '
                            'chapitre tourne autour de ce déplacement.'),
                      ex='Bodin s’interroge dès cette époque sur la probabilité d’une '
                         'inflation liée à l’accumulation de métaux, et écrit dans La '
                         'République (1576) : « Il n’est richesse ni force que d’hommes. »',
                      note='Pour accroître la richesse, les mercantilistes sont favorables '
                           'à l’intervention de l’État par les droits de douane : c’est le '
                           'protectionnisme, qui les oppose aux courants libéraux '
                           'ultérieurs.'),
               'Commerce apporte des richesses'),
        C.sous('Colbert et le protectionnisme sélectif',
               fait('Colbert, ministre de Louis XIV, crée au XVIIᵉ siècle des manufactures '
                    'dans les secteurs auxquels il accorde le monopole pendant dix ans, afin '
                    'de les protéger et de les financer. Il supprime les droits de douane '
                    'entre les villes du royaume et mène à l’extérieur un protectionnisme '
                    'sélectif, choisissant les produits autorisés à entrer. Selon lui, la '
                    'richesse vient du travail des individus et de l’industrie.',
                    'Le colbertisme est le mercantilisme appliqué : l’État crée des '
                    'manufactures en vue d’exporter. Le cours en retient deux critiques '
                    'précises, qui en font un cas d’école pour discuter de la politique '
                    'industrielle. Colbert a négligé l’agriculture, ce qui a contribué à la '
                    'faim de la population ; et il n’a pas réussi à rendre prospère la '
                    'Compagnie des Indes orientales, alors que les Anglais avec l’East '
                    'India Company et les Hollandais avec la VOC y sont parvenus.',
                    pts=['Manufactures avec monopole de dix ans.',
                         'Droits de douane supprimés à l’intérieur, sélectifs à '
                         'l’extérieur.',
                         'Deux échecs : l’agriculture négligée, la Compagnie des Indes.']),
               'Colbert ministre de Louis XIV'),
        C.sous('Mandeville : les vices privés font le bien public',
               auteur('Mandeville, dans La fable des abeilles, soutient que « private '
                      'vices, public benefits » : les vices privés font le bien collectif. '
                      'L’égoïsme et la malhonnêteté sont au cœur de l’économie, et la '
                      'prospérité est dans la consommation.',
                      'Le raisonnement renverse la morale économique de son temps. Si la '
                      'prospérité vient de la dépense, alors ce que la morale réprouve — le '
                      'luxe, l’ostentation, la recherche du plaisir — est économiquement '
                      'utile. La fable insiste donc sur le rôle de la demande, qui vient '
                      'des plus riches et bénéficie ensuite à toute la population. Les '
                      'autres économistes s’y opposent, parce que selon eux un pays '
                      's’enrichit lorsque les gens épargnent.',
                      'Mandeville est l’argument à mobiliser pour montrer que la place de '
                      'la demande dans l’analyse économique n’est pas une invention du '
                      'XXᵉ siècle : l’opposition entre une richesse par l’épargne et une '
                      'richesse par la dépense traverse toute l’histoire de la pensée '
                      'économique.',
                      pts=['La fable des abeilles : « private vices, public benefits ».',
                           'La prospérité est dans la consommation.',
                           'Opposition avec ceux qui font venir la richesse de '
                           'l’épargne.']),
               'Mandeville'),
        C.sous('Mercantilistes contre physiocrates',
               notion('L’opposition se formule en une ligne : pour les mercantilistes, la '
                      'richesse est un stock de métaux, et la question qui les occupe est '
                      'de savoir comment aider le roi à devenir plus puissant. Pour les '
                      'physiocrates, la richesse vient de la terre. Entre 1750 et 1770, les '
                      'physiocrates se réunissent et s’opposent aux mercantilistes, et Adam '
                      'Smith s’inspirera d’eux.',
                      dist=('Enrichir le prince et enrichir la nation',
                            'Le mercantilisme raisonne en termes de puissance relative : '
                            'ce qu’un pays gagne, un autre le perd, puisque le stock de '
                            'métaux est fini. Les physiocrates puis les classiques '
                            'raisonnent en termes de production : la richesse créée chaque '
                            'année peut croître pour tous.'),
                      ex='Adam Smith marque la fin des physiocrates avec la publication de '
                         'Recherches sur la nature et les causes de la richesse des nations '
                         'en 1776 : le même ouvrage clôt les deux courants.'),
               'Mercantilistes richesse stock de metaux'),
    ))

# ======================================== 2. physiocrates
C.zone('La pensee de Quesnay')
C.branche(
    'Quesnay et les physiocrates',
    partie(
        'Quesnay construit le premier système économique complet : une source de richesse '
        '— la terre —, une structure sociale en trois classes, un capital sous le nom '
        'd’avances, un modèle de circulation et une politique. Chaque élément découle du '
        'précédent.',
        ['L’ordre naturel et la productivité de la terre posent le principe.',
         'Les trois classes sociales en tirent une lecture fonctionnelle de la société.',
         'Les avances expliquent comment l’agriculture peut produire chaque année.',
         'Le Tableau économique met le tout en circulation, et la politique du '
         'laissez-faire en découle directement.']),
    'La pensee de Quesnay',
    schemas=['s2'],
    sous=(
        C.sous('L’ordre naturel et la productivité de la terre',
               auteur('François Quesnay (1694-1774), médecin de Louis XV, affirme que la '
                      'seule véritable source de richesse est l’agriculture, parce qu’elle '
                      'seule tire profit du don gratuit de la nature : la terre produit '
                      'plus que ce qu’on lui a donné.',
                      'Le raisonnement s’appuie sur l’idée d’un ordre naturel, selon lequel '
                      'l’économie obéit à des lois fixes : si cet ordre est respecté, la '
                      'société prospère ; s’il est entravé, elle s’appauvrit. De là découle '
                      'tout le système. Puisque seule la terre crée un surplus, la richesse '
                      'd’une nation se mesure à ce surplus ; puisque ce surplus doit '
                      'circuler pour nourrir les autres activités, il faut en décrire la '
                      'circulation ; et puisque toute entrave le réduit, l’État ne doit pas '
                      'intervenir. Fils de laboureur devenu propriétaire foncier, Quesnay '
                      'observe directement ce que la terre produit.',
                      'L’ordre naturel est la pièce maîtresse : c’est lui qui transforme une '
                      'observation agronomique en doctrine politique, et c’est par lui que '
                      'la physiocratie devient le premier libéralisme économique '
                      'structuré.',
                      pts=['Quesnay (1694-1774), médecin de Louis XV.',
                           'L’agriculture seule tire profit du don gratuit de la nature.',
                           'L’ordre naturel : des lois fixes qu’il ne faut pas entraver.']),
               'La pensee de Quesnay'),
        C.sous('Les trois classes sociales',
               notion('Quesnay identifie trois classes indissociables. La classe '
                      'productive, les agriculteurs fermiers, seule créatrice de produit '
                      'net, c’est-à-dire de surplus après déduction des dépenses '
                      'nécessaires à la production. La classe stérile — artisans, '
                      'commerçants, industriels, fonctionnaires — qui transforme et échange '
                      'mais ne crée aucun surplus nouveau. La classe des propriétaires '
                      'fonciers — nobles, Église, État — qui perçoit rentes, impôts et '
                      'fermages.',
                      dist=('Stérile et inutile',
                            'La classe stérile n’est pas inutile : elle transforme et '
                            'échange, et le Tableau économique montre qu’elle est '
                            'indispensable à la circulation. Elle est dite stérile au sens '
                            'strict qu’elle ne crée pas de produit net : le critère est la '
                            'productivité, non l’utilité.'),
                      ex='Le produit net se calcule comme la valeur annuelle de la '
                         'production diminuée des dépenses en capital. C’est la grandeur '
                         'autour de laquelle tout le modèle est construit.',
                      note='Quesnay est le premier à classer l’économie en classes '
                           'sociales : Ricardo reprendra l’idée avec les propriétaires, les '
                           'capitalistes et les travailleurs, et Smith avec trois classes '
                           'sans hiérarchie.'),
               'Les 3 classes sociales'),
        C.sous('Les avances : l’ancêtre du capital',
               notion('Pour que l’agriculture produise chaque année, elle doit disposer de '
                      'capital : Quesnay l’appelle les avances et en distingue trois types. '
                      'Les avances annuelles — semences, engrais, entretien — sont des '
                      'dépenses en capital circulant. Les avances foncières sont les '
                      'investissements des propriétaires en capital fixe. Les avances '
                      'primitives sont le capital fixe durable : bétail, matériel agricole.',
                      dist=('Avances annuelles et avances primitives',
                            'Les premières sont consommées dans l’année et doivent être '
                            'reconstituées à chaque cycle ; les secondes durent plusieurs '
                            'années. La distinction anticipe celle du capital circulant et '
                            'du capital fixe.'),
                      ex='La production doit non seulement rembourser ces avances, mais '
                         'aussi dégager un produit net : c’est cette double exigence qui '
                         'rend le modèle dynamique, puisque le cycle doit se reproduire '
                         'd’une année sur l’autre.'),
               'Les avances l ancetre du capital'),
        C.sous('Le Tableau économique (1758)',
               meca('Le Tableau économique, publié en 1758 et revu en 1766, est le premier '
                    'schéma de circulation des richesses de l’histoire économique. Il suit '
                    'le produit net de main en main, et montre comment l’économie se '
                    'reproduit.',
                    [('L’agriculture dégage un produit net : deux milliards dans l’exemple '
                      'du cours.',
                      'Parce qu’elle produit plus que la valeur des avances consommées.'),
                     ('Ce produit net est versé aux propriétaires sous forme de rente.',
                      'Parce que ce sont eux qui perçoivent rentes, impôts et fermages.'),
                     ('Les propriétaires dépensent : un milliard à la classe productive, '
                      'un milliard à la classe stérile.',
                      'Parce qu’ils ne produisent pas : leur revenu ne revient dans '
                      'l’économie que par leurs achats.'),
                     ('La classe stérile achète ensuite pour un milliard à '
                      'l’agriculture.',
                      'Parce qu’elle doit se nourrir et s’approvisionner en matières '
                      'premières agricoles.'),
                     ('La classe productive reconstitue ses avances et relance le cycle.',
                      'Parce qu’elle a récupéré de quoi financer les semences, les '
                      'engrais et l’entretien de l’année suivante.')],
                    'C’est le premier modèle de circuit économique de l’histoire : il '
                    'garantit la reproduction de l’économie d’une année sur l’autre, à '
                    'condition que chaque flux parvienne à destination. L’intérêt du modèle '
                    'est précisément là : il permet de montrer qu’une entrave en un point '
                    'du circuit se propage à l’ensemble.',
                    hyp=['Si les propriétaires thésaurisent leur rente au lieu de la '
                         'dépenser, la classe productive ne récupère pas de quoi '
                         'reconstituer ses avances : le cycle se contracte.',
                         'Si le prix du blé est bloqué, le revenu agricole baisse, les '
                         'avances diminuent, le produit net diminue et tout le circuit '
                         's’effondre : c’est l’argument décisif de la politique '
                         'physiocrate.'],
                    pts=['1758, version définitive 1766.',
                         'Produit net de deux milliards, redépensé pour moitié dans chaque '
                         'classe.',
                         'Premier modèle de circuit économique de l’histoire.']),
               'Le Tableau economique',
               schemas=['s2']),
        C.sous('Le laissez-faire physiocrate',
               notion('Pour Quesnay, l’État ne doit pas entraver l’ordre naturel : sa '
                      'politique est non interventionniste, surtout en matière agricole. '
                      'Les physiocrates défendent la liberté de produire, d’échanger, des '
                      'prix, et le libre-échange des grains. Vincent de Gournay '
                      '(1712-1759) en donne la formule : « Laissez faire les hommes, '
                      'laissez passer les marchandises. »',
                      dist=('Libéralisme physiocrate et libéralisme classique',
                            'Le libéralisme physiocrate est déduit d’une doctrine de '
                            'l’ordre naturel : il faut laisser faire parce que les lois '
                            'économiques sont naturelles. Le libéralisme de Smith sera '
                            'déduit d’un mécanisme : la concurrence et la main invisible '
                            'produisent l’harmonie. Les conclusions se ressemblent, les '
                            'fondements non.'),
                      ex='Le raisonnement est entièrement circulatoire : le revenu des '
                         'agriculteurs dépend du prix du blé, donc si l’État bloque les '
                         'prix ou empêche l’exportation, le revenu baisse, les avances '
                         'diminuent, le produit net diminue, et tout le circuit s’effondre.'),
               'La politique physiocrate'),
        C.sous('L’héritage et les limites de Quesnay',
               fait('Quesnay est le premier à classer l’économie en classes sociales et à '
                    'défendre une politique économique libérale structurée, influençant les '
                    'classiques et jusqu’à Adam Smith. Les limites relevées par le cours '
                    'sont de deux ordres : une vision trop restrictive de la richesse, et '
                    'un modèle qui suppose une agriculture parfaitement régulière.',
                    'La critique décisive viendra de Ricardo, qui reprend la centralité de '
                    'la terre mais en montre le revers : lorsqu’on exploite des terres de '
                    'moins en moins fertiles, les gains de production diminuent. C’est la '
                    'loi des rendements décroissants. Ricardo prolonge donc l’analyse '
                    'physiocratique tout en montrant que la terre, source de richesse, peut '
                    'aussi devenir une contrainte pour la croissance. C’est l’articulation '
                    'la plus utile entre les deux auteurs.',
                    pts=['Premier à raisonner en classes sociales et en circuit.',
                         'Limite : la richesse réduite à l’agriculture.',
                         'Ricardo retourne l’argument avec les rendements '
                         'décroissants.']),
               'L heritage de Quesnay'),
    ))

# ======================================== 3. Ricardo
C.zone('David RICARDO Loi des rendements decroissants')
C.branche(
    'Ricardo : rendements décroissants et état stationnaire',
    partie(
        'Ricardo tire les conséquences de la fertilité inégale des terres, et aboutit à '
        'une conclusion sombre : la croissance s’étouffe elle-même. Il fournit par '
        'ailleurs, avec l’avantage comparatif, l’argument le plus durable en faveur du '
        'libre-échange.',
        ['La loi des rendements décroissants pose le mécanisme de départ.',
         'La rente foncière et la baisse du taux de profit en sont les conséquences '
         'distributives.',
         'L’état stationnaire est le point d’arrivée, présenté comme inévitable.',
         'L’avantage comparatif conclut : la spécialisation internationale peut repousser '
         'la contrainte.']),
    'David RICARDO Loi des rendements decroissants',
    schemas=['s3'],
    sous=(
        C.sous('La loi des rendements décroissants',
               meca('Ricardo, dans Principes de l’économie politique et de l’impôt (1817), '
                    'démontre que l’agriculture devient mécaniquement moins productive à '
                    'mesure que la population croît. L’enchaînement est entièrement '
                    'déductif.',
                    [('La population augmente, donc la demande de nourriture augmente.',
                      'Parce qu’il faut nourrir davantage de personnes avec le même '
                      'territoire.'),
                     ('Il faut donc mettre en culture de nouvelles terres.',
                      'Parce que la production des terres déjà cultivées ne suffit plus à '
                      'la demande.'),
                     ('Ces nouvelles terres sont moins fertiles que les précédentes.',
                      'Parce que les meilleures terres — sol fertile, bonne exposition, '
                      'proximité — sont cultivées en premier.'),
                     ('Chaque unité de travail ou de capital produit donc de moins en '
                      'moins de récolte.',
                      'Parce que le rendement dépend de la qualité de la terre : c’est la '
                      'loi des rendements décroissants.'),
                     ('Le coût de production du blé augmente, donc son prix monte.',
                      'Parce que le prix est fixé par la terre marginale, la moins '
                      'productive, qui doit couvrir ses coûts.')],
                    'La loi a des conséquences majeures sur toute l’économie, et elle '
                    'retourne la thèse physiocratique : chez Quesnay, l’agriculture crée la '
                    'richesse par son surplus ; chez Ricardo, ce surplus peut diminuer '
                    'mécaniquement. La richesse venant de la terre n’est donc pas garantie.',
                    hyp=['Si le progrès technique relève la productivité des terres '
                         'marginales, la loi est repoussée : c’est l’hypothèse que Ricardo '
                         'ne retient pas, et dont l’histoire montrera la portée.',
                         'Si l’on peut importer du blé, le prix intérieur cesse d’être fixé '
                         'par la terre marginale nationale : c’est l’argument que Ricardo '
                         'développe lui-même avec l’avantage comparatif.'],
                    pts=['Principes de l’économie politique et de l’impôt (1817).',
                         'Les meilleures terres sont cultivées en premier.',
                         'Le prix est fixé par la terre marginale.']),
               'Il definit la loi des rendements decroissants'),
        C.sous('La rente foncière et la baisse du taux de profit',
               meca('De la hausse du prix du blé, Ricardo tire une redistribution entre les '
                    'trois classes : les propriétaires gagnent, les fermiers perdent, et '
                    'c’est ce transfert qui enclenche la mécanique de l’état stationnaire.',
                    [('Le prix du blé est fixé par la terre marginale, qui ne dégage aucun '
                      'surplus.',
                      'Parce qu’elle vend à son coût : elle ne gagne rien de plus.'),
                     ('Les terres plus fertiles vendent au même prix avec un coût '
                      'inférieur.',
                      'Parce que leur rendement est meilleur : elles dégagent donc un '
                      'surplus.'),
                     ('Ce surplus est la rente différentielle, perçue par les '
                      'propriétaires.',
                      'Parce qu’il correspond à la différence de revenu entre une terre '
                      'fertile et la terre marginale, et qu’il revient au propriétaire du '
                      'sol.'),
                     ('La rente augmente donc avec la population, et les profits des '
                      'fermiers diminuent.',
                      'Parce que la valeur ajoutée est captée par la rente : c’est la '
                      'baisse tendancielle du taux de profit.')],
                    'La répartition se déplace ainsi des capitalistes vers les '
                    'propriétaires fonciers, sans qu’aucune décision ne l’ait voulu. '
                    'Puisque le profit est pour Ricardo le moteur de l’économie, cette '
                    'baisse est le mécanisme par lequel la croissance se bloque.',
                    hyp=['Si les salaires peuvent baisser, les profits résistent plus '
                         'longtemps : mais Ricardo suppose que les salaires suivent le prix '
                         'de la nourriture, puisqu’il faut bien que les travailleurs se '
                         'nourrissent.',
                         'Si la rente est taxée, le transfert est corrigé : c’est pourquoi '
                         'le titre de l’ouvrage associe l’économie politique et l’impôt.'],
                    pts=['Rente différentielle : l’écart avec la terre marginale.',
                         'Les propriétaires captent le surplus, les fermiers perdent leur '
                         'profit.',
                         'Baisse tendancielle du taux de profit.']),
               'la rente fonciere des proprietaires augmente',
               schemas=['s3']),
        C.sous('L’état stationnaire',
               notion('L’état stationnaire est la situation dans laquelle il n’y a plus de '
                      'profit, donc plus d’investissement, donc plus de croissance : '
                      'l’économie atteint un point d’arrêt naturel. C’est, pour Ricardo, le '
                      'destin final de l’économie capitaliste — une phase de croissance, '
                      'puis une baisse des profits, puis l’arrêt.',
                      dist=('Crise et état stationnaire',
                            'Une crise est un accident conjoncturel dont on peut sortir ; '
                            'l’état stationnaire est un point d’arrivée structurel, '
                            'atteint par le fonctionnement normal du système. Rien ne s’est '
                            'détraqué : la croissance s’étouffe elle-même.'),
                      ex='L’enchaînement est le suivant : la demande alimentaire croît avec '
                         'la population, il faut cultiver des terres moins fertiles, le '
                         'coût de la nourriture augmente, les salaires doivent suivre, les '
                         'profits se réduisent. Plus un pays s’enrichit et se peuple, plus '
                         'son agriculture devient coûteuse et moins productive à la marge.',
                      note='Ricardo regarde l’économie par l’offre : ce sont les conditions '
                           'de production, non la demande, qui déterminent la trajectoire '
                           'de long terme.'),
               'le destin final de l economie selon Ricardo'),
        C.sous('L’avantage comparatif',
               auteur('Selon Ricardo, chaque pays a intérêt à se spécialiser dans les '
                      'productions pour lesquelles il dispose d’un avantage comparatif, '
                      'c’est-à-dire là où son coût d’opportunité est le plus faible. Le '
                      'coût d’opportunité est ce à quoi l’on renonce pour produire une '
                      'unité supplémentaire d’un bien.',
                      'Le raisonnement est contre-intuitif, et c’est ce qui en fait la '
                      'force. Même si un pays est plus productif que l’autre dans tous les '
                      'secteurs, la spécialisation reste avantageuse : si le Portugal est '
                      'plus productif que l’Angleterre dans deux secteurs, il a intérêt à '
                      'se spécialiser là où son avantage est le plus grand, et l’Angleterre '
                      'dans l’autre. Ce qui compte n’est pas la productivité absolue mais '
                      'le sacrifice relatif : si produire une unité de vin empêche de '
                      'produire deux unités de drap, le vin coûte deux draps. Le commerce '
                      'international peut donc être mutuellement bénéfique, et le '
                      'libre-échange devient une source d’enrichissement des nations.',
                      'L’avantage comparatif est l’argument qui permet de montrer que le '
                      'gain à l’échange ne suppose aucune supériorité : il suffit que les '
                      'coûts d’opportunité diffèrent. C’est la formulation à mobiliser dès '
                      'qu’un sujet porte sur les fondements du libre-échange.',
                      pts=['Coût d’opportunité : ce à quoi on renonce.',
                           'Exemple du cours : Portugal et Angleterre, vin et drap.',
                           'L’avantage absolu n’est pas nécessaire au gain à '
                           'l’échange.']),
               'avantage comparatif'),
    ))

# ======================================== 4. Smith
C.zone('ADAM SMITH 1723')
C.branche(
    'Smith : la richesse par la division du travail',
    partie(
        'Smith élargit la source de la richesse : non plus la terre seule, mais le travail '
        'humain et son organisation. Sa démonstration part de la division du travail, '
        'remonte à sa condition — l’étendue du marché — puis explique la coordination par '
        'la main invisible.',
        ['Le point de départ est l’origine de la richesse : Smith ajoute l’industrie à '
         'l’agriculture.',
         'La division du travail fournit la démonstration centrale, avec la manufacture '
         'd’épingles.',
         'L’étendue du marché en est la condition préalable : sans échange, pas de '
         'division du travail.',
         'La main invisible explique enfin la coordination, et les trois classes la '
         'répartition.']),
    'ADAM SMITH 1723',
    schemas=['s4'],
    sous=(
        C.sous('La division du travail',
               auteur('Dans Recherches sur la nature et les causes de la richesse des '
                      'nations (1776), Smith soutient, contre les physiocrates, que la '
                      'richesse ne vient pas seulement de l’agriculture : elle provient de '
                      'la manière dont les hommes organisent et spécialisent leur travail.',
                      'La démonstration passe par l’exemple de la manufacture d’épingles. '
                      'En divisant les tâches — un ouvrier tire le fil, un autre coupe, un '
                      'autre aiguise, un autre emballe — la production passe de 20 épingles '
                      'à 4 800 : la productivité est multipliée par plusieurs centaines. '
                      'Smith explique que la division du travail améliore trois choses : '
                      'l’habileté de chacun, le temps gagné puisqu’on évite les changements '
                      'de tâche, et l’invention de machines, les travailleurs cherchant à '
                      'rendre leur travail plus facile. Le point de départ anthropologique '
                      'est que chaque individu cherche son intérêt personnel, ce qui n’est '
                      'pas dangereux mais stimule l’activité.',
                      '« La richesse provient de la division du travail » : la formule est '
                      'la thèse centrale de Smith, à condition de nommer aussitôt sa '
                      'condition — l’échange et l’étendue du marché — sans quoi la division '
                      'du travail n’a pas lieu.',
                      pts=['Richesse des nations (1776).',
                           'Manufacture d’épingles : de 20 à 4 800 épingles.',
                           'Trois effets : habileté, temps gagné, invention de '
                           'machines.']),
               'Smith part d un exemple celebre'),
        C.sous('L’étendue du marché',
               notion('La division du travail n’existe que si les gens peuvent échanger '
                      'les produits : l’échange et l’étendue des marchés en sont le '
                      'préalable. D’où le rôle essentiel du marché, où les prix s’ajustent '
                      'et où l’offre et la demande s’équilibrent.',
                      dist=('Cause et condition de la richesse',
                            'La division du travail est la cause de la productivité ; '
                            'l’étendue du marché en est la condition. Un atelier ne peut '
                            'spécialiser ses ouvriers que s’il écoule une production '
                            'nombreuse : la taille du débouché commande le degré de '
                            'division possible.'),
                      ex='C’est par là que le libre-échange entre dans l’argumentaire de '
                         'Smith : élargir le marché, c’est permettre une division du '
                         'travail plus poussée, donc une productivité plus élevée. Le '
                         'commerce international n’est pas seulement un échange, c’est une '
                         'condition de la croissance.'),
               'L etendue du marche condition de la prosperite'),
        C.sous('La main invisible',
               auteur('Adam Smith est persuadé que la conduite des marchés est '
                      'naturellement harmonieuse, parce que la concurrence se trouve au '
                      'cœur du fonctionnement de l’économie. Les individus sont égoïstes '
                      'par nature, mais cet égoïsme est tempéré par les mécanismes du '
                      'marché.',
                      'Le mécanisme est celui de la flexibilité des prix. Lorsque la '
                      'demande augmente, les prix montent ; lorsque l’offre augmente, les '
                      'prix baissent : ce mouvement assure un équilibre spontané. Chaque '
                      'individu cherche son intérêt, et sans le vouloir contribue à '
                      'l’intérêt général. La main invisible n’est donc pas une providence, '
                      'c’est un effet de composition : la concurrence transforme la '
                      'poursuite des intérêts particuliers en une allocation acceptable '
                      'des ressources, à condition que les prix soient libres de varier.',
                      'La main invisible est l’argument à mobiliser pour la régulation '
                      'marchande, mais il faut en énoncer la condition : elle suppose la '
                      'concurrence et la flexibilité des prix. C’est précisément en '
                      'relâchant cette condition que Keynes puis les théoriciens des '
                      'imperfections de marché construiront leurs objections.',
                      pts=['La concurrence au cœur du fonctionnement de l’économie.',
                           'Les prix ajustent l’offre et la demande.',
                           'L’intérêt particulier concourt sans le vouloir à l’intérêt '
                           'général.']),
               'La main invisible Adam Smith est persuade'),
        C.sous('Les trois classes et le cercle vertueux',
               notion('Smith distingue trois classes économiques : les propriétaires '
                      'fonciers, dont le revenu est la rente ; les industriels, dont le '
                      'revenu est le profit et dont le rôle est d’investir, d’acheter des '
                      'machines et d’organiser la production ; les travailleurs, dont le '
                      'revenu est le salaire et qui vendent leur force de travail.',
                      dist=('Les classes chez Smith et chez Quesnay',
                            'Chez Quesnay, les classes sont hiérarchisées par leur '
                            'productivité : une seule crée le produit net. Chez Smith, '
                            'elles fonctionnent conjointement, sans hiérarchie. Le '
                            'changement est décisif : l’industrie cesse d’être stérile.'),
                      ex='Le cercle vertueux de la croissance est en cinq temps : '
                         'l’épargne permet d’investir, l’investissement crée des machines, '
                         'les machines augmentent la productivité, la productivité '
                         'augmente les revenus, les revenus permettent une nouvelle '
                         'épargne. Il suppose que les coûts des entreprises soient '
                         'contenus : d’où le refus des droits de douane.',
                      note='Smith et les classiques constatent que les salaires tendent à '
                           'baisser au fil du temps, de manière inéluctable : c’est la loi '
                           'd’airain des salaires. Comme Ricardo, Smith regarde toujours '
                           'l’économie par l’offre.'),
               'Les trois classes economiques chez Smith',
               schemas=['s4']),
    ))

# ======================================== 5. Malthus
C.zone('THOMAS MALTHUS')
C.branche(
    'Malthus : rareté, population et demande effective',
    partie(
        'Malthus est le pessimiste du courant classique, et le plus surprenant : il fonde '
        'l’économie sur le principe de rareté, puis anticipe de cent cinquante ans la '
        'notion keynésienne de demande effective.',
        ['Le contexte explique le pessimisme : enclosures et explosion démographique.',
         'La rente différentielle et les trois lois donnent le cœur de l’analyse.',
         'La demande effective constitue l’apport le plus inattendu, contre Say.',
         'La version révisée de 1803 nuance la thèse, et le cours en tire le bilan.']),
    'THOMAS MALTHUS',
    schemas=['s4'],
    sous=(
        C.sous('Le contexte : enclosures et population',
               fait('Les analyses de Malthus, dans l’Essai sur le principe de la population '
                    '(1798), sont influencées par le mouvement des enclosures en '
                    'Angleterre : les terres passent de l’open-field, exploité '
                    'collectivement, à la clôture obligatoire et aux grandes propriétés '
                    'privées. La conséquence est double — hausse de la productivité '
                    'agricole, mais expulsion des petits paysans devenus ouvriers pauvres.',
                    'Le contexte explique la forme de l’argument. Malthus observe une '
                    'augmentation très forte de la population anglaise en même temps qu’une '
                    'misère ouvrière croissante, et il en conclut à un décalage entre la '
                    'croissance de la population et celle des subsistances. Les Poor laws '
                    'sont dans son viseur, parce qu’il y voit un soutien qui, en permettant '
                    'aux plus pauvres de subsister, alimente précisément la croissance '
                    'démographique qu’il juge excessive.',
                    pts=['Essai sur le principe de la population (1798).',
                         'Enclosures : de l’open-field à la propriété privée clôturée.',
                         'Productivité en hausse, petits paysans expulsés.']),
               'Le mouvement des enclosures'),
        C.sous('La rente différentielle et les trois lois',
               auteur('Malthus montre que toutes les terres ne se valent pas et en tire la '
                      'rente différentielle. On lui doit par ailleurs les trois lois de '
                      'base de l’économie classique : la loi de population, la loi des '
                      'rendements décroissants et la théorie de la rente.',
                      'Le raisonnement sur la rente est arithmétique. Une bonne terre '
                      'produit 30 pour un coût de 10, une terre moyenne 20 pour 10, une '
                      'terre marginale 10 pour 10. Le prix du blé est fixé par la terre '
                      'marginale, qui ne dégage aucun surplus : elle vend 10 et coûte 10. '
                      'La terre moyenne vend au même prix avec un coût réel plus faible, '
                      'elle fait donc un surplus, et la bonne terre un surplus encore plus '
                      'grand. Cet écart est la rente différentielle, revenu lié à l’inégale '
                      'fertilité, qui accroît les inégalités entre propriétaires. Le cours '
                      'précise que Ricardo systématisera cette idée, mais que Malthus en '
                      'est l’origine.',
                      'Les analyses de Malthus reposent sur une idée centrale, le principe '
                      'de rareté : l’activité économique est une lutte permanente entre des '
                      'hommes aux besoins illimités et une nature avare, aux ressources '
                      'limitées. Ce principe devient la base de toute l’économie politique, '
                      'et c’est à ce titre que Malthus est un auteur fondamental.',
                      pts=['Rente différentielle : écart avec la terre marginale.',
                           'Trois lois : population, rendements décroissants, rente.',
                           'Principe de rareté : besoins illimités, nature avare.'],
                      note='Malthus propose une démarche dynamique : il étudie des '
                           'trajectoires longues — population, ressources, prix — ce qui en '
                           'fait un auteur fondamental mais profondément pessimiste.'),
               'la rente differentielle'),
        C.sous('La demande effective, avant Keynes',
               auteur('Contrairement à Say, pour qui l’offre crée sa propre demande, '
                      'Malthus montre que l’économie peut être en surproduction parce que '
                      'les travailleurs sont trop pauvres pour acheter ce qu’ils '
                      'produisent. Il introduit la demande effective : la demande '
                      'réellement solvable, c’est-à-dire la quantité d’un bien demandée par '
                      'ceux qui ont les moyens d’en payer le prix.',
                      'L’enchaînement est explicite dans le cours. Si les revenus sont trop '
                      'faibles, la demande baisse ; les entreprises vendent moins ; la '
                      'production diminue ; le chômage augmente. La production n’est donc '
                      'pas automatiquement absorbée par la demande : pour qu’il y ait '
                      'demande, il faut des consommateurs qui aient les moyens d’acheter. '
                      'Malthus va plus loin en voyant dans l’épargne une cause possible de '
                      'sous-consommation, ce qui l’oppose frontalement à l’idée classique '
                      'selon laquelle l’épargne finance toujours l’investissement.',
                      'Malthus est un précurseur direct de Keynes : l’intuition de la '
                      'demande effective, souvent attribuée à tort au seul Keynes, est '
                      'formulée cent cinquante ans plus tôt. C’est l’un des rapprochements '
                      'les plus payants en dissertation, parce qu’il interdit de réduire '
                      'les classiques à une pensée de l’offre.',
                      pts=['Demande effective : la demande solvable.',
                           'Opposition directe à la loi des débouchés de Say.',
                           'L’épargne comme cause possible de sous-consommation.']),
               'La demande effective Malthus precurseur de Keynes'),
        C.sous('La version révisée de 1803',
               fait('Malthus atténue sa vision dans la deuxième version de son ouvrage, en '
                    '1803 : il a voyagé en France et le contexte a changé — fin des '
                    'mauvaises récoltes, développement du commerce international. Il admet '
                    'alors que les progrès de la productivité permettent une plus grande '
                    'production, que les importations de blé accroissent l’offre '
                    'disponible, et que l’émigration permet de déverser les excédents de '
                    'population.',
                    'Le cours est explicite sur l’erreur rétrospective : Malthus n’a pas '
                    'pris la mesure du bouleversement démographique en cours, et n’a pas vu '
                    'que le facteur décisif n’était pas la hausse de la fécondité. '
                    'L’intérêt de la révision de 1803 est méthodologique : elle montre '
                    'qu’un auteur peut amender sa thèse sous l’effet des faits, et elle '
                    'fournit de quoi nuancer une dissertation qui opposerait un Malthus '
                    'uniformément pessimiste à un Smith uniformément optimiste.',
                    pts=['Deuxième version de l’Essai en 1803.',
                         'Trois atténuations : productivité, importations, émigration.',
                         'Erreur rétrospective sur la dynamique démographique.']),
               'la version revisee de 1803'),
    ))

# ======================================== 6. Marx
C.zone('MARX LA THEORIE ECONOMIQUE MARXISTE')
C.branche(
    'Marx : valeur, plus-value et crises',
    partie(
        'Marx déplace l’explication de la misère : elle n’est pas naturelle, comme chez '
        'Malthus, mais sociale et historique. Sa démonstration part de la valeur, en tire '
        'la plus-value, puis la baisse du taux de profit, puis les crises.',
        ['La valeur et la plus-value posent l’origine du profit dans l’exploitation du '
         'travail.',
         'La distinction du capital constant et du capital variable permet de calculer le '
         'taux de profit.',
         'La baisse tendancielle de ce taux est la contradiction interne du système.',
         'Le cycle des crises en découle, et la comparaison avec les classiques situe '
         'Marx.']),
    'MARX LA THEORIE ECONOMIQUE MARXISTE',
    schemas=['s5'],
    sous=(
        C.sous('Valeur, plus-value et exploitation',
               auteur('Pour Marx, toute marchandise possède une valeur d’usage, son utilité '
                      'concrète, et une valeur d’échange, sa valeur sur le marché. La '
                      'valeur d’échange n’est pas déterminée par l’utilité mais par le '
                      'travail incorporé : c’est la valeur-travail. Le travail lui-même '
                      'devient une marchandise.',
                      'Le point décisif est que le travailleur ne vend pas son travail '
                      'achevé mais sa force de travail pour une durée donnée. Pendant la '
                      'journée de travail, l’ouvrier produit une valeur supérieure à celle '
                      'de son salaire : une partie de la journée sert à produire '
                      'l’équivalent de son salaire, le reste produit un surplus que '
                      's’approprie le capitaliste. C’est la plus-value, définie dans le '
                      'cours comme ce que rapporte le salarié diminué de son salaire. Le '
                      'profit est donc au cœur du capitalisme, et il repose sur '
                      'l’exploitation du travail.',
                      'La plus-value est le concept qui permet de dire que le profit n’est '
                      'pas une rémunération du risque ou de l’attente, mais un '
                      'prélèvement : c’est la formulation la plus directe de la rupture de '
                      'Marx avec l’économie politique classique.',
                      pts=['Valeur d’usage et valeur d’échange.',
                           'Valeur-travail : la valeur vient du travail incorporé.',
                           'Plus-value : ce que rapporte le salarié moins son salaire.'],
                      note='Marx rejette la lecture naturaliste de Malthus : pour lui la '
                           'pauvreté n’est pas due à une surpopulation naturelle, mais à '
                           'l’exploitation capitaliste et à l’existence d’une réserve de '
                           'travailleurs disponibles. On passe d’une explication '
                           'démographique de la misère à une explication sociale et '
                           'historique.'),
               'La valeur la plus value et l exploitation'),
        C.sous('Capital constant, capital variable, taux de profit',
               notion('Marx distingue deux composantes du capital engagé. Le capital '
                      'constant désigne les moyens de production : machines, bâtiments, '
                      'matières premières. Le capital variable correspond à la valeur du '
                      'travail — il est dit variable parce qu’il est la seule source de '
                      'création de valeur nouvelle, le travail humain vivant étant seul '
                      'capable de produire plus qu’il ne coûte.',
                      dist=('Capital constant et capital variable',
                            'Le constant transmet de la valeur sans en créer : une machine '
                            'restitue au produit ce qu’elle a coûté. Le variable crée de '
                            'la valeur nouvelle. C’est pourquoi la plus-value ne peut '
                            'venir que du second, ce qui commande toute la suite du '
                            'raisonnement.'),
                      ex='Le taux de profit est le rapport entre la plus-value produite et '
                         'l’ensemble du capital engagé. En divisant numérateur et '
                         'dénominateur par le capital variable, Marx fait apparaître deux '
                         'rapports : le taux de plus-value et la composition organique du '
                         'capital.'),
               'Capital constant capital variable et taux de profit'),
        C.sous('La baisse tendancielle du taux de profit',
               meca('Avec le développement du capitalisme, la composition organique du '
                    'capital augmente : les entreprises utilisent de plus en plus de '
                    'machines par rapport au travail humain. Cette évolution engendre une '
                    'contradiction interne.',
                    [('Les capitalistes investissent davantage en machines pour accroître '
                      'leurs profits.',
                      'Parce que la mécanisation augmente la productivité et permet de '
                      'faire face à la concurrence.'),
                     ('La part du capital constant augmente, celle du capital variable '
                      'diminue relativement.',
                      'Parce que la même production mobilise plus de machines et moins de '
                      'travail : la composition organique s’élève.'),
                     ('Or seul le travail crée de la valeur nouvelle.',
                      'Parce que le capital constant ne transmet que la valeur qu’il '
                      'contient : la source de la plus-value se rétrécit.'),
                     ('Le taux de profit baisse donc tendanciellement.',
                      'Parce que la plus-value rapportée au capital total diminue à mesure '
                      'que le capital total s’alourdit.')],
                    'La recherche individuelle du profit détruit donc collectivement la '
                    'source du profit : c’est la contradiction interne du capitalisme chez '
                    'Marx. Cette baisse explique les crises économiques, le chômage, la '
                    'surproduction et les tensions sociales.',
                    hyp=['Si le taux de plus-value augmente assez — allongement de la '
                         'journée, intensification du travail — la baisse du taux de profit '
                         'peut être compensée : c’est pourquoi Marx parle d’une baisse '
                         'tendancielle et non mécanique.',
                         'Si la mécanisation abaisse aussi le coût du capital constant, '
                         'l’effet sur la composition organique est atténué.'],
                    pts=['Composition organique du capital : capital constant sur capital '
                         'variable.',
                         'Seul le travail vivant crée de la valeur nouvelle.',
                         'La baisse du taux de profit explique crises, chômage et '
                         'surproduction.']),
               'baisse tendancielle du taux de profit', depuis=400),
        C.sous('Approche classique et approche marxiste',
               notion('Les économistes classiques considèrent que l’économie obéit à des '
                      'lois naturelles et tend vers l’équilibre. Marx rejette cette '
                      'vision : pour lui, les lois économiques sont historiques et liées au '
                      'mode de production. Schumpeter le qualifie néanmoins de « dernier '
                      'des classiques », bien qu’il ne soit généralement pas rangé parmi '
                      'eux.',
                      dist=('Lois naturelles et lois historiques',
                            'Une loi naturelle vaut en tout temps : le capitalisme serait '
                            'alors indépassable, et ses limites techniques. Une loi '
                            'historique vaut pour un mode de production donné : le '
                            'capitalisme est alors daté, conflictuel et destiné à être '
                            'dépassé. Toute la différence de vision tient là.'),
                      ex='Marx partage pourtant des fondements avec les classiques : il '
                         'reprend la théorie de la valeur-travail et la distinction entre '
                         'valeur d’usage et valeur d’échange. Mais il montre que la rente '
                         'foncière et le profit industriel sont deux formes '
                         'd’appropriation de la plus-value.',
                      note='Les points communs relevés par le cours sont nombreux : '
                           'l’analyse porte sur la production et la richesse, le travail y '
                           'est central, le profit est au centre du capitalisme, et '
                           'l’approche est dynamique et de long terme. Les différences '
                           'portent sur la théorie de la valeur, l’origine du profit, la '
                           'régulation et les crises, les classes sociales et la vision '
                           'globale du capitalisme.'),
               'Approche classique et approche marxiste'),
        C.sous('Le cycle des crises du capitalisme',
               meca('Le cours présente le cycle des crises comme un enchaînement de '
                    'contradictions, qui part de l’exploitation et y revient. Les crises ne '
                    'sont pas accidentelles mais structurelles.',
                    [('L’exploitation des prolétaires crée la plus-value.',
                      'Parce qu’ils produisent plus de valeur qu’ils n’en reçoivent sous '
                      'forme de salaire.'),
                     ('Pour accroître leurs profits, les entreprises investissent dans les '
                      'machines.',
                      'Parce que l’automatisation augmente la productivité face à la '
                      'concurrence.'),
                     ('La part du travail humain baisse, donc le taux de profit baisse.',
                      'Parce que seul le travail crée de la valeur nouvelle.'),
                     ('Les entreprises les moins rentables font faillite, le chômage '
                      'monte.',
                      'Parce qu’un taux de profit trop faible ne permet plus de poursuivre '
                      'l’activité.'),
                     ('Le chômage réduit le pouvoir d’achat, donc la demande.',
                      'Parce que les salaires sont le revenu principal de la majorité.'),
                     ('La production restant élevée, le système entre en surproduction.',
                      'Parce que trop de marchandises sont produites par rapport à la '
                      'capacité de consommation.')],
                    'Le cycle est donc fermé : c’est le fonctionnement normal du système '
                    'qui engendre la crise, non un dérèglement extérieur. Marx propose '
                    'ainsi une analyse globale du capitalisme fondée sur la valeur-travail, '
                    'l’exploitation source d’inégalités, les contradictions internes et la '
                    'lutte des classes.',
                    hyp=['Si les salaires augmentent assez pour absorber la production, la '
                         'surproduction est évitée — mais la plus-value diminue : la '
                         'contradiction se déplace au lieu de disparaître.',
                         'Si de nouveaux débouchés extérieurs s’ouvrent, la crise est '
                         'reportée dans le temps sans que son mécanisme soit affecté.'],
                    pts=['Les crises sont structurelles, non accidentelles.',
                         'Enchaînement : exploitation, mécanisation, baisse du profit, '
                         'faillites, chômage, surproduction.'],
                    note='Le cours évoque l’actualisation contemporaine de '
                         'l’exploitation : débats sur les bas salaires, les travailleurs '
                         'essentiels, les écarts de rémunération. La sociologue Alizée '
                         'Delpierre montre que l’exploitation moderne peut prendre des '
                         'formes invisibles, des employés domestiques très bien rémunérés '
                         'pouvant être dominés par une disponibilité quasi totale.'),
               'Le cycle des crises du capitalisme',
               schemas=['s5']),
    ))

# ======================================== 7. néoclassiques
C.zone('Les neoclassiques une nouvelle maniere de penser')
C.branche(
    'Les néoclassiques : l’économie des choix',
    partie(
        'À partir des années 1870, les marginalistes déplacent le regard : non plus les '
        'classes sociales et l’histoire, mais les choix individuels sous contrainte de '
        'rareté. Cette partie expose leur socle commun, puis les trois écoles qui s’en '
        'réclament.',
        ['La naissance du courant pose la rupture : l’économie devient la science des '
         'choix sous contrainte.',
         'L’individualisme méthodologique et la rationalité fournissent la méthode et '
         'l’hypothèse centrale.',
         'L’utilité marginale fonde la valeur et explique la demande.',
         'La concurrence pure et parfaite, puis les trois écoles — Lausanne, Cambridge, '
         'Vienne — concluent en montrant que le socle commun admet des variantes '
         'importantes.']),
    'Les neoclassiques une nouvelle maniere de penser',
    schemas=['s6'],
    sous=(
        C.sous('La naissance du courant néoclassique',
               notion('À partir des années 1870, des économistes appelés marginalistes '
                      'développent une nouvelle manière d’analyser l’économie. Leur '
                      'objectif est double : revenir à certaines idées libérales des '
                      'classiques, et proposer une économie plus rigoureuse, fondée sur le '
                      'raisonnement logique et mathématique. L’économie devient la science '
                      'des choix sous contrainte de rareté.',
                      dist=('Économie politique et science des choix',
                            'L’économie politique classique étudiait la production, la '
                            'répartition et les rapports sociaux. La science des choix '
                            'étudie les décisions d’agents face à des ressources limitées '
                            'et des besoins illimités. Le changement d’objet entraîne un '
                            'changement de méthode : on part de l’individu, non de la '
                            'classe.'),
                      ex='Chaque décision implique un arbitrage : choisir une option revient '
                         'à renoncer à une autre — c’est le coût d’opportunité. Le '
                         'consommateur dispose d’un revenu limité, le producteur fait face '
                         'à des contraintes de capital, de travail, de budget, de '
                         'technologie et de temps.',
                      note='Les marginalistes cherchent à rompre avec l’analyse de Marx, '
                           'jugée trop centrée sur les classes sociales et les rapports de '
                           'domination, tout en s’éloignant partiellement des classiques. '
                           'Leur courant deviendra la théorie économique dominante.'),
               'La naissance du courant neoclassique'),
        C.sous('Individualisme méthodologique et rationalité',
               notion('Les néoclassiques adoptent l’individualisme méthodologique : ils '
                      'expliquent les phénomènes économiques globaux à partir des '
                      'comportements individuels, puis les agrègent. Leur hypothèse '
                      'fondamentale est que les agents sont rationnels : l’individu compare '
                      'coûts et bénéfices, cherche à améliorer sa situation et agit de '
                      'manière cohérente. Ce comportement type est l’homo œconomicus.',
                      dist=('Agréger les individus et partir des structures',
                            'L’individualisme méthodologique pose que la somme des '
                            'comportements individuels donne le comportement collectif. '
                            'Les classiques et Marx partaient à l’inverse des classes et '
                            'des structures historiques. C’est de cette méthode que naît '
                            'l’approche microéconomique.'),
                      ex='Dans ce cadre, le consommateur maximise son utilité sous '
                         'contrainte de revenu, et le producteur son profit sous contrainte '
                         'de coûts et de technologie : les deux programmes ont la même '
                         'forme, ce qui donne au courant son unité formelle.'),
               'l individualisme methodologique'),
        C.sous('L’utilité marginale',
               notion('L’utilité totale mesure la satisfaction globale procurée par un '
                      'bien ; l’utilité marginale, la satisfaction apportée par une unité '
                      'supplémentaire consommée. Cette utilité marginale est décroissante : '
                      'plus on consomme un bien, moins chaque unité supplémentaire procure '
                      'de satisfaction.',
                      dist=('Valeur-travail et valeur-utilité',
                            'Pour les classiques et Marx, la valeur vient du travail '
                            'incorporé. Pour les néoclassiques, elle vient de la '
                            'satisfaction procurée à la marge. Le rejet de la '
                            'valeur-travail est le premier des points communs à tous les '
                            'néoclassiques.'),
                      ex='La loi d’utilité marginale décroissante permet d’expliquer la '
                         'demande : un individu accepte d’acheter un bien tant que le gain '
                         'de satisfaction est supérieur au prix payé. Le prix devient '
                         'l’élément central de coordination : si la demande excède l’offre '
                         'il augmente, dans le cas inverse il diminue.'),
               'l utilite marginale'),
        C.sous('La concurrence pure et parfaite',
               notion('La concurrence pure et parfaite repose sur cinq conditions : '
                      'l’homogénéité des produits, l’atomicité des agents, la mobilité des '
                      'facteurs de production, la libre entrée et la libre sortie, et la '
                      'transparence de l’information.',
                      dist=('Concurrence réelle et concurrence pure et parfaite',
                            'La concurrence des classiques est un processus observable, qui '
                            'fait baisser les prix et stimule l’efficacité. La concurrence '
                            'pure et parfaite est un modèle : un ensemble d’hypothèses '
                            'permettant de démontrer l’existence d’un équilibre. C’est en '
                            'levant ces hypothèses une à une que se construiront les '
                            'théories des défaillances du marché.'),
                      ex='Les néoclassiques formalisent ainsi l’intuition classique : là où '
                         'Smith valorisait la concurrence pour ses effets, ils en font un '
                         'cadre démontrable, ce qui permet d’énoncer précisément dans quels '
                         'cas le marché est efficace — et donc dans quels cas il ne l’est '
                         'pas.'),
               'La concurrence pure et parfaite'),
        C.sous('Walras et l’équilibre général',
               auteur('Léon Walras, dans Éléments d’économie politique pure (1874), fonde '
                      'l’école de Lausanne, la plus formalisée et mathématique. Il cherche '
                      'à démontrer que tous les marchés — biens, travail, capital — sont '
                      'interdépendants, et que l’économie peut atteindre un équilibre '
                      'général où tous s’équilibrent simultanément.',
                      'La démonstration mobilise des équations et un mécanisme : le '
                      'commissaire-priseur, qui ajuste les prix jusqu’à l’égalité de '
                      'l’offre et de la demande. Chez Walras, le marché est donc un système '
                      'cohérent, autorégulé par les prix. La spécificité de son approche '
                      'est assumée : très abstraite, confiante dans l’équilibre, et peu '
                      'intéressée par l’histoire ou les institutions. C’est cette '
                      'abstraction qui en fait la cible privilégiée des critiques '
                      'ultérieures, de l’école autrichienne à la théorie du déséquilibre.',
                      'L’équilibre général est la formulation la plus forte de '
                      'l’autorégulation : il ne dit pas qu’un marché s’équilibre, mais que '
                      'tous s’équilibrent ensemble. C’est aussi la plus exigeante, et '
                      'toutes les objections au cadre néoclassique visent l’une de ses '
                      'conditions.',
                      pts=['Éléments d’économie politique pure (1874).',
                           'Équilibre général : tous les marchés simultanément.',
                           'Le commissaire-priseur ajuste les prix.']),
               'L ecole de Lausanne'),
        C.sous('Marshall et l’équilibre partiel',
               auteur('Alfred Marshall, dans Principes d’économie politique (1890), fonde '
                      'avec Jevons — Théorie de l’économie politique (1871) — l’école de '
                      'Cambridge : mêmes bases néoclassiques, mais approche plus réaliste '
                      'et pragmatique.',
                      'Contrairement à Walras, Marshall étudie les marchés un par un, en '
                      'équilibre partiel ; il introduit la distinction entre court terme et '
                      'long terme ; et il accorde une importance aux coûts de production en '
                      'complément de l’utilité. Son explication du prix est symétrique : la '
                      'demande dépend de l’utilité marginale, l’offre dépend des coûts, et '
                      'le prix résulte de leur rencontre — c’est la métaphore des deux '
                      'lames de ciseaux. Marshall cherche ainsi à rendre la théorie '
                      'opérationnelle et plus proche des faits.',
                      'La métaphore des ciseaux est la formulation la plus efficace du '
                      'compromis marshallien : ni l’utilité seule, ni les coûts seuls, mais '
                      'leur rencontre. C’est elle qui a fait du cadre offre-demande '
                      'l’instrument standard de l’analyse microéconomique.',
                      pts=['Principes d’économie politique (1890).',
                           'Équilibre partiel, marché par marché.',
                           'Les deux lames de ciseaux : utilité et coûts.']),
               'L ecole de Cambridge'),
        C.sous('Menger, l’école autrichienne et Hayek',
               auteur('Carl Menger, dans Fondements d’économie politique (1871), fonde '
                      'l’école autrichienne. Comme les autres néoclassiques, il défend la '
                      'valeur-utilité et insiste sur la subjectivité des préférences, mais '
                      'il refuse la formalisation mathématique excessive et les modèles trop '
                      'abstraits.',
                      'Pour les Autrichiens, l’économie est un processus dynamique, '
                      'l’information est dispersée, et le marché est un processus de '
                      'découverte, non un état d’équilibre figé. Ils rejettent donc l’idée '
                      'même d’un équilibre général : dans l’économie réelle, l’information '
                      'est fragmentée et subjective, et aucun agent n’en dispose de la '
                      'totalité. L’école adopte l’individualisme méthodologique — seuls les '
                      'individus agissent — et critique la concurrence pure et parfaite. '
                      'Hayek y ajoute une thèse monétaire : la monnaie n’est pas neutre, '
                      'une création monétaire excessive fait baisser artificiellement les '
                      'taux d’intérêt, provoque un surinvestissement et peut conduire à des '
                      'crises.',
                      'Contrairement aux autres néoclassiques, Hayek admet donc '
                      'l’instabilité du capitalisme et la possibilité de crises : c’est la '
                      'nuance à ne pas manquer, parce qu’elle interdit de traiter le '
                      'libéralisme comme un bloc homogène.',
                      pts=['Fondements d’économie politique (1871).',
                           'Le marché comme processus de découverte, non comme équilibre.',
                           'Hayek : la monnaie n’est pas neutre, le surinvestissement mène '
                           'à la crise.'],
                      note='Spécificités relevées par le cours : rejet des mathématiques, '
                           'importance du temps et de l’incertitude, méfiance envers les '
                           'modèles d’équilibre parfait.'),
               'L ecole autrichienne'),
    ))

# ======================================== 8. Keynes
C.zone('John Maynard Keynes')
C.branche(
    'Keynes : la demande effective',
    partie(
        'La crise des années 1930 met en échec la confiance néoclassique dans '
        'l’autorégulation : le chômage de masse persiste. Keynes explique pourquoi une '
        'économie peut rester durablement en crise, en renversant le sens de la causalité '
        'économique.',
        ['La rupture méthodologique vient d’abord : le court terme au centre, contre '
         'l’analyse de long terme.',
         'La demande effective fournit le principe central : la demande commande '
         'l’offre.',
         'Consommation, épargne et investissement précisent les comportements, et la '
         'monnaie cesse d’être neutre.',
         'L’équilibre de sous-emploi conclut : un équilibre stable avec du chômage '
         'involontaire.']),
    'John Maynard Keynes',
    schemas=['s7', 's8'],
    sous=(
        C.sous('La rupture avec les classiques',
               auteur('Keynes écrit dans un contexte de crise profonde — Grande Dépression '
                      'de 1929, chômage de masse durable, échec des mécanismes de marché à '
                      'rétablir le plein-emploi. Il publie en 1936 la Théorie générale de '
                      'l’emploi, de l’intérêt et de la monnaie.',
                      'Sa critique porte d’abord sur la méthode. L’économie dominante est '
                      'selon lui trop abstraite, trop éloignée de la réalité, et fondée sur '
                      'des hypothèses irréalistes : plein-emploi, rationalité parfaite. '
                      'D’où la formule « à long terme, nous serons tous morts », par '
                      'laquelle il refuse une analyse uniquement de long terme et met le '
                      'court terme au centre. L’objectif est double et pratique : expliquer '
                      'pourquoi une économie peut rester durablement en crise, et proposer '
                      'des solutions concrètes.',
                      '« À long terme, nous serons tous morts » n’est pas un mot d’esprit '
                      'mais un argument méthodologique : si l’ajustement finit par se '
                      'produire mais prend dix ans, la théorie qui le prévoit ne dit rien '
                      'd’utile sur la situation présente.',
                      pts=['Théorie générale de l’emploi, de l’intérêt et de la monnaie '
                           '(1936).',
                           'Contexte : 1929, chômage de masse durable.',
                           'Le court terme au centre de l’analyse.']),
               'LA RUPTURE AVEC L ECONOMIE CLASSIQUE'),
        C.sous('Le principe de la demande effective',
               meca('Pour Keynes, la production et l’emploi ne dépendent pas de l’offre '
                    'mais de la demande anticipée par les entrepreneurs. La demande '
                    'effective est la demande que les entreprises s’attendent réellement à '
                    'pouvoir vendre. Le raisonnement est circulaire.',
                    [('Les entreprises anticipent le niveau de la demande.',
                      'Parce qu’elles ne produisent que ce qu’elles pensent pouvoir '
                      'écouler : produire pour des stocks invendus serait une perte.'),
                     ('La demande effective détermine donc la production.',
                      'Parce que la décision de produire précède la vente et repose sur '
                      'cette anticipation.'),
                     ('La production détermine l’emploi.',
                      'Parce que le volume de travail embauché dépend de ce qu’il y a à '
                      'produire.'),
                     ('L’emploi détermine les revenus.',
                      'Parce que les salaires sont le revenu principal des ménages.'),
                     ('Les revenus influencent la consommation, qui alimente à nouveau la '
                      'demande.',
                      'Parce que la consommation dépend principalement du revenu courant.')],
                    'La demande commande donc l’offre, et non l’inverse : c’est le '
                    'renversement décisif par rapport à la loi des débouchés de Say. Si la '
                    'demande est insuffisante, les entreprises réduisent la production, '
                    'licencient, et le chômage apparaît puis persiste. Il est donc '
                    'involontaire : il ne résulte pas d’un refus de travailler.',
                    hyp=['Si les entrepreneurs anticipent une demande élevée, le circuit '
                         'tourne au plein-emploi : rien dans le modèle ne l’interdit, mais '
                         'rien ne le garantit non plus.',
                         'Si les anticipations sont pessimistes, elles se vérifient '
                         'elles-mêmes : produire peu engendre des revenus faibles, qui '
                         'justifient de produire peu.'],
                    pts=['Demande effective : la demande anticipée par les '
                         'entrepreneurs.',
                         'La demande commande l’offre.',
                         'Le chômage est involontaire.']),
               'LE PRINCIPE CENTRAL LA DEMANDE EFFECTIVE',
               schemas=['s7']),
        C.sous('Consommation, épargne, investissement',
               notion('La consommation dépend principalement du revenu courant et de la '
                      'propension marginale à consommer : quand le revenu augmente, la '
                      'consommation augmente mais moins vite. L’investissement dépend des '
                      'anticipations des entrepreneurs, de la confiance et des esprits '
                      'animaux, et non seulement du taux d’intérêt.',
                      dist=('L’épargne chez les classiques et chez Keynes',
                            'Pour les classiques, l’épargne finance l’investissement et '
                            'est donc toujours bénéfique. Pour Keynes, une épargne '
                            'excessive réduit la demande : c’est le paradoxe de l’épargne, '
                            'où ce qui est rationnel individuellement devient nuisible '
                            'collectivement.'),
                      ex='Les décisions d’investissement sont souvent incertaines et '
                         'psychologiques, pas parfaitement rationnelles : les esprits '
                         'animaux désignent cette part de confiance irréductible à un '
                         'calcul, ce qui rend l’investissement instable et donc la demande '
                         'effective volatile.'),
               'CONSOMMATION EPARGNE ET INVESTISSEMENT'),
        C.sous('La monnaie et le marché du travail',
               notion('Pour Keynes, la monnaie n’est pas neutre : elle influence la '
                      'production et l’emploi, donc la sphère réelle. Les agents peuvent '
                      'préférer thésauriser plutôt qu’investir, et le taux d’intérêt est le '
                      'prix du renoncement à la liquidité, non simplement le prix de '
                      'l’épargne.',
                      dist=('Le travail et les autres marchés',
                            'Keynes rejette l’idée que le travail soit un marché comme les '
                            'autres : les salaires sont rigides à la baisse, les '
                            'travailleurs négocient surtout les salaires nominaux, et le '
                            'salaire réel n’est pas parfaitement ajustable.'),
                      ex='La conséquence est contre-intuitive et décisive : la baisse des '
                         'salaires ne supprime pas le chômage, elle peut même aggraver la '
                         'crise en réduisant la demande. Le remède classique devient donc '
                         'une cause d’aggravation.'),
               'LA MONNAIE CHEZ KEYNES'),
        C.sous('L’équilibre de sous-emploi',
               meca('Le chômage keynésien est involontaire, lié à une insuffisance de la '
                    'demande effective, et compatible avec un équilibre économique. Il '
                    'existe donc un équilibre de sous-emploi, que le cours décrit comme un '
                    'cercle vicieux stable.',
                    [('Les entreprises produisent peu.',
                      'Parce qu’elles anticipent une demande faible.'),
                     ('Elles embauchent donc peu.',
                      'Parce que le volume d’emploi suit le volume de production.'),
                     ('Les ménages ont peu de revenus.',
                      'Parce que les salaires sont leur revenu principal.'),
                     ('Ils consomment donc moins qu’auparavant.',
                      'Parce que la consommation dépend du revenu courant.'),
                     ('Les entreprises ont donc raison de produire peu.',
                      'Parce que leur anticipation pessimiste est validée par les faits : '
                      'elle était autoréalisatrice.')],
                    'On obtient un équilibre : les entreprises sont satisfaites de leur '
                    'niveau de production, les ménages consomment ce qu’ils peuvent, les '
                    'marchés sont stables — et pourtant il y a du chômage. Rien ne pousse '
                    'spontanément l’économie à repartir, ce qui justifie l’intervention de '
                    'l’État par des politiques budgétaires et monétaires de soutien à la '
                    'demande.',
                    hyp=['Si une dépense autonome vient s’ajouter — investissement public, '
                         'commande de l’État — le cercle se rouvre par le haut : c’est le '
                         'fondement de la politique de relance.',
                         'Si les prix et les salaires étaient parfaitement flexibles, '
                         'l’ajustement se ferait par les prix : c’est précisément '
                         'l’hypothèse que Keynes refuse.'],
                    pts=['Un équilibre peut comporter du chômage involontaire.',
                         'Cercle vicieux stable : rien ne relance spontanément '
                         'l’économie.',
                         'D’où l’intervention de l’État comme acteur de la '
                         'stabilisation.']),
               'LE CHOMAGE INVOLONTAIRE',
               schemas=['s7']),
    ))

# ======================================== 9. après Keynes
C.zone('Hicks et Samuelson la synthese neo keynesienne')
C.branche(
    'Après Keynes : synthèse, monétarisme, NEC et NEK',
    partie(
        'La postérité de Keynes se joue en quatre temps : on le formalise, on montre que '
        'les marchés peuvent rester hors équilibre, on le conteste radicalement, puis on '
        'le refonde. Chaque étape répond à la précédente.',
        ['La synthèse néo-keynésienne formalise Keynes avec le modèle IS-LM.',
         'La théorie du déséquilibre objecte que l’ajustement se fait par les quantités, '
         'non par les prix.',
         'Le monétarisme puis la Nouvelle économie classique contestent l’efficacité de '
         'toute intervention.',
         'La Nouvelle économie keynésienne conclut en réintroduisant les imperfections '
         'avec des microfondements.']),
    'Hicks et Samuelson la synthese neo keynesienne',
    schemas=['s9'],
    sous=(
        C.sous('Hicks, Samuelson et le modèle IS-LM',
               auteur('John Hicks propose en 1937 une représentation graphique de la pensée '
                      'keynésienne : le modèle IS-LM. La courbe IS représente les '
                      'combinaisons de revenu et de taux d’intérêt pour lesquelles le '
                      'marché des biens est à l’équilibre — investissement égal à '
                      'l’épargne ; la courbe LM, celles pour lesquelles le marché monétaire '
                      'est à l’équilibre.',
                      'Le projet de Hicks et de Samuelson est de sauver Keynes sans rejeter '
                      'la théorie néoclassique : intégrer ses idées dans un cadre rigoureux '
                      'et les rendre compatibles avec la microéconomie et l’équilibre. '
                      'L’intersection IS-LM détermine un niveau de revenu et un taux '
                      'd’intérêt d’équilibre. Mais ce faisant, Hicks rapproche Keynes d’un '
                      'raisonnement d’équilibre et transforme une théorie du déséquilibre '
                      'en modèle d’équilibre. Samuelson va plus loin en formulant '
                      'explicitement la synthèse, notamment dans Foundations of Economic '
                      'Analysis (1947) : à court terme l’économie est keynésienne — '
                      'rigidités, rôle de la demande, intervention nécessaire ; à long '
                      'terme les mécanismes néoclassiques reprennent le dessus.',
                      'La synthèse connaît un immense succès : elle domine l’enseignement, '
                      'inspire les politiques des Trente Glorieuses et fonde l’État-'
                      'providence. Mais elle est critiquée pour avoir affaibli la rupture '
                      'radicale de Keynes, sous-estimé l’incertitude et les anticipations, '
                      'et réintroduit trop fortement l’équilibre et la rationalité.',
                      pts=['Hicks (1937) : le modèle IS-LM.',
                           'Samuelson, Foundations of Economic Analysis (1947).',
                           'Court terme keynésien, long terme néoclassique.']),
               'John Hicks le modele IS LM'),
        C.sous('La théorie du déséquilibre',
               notion('La théorie du déséquilibre se développe à partir de la fin des '
                      'années 1960, avec Clower, Leijonhufvud et Malinvaud, en réaction au '
                      'modèle IS-LM et plus largement au cadre walrasien. Son objectif est '
                      'de montrer que l’économie peut fonctionner durablement hors '
                      'équilibre et que les marchés ne s’auto-ajustent pas.',
                      dist=('Ajustement par les prix et ajustement par les quantités',
                            'Dans le cadre walrasien, les prix s’ajustent, il n’y a pas de '
                            'rationnement et les déséquilibres sont temporaires. Dans la '
                            'théorie du déséquilibre, prix et salaires sont rigides, '
                            'l’ajustement se fait par les quantités — production, emploi — '
                            'et le rationnement est possible et durable.'),
                      ex='Robert Clower distingue la demande notionnelle, ce que les agents '
                         'voudraient faire, et la demande effective, ce qu’ils peuvent '
                         'réellement faire compte tenu de leurs revenus. En situation de '
                         'chômage, les travailleurs sont rationnés sur le marché du '
                         'travail, leurs revenus diminuent, et leur demande de biens est '
                         'contrainte : les comportements observés ne sont pas des '
                         'comportements d’équilibre.'),
               'LA THEORIE DU DESEQUILIBRE'),
        C.sous('Friedman et le monétarisme',
               auteur('Dans le contexte des années 1970 — stagflation inédite, hausse '
                      'continue des déficits publics, phénomènes que les modèles keynésiens '
                      'traditionnels n’expliquent pas — l’école monétariste, associée à '
                      'l’École de Chicago, s’impose progressivement. Son représentant '
                      'majeur est Milton Friedman.',
                      'La crédibilité du keynésianisme est alors fortement remise en cause, '
                      'notamment par l’échec de la courbe de Phillips, et la voie s’ouvre à '
                      'un renouveau des idées libérales : réhabilitation du rôle '
                      'autorégulateur du marché, condamnation des politiques de demande et '
                      'critique des interventions. Pour relancer l’économie, les libéraux '
                      'défendent qu’il faut agir sur l’offre : restaurer le taux de marge '
                      'des entreprises et libéraliser les économies. Ces idées inspirent '
                      'directement les politiques des années 1980, sous Reagan et Thatcher.',
                      'Le monétarisme marque le moment où la politique économique change de '
                      'cible : non plus soutenir la demande, mais améliorer les conditions '
                      'de l’offre. C’est le basculement à situer précisément dans une '
                      'dissertation sur l’efficacité des politiques économiques.',
                      pts=['École de Chicago, Milton Friedman.',
                           'Contexte : stagflation des années 1970.',
                           'Politiques de Reagan et de Thatcher dans les années 1980.']),
               'Friedman', depuis=1000),
        C.sous('La Nouvelle économie classique de Lucas',
               auteur('La Nouvelle économie classique apparaît à la fin des années 1970 '
                      'avec Robert Lucas et Thomas Sargent. Elle ne corrige pas le '
                      'keynésianisme : elle cherche à rompre totalement avec lui, par une '
                      'approche macroéconomique. Son hypothèse centrale est celle des '
                      'anticipations rationnelles.',
                      'Selon Lucas, les agents utilisent toute l’information disponible, '
                      'comprennent le fonctionnement de l’économie et anticipent '
                      'correctement les politiques économiques : ils ne se laissent donc pas '
                      'tromper durablement par l’État, et il n’existe pas d’illusion '
                      'monétaire durable. Il en découle que la monnaie est neutre, même à '
                      'court terme, et que les politiques monétaires et budgétaires sont '
                      'inefficaces : si l’État relance la demande, les agents anticipent '
                      'l’inflation future, ajustent salaires, prix et épargne, et annulent '
                      'l’effet réel. Les fluctuations sont alors dues à des chocs exogènes, '
                      'technologiques ou monétaires, et non à une insuffisance de la '
                      'demande ; le chômage devient volontaire ou frictionnel, jamais '
                      'durable.',
                      'Pour la NEC, l’intervention n’est pas seulement inutile mais '
                      'dangereuse : les politiques discrétionnaires créent de l’incertitude '
                      'et accentuent l’instabilité. La meilleure politique économique est '
                      'donc l’absence de politique économique, seules étant acceptées des '
                      'règles simples, crédibles et stables.',
                      pts=['Lucas, Sargent : les anticipations rationnelles.',
                           'Monnaie neutre même à court terme.',
                           'Des règles plutôt que des politiques discrétionnaires.'],
                      note='La NEC est rapidement critiquée : hypothèses jugées '
                           'irréalistes, agents trop rationnels, incapacité à expliquer les '
                           'crises majeures.'),
               'La Nouvelle Economie neoclassique NEC'),
        C.sous('La Nouvelle économie keynésienne',
               notion('La Nouvelle économie keynésienne naît dans les années 1980 avec un '
                      'objectif clair : répondre aux critiques néoclassiques sans '
                      'abandonner Keynes. Elle montre que même avec des agents rationnels '
                      'et des marchés concurrentiels, l’économie peut connaître du chômage '
                      'involontaire et des déséquilibres durables.',
                      dist=('Continuité et rupture avec la NEC',
                            'La NEK accepte les agents rationnels, l’usage de '
                            'l’information disponible, les anticipations cohérentes et les '
                            'microfondements. Elle rompt sur un point : les imperfections '
                            'de marché — rigidités des prix et des salaires, asymétries '
                            'd’information, concurrence imparfaite.'),
                      ex='La conséquence est que les conclusions keynésiennes restent '
                         'valables, mais sur des fondements néoclassiques : les marchés ne '
                         's’auto-ajustent pas parfaitement, et l’intervention publique '
                         'retrouve une justification. La plupart des modèles utilisés '
                         'aujourd’hui par les banques centrales sont d’inspiration nouvelle '
                         'keynésienne.',
                      note='La NEK réalise ainsi un dépassement de l’opposition entre '
                           'micro et macro, et constitue le socle de la macroéconomie '
                           'contemporaine.'),
               'La Nouvelle Economie Keynesienne NEK',
               schemas=['s9']),
    ))

# ======================================== 10. hétérodoxes
C.zone('Thorstein VEBLEN')
C.branche(
    'Les hétérodoxes : institutions, statut, limites',
    partie(
        'Les courants hétérodoxes contemporains ont un point commun : ils refusent de '
        'réduire l’économie à des choix individuels dans un cadre abstrait. Veblen y '
        'ajoute le statut social, North les institutions, la régulation les compromis '
        'historiques, Raworth les limites planétaires.',
        ['Veblen vient d’abord : la consommation comme instrument de distinction, et le '
         'capitalisme financier contre l’efficacité productive.',
         'North installe ensuite les institutions au cœur de l’explication de la '
         'croissance.',
         'L’école de la régulation lit les crises comme l’épuisement d’un mode de '
         'régulation.',
         'Raworth conclut en remplaçant la croissance par un espace sûr et juste entre '
         'deux limites.']),
    'Thorstein VEBLEN',
    schemas=['s10'],
    sous=(
        C.sous('Veblen : la classe de loisir et la consommation ostentatoire',
               auteur('Thorstein Veblen (1857-1929), dans Théorie de la classe de loisir '
                      '(1899), rejette l’homo œconomicus : les comportements économiques ne '
                      'sont pas des choix purs, ils dépendent des habitudes, des normes, '
                      'des institutions, et surtout de la recherche de statut social.',
                      'Veblen montre qu’une classe dominante — la classe de loisir — ne '
                      'produit pas directement, vit du capital et de la rente, et impose '
                      'les normes du prestige. Cette domination s’exprime par la '
                      'consommation ostentatoire : consommer non pour satisfaire un besoin, '
                      'mais pour afficher richesse et statut, la consommation devenant un '
                      'instrument de distinction et de domination symbolique. La logique ne '
                      's’arrête pas là : les classes inférieures entrent dans une dynamique '
                      'd’imitation, cherchant à copier les signes de richesse, parfois au '
                      'détriment de leurs besoins essentiels. La reproduction des '
                      'hiérarchies se fait donc par l’imitation sociale, la diffusion des '
                      'normes de prestige et le conformisme.',
                      'Ce n’est pas une lutte de classes, mais une reproduction sociale par '
                      'imitation, qui entretient inégalités et gaspillage : c’est la '
                      'formule qui distingue le plus nettement Veblen de Marx.',
                      pts=['Théorie de la classe de loisir (1899).',
                           'Consommation ostentatoire : consommer pour être vu.',
                           'Imitation et émulation sociale, non lutte des classes.'],
                      note='Le cours met en garde contre deux confusions. Chez Marx, les '
                           'classes sont définies par la place dans la production et '
                           'l’histoire avance par la lutte ; chez Veblen, la hiérarchie se '
                           'maintient par l’imitation. Et la classe de loisir n’est pas la '
                           'classe stérile de Quesnay : Quesnay classe par productivité '
                           'économique, Veblen par prestige social.'),
               'LA CLASSE DE LOISIR UNE DOMINATION',
               schemas=['s10']),
        C.sous('Veblen : les ingénieurs contre les hommes d’affaires',
               auteur('Dans Théorie de l’entreprise d’affaires (1904), Veblen soutient que '
                      'le capitalisme moderne n’est pas guidé par l’efficacité productive '
                      'mais par la recherche du profit financier, ce qui crée un décalage '
                      'entre ce que l’économie pourrait produire et ce qu’elle produit '
                      'réellement.',
                      'La distinction fondamentale oppose deux logiques. Les ingénieurs '
                      'relèvent de la logique industrielle, orientée vers l’efficacité '
                      'productive : produire plus et mieux. Les hommes d’affaires relèvent '
                      'de la logique financière, orientée vers la rentabilité : or produire '
                      'davantage augmente l’offre, ce qui exerce une pression à la baisse '
                      'sur les prix, donc sur les profits. L’intérêt financier peut donc '
                      'commander de limiter la production, à rebours de l’efficacité '
                      'technique.',
                      'Veblen montre ainsi que le capitalisme est traversé par une '
                      'opposition entre la logique industrielle des ingénieurs et la logique '
                      'financière des hommes d’affaires, source d’inefficacité et '
                      'd’instabilité. C’est un argument directement mobilisable sur la '
                      'financiarisation.',
                      pts=['Théorie de l’entreprise d’affaires (1904).',
                           'Ingénieurs : logique industrielle ; hommes d’affaires : logique '
                           'financière.',
                           'Produire plus fait baisser les prix, donc les profits.']),
               'Theorie de l entreprise d affaires 1904'),
        C.sous('North : les institutions et la croissance',
               auteur('Douglass North (1920-2015), dans Structure et changement dans '
                      'l’histoire économique (1973) puis Institutions, changement '
                      'institutionnel et performance économique (1990), fonde la Nouvelle '
                      'économie institutionnelle. Les institutions sont l’ensemble des '
                      'règles formelles — lois, droits de propriété, contrats — et '
                      'informelles — coutumes, traditions — qui encadrent les '
                      'comportements.',
                      'North part d’un constat : les théories standard expliquent mal les '
                      'différences durables de développement entre pays, et la seule '
                      'accumulation de capital ou le progrès technique ne suffisent pas à '
                      'expliquer la croissance de long terme. Son raisonnement enchaîne '
                      'trois idées. Les institutions créent des incitations, orientent les '
                      'choix et réduisent ou augmentent l’incertitude : les individus '
                      'restent rationnels, mais leur rationalité s’exerce dans un cadre '
                      'donné. Le fonctionnement du marché n’est jamais gratuit : les '
                      'échanges impliquent des coûts d’information, de négociation, de '
                      'contrôle et d’exécution des contrats — les coûts de transaction — '
                      'que de bonnes institutions réduisent. La croissance dépend donc '
                      'moins de l’accumulation de capital que de la qualité des '
                      'institutions. North ajoute la dépendance au sentier : les choix '
                      'passés conditionnent fortement les trajectoires futures, et une '
                      'mauvaise organisation institutionnelle peut enfermer une économie '
                      'dans un équilibre inefficace durable.',
                      'Le marché ne fonctionne efficacement que s’il est soutenu par des '
                      'institutions adaptées : c’est la formule qui permet de sortir de '
                      'l’opposition entre marché et État, puisque l’État y est indispensable '
                      'pour définir et faire respecter les règles, tandis qu’un État '
                      'prédateur ou instable détruit la confiance.',
                      pts=['Institutions, changement institutionnel et performance '
                           'économique (1990).',
                           'Coûts de transaction : information, négociation, contrôle, '
                           'exécution.',
                           'Dépendance au sentier : les choix passés enferment les '
                           'trajectoires.']),
               'Nouvelle economie institutionnelle Douglas North'),
        C.sous('L’école de la régulation',
               auteur('Michel Aglietta, dans Régulation et crises du capitalisme (1976), et '
                      'Robert Boyer, dans La théorie de la régulation (1986), fondent en '
                      'France l’école de la régulation. Elle considère que le capitalisme '
                      'n’est pas naturellement stable, que les marchés ne s’auto-ajustent '
                      'pas durablement, et que la croissance dépend de règles, de normes et '
                      'de compromis sociaux.',
                      'Deux concepts structurent l’analyse. Le régime d’accumulation est la '
                      'manière dont la production, la répartition et la consommation '
                      's’articulent dans le temps : il peut être extensif, par les '
                      'quantités, ou intensif, par la productivité, et n’est viable que s’il '
                      'est cohérent. Le mode de régulation est l’ensemble des institutions '
                      'qui stabilisent temporairement le capitalisme : rapport salarial, '
                      'concurrence, monnaie, État, insertion internationale. L’histoire se '
                      'lit alors comme une succession. Avant 1929 domine une régulation '
                      'concurrentielle — salaires flexibles, faible intervention de l’État, '
                      'ajustement par les prix, accumulation extensive — dont la logique '
                      'conduit à une insuffisance de la demande et à la crise de 1929. '
                      'Selon Boyer, 1929 révèle l’épuisement de ce mode de régulation : il '
                      'ne s’agit pas d’un choc accidentel mais d’une crise du régime '
                      'd’accumulation. Après 1945 s’installe la régulation monopoliste, ou '
                      'fordiste, elle-même remise en cause à partir des années 1970.',
                      'Les crises du capitalisme ne sont pas des accidents conjoncturels '
                      'mais le résultat de l’épuisement d’un mode de régulation devenu '
                      'incompatible avec le régime d’accumulation : c’est la thèse à '
                      'mobiliser pour refuser une lecture purement conjoncturelle des '
                      'crises.',
                      pts=['Aglietta (1976) et Boyer (1986).',
                           'Régime d’accumulation et mode de régulation.',
                           '1929 : épuisement de la régulation concurrentielle, non choc '
                           'accidentel.']),
               'L ECOLE DE LA REGULATION'),
        C.sous('Raworth et la théorie du donut',
               auteur('Kate Raworth, dans L’économie de demain en 7 principes (2017), '
                      'propose de repenser l’économie pour le XXIᵉ siècle. Son concept '
                      'central est le donut : un espace économique sûr et juste, compris '
                      'entre un plancher social et un plafond écologique.',
                      'Le contexte est celui de la crise financière de 2008, de '
                      'l’aggravation des inégalités, de l’urgence climatique et de la '
                      'remise en cause du PIB. Raworth critique les fondements de '
                      'l’économie standard : l’homo œconomicus rationnel et isolé, '
                      'l’autorégulation du marché, la croissance comme finalité ultime, la '
                      'neutralité de l’économie à l’égard de l’environnement. L’économie '
                      'dominante ignore selon elle les limites planétaires, tolère des '
                      'inégalités massives, et confond le moyen — la croissance — avec la '
                      'finalité — le bien-être. Le donut en tire une double borne. Le '
                      'plancher social correspond aux besoins fondamentaux : alimentation, '
                      'éducation, logement, emploi, égalité. Le plafond écologique '
                      'correspond aux limites planétaires : changement climatique, perte de '
                      'biodiversité, pollution, épuisement des ressources — et le dépasser '
                      'entraîne une dégradation irréversible.',
                      'L’objectif n’est plus la croissance infinie mais le bien-être dans '
                      'les limites écologiques : une économie peut être performante sans '
                      'croissance du PIB, et la croissance peut devenir inutile voire '
                      'dangereuse dans les pays riches. Raworth défend une économie '
                      'redistributive par conception et régénérative par nature.',
                      pts=['L’économie de demain en 7 principes (2017).',
                           'Plancher social et plafond écologique.',
                           'Le donut : l’espace où l’humanité peut prospérer '
                           'durablement.']),
               'Kate Raworth et la theorie du Donut',
               schemas=['s10']),
    ))

# ============================================================== schémas
C.schema('s1', 'Les grands courants dans le temps', 'frise',
         frise([('XVIᵉ-XVIIIᵉ', 'Mercantilistes : la richesse est un stock de métaux, '
                                'obtenu par le commerce et protégé par les droits de '
                                'douane.'),
                ('1576', 'Bodin, La République : « Il n’est richesse ni force que '
                         'd’hommes. »'),
                ('1750-1770', 'Physiocrates : Quesnay fait venir la richesse de la terre '
                              'et publie le Tableau économique (1758).'),
                ('1776', 'Smith, Richesse des nations : la richesse vient du travail et de '
                         'sa division. Fin du mercantilisme et de la physiocratie.'),
                ('1798 et 1817', 'Malthus, Essai sur le principe de la population ; '
                                 'Ricardo, Principes de l’économie politique et de '
                                 'l’impôt.'),
                ('années 1860-1880', 'Marx : valeur-travail, plus-value, baisse '
                                     'tendancielle du taux de profit et crises '
                                     'structurelles.'),
                ('à partir de 1870', 'Marginalistes : Menger et Jevons (1871), Walras '
                                     '(1874), Marshall (1890). L’économie devient la '
                                     'science des choix.'),
                ('1899-1904', 'Veblen : classe de loisir, consommation ostentatoire, '
                              'ingénieurs contre hommes d’affaires.'),
                ('1936-1947', 'Keynes, Théorie générale ; Hicks (1937) et Samuelson '
                              '(1947) formalisent la synthèse néo-keynésienne.'),
                ('années 1970-1980', 'Monétarisme de Friedman, NEC de Lucas, puis NEK ; '
                                     'école de la régulation avec Aglietta (1976) et '
                                     'Boyer (1986).'),
                ('1990 et 2017', 'North, Institutions, changement institutionnel et '
                                 'performance économique ; Raworth, théorie du donut.'),
                ]),
         'La frise se lit comme une alternance : à chaque fois qu’un courant fait de '
         'l’autorégulation sa thèse centrale, une crise lui répond — 1929 pour les '
         'néoclassiques, les années 1970 pour la synthèse keynésienne. Les hétérodoxes '
         'apparaissent précisément dans ces intervalles.',
         'On distingue 5 grands courants')

C.schema('s2', 'Le Tableau économique de Quesnay : la circulation du produit net', 'flux',
         flux([('Le versement de la rente',
                [('Classe productive', 'produit net de 2 milliards', 'Propriétaires'),
                 ('Propriétaires', 'rentes, impôts et fermages perçus', 'Propriétaires')]),
               ('La dépense des propriétaires',
                [('Propriétaires', '1 milliard de dépenses', 'Classe productive'),
                 ('Propriétaires', '1 milliard de dépenses', 'Classe stérile')]),
               ('Le retour vers l’agriculture et la reproduction',
                [('Classe stérile', 'achats de produits agricoles pour 1 milliard',
                  'Classe productive'),
                 ('Classe productive', 'reconstitution des avances annuelles',
                  'Classe productive'),
                 ('Classe productive', 'nouvelle production et nouveau produit net',
                  'Propriétaires')])]),
         'Suivez le même milliard de parcours en parcours : versé en rente, dépensé par '
         'les propriétaires, revenu à l’agriculture par les achats de la classe stérile. '
         'La leçon est dans le troisième parcours : si un maillon se bloque — rente '
         'thésaurisée, prix du blé administré — les avances ne se reconstituent pas et le '
         'circuit s’effondre.',
         'Le Tableau economique')

C.schema('s3', 'Ricardo : des rendements décroissants à l’état stationnaire', 'chaine',
         chaine([
             ('La population augmente, donc la demande de nourriture',
              'Il faut nourrir plus de personnes sur le même territoire.'),
             ('On cultive des terres de moins en moins fertiles',
              'Les meilleures terres ont été cultivées en premier.'),
             ('Le rendement de chaque unité de travail diminue',
              'C’est la loi des rendements décroissants.'),
             ('Le coût de production du blé augmente, donc son prix',
              'Le prix est fixé par la terre marginale, qui doit couvrir ses coûts.'),
             ('La rente des propriétaires augmente',
              'Les terres fertiles vendent au prix de la terre marginale avec un coût '
              'plus faible : c’est la rente différentielle.'),
             ('Les salaires doivent suivre le prix de la nourriture',
              'Les travailleurs doivent pouvoir se nourrir.'),
             ('Les profits des fermiers diminuent',
              'C’est la baisse tendancielle du taux de profit : rente et salaires captent '
              'la valeur ajoutée.'),
             ('Plus de profit, donc plus d’investissement, donc plus de croissance',
              'C’est l’état stationnaire : un point d’arrêt naturel, non une crise.'),
         ]),
         'La chaîne est entièrement déductive : aucune décision humaine n’y intervient, '
         'ce qui fait la force et la faiblesse de l’argument. Son point de rupture est le '
         'maillon 2 : le progrès technique et les importations de blé — que Ricardo '
         'défend lui-même par l’avantage comparatif — suffisent à le desserrer.',
         'le destin final de l economie selon Ricardo')

C.schema('s4', 'Classiques optimistes et classiques pessimistes', 'compare',
         compare(['Smith', 'Ricardo', 'Malthus', 'Say'],
                 [('Source de la richesse',
                   ['Le travail et sa division',
                    'Le travail, mais contraint par la terre',
                    'La production agricole face à la population',
                    'La productivité']),
                  ('Perspective de croissance',
                   ['Optimiste : la richesse peut croître durablement',
                    'Pessimiste : état stationnaire inévitable',
                    'Pessimiste : la population rattrape les subsistances',
                    'Optimiste : pas de crise générale possible']),
                  ('Mécanisme central',
                   ['Division du travail et main invisible',
                    'Rendements décroissants et rente',
                    'Principe de rareté et rente différentielle',
                    'Loi des débouchés : l’offre crée sa demande']),
                  ('Théorie de la valeur',
                   ['Valeur-travail', 'Valeur-travail', 'Valeur-travail',
                    'Valeur-utilité']),
                  ('Place de la demande',
                   ['Assurée par l’étendue du marché',
                    'Secondaire : l’analyse est du côté de l’offre',
                    'Centrale : la demande effective peut manquer',
                    'Nulle : elle suit mécaniquement l’offre']),
                  ]),
         'La dernière ligne est la plus utile : elle montre que l’opposition entre une '
         'économie de l’offre et une économie de la demande traverse déjà le courant '
         'classique. Malthus contre Say, c’est Keynes contre les classiques, cent '
         'cinquante ans plus tôt.',
         'Le courant classique optimistes vs pessimistes')

C.schema('s5', 'Marx : le cycle des crises du capitalisme', 'chaine',
         chaine([
             ('L’exploitation du travail crée la plus-value',
              'Les travailleurs produisent plus de valeur qu’ils ne reçoivent en '
              'salaire.'),
             ('Les entreprises investissent dans les machines',
              'Pour accroître leurs profits et faire face à la concurrence.'),
             ('La composition organique du capital s’élève',
              'Plus de capital constant, relativement moins de capital variable.'),
             ('Le taux de profit baisse tendanciellement',
              'Seul le travail vivant crée de la valeur nouvelle : la source de la '
              'plus-value se rétrécit.'),
             ('Les entreprises les moins rentables font faillite',
              'Un taux de profit trop faible ne permet plus de poursuivre '
              'l’activité.'),
             ('Le chômage monte, le pouvoir d’achat baisse',
              'Les salaires sont le revenu principal de la majorité.'),
             ('La production reste élevée : c’est la crise de surproduction',
              'Trop de marchandises face à la capacité de consommation de la '
              'population.'),
         ]),
         'Le cycle est fermé, et c’est tout l’argument : la crise n’est pas un '
         'dérèglement mais le produit du fonctionnement normal du système. Le maillon 4 '
         'est le cœur de la démonstration, et il dépend entièrement de la thèse de la '
         'valeur-travail énoncée au maillon 1.',
         'Le cycle des crises du capitalisme')

C.schema('s6', 'Classiques, néoclassiques, keynésiens : cinq lignes de partage',
         'compare',
         compare(['Classiques', 'Néoclassiques', 'Keynes'],
                 [('Point de départ de l’analyse',
                   ['La production et la répartition entre classes',
                    'Les choix individuels sous contrainte de rareté',
                    'La demande effective anticipée par les entrepreneurs']),
                  ('Théorie de la valeur',
                   ['Valeur-travail', 'Valeur-utilité marginale',
                    'Question déplacée : ce qui compte est le niveau de la demande']),
                  ('Régulation du marché',
                   ['Main invisible et concurrence',
                    'Équilibre par les prix, général ou partiel',
                    'Pas d’autorégulation : équilibre de sous-emploi possible']),
                  ('Rôle de l’État',
                   ['Limité : garantir les règles et la propriété',
                    'Limité : le marché n’a pas besoin de pilotage central',
                    'Central : soutenir la demande par le budget et la monnaie']),
                  ('Statut de la monnaie',
                   ['Un voile : elle agit sur les prix, pas sur la production',
                    'Neutre à long terme',
                    'Non neutre : elle influence la production et l’emploi']),
                  ('Horizon temporel',
                   ['Le long terme et les trajectoires',
                    'L’équilibre, hors du temps historique',
                    'Le court terme : « à long terme, nous serons tous morts »']),
                  ]),
         'Les lignes 3 et 4 vont ensemble : la position sur l’État découle de la position '
         'sur l’autorégulation, jamais l’inverse. C’est le tableau à reconstituer de tête '
         'avant toute dissertation sur le rôle de l’État ou l’efficacité des marchés.',
         'POINTS COMMUNS ET DIFFERENCES CLASSIQUES et NEOCLASSIQUES')

C.schema('s7', 'L’équilibre de sous-emploi : un cercle vicieux stable', 'chaine',
         chaine([
             ('Les entreprises anticipent une demande faible',
              'Point de départ : la demande effective est le niveau qu’elles pensent '
              'pouvoir écouler.'),
             ('Elles produisent peu',
              'Produire pour des stocks invendus serait une perte.'),
             ('Elles embauchent peu',
              'Le volume d’emploi suit le volume de production.'),
             ('Les ménages ont peu de revenus',
              'Les salaires sont leur revenu principal.'),
             ('Ils consomment peu de biens',
              'La consommation dépend principalement du revenu courant.'),
             ('L’anticipation initiale se vérifie',
              'Les entreprises ont eu raison de produire peu : rien ne les pousse à '
              'changer.'),
         ]),
         'Le dernier maillon referme la boucle sur le premier : c’est ce qui fait un '
         'équilibre, et non une crise. Tout le monde est satisfait de sa décision, les '
         'marchés sont stables, et il y a pourtant du chômage involontaire — d’où la '
         'nécessité d’une dépense venue de l’extérieur du circuit.',
         'LE CHOMAGE INVOLONTAIRE')

C.schema('s8', 'Les marchés s’auto-ajustent-ils ?', 'arbre',
         arbre('Un pays connaît un chômage durable : que faut-il en conclure, selon le '
               'courant mobilisé ?',
               [('Pour Smith et les classiques, les prix finiront par ajuster',
                 'La main invisible et la concurrence ramènent l’équilibre : il suffit de '
                 'laisser les prix varier et de ne pas entraver le marché.'),
                ('Pour les néoclassiques, l’équilibre est démontrable',
                 'Sous les conditions de la concurrence pure et parfaite, tous les marchés '
                 's’équilibrent par les prix : un chômage durable signale que l’une de ces '
                 'conditions manque.'),
                ('Pour Keynes, l’équilibre peut comporter du chômage',
                 'La demande effective détermine la production : un équilibre de '
                 'sous-emploi est stable, et seule une dépense autonome le déplace.'),
                ('Pour la théorie du déséquilibre, l’ajustement se fait par les '
                 'quantités',
                 'Prix et salaires étant rigides, le rationnement est possible et '
                 'durable : les agents sont contraints, et leurs comportements ne sont pas '
                 'des comportements d’équilibre.'),
                ('Pour la NEC, le chômage durable ne peut pas exister',
                 'Les anticipations étant rationnelles, les déséquilibres sont temporaires '
                 'et le chômage volontaire ou frictionnel : toute intervention sera '
                 'anticipée et neutralisée.'),
                ('Pour la régulation, il faut regarder le mode de régulation',
                 'Un chômage durable signale l’épuisement d’un compromis institutionnel, '
                 'et non un déséquilibre de marché.')]),
         'Les six réponses ne diffèrent pas par les faits mais par ce qu’elles '
         'considèrent comme ajustable : les prix, les quantités, les anticipations ou les '
         'institutions. Identifier cette variable d’ajustement est la façon la plus '
         'rapide de situer un auteur.',
         'LA THEORIE DU DESEQUILIBRE')

C.schema('s9', 'NEC et NEK : la même méthode, des conclusions opposées', 'compare',
         compare(['Nouvelle économie classique', 'Nouvelle économie keynésienne'],
                 [('Hypothèse sur les agents',
                   ['Anticipations rationnelles, information complète utilisée',
                    'Agents rationnels, anticipations cohérentes — même hypothèse']),
                  ('Hypothèse sur les marchés',
                   ['Marchés efficaces, ajustement par les prix',
                    'Imperfections : rigidités, asymétries, concurrence imparfaite']),
                  ('Statut de la monnaie',
                   ['Neutre même à court terme',
                    'Non neutre : les rigidités transmettent les chocs monétaires']),
                  ('Nature du chômage',
                   ['Volontaire ou frictionnel, jamais durable',
                    'Involontaire et possiblement durable']),
                  ('Politique économique',
                   ['Inefficace et nuisible : des règles, pas de discrétion',
                    'Justifiée : les marchés ne s’auto-ajustent pas parfaitement']),
                  ('Postérité',
                   ['Critiquée pour ses hypothèses irréalistes',
                    'Socle des modèles des banques centrales aujourd’hui']),
                  ]),
         'Lisez les deux premières lignes ensemble : les deux courants partagent '
         'l’hypothèse sur les agents et diffèrent sur celle des marchés. C’est la '
         'démonstration la plus nette que les conclusions keynésiennes ne dépendent pas '
         'de l’irrationalité des agents, mais des imperfections du marché.',
         'La Nouvelle Economie Keynesienne NEK')

C.schema('s10', 'Hiérarchies sociales : Quesnay, Marx, Veblen', 'compare',
         compare(['Quesnay', 'Marx', 'Veblen'],
                 [('Critère de classement',
                   ['La productivité économique', 'La place dans la production',
                    'Le prestige et le statut social']),
                  ('Classes identifiées',
                   ['Productive, stérile, propriétaires',
                    'Bourgeoisie et prolétariat',
                    'Classe de loisir et classes qui l’imitent']),
                  ('Moteur de la dynamique sociale',
                   ['La circulation du produit net',
                    'La lutte des classes liée à l’exploitation',
                    'L’imitation et l’émulation sociale']),
                  ('Rôle de la consommation',
                   ['Elle fait circuler la richesse et reconstitue les avances',
                    'Elle est limitée par le niveau des salaires',
                    'Elle sert à afficher le statut : consommation ostentatoire']),
                  ('Ce qu’il faut éviter de confondre',
                   ['Stérile ne veut pas dire inutile',
                    'La domination vient du conflit, non du prestige',
                    'La classe de loisir n’est pas la classe stérile']),
                  ]),
         'La dernière ligne est un avertissement du cours lui-même : les trois auteurs '
         'découpent la société en classes, mais selon trois critères distincts. '
         'Confondre classe stérile et classe de loisir revient à prendre un critère de '
         'productivité pour un critère de statut.',
         'COMPARAISON PRECISE AVEC QUESNAY')
