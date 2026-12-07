# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 7."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('7',
          'Développement : stratégies, inégalités et soutenabilité',
          'Le chapitre commence par un problème de mesure — le revenu ne suffit pas à dire '
          'le développement — puis examine la démographie, la dette et le commerce, les '
          'trois grandes théories du sous-développement, les stratégies '
          'd’industrialisation, et enfin la contrainte écologique.',
          'Le développement')

# ======================================== 1. mesurer
C.zone()
C.branche(
    'Mesurer le développement',
    partie(
        'Le revenu est le premier critère de classement, et le plus insuffisant. Cette '
        'partie construit la mesure du développement en ajoutant successivement la '
        'pauvreté, la santé, l’éducation, puis en les combinant dans l’IDH.',
        ['Le RNB par habitant fournit le classement de référence, et ses limites.',
         'La pauvreté absolue et sa recomposition géographique ajoutent la distribution.',
         'La santé et l’éducation introduisent les deux autres dimensions de l’IDH.',
         'L’IDH les combine, et Sen en fournit la justification théorique.']),
    'L IDH depasser la seule logique du PIB',
    schemas=['s1'],
    sous=(
        C.sous('Le RNB par habitant et ses limites',
               notion('La Banque mondiale classe les pays selon le revenu national brut '
                      'par habitant. Le RNB est préféré au PIB parce qu’il mesure les '
                      'revenus perçus par les résidents, quelle que soit leur origine '
                      'géographique, et non la production réalisée sur le territoire.',
                      dist=('PIB et RNB',
                            'Le PIB mesure ce qui est produit sur le territoire ; le RNB '
                            'ajoute les revenus reçus du reste du monde et retire ceux qui '
                            'y sont versés. L’écart est décisif pour un pays où les profits '
                            'de l’extraction minière sont rapatriés par des firmes '
                            'étrangères : le PIB est élevé et le RNB bien moindre.'),
                      ex='La limite principale est celle d’un indicateur moyen : il ne dit '
                         'rien de la distribution, et un RNB par habitant correct peut '
                         'recouvrir une pauvreté massive. C’est pourquoi le classement par '
                         'revenu doit être complété par une mesure de la pauvreté.',
                      note='Le revenu national net retire en outre la consommation de '
                           'capital fixe : il mesure donc ce qui reste réellement '
                           'disponible une fois l’usure du capital compensée.'),
               'Le classement de la Banque mondiale par RNB habitant'),
        C.sous('La pauvreté mondiale et sa recomposition',
               fait('La pauvreté absolue se mesure par des seuils internationaux, exprimés '
                    'en parité de pouvoir d’achat, ce qui permet de comparer des pays aux '
                    'niveaux de prix très différents. On observe un recul historique depuis '
                    'les années 1990, mais une pauvreté encore massive à l’échelle '
                    'mondiale.',
                    'La recomposition géographique est l’élément le plus révélateur : le '
                    'recul de la pauvreté est spectaculaire en Asie, tandis qu’elle se '
                    'concentre de plus en plus en Afrique subsaharienne. Cette divergence '
                    'interdit de traiter les pays en développement comme un bloc homogène : '
                    'ils suivent des trajectoires profondément inégales, et la catégorie '
                    'elle-même se fragmente. C’est ce constat qui justifie d’abandonner la '
                    'notion unique de tiers-monde au profit de typologies plus fines.',
                    pts=['Seuils internationaux exprimés en parité de pouvoir d’achat.',
                         'Recul historique depuis les années 1990, mais pauvreté encore '
                         'massive.',
                         'Recul en Asie, concentration en Afrique subsaharienne.'],
                    note='La pauvreté absolue se distingue de la pauvreté relative, qui se '
                         'définit par rapport au revenu médian national : la première dit '
                         'un niveau de privation, la seconde une position dans la '
                         'distribution.'),
               'Une mesure de la pauvrete absolue par seuils internationaux'),
        C.sous('La santé comme dimension du développement',
               notion('La santé est la deuxième dimension du développement, et se mesure '
                      'par trois indicateurs principaux : l’espérance de vie à la '
                      'naissance, la mortalité infantile, et les dépenses de santé '
                      'rapportées au PIB.',
                      dist=('Dépenses de santé et état de santé',
                            'Les dépenses mesurent un effort, l’espérance de vie un '
                            'résultat. Les deux peuvent diverger : un système efficace '
                            'obtient de bons résultats pour une dépense modérée, tandis '
                            'qu’une dépense élevée peut recouvrir des inégalités d’accès.'),
                      ex='La mortalité infantile est l’indicateur le plus sensible aux '
                         'conditions de vie élémentaires — eau potable, assainissement, '
                         'soins périnatals — ce qui en fait un révélateur plus précis que '
                         'l’espérance de vie globale pour les pays les moins développés.'),
               'La sante comme dimension essentielle'),
        C.sous('L’éducation et ses deux indicateurs',
               notion('L’éducation est la troisième dimension. L’IDH mobilise deux '
                      'indicateurs : la durée attendue de scolarisation, qui mesure les '
                      'perspectives offertes aux enfants entrant à l’école, et la durée '
                      'moyenne de scolarisation des adultes, qui mesure l’héritage éducatif '
                      'déjà constitué.',
                      dist=('Indicateur de stock et indicateur de perspective',
                            'La durée moyenne est un stock : elle décrit ce que la '
                            'population adulte a déjà reçu. La durée attendue est une '
                            'perspective : elle décrit ce que les enfants d’aujourd’hui '
                            'peuvent espérer. L’écart entre les deux révèle la dynamique '
                            'éducative — progrès si la seconde dépasse nettement la '
                            'première, recul dans le cas inverse.'),
                      ex='Le cours insiste par ailleurs sur une distinction souvent '
                         'négligée : éducation n’est pas scolarisation. Être inscrit à '
                         'l’école ne garantit ni la qualité de l’enseignement ni les '
                         'acquis réels, de sorte qu’un taux de scolarisation élevé peut '
                         'coexister avec de faibles compétences.',
                      note='L’éducation vaut à la fois comme facteur de capital humain, '
                           'donc de croissance, et comme dimension du développement humain '
                           'en elle-même : c’est ce double statut que Sen va théoriser.'),
               'Les deux indicateurs educatifs de l IDH'),
        C.sous('L’IDH et les capabilités de Sen',
               auteur('L’IDH est un indicateur composite et comparatif, qui combine le '
                      'revenu — mesuré par le RNB par habitant en parité de pouvoir '
                      'd’achat — la santé et l’éducation. Il permet un classement relatif '
                      'entre pays, et surtout la comparaison du rang IDH au rang RNB. Sa '
                      'justification théorique vient d’Amartya Sen, dans Development as '
                      'Freedom (1999).',
                      'Sen critique une vision purement monétaire du développement : le '
                      'revenu n’est qu’un moyen, et ce qui compte est ce que les individus '
                      'peuvent réellement faire et être. Il nomme capabilités ces libertés '
                      'réelles, c’est-à-dire l’ensemble des accomplissements qu’une '
                      'personne a effectivement la possibilité de choisir. Santé, éducation '
                      'et revenu ne sont donc pas des finalités mais des facteurs '
                      'd’émancipation : disposer d’un revenu sans accès aux soins ni à '
                      'l’école laisse l’éventail des choix très étroit. L’écart entre rang '
                      'IDH et rang RNB prend alors tout son sens : un rang IDH meilleur que '
                      'le rang RNB signale un pays qui a converti sa richesse en santé et '
                      'en éducation ; l’écart inverse signale une richesse non convertie.',
                      'Richesse n’est donc pas développement : c’est la formule la plus '
                      'efficace, et l’écart entre les deux rangs en fournit la preuve '
                      'statistique chapitre après chapitre.',
                      pts=['Development as Freedom (1999).',
                           'Capabilités : les libertés réelles, non les ressources.',
                           'Écart rang IDH / rang RNB : la richesse n’est pas le '
                           'développement.'],
                      note='Le RNB de l’IDH est mesuré en parité de pouvoir d’achat parce '
                           'que les taux de change de marché reflètent les flux financiers '
                           'plutôt que le coût de la vie : la PPA est une correction '
                           'statistique qui donne une mesure plus juste du niveau de vie '
                           'réel.'),
               'L apport d Amartya Sen',
               schemas=['s1']),
        C.sous('Au-delà de l’IDH : IDHI, IIG et IDHP',
               notion('L’IDH est un progrès majeur par rapport au PIB seul, mais reste une '
                      'moyenne qui masque les inégalités : d’où des indicateurs '
                      'complémentaires. L’IDHI ajuste l’IDH aux inégalités internes. L’IIG '
                      'mesure l’inégalité de genre. L’IDHP ajuste le développement aux '
                      'pressions planétaires.',
                      dist=('IDH et IDH ajusté',
                            'L’IDH classe les pays sur des moyennes ; l’IDHI pénalise les '
                            'pays où ces moyennes recouvrent de fortes inégalités. L’écart '
                            'entre IDH et IDHI est donc lui-même un indicateur : il mesure '
                            'le coût des inégalités en termes de développement humain.'),
                      ex='L’IDHP joue le même rôle pour l’environnement : l’écart entre IDH '
                         'et IDHP mesure l’insoutenabilité d’un développement, et les pays '
                         'à IDH élevé ont souvent la plus forte pression écologique. C’est '
                         'le fondement statistique de la justice climatique étudiée en fin '
                         'de chapitre.'),
               'L IDHI l IDH ajuste aux inegalites'),
    ))

# ======================================== 2. démographie
C.zone('DEMOGRAPHIE ET DEVELOPPEMENT')
C.branche(
    'Démographie et développement',
    partie(
        'La relation entre population et développement n’est pas mécanique : la même '
        'croissance démographique est un atout ou un obstacle selon les conditions. Cette '
        'partie expose les positions théoriques, puis les outils, puis le modèle de la '
        'transition démographique.',
        ['Bodin et la vision populationniste ouvrent le débat.',
         'Malthus, Marx, Boserup et Hansen en donnent les quatre positions théoriques.',
         'La structure par âge introduit le dividende démographique.',
         'La transition démographique fournit le modèle central, et sa critique '
         'eurocentriste la limite.']),
    'DEMOGRAPHIE ET DEVELOPPEMENT',
    schemas=['s2'],
    sous=(
        C.sous('Les quatre positions théoriques',
               auteur('Quatre auteurs structurent le débat. Jean Bodin, dans La République '
                      '(1576), défend la position populationniste : il n’est richesse ni '
                      'force que d’hommes. Malthus voit dans la population une pression sur '
                      'les ressources. Marx critique socialement cette thèse. Boserup fait '
                      'de la pression démographique un moteur d’innovation. Hansen craint '
                      'au contraire la stagnation en cas de ralentissement démographique.',
                      'Les quatre positions ne portent pas sur les mêmes faits mais sur le '
                      'sens de la causalité. Pour Bodin, la population est une puissance : '
                      'plus d’hommes, plus de production et plus de force militaire. Pour '
                      'Malthus, elle est une contrainte : la population croît plus vite que '
                      'les subsistances. Marx répond que la pauvreté n’est pas due à une '
                      'surpopulation naturelle mais à l’organisation sociale, et parle de '
                      'surpopulation relative — relative au mode de production, non aux '
                      'ressources. Boserup inverse l’argument malthusien : la pression '
                      'démographique contraint à innover, intensifier les cultures et '
                      'améliorer les techniques, de sorte que la population produit le '
                      'progrès au lieu de l’épuiser. Hansen, enfin, s’inquiète du sens '
                      'inverse : un ralentissement démographique réduit les débouchés et '
                      'l’investissement, d’où le risque de stagnation séculaire.',
                      'La relation est donc fondamentalement non mécanique, et c’est l’idée '
                      'essentielle du cours : la croissance démographique est un atout '
                      'potentiel mais aussi un défi, selon les institutions, le niveau de '
                      'capital et la structure par âge.',
                      pts=['Bodin, La République (1576) : le populationnisme.',
                           'Malthus contre Boserup : contrainte ou moteur d’innovation.',
                           'Marx : surpopulation relative, non naturelle.',
                           'Hansen : le ralentissement démographique comme risque.']),
               'La vision populationniste Jean Bodin'),
        C.sous('Structure par âge et dividende démographique',
               meca('La croissance totale de la population combine l’accroissement naturel '
                    '— solde des naissances et des décès — et le solde migratoire. Mais '
                    'c’est la structure par âge, lisible sur la pyramide des âges, qui '
                    'détermine l’effet économique, selon un enchaînement en trois temps.',
                    [('Une population très jeune représente d’abord une charge.',
                      'Parce que beaucoup d’enfants impliquent des dépenses scolaires et '
                      'de santé sans contrepartie productive immédiate : la dépendance '
                      'démographique est forte.'),
                     ('Lorsque ces cohortes entrent dans l’âge actif, le rapport s’inverse.',
                      'Parce que le nombre d’actifs croît plus vite que celui des '
                      'inactifs : c’est le dividende démographique analysé par Bloom et '
                      'Canning.'),
                     ('Le dividende n’est effectif que si l’économie crée des emplois.',
                      'Parce qu’une génération nombreuse sans débouchés devient un chômage '
                      'de masse plutôt qu’une ressource.'),
                     ('Le vieillissement constitue ensuite une nouvelle charge.',
                      'Parce que la part des inactifs âgés croît, avec des dépenses de '
                      'retraite et de santé croissantes.')],
                    'Le dividende démographique est donc une fenêtre temporaire, et non un '
                    'acquis : il s’ouvre quand les jeunes générations deviennent actives et '
                    'se referme avec le vieillissement. La population mondiale est passée '
                    'd’environ un milliard vers 1800 à 2,5 milliards vers 1950, puis à '
                    '8,1 à 8,2 milliards en 2024, mais le rythme de croissance ralentit.',
                    hyp=['Si l’éducation et la santé ont été financées pendant la phase de '
                         'charge, le dividende est élevé : la dépense initiale est la '
                         'condition du gain ultérieur.',
                         'Si la fécondité tombe très vite sous le seuil de renouvellement, '
                         'la fenêtre se referme rapidement — le cas de la Corée du Sud '
                         'illustre les risques du vieillissement accéléré.'],
                    pts=['Croissance totale = accroissement naturel + solde migratoire.',
                         'Dividende démographique : Bloom et Canning.',
                         'Population mondiale : 1 milliard vers 1800, 8,1 à 8,2 en 2024.']),
               'Le dividende demographique'),
        C.sous('La transition démographique',
               auteur('Adolphe Landry formalise le modèle de la transition démographique : '
                      'le passage d’un régime démographique traditionnel — natalité et '
                      'mortalité élevées, accroissement naturel faible — à un régime '
                      'moderne où les deux sont faibles.',
                      'Le mécanisme tient à un décalage. La mortalité baisse d’abord, sous '
                      'l’effet des progrès sanitaires, de l’hygiène, de l’accès à l’eau '
                      'potable et de l’alimentation ; la natalité, elle, reste élevée '
                      'pendant un temps, parce que les comportements de fécondité '
                      's’ajustent lentement. L’accroissement naturel atteint donc un '
                      'maximum au milieu de la transition : c’est là que la population '
                      'croît le plus vite. Puis la natalité baisse à son tour — les enfants '
                      'coûtent davantage, le contrôle des naissances se diffuse, le mariage '
                      'recule, l’autonomie des femmes progresse — et la croissance '
                      'démographique ralentit. Le régime se stabilise, avec un '
                      'vieillissement progressif et un changement qualitatif : moins '
                      'd’enfants, mais davantage investis.',
                      'La baisse de la fécondité est donc elle-même un indicateur de '
                      'développement, et le rôle de la scolarisation féminine y est '
                      'central : l’éducation des filles permet la maîtrise de la fécondité, '
                      'ce qui en fait un levier majeur — les disparités régionales en Inde '
                      'en fournissent l’illustration.',
                      pts=['Landry : la formalisation du modèle.',
                           'La mortalité baisse d’abord, la natalité ensuite.',
                           'Le pic d’accroissement naturel se situe au milieu de la '
                           'transition.'],
                      note='Le modèle est utile mais non universel, et le cours en fait une '
                           'critique explicite : l’eurocentrisme, puisqu’il est construit '
                           'sur une expérience européenne et surtout occidentale ; et une '
                           'critique méthodologique, le cas français montrant une baisse '
                           'précoce de la fécondité liée aussi aux institutions et à '
                           'l’héritage, donc non réductible au seul enchaînement '
                           'sanitaire.'),
               'L auteur de reference Adolphe Landry',
               schemas=['s2']),
    ))

# ======================================== 3. dette
C.zone('Logique economique')
C.branche(
    'La dette des pays en développement',
    partie(
        'La dette extérieure est un instrument de financement du développement, qui devient '
        'un piège lorsqu’elle cesse d’être soutenable. Cette partie expose la condition de '
        'soutenabilité, le choc des années 1980, les traitements possibles, puis leurs '
        'effets pervers.',
        ['La condition de soutenabilité vient d’abord : elle dit quand la dette finance '
         'et quand elle étouffe.',
         'Le tournant de la fin des années 1970 déclenche la crise par trois chocs '
         'simultanés.',
         'Les traitements de la dette se succèdent, du rééchelonnement à l’annulation '
         'partielle.',
         'Les plans d’ajustement structurel et le cas argentin concluent sur les effets '
         'pervers et la judiciarisation.']),
    'L endettement permet de mobiliser immediatement des ressources',
    schemas=['s3'],
    sous=(
        C.sous('La condition de soutenabilité',
               notion('L’endettement extérieur permet de financer le développement et '
                      'd’accélérer le rattrapage, à condition que la dette reste '
                      'soutenable. La condition est économique : il faut que le rendement '
                      'des projets financés dépasse le coût du service de la dette, et que '
                      'les recettes en devises permettent de rembourser.',
                      dist=('Dette soutenable et dette insoutenable',
                            'Une dette est soutenable lorsqu’elle finance des '
                            'investissements productifs générant les ressources de son '
                            'propre remboursement. Elle devient insoutenable quand il faut '
                            'emprunter pour rembourser : s’enclenche alors la spirale de la '
                            'dette, et avec elle la dépendance aux créanciers.'),
                      ex='La dette d’un pays en développement est de plus libellée en '
                         'devises, ce qui ajoute un risque de change : une dépréciation de '
                         'la monnaie nationale alourdit mécaniquement la charge de la '
                         'dette, sans qu’aucune décision interne ne soit intervenue.'),
               'Condition de soutenabilite'),
        C.sous('Le tournant de la fin des années 1970',
               meca('La crise de la dette des années 1980 ne résulte pas d’un relâchement '
                    'des emprunteurs mais de trois chocs extérieurs simultanés, dont '
                    'l’enchaînement est entièrement subi.',
                    [('Les taux d’intérêt américains sont brutalement relevés.',
                      'Parce que la Réserve fédérale, sous Volcker, mène une politique '
                      'monétaire restrictive pour casser l’inflation.'),
                     ('Le dollar s’apprécie fortement.',
                      'Parce que des taux élevés attirent les capitaux : or les dettes sont '
                      'libellées en dollars, et leur charge augmente en monnaie '
                      'nationale.'),
                     ('Les prix des matières premières baissent.',
                      'Parce que la récession mondiale réduit la demande : les recettes '
                      'd’exportation des pays endettés diminuent.'),
                     ('Les pays endettés ne peuvent plus rembourser.',
                      'Parce que la charge augmente tandis que les ressources diminuent : '
                      'la crise est l’incapacité à rembourser, non un refus.')],
                    'La crise est donc d’origine externe : les trois chocs jouent dans le '
                    'même sens et se renforcent. Cette origine est décisive pour '
                    'l’argumentation, parce qu’elle déplace la responsabilité et '
                    'relativise les conditionnalités imposées ensuite aux pays débiteurs.',
                    hyp=['Si la dette avait été libellée en monnaie nationale, '
                         'l’appréciation du dollar n’aurait eu aucun effet : la devise '
                         'd’emprunt est le facteur aggravant décisif.',
                         'Si les exportations avaient été diversifiées, la baisse des prix '
                         'des matières premières aurait été amortie : la spécialisation '
                         'primaire est l’autre fragilité.'],
                    pts=['Trois chocs : taux Volcker, appréciation du dollar, baisse des '
                         'matières premières.',
                         'La crise est une incapacité à rembourser.',
                         'Origine externe, non interne.']),
               'Le tournant de la fin des annees 1970',
               schemas=['s3']),
        C.sous('Rééchelonner, alléger, annuler',
               notion('Trois traitements se distinguent par leur portée. Le rééchelonnement '
                      'reporte les échéances sans réduire le montant dû. L’allègement ou la '
                      'restructuration modifie les conditions — taux, durée — et réduit la '
                      'valeur actuelle de la dette. L’annulation partielle efface une part '
                      'du capital.',
                      dist=('Rééchelonner et annuler',
                            'Le rééchelonnement ne traite qu’un problème de liquidité : il '
                            'suppose que le pays pourra payer plus tard. L’annulation '
                            'traite un problème de solvabilité : elle reconnaît que la '
                            'dette ne sera jamais remboursable. Confondre les deux conduit '
                            'à repousser indéfiniment une insolvabilité.'),
                      ex='Les limites de l’annulation sont celles déjà rencontrées : elle '
                         'soulage immédiatement le budget mais dégrade la confiance des '
                         'créanciers, et peut renchérir les emprunts futurs du pays comme '
                         'de ses voisins.'),
               'Le reechelonnement de la dette'),
        C.sous('Les plans d’ajustement structurel',
               meca('Les plans d’ajustement structurel conditionnent l’aide financière à '
                    'des réformes : réduction des dépenses publiques, libéralisation, '
                    'ouverture commerciale, privatisations. Ils forment ce que l’on appelle '
                    'le consensus de Washington, et leurs effets pervers s’enchaînent.',
                    [('La dépense publique est réduite pour dégager un excédent.',
                      'Parce que l’objectif immédiat est de rétablir la capacité de '
                      'remboursement.'),
                     ('La demande intérieure se contracte.',
                      'Parce que la baisse des dépenses publiques et des salaires réduit '
                      'les revenus disponibles.'),
                     ('La pauvreté s’aggrave et les inégalités s’accentuent.',
                      'Parce que les coupes touchent en priorité la santé, l’éducation et '
                      'les subventions aux produits de base.'),
                     ('Les économies nationales sont fragilisées à long terme.',
                      'Parce que la réduction des dépenses d’éducation et de santé entame '
                      'précisément le capital humain dont dépend le développement.')],
                    'Les plans traitent donc le symptôme financier en aggravant la cause '
                    'réelle : l’ajustement rétablit à court terme la capacité de paiement et '
                    'réduit à long terme la capacité de développement. C’est la critique '
                    'centrale, et elle a conduit à des conditionnalités plus attentives aux '
                    'dépenses sociales.',
                    hyp=['Si les coupes épargnent la santé et l’éducation, l’effet sur le '
                         'capital humain est évité : la composition de l’ajustement compte '
                         'autant que son montant.',
                         'Si l’ajustement est mené par tous les pays endettés en même temps, '
                         'la contraction est mondiale et les recettes d’exportation baissent '
                         'encore : l’effet se retourne contre son objectif.'],
                    pts=['Conditionnalité : aide contre réformes.',
                         'Quatre effets pervers : demande, pauvreté, inégalités, '
                         'fragilisation.',
                         'Le consensus de Washington comme doctrine.']),
               'Les effets negatifs ou pervers des PAS'),
        C.sous('L’Argentine, les fonds vautours et la judiciarisation',
               fait('L’Argentine est le cas emblématique : défaut partiel en 2001, puis '
                    'restructuration, puis affrontement judiciaire avec des créanciers '
                    'ayant refusé l’accord. Deux évolutions s’y lisent : la financiarisation '
                    'des dettes souveraines, et la judiciarisation des relations '
                    'financières.',
                    'La financiarisation signifie que la dette souveraine se négocie sur un '
                    'marché secondaire : des fonds peuvent acheter à bas prix une dette '
                    'décotée, puis exiger le paiement intégral — ce sont les fonds '
                    'vautours, qui engagent des recours en justice contre les États. La '
                    'judiciarisation en est la conséquence : le règlement d’une dette '
                    'souveraine, qui relevait de la négociation politique entre États et '
                    'créanciers publics, devient un contentieux devant des tribunaux '
                    'étrangers. Benjamin Lemoine analyse ce déplacement, qui transforme la '
                    'nature même de la souveraineté financière : un État peut être contraint '
                    'par une décision de justice étrangère.',
                    pts=['Argentine : défaut partiel en 2001.',
                         'Fonds vautours : achat de dette décotée, puis recours en '
                         'justice.',
                         'Benjamin Lemoine : financier et judiciaire à la fois.'],
                    note='Le cours relève plus largement que l’économie est de plus en plus '
                         'judiciarisée : le même mouvement se retrouve dans les contentieux '
                         'climatiques contre les entreprises, étudiés en fin de chapitre.'),
               'L Argentine un cas emblematique'),
    ))

# ======================================== 4. commerce et désindustrialisation
C.zone('Une mondialisation asymetrique')
C.branche(
    'Commerce, spécialisation et piège colonial',
    partie(
        'Le libre-échange n’a pas les mêmes effets selon le point de départ. Le cas indien '
        'montre qu’une spécialisation efficace à court terme peut bloquer le développement '
        'à long terme, et il met en cause la vision linéaire de la croissance.',
        ['La mondialisation du XIXᵉ siècle est asymétrique : tous les pays n’en profitent '
         'pas pareillement.',
         'Le textile de coton indien fournit le cas central de désindustrialisation.',
         'Le cadre colonial n’est pas neutre : institutions et absence de protection '
         'industrielle.',
         'La portée théorique conclut : le développement n’est pas linéaire, et les '
         'limites de Rostow apparaissent.']),
    'Une mondialisation asymetrique',
    schemas=['s4'],
    sous=(
        C.sous('L’avantage comparatif peut piéger',
               notion('La révolution industrielle occidentale change les conditions de la '
                      'concurrence internationale : les pays n’entrent pas dans l’échange '
                      'avec les mêmes capacités productives. L’avantage comparatif, qui '
                      'garantit un gain à l’échange, peut alors enfermer un pays dans une '
                      'spécialisation défavorable.',
                      dist=('Efficacité statique et dynamique',
                            'À un instant donné, se spécialiser là où l’on a un avantage '
                            'comparatif est efficace : c’est l’efficacité statique. Mais si '
                            'cette spécialisation porte sur des produits à faible '
                            'productivité et à faible potentiel d’apprentissage, elle '
                            'bloque la montée en gamme future : c’est la perte d’efficacité '
                            'dynamique.'),
                      ex='Le cours résume le mécanisme en une formule : efficacité à court '
                         'terme, blocage à long terme. C’est l’argument qui fonde toutes '
                         'les stratégies de protection temporaire étudiées plus loin.'),
               'Une mondialisation asymetrique'),
        C.sous('Le textile de coton indien',
               fait('L’Inde dispose d’une base textile ancienne et réputée. Les innovations '
                    'britanniques — mécanisation du filage et du tissage — l’intégration '
                    'des marchés et la chute des prix renversent la situation : l’Inde '
                    'passe d’exportatrice de textile à exportatrice de coton brut, et '
                    'importatrice de tissus manufacturés.',
                    'La conséquence est une désindustrialisation : l’emploi se replie vers '
                    'l’agriculture, et le pays se spécialise dans la fourniture de matières '
                    'premières à l’industrie britannique. Le cas est central parce qu’il '
                    'montre une désindustrialisation non par ralentissement de la demande '
                    'intérieure, mais par exposition à une concurrence devenue '
                    'incomparablement plus productive. L’avantage comparatif a joué : '
                    'l’Inde s’est spécialisée là où son coût relatif était le plus '
                    'favorable — le coton brut — et c’est précisément ce qui l’a privée de '
                    'son industrie.',
                    pts=['Inde : d’exportatrice de textile à exportatrice de coton brut.',
                         'Innovations britanniques et chute des prix.',
                         'Désindustrialisation et repli de l’emploi vers '
                         'l’agriculture.']),
               'Le textile de coton comme cas central',
               schemas=['s4']),
        C.sous('Le libre-échange colonial n’est pas neutre',
               notion('Trois éléments institutionnels expliquent que l’ouverture ait produit '
                      'ce résultat : les institutions coloniales, un libre-échange '
                      'asymétrique, et l’absence de protection ou de politique '
                      'industrielle.',
                      dist=('Libre-échange choisi et libre-échange imposé',
                            'Un pays souverain peut protéger temporairement une industrie '
                            'naissante, puis ouvrir ; un territoire colonisé ne le peut '
                            'pas, l’ouverture étant décidée par la puissance coloniale. La '
                            'même règle commerciale produit donc des effets opposés selon '
                            'qui la décide.'),
                      ex='Le chemin de fer illustre l’ambivalence : il constitue un atout '
                         'réel — infrastructure durable, intégration du marché intérieur — '
                         'mais le cours parle d’une occasion manquée, parce qu’il a surtout '
                         'servi à évacuer les matières premières vers les ports plutôt qu’à '
                         'structurer une industrie nationale.',
                      note='La portée théorique est double : le développement n’est pas '
                           'linéaire, puisqu’un pays peut régresser industriellement ; et '
                           'les limites de Rostow apparaissent, puisque son modèle d’étapes '
                           'ne prévoit pas qu’un pays puisse perdre une industrie déjà '
                           'constituée.'),
               'Libre echange asymetrique'),
    ))

# ======================================== 5. théories du sous-développement
C.zone('I Problematique')
C.branche(
    'Trois lectures du sous-développement',
    partie(
        'Le sous-développement est-il un retard, un ensemble de blocages internes, ou le '
        'produit d’une domination externe ? Trois approches répondent, et chacune '
        'implique une politique différente.',
        ['L’approche libérale y voit un retard, que l’ouverture et le marché permettent '
         'de combler.',
         'L’approche structuraliste y voit des blocages internes, avec Lewis et Nurkse.',
         'L’approche tiers-mondiste y voit un blocage externe, avec Prebisch, Emmanuel et '
         'Amin.',
         'La comparaison conclut : retard, blocage interne, blocage externe.']),
    'Le sous developpement comme retard la lecture liberale',
    schemas=['s5'],
    sous=(
        C.sous('L’approche libérale : un retard à combler',
               notion('L’approche libérale propose une vision optimiste et linéaire : le '
                      'sous-développement est un retard, et le marché comme l’ouverture en '
                      'sont les moteurs du rattrapage. Rostow en fournit la formulation la '
                      'plus connue, avec ses étapes de la croissance et le take-off comme '
                      'sortie du retard.',
                      dist=('Retard et blocage',
                            'Un retard se comble avec le temps et les bons mécanismes : la '
                            'trajectoire est universelle. Un blocage exige d’être levé : '
                            'rien ne garantit qu’il se dissipe. Toute la différence entre '
                            'les trois approches tient à ce choix de vocabulaire.'),
                      ex='La conséquence politique est directe : si le sous-développement '
                         'est un retard, il faut ouvrir, laisser jouer les avantages '
                         'comparatifs et attirer les capitaux. Les deux approches suivantes '
                         'contestent précisément cette conclusion.'),
               'Une premiere lecture dominante dans les annees 1950 1960'),
        C.sous('Lewis et le dualisme économique',
               auteur('Arthur Lewis, prix Nobel 1979, analyse le sous-développement par le '
                      'dualisme : deux secteurs coexistent, le secteur traditionnel et le '
                      'secteur moderne, et leur articulation détermine le développement.',
                      'Le secteur traditionnel est rural, peu mécanisé, à main-d’œuvre '
                      'abondante, et comporte un surplus de main-d’œuvre : la productivité '
                      'marginale du travail y est très faible, de sorte qu’on peut en '
                      'retirer des travailleurs sans réduire la production. Le secteur '
                      'moderne est urbain, capitaliste et industriel, plus productif, mais '
                      'encore limité en taille. Le développement consiste alors en un '
                      'transfert : la main-d’œuvre excédentaire du secteur traditionnel '
                      'alimente le secteur moderne à salaire quasi constant, ce qui permet '
                      'au secteur moderne d’accumuler et de s’étendre. La vision de Lewis '
                      'est donc relativement optimiste : le transfert est possible, et la '
                      'transition peut s’enclencher.',
                      'Le dualisme est l’outil à mobiliser pour expliquer qu’une économie '
                      'puisse avoir un secteur très productif et rester globalement pauvre : '
                      'la croissance est réelle mais mal diffusée, parce qu’elle reste '
                      'confinée à une enclave moderne.',
                      pts=['Arthur Lewis (1915-1991), prix Nobel 1979.',
                           'Deux secteurs : traditionnel rural, moderne urbain.',
                           'Surplus de main-d’œuvre et transfert à salaire quasi '
                           'constant.']),
               'Arthur Lewis le sous developpement comme dualisme economique'),
        C.sous('Nurkse et le cercle vicieux de la pauvreté',
               meca('Ragnar Nurkse formule le cercle vicieux de la pauvreté, qui explique '
                    'pourquoi un pays pauvre peut rester pauvre sans qu’aucun acteur ne se '
                    'comporte de façon irrationnelle. L’enchaînement est circulaire.',
                    [('Le revenu est faible, donc l’épargne est faible.',
                      'Parce que l’essentiel du revenu est consacré à la consommation de '
                      'subsistance.'),
                     ('L’épargne faible limite l’investissement.',
                      'Parce qu’il n’existe pas de ressources internes pour financer '
                      'l’accumulation de capital.'),
                     ('L’investissement faible maintient une productivité faible.',
                      'Parce que sans équipement, chaque travailleur produit peu.'),
                     ('La productivité faible maintient un revenu faible.',
                      'Parce que le revenu distribué dépend de la valeur produite : le '
                      'cercle se referme.'),
                     ('Du côté de la demande, le marché intérieur est trop étroit.',
                      'Parce que des revenus faibles n’offrent pas de débouchés : investir '
                      'n’est pas rentable, même si la technique le permet.')],
                    'Le cercle est donc double, par l’offre et par la demande, et il se '
                    'maintient sans qu’aucune décision individuelle ne soit en cause. D’où '
                    'la conclusion structuraliste : il faut une impulsion extérieure au '
                    'marché — l’État — pour rompre le cercle, par un investissement '
                    'd’ampleur suffisante.',
                    hyp=['Si l’épargne extérieure finance l’investissement initial, le '
                         'cercle peut être rompu : c’est l’argument en faveur de l’aide et '
                         'de l’emprunt extérieur.',
                         'Si l’investissement est trop dispersé, l’étroitesse du marché le '
                         'rend non rentable : d’où l’idée d’un effort concentré et '
                         'simultané.'],
                    pts=['Cercle par l’offre : revenu, épargne, investissement, '
                         'productivité.',
                         'Cercle par la demande : marché intérieur trop étroit.',
                         'Limite de l’approche : elle justifie une intervention sans en '
                         'garantir l’efficacité.']),
               'Le cercle vicieux de la pauvrete'),
        C.sous('Prebisch : centre, périphérie et termes de l’échange',
               auteur('Raúl Prebisch (1901-1986), depuis la Commission économique pour '
                      'l’Amérique latine, formule l’opposition entre centre et périphérie. '
                      'Sa thèse est que la division internationale du travail est '
                      'structurellement défavorable à la périphérie, du fait de la '
                      'détérioration des termes de l’échange.',
                      'Le mécanisme de la dépendance se déroule ainsi. La périphérie exporte '
                      'des produits primaires et importe des produits manufacturés. Or les '
                      'prix des produits primaires progressent moins vite que ceux des '
                      'produits manufacturés : il faut donc exporter toujours plus pour '
                      'importer autant, et les termes de l’échange se détériorent. La '
                      'raison avancée est double : la demande de produits primaires est peu '
                      'élastique au revenu, tandis que les gains de productivité '
                      'industriels sont captés au centre sous forme de salaires et de '
                      'profits plutôt que répercutés en baisse de prix. La conséquence '
                      'politique est claire chez Prebisch : il faut s’industrialiser, et '
                      'donc protéger — ce qui fonde la stratégie de substitution aux '
                      'importations.',
                      'Les indicateurs à manier sont le degré d’ouverture, qui mesure le '
                      'poids du commerce extérieur dans l’économie, et le taux de '
                      'couverture, qui rapporte les exportations aux importations : un taux '
                      'inférieur à 100 signale un déficit commercial structurel.',
                      pts=['Prebisch : centre et périphérie.',
                           'Détérioration des termes de l’échange.',
                           'Conséquence : s’industrialiser et protéger.'],
                      note='Les critiques sont de deux ordres. Les indicateurs mobilisés '
                           'sont discutés, la mesure des termes de l’échange dépendant du '
                           'panier retenu et de la qualité des produits. Et Paul Bairoch '
                           'conteste la thèse sur le plan historique, en montrant que les '
                           'évolutions de long terme ne vont pas toutes dans le sens '
                           'annoncé.'),
               'Raul Prebisch'),
        C.sous('Emmanuel, Amin et l’échange inégal',
               auteur('Arghiri Emmanuel formule la thèse de l’échange inégal : le '
                      'libre-échange peut être inégal, même lorsque chacun respecte les '
                      'règles du marché. Samir Amin prolonge l’analyse par la captation des '
                      'surplus.',
                      'Le raisonnement d’Emmanuel porte sur les salaires. Si deux pays '
                      'échangent des produits incorporant la même quantité de travail mais '
                      'que les salaires y sont très différents, l’échange transfère de la '
                      'valeur du pays à bas salaires vers le pays à hauts salaires : '
                      'l’inégalité ne vient pas d’une tricherie mais de l’écart salarial '
                      'lui-même. Samir Amin y ajoute la captation des surplus : le surplus '
                      'produit à la périphérie est transféré au centre par les prix, les '
                      'profits rapatriés et le service de la dette, de sorte que la '
                      'périphérie finance le développement du centre. On obtient ainsi une '
                      'lecture pessimiste et radicale : le sous-développement n’est pas un '
                      'retard mais un produit de la domination internationale.',
                      'La formule à retenir est celle du cours : le libre-échange peut être '
                      'inégal. Elle permet de contester la neutralité de l’échange sans '
                      'nier le gain à l’échange, ce qui est plus solide qu’un rejet global '
                      'du commerce international.',
                      pts=['Emmanuel : l’échange inégal par les écarts de salaires.',
                           'Samir Amin : captation des surplus par le centre.',
                           'Lecture tiers-mondiste : un blocage externe, non un '
                           'retard.']),
               'A Emmanuel l echange inegal',
               schemas=['s5']),
    ))

# ======================================== 6. stratégies
C.zone('Les trois grands types d industries')
C.branche(
    'Les stratégies d’industrialisation',
    partie(
        'Si le sous-développement vient d’un défaut d’industrie, quelle stratégie adopter ? '
        'Le chapitre oppose développement autocentré et extraverti, puis examine les '
        'industries industrialisantes, la substitution aux importations et la promotion '
        'des exportations.',
        ['Les trois grands types d’industries fournissent le vocabulaire préalable.',
         'Le développement autocentré privilégie le marché intérieur.',
         'Le développement extraverti mise sur les exportations.',
         'Les industries industrialisantes, puis l’ISI et la promotion des exportations, '
         'concluent : ce sont des séquences plus que des alternatives.']),
    'Les trois grands types d industries',
    schemas=['s6'],
    sous=(
        C.sous('Autocentré ou extraverti ?',
               notion('Le développement autocentré privilégie le marché intérieur : on '
                      'produit d’abord pour satisfaire la demande nationale, en protégeant '
                      'l’industrie naissante. Le développement extraverti privilégie les '
                      'exportations : on s’insère dans le commerce mondial pour bénéficier '
                      'de débouchés larges et de la concurrence.',
                      dist=('Autocentré et autarcique',
                            'Autocentré ne signifie pas fermé : le pays commerce, mais '
                            'oriente sa production vers les besoins intérieurs et protège '
                            'les secteurs qu’il veut développer. L’autarcie supprimerait '
                            'l’échange, ce que nulle stratégie du chapitre ne '
                            'recommande.'),
                      ex='Les exemples du cours opposent l’Inde de 1951 à 1979 et l’Algérie '
                         'des années 1960, orientées vers l’autocentré, au Brésil des '
                         'années 1950 puis à la Corée du Sud à partir de 1961 et aux '
                         'nouveaux pays industrialisés d’Asie, orientés vers '
                         'l’extraverti.'),
               'Le developpement autocentre'),
        C.sous('Les industries industrialisantes',
               notion('La stratégie des industries industrialisantes consiste à développer '
                      'en priorité les industries qui en entraînent d’autres : sidérurgie, '
                      'chimie, machines-outils, énergie. L’idée est de créer les conditions '
                      'de l’industrialisation plutôt que de répondre immédiatement à la '
                      'demande.',
                      dist=('Industrie industrialisante et industrie de biens de '
                            'consommation',
                            'La première fournit des intrants et des équipements à '
                            'l’ensemble de l’appareil productif : son rendement est '
                            'indirect et différé. La seconde satisfait une demande '
                            'immédiate, mais n’entraîne pas en amont. Le choix est donc un '
                            'arbitrage entre effet d’entraînement et rentabilité '
                            'rapide.'),
                      ex='La logique s’articule aux trois grands types d’industries '
                         'distingués par le cours, et elle suppose un investissement public '
                         'massif : aucune entreprise privée n’entreprend seule une '
                         'sidérurgie dont les bénéfices se diffusent dans toute '
                         'l’économie.'),
               'La strategie des industries industrialisantes'),
        C.sous('De l’ISI à la promotion des exportations',
               meca('La substitution aux importations et la promotion des exportations sont '
                    'souvent présentées comme opposées. Le cours insiste au contraire sur '
                    'une articulation : ce sont les étapes d’une même séquence.',
                    [('Première étape : le pays importe le produit.',
                      'Parce qu’il ne sait pas encore le fabriquer : l’importation révèle '
                      'une demande solvable.'),
                     ('Deuxième étape : il le produit lui-même, derrière une protection.',
                      'Parce que l’industrie naissante ne peut pas affronter d’emblée des '
                      'concurrents expérimentés : c’est la substitution aux importations.'),
                     ('Troisième étape : il exporte ce produit.',
                      'Parce que l’apprentissage accumulé et les économies d’échelle '
                      'atteintes rendent la production compétitive.'),
                     ('Quatrième étape : il monte en gamme et recommence plus haut.',
                      'Parce que les salaires s’élèvent avec le développement : il faut '
                      'passer à des produits à plus forte valeur ajoutée.')],
                    'L’ISI est donc une phase d’apprentissage, et non une fin en soi : '
                    'importer d’abord, produire ensuite, exporter enfin. Présentée ainsi, la '
                    'protection n’est pas l’inverse de l’ouverture, c’en est la préparation '
                    '— ce qui désamorce l’opposition traditionnelle entre les deux '
                    'stratégies.',
                    hyp=['Si la protection est maintenue indéfiniment, l’apprentissage '
                         'cesse et la rente s’installe : la limite temporelle est la '
                         'condition de réussite.',
                         'Si le marché intérieur est trop étroit, l’ISI ne permet pas '
                         'd’atteindre la taille critique et l’exportation devient '
                         'nécessaire plus tôt.'],
                    pts=['Importer, produire, exporter : une séquence.',
                         'L’ISI comme phase d’apprentissage.',
                         'La montée en gamme relance la séquence à un niveau '
                         'supérieur.']),
               'Protection production nationale ISI',
               schemas=['s6']),
    ))

# ======================================== 7. oies volantes
C.zone('Le Japon comme oie de tete')
C.branche(
    'Le modèle des oies volantes',
    partie(
        'Le modèle des oies volantes articule les stratégies précédentes dans une dynamique '
        'régionale : un pays leader se développe, puis transfère ses industries '
        'vieillissantes aux suiveurs, qui reproduisent la séquence. Il est à la fois '
        'historique, économique et géographique.',
        ['Le Japon est l’oie de tête : son rattrapage depuis Meiji fournit le modèle '
         'historique.',
         'La remontée de filière donne le mécanisme économique : montée en gamme et '
         'transfert.',
         'La spécialisation régionale en est la traduction géographique.',
         'Les compatibilités théoriques et les limites concluent.']),
    'Le Japon comme oie de tete',
    schemas=['s7'],
    sous=(
        C.sous('Le Japon, oie de tête',
               fait('Le modèle part du rattrapage japonais. L’impulsion vient de l’État à '
                    'l’ère Meiji, qui développe d’abord le capital humain par '
                    'l’éducation, puis laisse le relais au privé. Les conglomérats — les '
                    'zaibatsu — jouent un rôle central, en concentrant capital, industrie '
                    'et banque.',
                    'Le double enjeu du modèle pour le Japon est à la fois de rattraper '
                    'l’Occident et d’organiser sa zone d’influence régionale. Le Japon '
                    'devient ainsi l’oie de tête : le pays leader dont les industries, en '
                    'perdant leur avantage avec la hausse des salaires, se déplacent vers '
                    'les pays suiveurs — nouveaux pays industrialisés, puis pays de '
                    'l’ASEAN, puis latecomers. Le cours relève deux angles morts qu’il faut '
                    'nommer : la dimension coloniale et impériale japonaise, et les '
                    'transferts technologiques américains accompagnés de l’ouverture du '
                    'marché des États-Unis — deux conditions externes que le modèle, pris '
                    'seul, tend à masquer.',
                    pts=['Impulsion de l’État à l’ère Meiji, puis relais du privé.',
                         'Rôle des zaibatsu, conglomérats industriels et financiers.',
                         'Deux angles morts : dimension impériale et appui américain.']),
               'Le Japon comme oie de tete'),
        C.sous('La remontée de filière',
               meca('Le mécanisme économique du modèle est la remontée de filière, ou montée '
                    'en gamme sectorielle : chaque pays progresse le long de la chaîne de '
                    'valeur en abandonnant ce qu’il faisait au pays suivant.',
                    [('Le pays leader produit un bien à faible valeur ajoutée, le textile '
                      'par exemple.',
                      'Parce que c’est par là que l’apprentissage industriel commence : '
                      'technologie simple, main-d’œuvre abondante.'),
                     ('Les salaires s’élèvent avec le développement.',
                      'Parce que la productivité augmente et que le marché du travail se '
                      'resserre.'),
                     ('Le bien à faible valeur ajoutée cesse d’être compétitif chez lui.',
                      'Parce que son avantage reposait précisément sur des coûts '
                      'salariaux bas.'),
                     ('L’industrie se délocalise vers un pays suiveur à salaires plus '
                      'bas.',
                      'Parce que le suiveur y trouve un avantage comparatif et un accès au '
                      'marché du leader.'),
                     ('Le leader se spécialise dans des produits à plus forte valeur '
                      'ajoutée.',
                      'Parce qu’il a accumulé le capital, les compétences et la technologie '
                      'nécessaires : c’est la remontée de filière.')],
                    'On obtient ainsi une nouvelle division régionale du travail, qui se '
                    'reconfigure en permanence : chaque pays suit la même séquence avec un '
                    'décalage temporel, d’où l’image de la formation d’oies en vol. La '
                    'conclusion théorique du cours est que le développement peut être '
                    'séquencé et non linéaire, et que l’on peut combiner protection '
                    'initiale et ouverture ultérieure.',
                    hyp=['Si le pays leader conserve ses industries anciennes par '
                         'protection, le transfert ne se fait pas et les suiveurs ne '
                         'démarrent pas : le modèle suppose que le leader accepte de '
                         'céder.',
                         'Si le suiveur n’investit pas dans l’éducation et les '
                         'infrastructures, il reçoit l’industrie sans monter en gamme : il '
                         'reste au bas de la filière.'],
                    pts=['Montée en gamme du leader, transfert aux suiveurs.',
                         'Nouvelle division régionale du travail, reconfigurée en '
                         'continu.',
                         'Le développement est séquencé, non linéaire.']),
               'La remontee de filiere',
               schemas=['s7']),
        C.sous('Compatibilités théoriques et limites',
               notion('Le modèle est compatible avec plusieurs théories étudiées ailleurs, '
                      'ce qui en fait un point de convergence commode. Il s’accorde avec le '
                      'modèle HOS, puisqu’il repose sur des avantages comparatifs évolutifs '
                      'et non figés ; et avec Vernon, puisque le cycle de vie du produit '
                      'explique le déplacement géographique de la production.',
                      dist=('Avantage comparatif figé et évolutif',
                            'Dans la lecture statique, l’avantage comparatif est donné par '
                            'les dotations et commande une spécialisation durable. Dans le '
                            'modèle des oies volantes, il se construit et se déplace : '
                            'c’est ce qui réconcilie la théorie du commerce avec les '
                            'politiques industrielles.'),
                      ex='Quatre réserves sont à retenir : le rôle central de l’État et du '
                         'protectionnisme, que le modèle suppose sans toujours le dire ; le '
                         'rôle des conglomérats ; la dimension coloniale japonaise ; et les '
                         'transferts technologiques américains. Le modèle reste donc à '
                         'nuancer par les rapports de puissance.',
                      note='Un lien possible existe avec Gerschenkron : le suiveur n’imite '
                           'pas le leader étape par étape, il adopte directement des '
                           'technologies avancées, ce qui fait du retard un avantage.'),
               'Un modele geographique de specialisation regionale'),
    ))

# ======================================== 8. Chine
C.zone('La strategie chinoise de developpement')
C.branche(
    'La trajectoire chinoise',
    partie(
        'La Chine illustre une stratégie séquencée menée à l’échelle d’un continent : '
        'réformes internes, ouverture sélective, insertion dans le commerce mondial, puis '
        'recentrage. Ses atouts sont considérables et ses fragilités identifiées.',
        ['Les réformes de Deng Xiaoping ouvrent la séquence.',
         'L’insertion dans le commerce mondial fait de la Chine l’atelier du monde.',
         'L’essoufflement du modèle exportateur après 2008 impose un recentrage.',
         'Les atouts et les fragilités concluent, y compris monétaires.']),
    'La strategie chinoise de developpement',
    schemas=['s8'],
    sous=(
        C.sous('Les réformes et l’ouverture sélective',
               fait('La stratégie chinoise commence avec Deng Xiaoping et la formule '
                    'd’économie socialiste de marché. Elle combine une réforme agricole, '
                    'une réforme des entreprises publiques, la création de zones économiques '
                    'spéciales, et une ouverture sélective — c’est-à-dire maîtrisée dans son '
                    'rythme et dans sa géographie.',
                    'La séquence est exactement celle des stratégies étudiées plus haut, '
                    'mais menée avec un contrôle politique étroit. Les zones économiques '
                    'spéciales permettent d’accueillir les investissements étrangers et '
                    'd’obtenir des transferts de technologie sans ouvrir l’ensemble du '
                    'territoire ; la réforme agricole libère de la main-d’œuvre pour '
                    'l’industrie, exactement selon le schéma dualiste de Lewis ; et l’État '
                    'coordonne infrastructures et politiques économiques. L’insertion dans '
                    'le commerce mondial s’achève avec l’adhésion à l’OMC en 2001, qui fait '
                    'de la Chine l’atelier du monde, les exportations constituant le moteur '
                    'de la croissance jusqu’en 2009.',
                    pts=['Économie socialiste de marché, zones économiques spéciales.',
                         'Transferts de technologie et ouverture sélective.',
                         'OMC en 2001 : les exportations comme moteur jusqu’en 2009.']),
               'La strategie chinoise de developpement'),
        C.sous('L’essoufflement du modèle exportateur',
               meca('Après 2008, le modèle exportateur s’essouffle, et la Chine doit en '
                    'changer. L’enchaînement est à la fois externe et interne.',
                    [('La crise de 2008 réduit la demande des pays développés.',
                      'Parce que les débouchés européens et américains se contractent : un '
                      'moteur externe dépend de clients externes.'),
                     ('La hausse des salaires chinois érode l’avantage de coût.',
                      'Parce que le développement élève les rémunérations : d’autres pays '
                      'deviennent moins chers.'),
                     ('La croissance doit se recentrer sur la demande intérieure.',
                      'Parce qu’un marché d’un milliard de consommateurs peut remplacer '
                      'les débouchés extérieurs.'),
                     ('Le recentrage exige une montée en productivité et en innovation.',
                      'Parce que servir sa propre demande à des salaires plus élevés '
                      'suppose de produire mieux, non seulement plus.')],
                    'La réorientation est donc à la fois conjoncturelle et structurelle, et '
                    'elle se traduit par des plans quinquennaux visant l’innovation verte et '
                    'inclusive, et l’autosuffisance technologique — notamment sur les '
                    'semi-conducteurs et l’intelligence artificielle. S’y ajoute une '
                    'stratégie extérieure, l’initiative des nouvelles routes de la soie '
                    'lancée en 2013, qui vise l’intégration commerciale et financière autour '
                    'du renminbi.',
                    hyp=['Si la demande intérieure ne prend pas le relais, les surcapacités '
                         'de production s’accumulent et doivent être exportées à bas prix : '
                         'c’est l’une des fragilités identifiées.',
                         'Si l’accès aux technologies avancées est restreint, '
                         'l’autosuffisance devient une contrainte et non un choix : d’où la '
                         'limite sur les semi-conducteurs avancés.'],
                    pts=['Exportations : moteur jusqu’en 2009, puis essoufflement.',
                         'Recentrage sur la demande intérieure et l’innovation.',
                         'Initiative des nouvelles routes de la soie lancée en 2013.']),
               'Les limites du modele exportateur apres 2008',
               schemas=['s8']),
        C.sous('Atouts et fragilités',
               fait('Les atouts sont considérables : la Chine est à la frontière '
                    'technologique dans la transition énergétique, avec un leadership dans '
                    'les batteries, le solaire, l’éolien et les véhicules électriques — '
                    'BYD et Geely en sont les exemples — et un contrôle de ressources '
                    'minérales critiques. Elle représente 19 % du PIB mondial en parité de '
                    'pouvoir d’achat.',
                    'Les fragilités sont de cinq ordres, et le cours les énumère '
                    'précisément : le vieillissement de la population, un endettement '
                    'élevé, des surcapacités de production, un coût environnemental très '
                    'élevé — 31 % des émissions mondiales de gaz à effet de serre pour '
                    '19 % du PIB mondial — et une opacité financière doublée d’un risque '
                    'institutionnel. La limite monétaire est également nette : le dollar '
                    'représente environ 80 % des paiements internationaux, le renminbi '
                    '8,3 % et l’euro 6,1 %, de sorte que le leadership industriel n’a pas '
                    'encore d’équivalent monétaire.',
                    pts=['19 % du PIB mondial en PPA, 31 % des émissions mondiales.',
                         'Leadership : batteries, solaire, éolien, véhicules '
                         'électriques.',
                         'Paiements internationaux : dollar environ 80 %, renminbi '
                         '8,3 %.'],
                    note='Le bilan du cours est net : réussite économique rapide, '
                         'leadership industriel et monétaire en progression, mais '
                         'fragilités persistantes — dette, vieillissement, émissions, '
                         'opacité, institutions.'),
               'Les atouts de la Chine'),
    ))

# ======================================== 9. soutenabilité
C.zone('Developpement humain soutenabilite et contrainte ecologique')
C.branche(
    'Développement et soutenabilité',
    partie(
        'Le développement n’est pas la soutenabilité : la dernière partie confronte les '
        'deux, avec les grands jalons théoriques, un outil de décomposition des émissions, '
        'et l’analyse des risques financiers.',
        ['L’IDHP et la double injustice climatique viennent d’abord : ils chiffrent '
         'l’insoutenabilité.',
         'L’identité de Kaya décompose ensuite les émissions en quatre facteurs.',
         'Carney formule la tragédie des horizons et les trois risques financiers.',
         'Meadows, Brundtland et le GIEC concluent en posant les trois grands jalons.']),
    'Developpement humain soutenabilite et contrainte ecologique',
    schemas=['s9'],
    sous=(
        C.sous('L’IDHP et la double injustice climatique',
               notion('L’IDH ne prend pas assez en compte l’empreinte écologique : l’IDHP '
                      'ajuste le développement aux pressions planétaires, et l’écart entre '
                      'les deux mesure l’insoutenabilité d’une trajectoire.',
                      dist=('Développement et soutenabilité',
                            'Un pays peut avoir un IDH élevé et une trajectoire '
                            'insoutenable : les pays à IDH élevé ont souvent la plus forte '
                            'pression écologique. Développement n’est donc pas '
                            'soutenabilité, et l’écart IDH-IDHP le chiffre.'),
                      ex='La double injustice climatique en découle : les pays les moins '
                         'responsables des émissions passées sont souvent les plus '
                         'vulnérables à leurs conséquences — géographiquement exposés et '
                         'financièrement moins capables de s’adapter. C’est le fondement de '
                         'la justice climatique.',
                      note='Les conséquences sont déjà observables : migrations '
                           'environnementales liées aux sécheresses, aux inondations, à la '
                           'dégradation des milieux de vie et à l’insécurité alimentaire ; '
                           'et conflits pour l’accès aux ressources — minerais stratégiques '
                           'en République démocratique du Congo, tensions sur l’eau, '
                           'ressources énergétiques et extractives.'),
               'L IDHP ajuste le developpement aux pressions planetaires'),
        C.sous('L’identité de Kaya',
               meca('L’identité de Kaya est une identité de décomposition : elle exprime '
                    'les émissions de CO₂ comme le produit de quatre facteurs, ce qui '
                    'permet de voir sur lesquels agir et pourquoi les gains techniques ne '
                    'suffisent pas.',
                    [('On part de la population.',
                      'Parce que les émissions totales dépendent du nombre d’habitants, '
                      'toutes choses égales par ailleurs.'),
                     ('On la multiplie par le PIB par habitant.',
                      'Parce que le niveau de vie détermine le volume de production et de '
                      'consommation.'),
                     ('On multiplie par l’intensité énergétique du PIB.',
                      'Parce qu’une même production peut mobiliser plus ou moins '
                      'd’énergie : c’est le levier de l’efficacité énergétique.'),
                     ('On multiplie enfin par le contenu carbone de l’énergie.',
                      'Parce qu’à énergie égale, les émissions dépendent du mix '
                      'énergétique : c’est le levier de la décarbonation.')],
                    'La leçon est que les gains techniques ne suffisent pas si le niveau de '
                    'vie et la population augmentent : améliorer l’intensité énergétique et '
                    'le contenu carbone peut être annulé par la croissance des deux premiers '
                    'facteurs. L’identité ne dit pas quoi faire, mais elle interdit les '
                    'raisonnements partiels, et c’est précisément son utilité en '
                    'dissertation.',
                    hyp=['Si la baisse de l’intensité énergétique est plus rapide que la '
                         'hausse du PIB par habitant, les émissions baissent à population '
                         'constante : c’est la condition arithmétique du découplage.',
                         'Si le mix énergétique ne se décarbone pas, l’efficacité seule ne '
                         'peut compenser la croissance : les deux derniers facteurs doivent '
                         'bouger ensemble.'],
                    pts=['Quatre facteurs : population, PIB par habitant, intensité '
                         'énergétique, contenu carbone.',
                         'Les gains techniques ne suffisent pas si les deux premiers '
                         'augmentent.']),
               'Identite de Kaya',
               schemas=['s9']),
        C.sous('Carney et la tragédie des horizons',
               auteur('Mark Carney formule en 2015 la tragédie des horizons : les effets du '
                      'changement climatique se manifestent à un horizon plus lointain que '
                      'celui des décideurs économiques et financiers, de sorte que personne '
                      'n’a intérêt à agir dans son propre horizon.',
                      'Le raisonnement est une variante de la tragédie des communs, '
                      'appliquée au temps plutôt qu’à l’espace. Les mandats politiques, les '
                      'cycles d’affaires et les horizons d’investissement se comptent en '
                      'années, les conséquences climatiques en décennies : l’acteur '
                      'rationnel ne porte pas le coût de son inaction. Carney en tire trois '
                      'catégories de risques financiers. Les risques physiques, liés aux '
                      'événements climatiques eux-mêmes — destructions, pertes '
                      'd’exploitation. Les risques de responsabilité, liés aux actions en '
                      'justice contre les acteurs jugés responsables. Et les risques de '
                      'transition, liés à la dévalorisation brutale d’actifs devenus '
                      'incompatibles avec une trajectoire bas carbone.',
                      'L’intérêt de l’analyse est de faire du climat un sujet de stabilité '
                      'financière et non seulement d’environnement : c’est ce qui explique '
                      'l’entrée des banques centrales dans le débat, étudiée dans le '
                      'chapitre sur le financement.',
                      pts=['Mark Carney (2015) : la tragédie des horizons.',
                           'Trois risques : physiques, de responsabilité, de transition.',
                           'Les acteurs concernés : entreprises pétrolières, '
                           'infrastructures carbonées, actifs financiers liés.'],
                      note='Les risques de responsabilité se concrétisent déjà : devoir de '
                           'vigilance, actions d’ONG, contentieux climatiques — autant de '
                           'formes de la judiciarisation de l’économie que le cours relève '
                           'par ailleurs.'),
               'La tragedie des horizons'),
        C.sous('Meadows, Brundtland, GIEC',
               fait('Trois jalons structurent la prise de conscience. Le rapport Meadows '
                    '(1972) formule les limites à la croissance. Le rapport Brundtland '
                    '(1987) redéfinit le développement en introduisant le développement '
                    'durable. Le GIEC, créé en 1988, installe une expertise scientifique '
                    'mondiale.',
                    'Les trois jalons n’ont pas la même fonction, et c’est ce qui les rend '
                    'complémentaires. Meadows pose une limite physique : la croissance '
                    'matérielle se heurte à la finitude des ressources et des capacités '
                    'd’absorption. Brundtland propose une redéfinition normative : le '
                    'développement durable est celui qui satisfait les besoins présents '
                    'sans compromettre la capacité des générations futures à satisfaire les '
                    'leurs. Le GIEC apporte l’objectivation scientifique, qui transforme un '
                    'débat d’opinion en constat partagé. Ensemble, ils déplacent la question '
                    'du développement : il ne s’agit plus seulement de rattraper, mais de '
                    'savoir ce qui peut être généralisé.',
                    pts=['Meadows (1972) : les limites à la croissance.',
                         'Brundtland (1987) : le développement durable.',
                         'GIEC (1988) : l’expertise scientifique mondiale.']),
               'Meadows 1972 limites a la croissance'),
    ))

# ======================================== 10. gouvernance
C.zone('Les limites du marche du carbone')
C.branche(
    'Agir : marché, règle et échelles',
    partie(
        'Reste à savoir comment agir. Deux grandes familles d’instruments — le marché et '
        'la règle — et deux logiques d’action — par le haut et par le bas — se combinent, '
        'aucune ne suffisant seule.',
        ['Le marché du carbone vient d’abord, avec ses limites de prix.',
         'La règle offre l’alternative : normes, interdictions, obligations '
         'juridiques.',
         'Les démarches ascendantes complètent : commerce équitable, économie circulaire, '
         'sobriété.',
         'La gouvernance multi-échelles conclut, et Ostrom fournit la troisième voie.']),
    'Les limites du marche du carbone',
    schemas=['s10'],
    sous=(
        C.sous('Le marché du carbone et ses limites',
               notion('L’action par le marché consiste à donner un prix au carbone, par une '
                      'taxe ou par un marché de quotas : les incitations font alors le '
                      'travail, chaque acteur réduisant ses émissions là où cela lui coûte '
                      'le moins. La limite principale est le niveau du prix.',
                      dist=('Taxe carbone et marché de quotas',
                            'La taxe fixe le prix et laisse la quantité s’ajuster ; le '
                            'marché de quotas fixe la quantité et laisse le prix '
                            's’ajuster. Le second garantit l’objectif environnemental, le '
                            'premier garantit la prévisibilité du signal-prix.'),
                      ex='Le cours relève un prix du carbone européen autour de 80 euros la '
                         'tonne, jugé insuffisant pour déclencher les investissements de '
                         'décarbonation les plus lourds. S’y ajoutent les limites générales '
                         'déjà connues : volatilité du prix, complexité, répartition '
                         'initiale des quotas.'),
               'Les limites du marche du carbone'),
        C.sous('Du haut vers le bas, du bas vers le haut',
               notion('Deux logiques d’action se distinguent. L’approche descendante part '
                      'de la gouvernance mondiale et des accords internationaux, puis se '
                      'décline en règles nationales. L’approche ascendante part des '
                      'entreprises, des chaînes de valeur et des comportements concrets.',
                      dist=('Descendante et ascendante',
                            'La première a la portée mais souffre du défaut de '
                            'contrainte : les engagements internationaux sont difficiles à '
                            'faire respecter. La seconde a l’effectivité mais pas '
                            'l’échelle : elle agit réellement, mais sur un périmètre '
                            'restreint. Elles sont complémentaires, non concurrentes.'),
                      ex='L’approche ascendante prend trois formes dans le cours. Une '
                         'logique de commerce équitable, où le producteur est payé plus '
                         'cher — le caoutchouc payé au-dessus du prix de marché en est '
                         'l’exemple. Une réduction de l’empreinte carbone logistique et le '
                         'recours à des ateliers d’insertion. Et une logique d’économie '
                         'circulaire.',
                      note='La sobriété, comme changement de comportement, relève de la '
                           'même famille : elle agit au niveau des usages, là où les '
                           'instruments économiques agissent sur les prix.'),
               'Une logique de commerce equitable'),
        C.sous('La gouvernance multi-échelles et Ostrom',
               notion('La conclusion du chapitre est qu’aucune échelle ne suffit : il faut '
                      'une gouvernance multi-échelles, où les instruments soient efficaces, '
                      'coordonnés, durables et pris à la bonne échelle. Elinor Ostrom '
                      'fournit le cadre de la troisième voie.',
                      dist=('Le marché, la règle et la communauté',
                            'Le marché agit par les prix — taxe carbone, prix du carbone, '
                            'marché de quotas, incitations. La règle agit par la '
                            'contrainte — normes, interdictions, standards de production, '
                            'obligations juridiques. La gestion collective agit par les '
                            'arrangements institutionnels, construits par les usagers '
                            'eux-mêmes.'),
                      ex='Les exemples du cours montrent l’enjeu d’échelle : le traité de '
                         'la haute mer, signé en 2023, tente de réguler une ressource '
                         'commune mondiale, là où Ostrom décrivait des communautés '
                         'locales. Et la question du statut juridique de la nature — forêt, '
                         'fleuve, Amazonie, écosystèmes — pose le choix entre le droit et '
                         'la gouvernance locale.',
                      note='Le cours renvoie explicitement à Hardin (1968) et à la tragédie '
                           'des communs : des ressources communes mal régulées sont '
                           'surexploitées, et le climat en est le cas limite, puisque '
                           'aucune communauté locale ne peut en avoir la charge.'),
               'Une gouvernance multi echelles',
               schemas=['s10']),
    ))

# ============================================================== schémas
C.schema('s1', 'Du revenu au développement : ce que chaque indicateur ajoute', 'chaine',
         chaine([
             ('PIB : ce qui est produit sur le territoire',
              'Première mesure, mais elle ignore à qui vont les revenus.'),
             ('RNB par habitant : ce que perçoivent les résidents',
              'On ajoute les revenus reçus du reste du monde et l’on retire ceux qui y '
              'sont versés.'),
             ('RNB en parité de pouvoir d’achat : ce que ce revenu permet d’acheter',
              'Les taux de change de marché reflètent les flux financiers, non le coût de '
              'la vie.'),
             ('Taux de pauvreté : comment ce revenu se répartit',
              'Un indicateur moyen peut recouvrir une pauvreté massive.'),
             ('Santé et éducation : ce que les individus peuvent faire',
              'Espérance de vie, mortalité infantile, durée attendue et durée moyenne de '
              'scolarisation.'),
             ('IDH : les trois dimensions combinées',
              'L’écart entre rang IDH et rang RNB mesure la conversion de la richesse en '
              'développement.'),
             ('IDHI, IIG, IDHP : inégalités internes, genre, pressions planétaires',
              'Chaque écart avec l’IDH devient lui-même un indicateur.'),
         ]),
         'Chaque maillon corrige une insuffisance du précédent, exactement comme la chaîne '
         'du niveau de vie au chapitre 1. Le maillon 6 est le plus utile en dissertation : '
         'l’écart entre les deux rangs prouve que richesse n’est pas développement.',
         'L IDH depasser la seule logique du PIB')

C.schema('s2', 'Démographie : quatre lectures d’un même fait', 'compare',
         compare(['Bodin', 'Malthus', 'Boserup', 'Hansen'],
                 [('Position',
                   ['Populationniste', 'La population pèse sur les ressources',
                    'La pression démographique stimule l’innovation',
                    'Le ralentissement démographique menace la croissance']),
                  ('Sens de la causalité',
                   ['Plus d’hommes, plus de puissance',
                    'Plus d’hommes, moins de subsistances par tête',
                    'Plus d’hommes, plus de techniques nouvelles',
                    'Moins d’hommes, moins de débouchés']),
                  ('Mécanisme',
                   ['La population fait la force économique et militaire',
                    'La population croît plus vite que les ressources',
                    'La contrainte force à intensifier les cultures',
                    'Moins d’investissement, donc stagnation séculaire']),
                  ('Référence',
                   ['La République (1576)', 'Essai sur le principe de la population',
                    'Pression démographique et innovation agricole',
                    'Stagnation séculaire (1938)']),
                  ('Conséquence politique',
                   ['Encourager la natalité',
                    'Limiter la croissance démographique',
                    'Laisser jouer l’adaptation technique',
                    'Soutenir la demande et l’investissement']),
                  ]),
         'Les quatre colonnes montrent que la relation démographie-développement n’est pas '
         'mécanique : la même croissance de population se lit comme atout ou comme '
         'contrainte selon les hypothèses. Marx ajoute la seule lecture qui refuse le '
         'cadre : la surpopulation est relative au mode de production, non aux ressources.',
         'La vision populationniste Jean Bodin')

C.schema('s3', 'La crise de la dette des années 1980', 'chaine',
         chaine([
             ('Les pays en développement empruntent pour financer leur rattrapage',
              'La dette est soutenable si les projets financés rapportent plus qu’ils ne '
              'coûtent.'),
             ('La Réserve fédérale relève brutalement ses taux',
              'Politique Volcker contre l’inflation : le coût du crédit explose.'),
             ('Le dollar s’apprécie fortement',
              'Les dettes étant libellées en dollars, leur charge augmente en monnaie '
              'nationale.'),
             ('Les prix des matières premières baissent',
              'La récession mondiale réduit la demande : les recettes d’exportation '
              'diminuent.'),
             ('La charge augmente tandis que les ressources diminuent',
              'La crise est une incapacité à rembourser, non un refus de payer.'),
             ('Il faut emprunter pour rembourser : spirale de la dette',
              'La dépendance aux créanciers s’installe, et avec elle la '
              'conditionnalité.'),
             ('Les plans d’ajustement structurel imposent des réformes',
              'Contraction de la demande, aggravation de la pauvreté, accentuation des '
              'inégalités, fragilisation à long terme.'),
         ]),
         'Les maillons 2 à 4 sont trois chocs extérieurs simultanés : c’est ce qui rend '
         'l’argument décisif, puisque la crise ne vient pas d’une mauvaise gestion '
         'interne. Le maillon 7 montre que le remède attaque précisément le capital humain '
         'dont dépend le développement.',
         'Le tournant de la fin des annees 1970')

C.schema('s4', 'Comment une spécialisation efficace peut bloquer un développement',
         'chaine',
         chaine([
             ('L’Inde dispose d’une base textile ancienne et réputée',
              'Point de départ : une industrie existante et exportatrice.'),
             ('Les innovations britanniques mécanisent filage et tissage',
              'La productivité britannique devient incomparablement supérieure.'),
             ('L’intégration des marchés fait chuter les prix du textile',
              'Les tissus britanniques arrivent moins chers que la production locale.'),
             ('La production textile indienne s’effondre',
              'Aucune protection ne la défend : le libre-échange est imposé, non '
              'choisi.'),
             ('L’Inde se spécialise dans le coton brut',
              'C’est bien son avantage comparatif du moment : l’échange reste efficace à '
              'court terme.'),
             ('L’emploi se replie vers l’agriculture',
              'C’est la désindustrialisation : une régression industrielle, non un '
              'retard.'),
             ('La montée en gamme future devient impossible',
              'Blocage à long terme : le développement n’est donc pas linéaire, et le '
              'modèle d’étapes de Rostow ne le prévoit pas.'),
         ]),
         'Le maillon 5 est le cœur du paradoxe : la théorie de l’avantage comparatif a '
         'parfaitement fonctionné, et c’est ce qui a produit le blocage. Le maillon 4 dit '
         'où agir : ce qui manquait n’était pas un autre avantage, c’était une politique '
         'industrielle.',
         'Le textile de coton comme cas central')

C.schema('s5', 'Trois lectures du sous-développement', 'compare',
         compare(['Libérale', 'Structuraliste', 'Tiers-mondiste'],
                 [('Nature du sous-développement',
                   ['Un retard', 'Des blocages internes', 'Un blocage externe']),
                  ('Auteurs mobilisés',
                   ['Rostow : les étapes de la croissance',
                    'Lewis : le dualisme ; Nurkse : le cercle vicieux ; Gerschenkron : '
                    'pas de trajectoire unique',
                    'Prebisch : centre-périphérie ; Emmanuel : échange inégal ; Amin : '
                    'captation des surplus']),
                  ('Mécanisme central',
                   ['Le take-off comme sortie du retard',
                    'Dualisme, surplus de main-d’œuvre, étroitesse du marché intérieur',
                    'Détérioration des termes de l’échange et transfert de valeur']),
                  ('Rôle du commerce extérieur',
                   ['Moteur du rattrapage', 'Utile mais insuffisant seul',
                    'Vecteur de la domination']),
                  ('Rôle de l’État',
                   ['Limité : ouvrir et laisser faire',
                    'Nécessaire : rompre le cercle vicieux',
                    'Central : protéger, voire se déconnecter']),
                  ('Perspective',
                   ['Optimiste et linéaire', 'Possible, sous conditions internes',
                    'Pessimiste et radicale']),
                  ]),
         'La première ligne tient tout le tableau : retard, blocage interne, blocage '
         'externe. Chaque lecture implique sa politique, et c’est pourquoi le plan d’une '
         'dissertation sur le sous-développement se construit presque toujours sur ces '
         'trois colonnes.',
         'Version courte')

C.schema('s6', 'Quelle stratégie d’industrialisation ?', 'arbre',
         arbre('Un pays veut s’industrialiser : quelle stratégie, et à quelle '
               'condition ?',
               [('Développement autocentré',
                 'Produire d’abord pour le marché intérieur, en protégeant l’industrie '
                 'naissante. Inde de 1951 à 1979, Algérie des années 1960. Condition : un '
                 'marché intérieur assez large.'),
                ('Développement extraverti',
                 'S’insérer dans le commerce mondial pour bénéficier de débouchés larges. '
                 'Brésil des années 1950, Corée du Sud à partir de 1961, NPI asiatiques. '
                 'Condition : un accès aux marchés extérieurs.'),
                ('Industries industrialisantes',
                 'Développer en priorité les industries qui entraînent les autres : '
                 'sidérurgie, chimie, énergie. Condition : un investissement public massif '
                 'et durable.'),
                ('Substitution aux importations',
                 'Importer, puis produire soi-même derrière une protection. Condition '
                 'décisive : que la protection soit temporaire, sous peine de rente '
                 'installée.'),
                ('Promotion des exportations',
                 'Exporter ce qu’on a appris à produire, puis monter en gamme. Condition : '
                 'avoir atteint la taille critique et la compétitivité.')]),
         'Les deux dernières branches ne sont pas des alternatives mais des étapes '
         'successives : importer, produire, exporter. C’est la formulation du cours, et '
         'elle désamorce l’opposition classique entre protectionnisme et libre-échange.',
         'Importer d abord')

C.schema('s7', 'Le vol des oies : comment une industrie se déplace', 'flux',
         flux([('La montée en gamme du pays leader',
                [('Pays leader', 'produit un bien à faible valeur ajoutée', 'Marché '
                                                                            'mondial'),
                 ('Développement', 'fait monter les salaires', 'Pays leader'),
                 ('Pays leader', 'abandonne le bien devenu non compétitif', 'Pays '
                                                                            'suiveur'),
                 ('Pays leader', 'se spécialise plus haut dans la filière',
                  'Marché mondial')]),
               ('La reprise par le pays suiveur',
                [('Pays suiveur', 'reçoit l’industrie délocalisée', 'Pays suiveur'),
                 ('Pays suiveur', 'exporte vers le marché du leader', 'Pays leader'),
                 ('Pays suiveur', 'accumule capital et compétences', 'Pays suiveur'),
                 ('Pays suiveur', 'transmet à son tour aux latecomers', 'Latecomers')]),
               ('Les conditions externes que le modèle masque',
                [('Puissance coloniale', 'organise la zone d’influence', 'Pays leader'),
                 ('États-Unis', 'transferts technologiques', 'Pays leader'),
                 ('États-Unis', 'ouverture du marché américain', 'Pays leader'),
                 ('Conglomérats', 'concentrent capital et industrie', 'Pays leader')])]),
         'Les deux premiers parcours décrivent le mécanisme : chaque pays suit la même '
         'séquence avec un décalage, d’où l’image de la formation d’oies. Le troisième est '
         'la nuance du cours : sans la dimension impériale japonaise et l’appui américain, '
         'le modèle ne se serait pas déroulé ainsi.',
         'La remontee de filiere')

C.schema('s8', 'La séquence chinoise', 'frise',
         frise([('à partir de 1978', 'Réformes de Deng Xiaoping : économie socialiste de '
                                     'marché, réforme agricole, réforme des entreprises '
                                     'publiques.'),
                ('années 1980', 'Zones économiques spéciales et ouverture sélective : '
                                'investissements étrangers et transferts de technologie '
                                'sans ouvrir tout le territoire.'),
                ('2001', 'Adhésion à l’OMC : la Chine devient l’atelier du monde, les '
                         'exportations sont le moteur de la croissance.'),
                ('2009', 'Essoufflement du modèle exportateur : la crise réduit les '
                         'débouchés et les salaires chinois montent.'),
                ('2013', 'Lancement des nouvelles routes de la soie : intégration '
                         'commerciale et financière autour du renminbi.'),
                ('années 2010-2020', 'Recentrage sur la demande intérieure, plans '
                                     'quinquennaux, innovation verte et autosuffisance '
                                     'technologique.'),
                ('aujourd’hui', '19 % du PIB mondial en PPA et 31 % des émissions '
                                'mondiales ; renminbi à 8,3 % des paiements '
                                'internationaux.'),
                ]),
         'La frise montre une séquence conforme au schéma général — importer, produire, '
         'exporter, monter en gamme — mais menée sous contrôle politique et à l’échelle '
         'd’un continent. Les deux derniers repères donnent les limites : industrielle '
         'oui, monétaire pas encore, et un coût environnemental disproportionné.',
         'La strategie chinoise de developpement')

C.schema('s9', 'L’identité de Kaya : quatre leviers, aucun suffisant', 'chaine',
         chaine([
             ('Population : combien sommes-nous ?',
              'Premier facteur : les émissions totales dépendent du nombre '
              'd’habitants.'),
             ('PIB par habitant : quel niveau de vie ?',
              'Deuxième facteur : il commande le volume de production et de '
              'consommation.'),
             ('Intensité énergétique : combien d’énergie par unité de PIB ?',
              'Troisième facteur : c’est le levier de l’efficacité énergétique.'),
             ('Contenu carbone : combien de CO₂ par unité d’énergie ?',
              'Quatrième facteur : c’est le levier de la décarbonation du mix.'),
             ('Le produit des quatre donne les émissions totales',
              'C’est une identité : elle est vraie par construction, et donc '
              'incontestable.'),
             ('Les gains techniques ne suffisent pas si les deux premiers augmentent',
              'Améliorer les facteurs 3 et 4 peut être annulé par la croissance des '
              'facteurs 1 et 2.'),
         ]),
         'Le maillon 5 est la force de l’outil : une identité ne se discute pas. Le '
         'maillon 6 est son usage critique — il interdit de conclure à un découplage à '
         'partir d’un seul facteur, et il situe exactement le débat entre croissance verte '
         'et sobriété.',
         'Identite de Kaya')

C.schema('s10', 'Agir sur le climat : trois instruments, trois échelles', 'compare',
         compare(['Le marché', 'La règle', 'La gestion collective'],
                 [('Outils',
                   ['Taxe carbone, prix du carbone, marché de quotas, incitations',
                    'Normes, interdictions, standards de production, obligations '
                    'juridiques',
                    'Arrangements institutionnels construits par les usagers']),
                  ('Logique',
                   ['Rendre le coût visible dans le prix',
                    'Contraindre directement les comportements',
                    'Organiser la coopération entre usagers']),
                  ('Avantage',
                   ['La réduction se fait là où elle coûte le moins',
                    'L’objectif est atteint par construction',
                    'Règles acceptées, donc respectées sans coût de contrôle externe']),
                  ('Limite',
                   ['Prix souvent trop bas : environ 80 € la tonne, jugé insuffisant',
                    'Peu incitative, sensible au lobbying, contournable',
                    'Fonctionne surtout à petite échelle et sur une ressource '
                    'identifiable']),
                  ('Échelle pertinente',
                   ['Nationale et régionale, par marchés organisés',
                    'Nationale et internationale, par le droit',
                    'Locale, voire mondiale pour un commun partagé — traité de la haute '
                    'mer de 2023']),
                  ('Référence du cours',
                   ['Pigou et le signal-prix', 'Coase par les quotas échangeables',
                    'Hardin et la réponse d’Ostrom']),
                  ]),
         'La dernière ligne relie ce chapitre au chapitre 5 : ce sont les mêmes trois '
         'réponses aux défaillances, appliquées au climat. L’avant-dernière dit pourquoi '
         'aucune ne suffit : le climat est un commun mondial, et aucune communauté locale '
         'ne peut en avoir la charge.',
         'Une gouvernance multi echelles')
