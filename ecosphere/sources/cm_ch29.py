# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 9 (clé 29)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('29',
          'L’intégration européenne',
          'Le chapitre suit une même tension : l’Europe a intégré ses marchés et sa '
          'monnaie bien plus loin que ses budgets, ses systèmes sociaux et ses '
          'décisions politiques. On part du projet et de ses étapes, on regarde ce '
          'que l’Union finance et régule, on suit la construction monétaire jusqu’aux '
          'crises qu’elle a révélées, puis on examine le décrochage que cette '
          'asymétrie contribue à entretenir.',
          'L’intégration européenne')

# ====================================================== 1. le projet européen
C.zone('La construction européenne répond initialement à un objectif politique')
C.branche(
    'Un projet politique devenu intégration économique',
    partie(
        'La construction européenne naît d’un problème géopolitique et y répond par '
        'des moyens économiques. Mettre en commun le charbon et l’acier, c’est placer '
        'sous une autorité unique les ressources de l’armement : l’économie est le '
        'moyen, la paix est la fin. Les étapes suivantes obéissent à une logique '
        'd’engrenage que Balassa a formalisée, mais qui n’a jamais été automatique.',
        ['On commence par les origines, parce qu’elles expliquent pourquoi '
         'l’intégration a toujours avancé par des domaines techniques avant les '
         'domaines politiques.',
         'Les cinq étapes de Balassa viennent ensuite : elles donnent l’échelle sur '
         'laquelle situer l’Union et mesurer son inachèvement.',
         'Le rythme du processus clôt la partie, car la tension entre élargissement et '
         'approfondissement est le fil que reprendront toutes les parties suivantes.']),
    'La construction européenne répond initialement à un objectif politique',
    schemas=['s1'],
    sous=(
        C.sous('La paix comme objectif premier',
               auteur('Pour Robert Schuman, dans la déclaration du 9 mai 1950, placer '
                      'la production franco-allemande de charbon et d’acier sous une '
                      'autorité commune doit rendre la guerre « non seulement '
                      'impensable, mais matériellement impossible ».',
                      'Le raisonnement est indirect et c’est ce qui en fait la force : '
                      'on ne demande pas aux États de renoncer à la guerre, on leur '
                      'retire la maîtrise exclusive des ressources qui la rendent '
                      'possible. Le charbon et l’acier sont les intrants de '
                      'l’industrie lourde et de l’armement ; mis en commun, ils créent '
                      'une interdépendance que nul ne peut dénouer seul. La CECA de '
                      '1951 fait ainsi de la coopération économique l’instrument d’un '
                      'projet politique, et le prix Nobel de la paix décerné à l’Union '
                      'en 2012 rappelle que ce premier acquis est le plus oublié.',
                      'La construction européenne est d’abord une réponse économique à '
                      'un problème géopolitique : c’est l’entrée en matière de toute '
                      'dissertation sur l’intégration.'),
               'solidarite de fait'),
        C.sous('Les cinq étapes de Balassa',
               notion('Béla Balassa distingue en 1961 cinq degrés d’intégration '
                      'économique : zone de libre-échange, union douanière, marché '
                      'commun, union économique, intégration économique totale. Chaque '
                      'degré ajoute un élément au précédent — tarif extérieur commun, '
                      'puis libre circulation des facteurs, puis harmonisation des '
                      'politiques, puis autorité supranationale.',
                      dist=('Élargissement et approfondissement',
                            'L’élargissement étend l’Union à de nouveaux membres, '
                            'l’approfondissement renforce l’intégration entre les '
                            'membres existants. Les étapes de Balassa mesurent le '
                            'second, pas le premier : une Union plus vaste n’est pas '
                            'une Union plus intégrée.'),
                      ex='L’Union a achevé son union douanière en 1968, relancé son '
                         'marché commun avec l’Acte unique de 1986 et franchi le '
                         'quatrième degré avec l’euro en 1999 ; elle n’a pas atteint '
                         'le cinquième, faute d’intégration budgétaire et politique.'),
               'Balassa distingue',
               schemas=['s1']),
        C.sous('Un processus lent et non linéaire',
               auteur('Pour François Perroux, en 1974, « gagnant en extension, '
                      'l’Europe perd en intensité » : chaque élargissement rend '
                      'l’approfondissement plus difficile.',
                      'Le mécanisme tient à trois effets cumulés. Chaque adhésion '
                      'accroît l’hétérogénéité des niveaux de développement, des '
                      'structures productives et des modèles sociaux, ce qui rend plus '
                      'difficile une règle commune. Elle multiplie ensuite les '
                      'intérêts à concilier dans les domaines restés unanimes. Elle '
                      'augmente enfin les besoins de convergence financés par des fonds '
                      'structurels dont l’enveloppe reste plafonnée. La candidature '
                      'ukrainienne, dont le coût est estimé à 600 milliards d’euros, '
                      'pose la question dans des termes nouveaux : pour la première '
                      'fois, l’approfondissement budgétaire devient la condition de '
                      'l’élargissement, et non sa conséquence.',
                      'La formule de Perroux sert à discuter tout sujet sur les futurs '
                      'élargissements, à condition de rappeler que la politique de '
                      'cohésion a aussi produit de la convergence réelle.'),
               'Gagnant en extension'),
        C.sous('Le Brexit, révélateur de fragilité',
               fait('Le référendum de 2016 aboutit à une sortie effective en 2020, '
                    'après environ quatre ans de négociations. Thomas Piketty analyse '
                    'la sociologie du vote : environ 70 % des électeurs les plus '
                    'diplômés votent pour le maintien, contre environ 25 % des moins '
                    'diplômés.',
                    'Le clivage ne recoupe pas les partis mais le diplôme et la '
                    'position dans la division du travail : le Brexit se lit comme une '
                    'réaction des perdants de l’ouverture, ce que Dani Rodrik analyse '
                    'par son triangle d’incompatibilité politique entre '
                    'hyperglobalisation, souveraineté nationale et démocratie. Bloom '
                    'et ses coauteurs chiffrent en 2025 la perte entre 6 et 8 % du PIB '
                    'britannique. Le cas rappelle enfin une distinction décisive : '
                    'quitter l’Union européenne n’est pas quitter la zone euro, '
                    'puisque le Royaume-Uni conservait sa monnaie.'),
               'Piketty'),
        C.sous('Un système politique hybride',
               notion('L’Union associe une logique supranationale — Commission, '
                      'Parlement européen de 720 députés élus au suffrage direct, BCE — '
                      'et une logique intergouvernementale, portée par le Conseil '
                      'européen et le Conseil de l’Union, où les États défendent leurs '
                      'intérêts. La majorité qualifiée requiert 55 % des États '
                      'représentant 65 % de la population.',
                      dist=('Subsidiarité et méthode ouverte de coordination',
                            'La subsidiarité répartit les compétences : l’Union '
                            'n’intervient, hors compétences exclusives, que là où son '
                            'action est plus efficace. La méthode ouverte de '
                            'coordination agit dans les domaines restés nationaux par '
                            'objectifs, indicateurs et comparaison, sans contrainte '
                            'juridique.'),
                      ex='Richard Musgrave distingue en 1959 allocation, redistribution '
                         'et stabilisation : l’Union exerce largement la première, '
                         'partiellement la troisième, et laisse la seconde aux États.'),
               '720'),
    ))

# ====================================================== 2. budget et politiques
C.zone('H. Un budget européen limité, essentiellement consacré aux politiques')
C.branche(
    'Un budget contraint et des politiques structurelles',
    partie(
        'Le budget européen est le point où l’asymétrie de l’intégration devient '
        'mesurable : plafonné autour de 1 % du revenu national brut et soumis à '
        'l’équilibre obligatoire, il ne peut pas stabiliser l’activité. Ce qu’il '
        'finance est donc structurel — l’agriculture, la cohésion — et ce qu’il ne '
        'finance pas définit la frontière de l’action européenne.',
        ['On part du volume et des règles du budget, car ils expliquent à eux seuls '
         'pourquoi l’Union ne peut pas répondre à un choc asymétrique.',
         'Les deux grandes politiques historiques viennent ensuite : elles absorbent '
         'plus de 60 % des crédits et montrent ce que l’Europe sait faire.',
         'L’étude de cas polonaise sert de preuve, et les nouvelles priorités montrent '
         'ce que l’Union voudrait financer sans en avoir les moyens.']),
    'H. Un budget européen limité, essentiellement consacré aux politiques',
    schemas=['s2'],
    sous=(
        C.sous('Un budget plafonné et sans déficit',
               notion('Le budget européen représente un ordre de grandeur de 1 à 1,2 % '
                      'du revenu national brut de l’Union, est programmé par un cadre '
                      'financier pluriannuel — 1 074,3 milliards d’euros pour '
                      '2021-2027 — et doit être voté à l’équilibre.',
                      dist=('Budget européen et budget fédéral',
                            'Un budget fédéral peut emprunter et organise des '
                            'transferts automatiques entre territoires. Le budget '
                            'européen ne le peut pas : même augmenté de '
                            'NextGenerationEU, il atteint environ 1,6 % du PIB par an, '
                            'contre un ordre de grandeur de 25 % pour le budget '
                            'fédéral américain.'),
                      ex='Les recettes dépendent des États : environ 70 % proviennent '
                         'de la ressource assise sur le revenu national brut, 13 % de '
                         'la TVA, 11 % des droits de douane et prélèvements agricoles, '
                         'le reste d’une contribution sur les plastiques non recyclés.'),
               'NextGenerationEU'),
        C.sous('Contributeurs nets et logique de juste retour',
               notion('Un contributeur net verse au budget européen davantage qu’il ne '
                      'reçoit de financements européens ; un bénéficiaire net est dans '
                      'la situation inverse. Le solde net sert de référence dans toutes '
                      'les négociations budgétaires européennes.',
                      dist=('Solde net et gains de l’appartenance',
                            'Le solde net ne mesure pas ce que l’Union rapporte : un '
                            'contributeur net peut tirer du marché unique des débouchés, '
                            'des économies d’échelle et la suppression du risque de '
                            'change, sans que rien de cela n’apparaisse au budget.'),
                      ex='Margaret Thatcher obtient en 1984 le rabais britannique en '
                         'réclamant « I want my money back » : la logique de juste '
                         'retour pèse depuis sur chaque cadre financier pluriannuel, et '
                         'explique en partie pourquoi l’enveloppe reste plafonnée.'),
               'Contributeur net'),
        C.sous('PAC et politique de cohésion',
               notion('La PAC, première politique commune depuis 1962, repose sur '
                      'l’unicité du marché, la préférence communautaire et la '
                      'solidarité financière ; elle représente environ 30,9 % du '
                      'budget. La politique de cohésion, environ 30,4 %, réduit les '
                      'écarts régionaux par le FEDER créé en 1975 et les financements '
                      'de la BEI créée en 1958.',
                      dist=('Les deux piliers de la PAC',
                            'Depuis 1999, le premier pilier soutient les revenus '
                            'agricoles, le second finance le développement rural. La '
                            'réforme de 1992 avait déjà fait passer le soutien des '
                            'prix garantis aux aides directes.'),
                      ex='L’éligibilité à la cohésion vise les régions dont le PIB par '
                         'habitant est inférieur à 75 % de la moyenne européenne.'),
               'I. La politique agricole commune'),
        C.sous('Étude de cas — la Pologne',
               fait('Adhérente en 2004, la Pologne a conservé le zloty, dirige environ '
                    '80 % de ses exportations vers l’Union et reçoit l’équivalent '
                    'd’environ 2 % de son PIB en aides européennes.',
                    'Le résultat illustre ce qu’une politique de convergence peut '
                    'produire : son PIB par habitant passe d’environ 52 % à près de '
                    '80 % de la moyenne européenne, et un dépassement de la France est '
                    'envisagé à l’horizon 2034. Deux enseignements s’en dégagent. Le '
                    'rattrapage a été réalisé sans l’euro, ce qui interdit d’attribuer '
                    'toute convergence à la monnaie unique. Et il reste fragile : fuite '
                    'des cerveaux et dépenses de R&D limitées à environ 1,5 % du PIB '
                    'pèsent sur la poursuite de la montée en gamme.'),
               'zloty'),
        C.sous('Les nouvelles priorités',
               notion('Les nouvelles priorités — climat, numérique, défense, soutien à '
                      'l’Ukraine — représentent environ 31,9 % du budget. Le mécanisme '
                      'd’ajustement carbone aux frontières applique aux importations un '
                      'prix du carbone comparable à celui supporté par les producteurs '
                      'européens, et les PIIEC permettent à plusieurs États de soutenir '
                      'conjointement des projets stratégiques.',
                      dist=('Fuite de carbone et découplage absolu',
                            'La fuite de carbone déplace les émissions vers des '
                            'territoires moins contraints, sans gain climatique '
                            'global. Le découplage absolu désigne au contraire une '
                            'production qui augmente tandis que les émissions '
                            'reculent en valeur absolue.'),
                      ex='La défense doit passer de 2 % à 3,5 % du PIB à l’horizon '
                         '2035, et la facilité pour l’Ukraine représente 50 milliards '
                         'd’euros, à côté de 300 milliards de dollars d’avoirs russes '
                         'immobilisés.'),
               'L. Les nouvelles priorités européennes'),
    ))

# ====================================================== 3. concurrence et social
C.zone('M. L’importance de la politique de la concurrence en Europe')
C.branche(
    'Concurrence et Europe sociale : deux intégrations inégales',
    partie(
        'La politique de la concurrence est la compétence européenne la plus aboutie, '
        'l’Europe sociale la moins avancée. L’écart entre les deux n’est pas un hasard '
        'de calendrier : réguler un marché suppose une règle commune, redistribuer '
        'suppose un consentement commun à l’impôt. La comparaison des deux domaines '
        'montre où s’arrête l’intégration et pourquoi.',
        ['On commence par les fondements théoriques, parce qu’ils donnent le critère '
         'au nom duquel l’Union intervient : le surplus du consommateur et la '
         'contestabilité des marchés.',
         'Les instruments viennent ensuite, car c’est leur efficacité réelle qui '
         'nourrit le débat sur les champions européens.',
         'L’Europe sociale clôt la partie par contraste : mêmes ambitions affichées, '
         'instruments incomparablement plus faibles.']),
    'M. L’importance de la politique de la concurrence en Europe',
    schemas=['s3'],
    sous=(
        C.sous('Concurrence et innovation : la relation en U inversé',
               auteur('Pour Philippe Aghion et ses coauteurs, en 2005, l’innovation est '
                      'maximale pour un degré intermédiaire de concurrence, et faible '
                      'aux deux extrêmes.',
                      'Le raisonnement combine deux effets contraires. Une concurrence '
                      'très faible prive l’entreprise en place de toute incitation : '
                      'sa rente est acquise, innover coûte sans rapporter. Une '
                      'concurrence très forte la prive au contraire des profits qui '
                      'financeraient la recherche, puisque toute avance est aussitôt '
                      'érodée. Entre les deux, l’entreprise a à la fois la raison et '
                      'les moyens d’innover. Le chapitre en donne une vérification '
                      'européenne inattendue : l’OFCE montre que les entreprises '
                      'européennes ont davantage comprimé leurs marges que les '
                      'américaines, ce qui a réduit leurs capacités d’autofinancement.',
                      'La courbe en U inversé permet de nuancer sans contredire '
                      'Philippon : l’Europe est plus concurrentielle, et c’est un '
                      'avantage, mais pas sans limite.'),
               'U inverse'),
        C.sous('Les instruments de l’Union',
               notion('L’Union dispose de quatre instruments : la sanction des ententes, '
                      'la poursuite des abus de position dominante au titre de '
                      'l’article 102 du TFUE, l’encadrement des aides d’État au titre '
                      'de l’article 107, et le contrôle des concentrations.',
                      dist=('Position dominante et abus de position dominante',
                            'Occuper une position dominante n’est pas interdit : c’est '
                            'son exploitation abusive qui l’est. La distinction est le '
                            'piège le plus fréquent des copies.'),
                      ex='Le programme de clémence, introduit en 1978 aux États-Unis et '
                         'en 1996 dans l’Union, réduit la sanction de l’entreprise qui '
                         'dénonce une entente : il introduit une incitation '
                         'individuelle à trahir, ce que George Stigler expliquait dès '
                         '1964 en montrant qu’une entente tient par la surveillance '
                         'mutuelle.'),
               'clemence'),
        C.sous('Plateformes numériques et Digital Markets Act',
               meca('Un marché numérique à forts effets de réseau se concentre '
                    'spontanément, au point que la libre entrée formelle ne suffit plus '
                    'à le discipliner.',
                    [('L’utilité du service croît avec le nombre d’utilisateurs',
                      'Chaque nouvel utilisateur accroît la valeur du service pour tous '
                      'les autres : l’avantage du premier entrant se renforce de '
                      'lui-même.'),
                     ('Un acteur devient un point de passage obligé',
                      'Il fixe alors les conditions d’accès au marché pour les '
                      'entreprises qui veulent atteindre les clients : c’est le '
                      'contrôleur d’accès visé par le DMA.'),
                     ('Les concurrents potentiels sont rachetés avant d’être visibles',
                      'Ces acquisitions prédatrices échappent au contrôle des '
                      'concentrations, qui repose sur des seuils de chiffre d’affaires '
                      'que la cible n’atteint pas encore.'),
                     ('Le contrôle a posteriori arrive trop tard',
                      'Le temps de l’instruction, la position est consolidée et '
                      'l’amende ne rétablit pas la contestabilité du marché.')],
                    'D’où le Digital Markets Act, adopté en 2022 et applicable à partir '
                    'de 2024 : il impose des obligations ex ante aux contrôleurs '
                    'd’accès, au lieu de sanctionner après coup.',
                    hyp=['Si l’entrée et la sortie étaient sans coût irrécupérable, la '
                         'seule menace d’entrée suffirait à discipliner l’acteur en '
                         'place : c’est la théorie des marchés contestables de Baumol, '
                         'Panzar et Willig (1982), que les effets de réseau mettent en '
                         'défaut.',
                         'Si la domination n’était pas durable, l’intervention serait '
                         'moins nécessaire : Nelson et Winter (1982) rappellent que '
                         'Kodak et Nokia ont été évincés par des innovations qu’ils '
                         'n’avaient pas anticipées.']),
               'DMA'),
        C.sous('L’Europe sociale, « jambe boiteuse » de la construction',
               auteur('Pour B. Magliulo, en 1991, l’Europe sociale constitue la « jambe '
                      'boiteuse » de la construction européenne : l’intégration '
                      'économique et monétaire a progressé bien plus vite que '
                      'l’intégration sociale.',
                      'Le diagnostic tient à la nature des compétences. Le marché '
                      'unique et l’euro relèvent de règles communes que la Commission '
                      'et la BCE appliquent directement. Les systèmes fiscaux et '
                      'sociaux restent nationaux et ne font l’objet que d’une '
                      'coordination souple, par la méthode ouverte de coordination : '
                      'Charte de 1989, stratégie de Lisbonne, Europe 2020, socle des '
                      'droits sociaux pour 2021-2030 fixent des objectifs sans '
                      'contrainte juridique. La directive sur les salaires minimaux '
                      'adéquats de 2022 constitue l’une des rares interventions plus '
                      'contraignantes.',
                      'L’asymétrie n’est pas seulement sociale : elle limite la '
                      'mobilité du travail, donc la capacité de la zone euro à absorber '
                      'les chocs asymétriques au sens de Mundell.'),
               'jambe boiteuse'),
        C.sous('Les régimes d’État-providence d’Esping-Andersen',
               notion('Gøsta Esping-Andersen classe en 1990 les États-providence selon '
                      'leur degré de démarchandisation, leurs effets sur la '
                      'stratification sociale et la générosité des prestations : '
                      'régimes libéral, conservateur-corporatiste et social-démocrate, '
                      'auxquels il ajoute en 1999 un régime familialiste '
                      'méditerranéen.',
                      dist=('Démarchandisation et générosité',
                            'La démarchandisation mesure la capacité à maintenir son '
                            'niveau de vie hors du marché du travail ; la générosité ne '
                            'dit que le niveau des prestations. Deux pays également '
                            'généreux peuvent démarchandiser très différemment selon '
                            'qu’ils conditionnent l’aide à l’emploi antérieur.'),
                      ex='A. Cartapanis, A. Koulinsky et N. Richez-Battesti (2006) '
                         'montrent que les pays d’Europe centrale et orientale ne '
                         'convergent pas tous vers le modèle continental : les pays '
                         'baltes se rapprochent du modèle libéral, ce qui accentue '
                         'l’hétérogénéité.'),
               'Esping-Andersen'),
    ))

# ====================================================== 4. intégration monétaire
C.zone('II. L’INTÉGRATION MONÉTAIRE DE LA ZONE EURO')
C.branche(
    'De la contrainte de change à la monnaie unique',
    partie(
        'L’union monétaire n’est pas un projet de départ, c’est l’issue d’une '
        'contrainte. Une fois les capitaux libérés, le triangle de Mundell interdit de '
        'tenir des changes fixes avec des politiques monétaires nationales autonomes : '
        'il fallait renoncer à l’un des trois. Le chapitre suit cette logique du '
        'serpent de 1972 jusqu’à l’euro, puis mesure ce que la monnaie unique apporte '
        'et ce qu’elle retire.',
        ['On part des échecs des changes fixes européens, car ce sont eux qui rendent '
         'la monnaie unique nécessaire plutôt que souhaitable.',
         'La BCE et le policy mix viennent ensuite : ils fixent les règles du jeu dans '
         'lesquelles les crises ultérieures se dérouleront.',
         'Les avantages et les critères d’optimalité closent la partie, parce qu’ils '
         'fournissent la grille d’évaluation de tout ce qui suit.']),
    'II. L’INTÉGRATION MONÉTAIRE DE LA ZONE EURO',
    schemas=['s4', 's5'],
    sous=(
        C.sous('Du serpent monétaire au rapport Delors',
               fait('Le serpent monétaire européen de 1972 est remplacé en 1979 par le '
                    'Système monétaire européen, organisé autour de l’ECU et de marges '
                    'de fluctuation de ±2,25 %, élargies à ±15 % après les crises de '
                    '1992-1993. Le rapport Delors de 1989 organise ensuite l’UEM en '
                    'trois étapes.',
                    'La séquence illustre une impasse et sa sortie. Les crises de '
                    '1992-1993 relèvent des crises de deuxième génération d’Obstfeld : '
                    'les taux allemands sont élevés après la réunification, et les '
                    'marchés anticipent que certains gouvernements préféreront '
                    'abandonner la parité plutôt qu’en supporter le coût en activité — '
                    'l’anticipation provoque les ventes qui la vérifient. Le rapport '
                    'Delors tire la conséquence : libération complète des capitaux, '
                    'convergence des politiques et Institut monétaire européen, puis '
                    'fixation irrévocable des parités et monnaie unique. Supprimer la '
                    'parité plutôt que la défendre, c’est la seule issue compatible '
                    'avec le marché unique.'),
               'Delors',
               schemas=['s4']),
        C.sous('La BCE et son mandat hiérarchique',
               notion('La BCE conduit la politique monétaire de la zone euro au centre '
                      'du Système européen de banques centrales et de l’Eurosystème. '
                      'Son mandat est hiérarchique : la stabilité des prix prime, le '
                      'soutien aux politiques économiques générales ne vient qu’ensuite.',
                      dist=('Mandat hiérarchique et double mandat',
                            'La Réserve fédérale place au même niveau la stabilité des '
                            'prix et le plein emploi. La BCE ne le peut pas : un '
                            'arbitrage entre inflation et activité lui est '
                            'juridiquement interdit tant que l’objectif de prix n’est '
                            'pas atteint.'),
                      ex='Le 26 juillet 2012, Mario Draghi annonce qu’il fera « tout ce '
                         'qu’il faudra », dans le cadre de son mandat, pour préserver '
                         'l’euro : l’annonce fait refluer les spreads sans achat '
                         'massif préalable.'),
               'whatever'),
        C.sous('Un policy mix structurellement asymétrique',
               meca('La zone euro associe une politique monétaire unique à des '
                    'politiques budgétaires restées nationales : la réponse à un choc '
                    'dépend donc de sa nature.',
                    [('Un choc symétrique frappe toutes les économies de la même façon',
                      'La politique monétaire commune y répond efficacement, puisque le '
                      'remède convient à tous les membres.'),
                     ('Un choc asymétrique frappe différemment selon les structures',
                      'La BCE ne peut pas fixer un taux par pays : la politique '
                      'monétaire devient inadaptée à une partie de la zone.'),
                     ('Les États ne disposent plus que de leur budget',
                      'Privés du change et de la monnaie, ils reportent l’ajustement '
                      'sur la dépense publique, instrument que le modèle de '
                      'Mundell-Fleming rend précisément efficace en changes fixes.'),
                     ('Leurs décisions produisent des externalités budgétaires',
                      'La relance d’un État soutient ses partenaires par les '
                      'importations, ses difficultés les contaminent par la défiance : '
                      'la discipline devient un enjeu collectif.')],
                    'D’où la nécessité d’encadrer les budgets nationaux : non pour '
                    'punir l’indiscipline, mais parce qu’aucun État ne supporte seul '
                    'les conséquences de ses choix dans une union monétaire.',
                    hyp=['Si un budget fédéral existait, les transferts amortiraient le '
                         'choc asymétrique à la place des budgets nationaux : c’est '
                         'précisément ce qui manque, avec environ 1,6 % du PIB contre '
                         '25 % aux États-Unis.',
                         'Si les économies étaient diversifiées et la main-d’œuvre '
                         'mobile, les chocs seraient moins asymétriques et le problème '
                         'se poserait moins : les critères de Mundell et de Kenen sont '
                         'mal remplis.']),
               'D. La particularité du policy mix'),
        C.sous('Ce que la monnaie unique apporte',
               auteur('Pour Michael Emerson et ses coauteurs, en 1990, les gains de la '
                      'monnaie unique sont microéconomiques autant que '
                      'macroéconomiques.',
                      'Au niveau micro, la suppression des coûts de conversion et du '
                      'risque de change intra-zone abaisse directement le coût des '
                      'échanges, et la comparabilité des prix accroît la concurrence, '
                      'donc approfondit le marché unique. Au niveau macro, la '
                      'crédibilité de la politique monétaire abaisse les taux pour les '
                      'pays à monnaie historiquement faible, met fin aux crises de '
                      'change intra-européennes et crée une monnaie internationale. '
                      'Ces gains sont d’autant plus importants que les économies sont '
                      'ouvertes et commercent entre elles : c’est le critère de '
                      'McKinnon, le seul que la zone euro satisfait pleinement.',
                      'Exposer les promesses d’Emerson avant d’en discuter les coûts '
                      'évite la copie à charge, et permet de distinguer ce que l’euro a '
                      'causé de ce qu’il a seulement révélé.'),
               'Emerson'),
        C.sous('Les trois critères d’une zone monétaire optimale',
               notion('Une zone monétaire est optimale lorsque les avantages de la '
                      'monnaie commune compensent la perte des politiques monétaires et '
                      'de change nationales. Mundell (1961) retient la mobilité des '
                      'facteurs, McKinnon (1963) le degré d’ouverture, Kenen (1969) la '
                      'diversification des structures productives.',
                      dist=('Endogénéité et agglomération',
                            'Frankel et Rose (1998) soutiennent que l’union monétaire '
                            'intensifie les échanges, synchronise les cycles et rend la '
                            'zone optimale après coup. Krugman (1993) répond que '
                            'l’intégration concentre les activités, accentue les '
                            'spécialisations et rend les chocs plus asymétriques.'),
                      ex='Dans la zone euro, l’Irlande dépend du numérique et de la '
                         'pharmacie, la Grèce du tourisme et du transport maritime, '
                         'l’Allemagne de l’automobile : le critère de Kenen est mal '
                         'rempli, et un choc sectoriel y devient macroéconomique.'),
               'Kenen',
               schemas=['s5']),
    ))

# ====================================================== 5. crises de la zone euro
C.zone('G. La première décennie de l’euro')
C.branche(
    'La crise des dettes souveraines et le policy mix',
    partie(
        'La crise de 2008 est un choc symétrique qui devient une crise propre à la '
        'zone euro. L’enchaînement est le cœur du chapitre : une crise de '
        'l’endettement privé devient bancaire, puis publique, puis souveraine, parce '
        'que l’union monétaire ne disposait ni d’union bancaire ni de capacité '
        'budgétaire commune. Les politiques menées ensuite ont aggravé la récession '
        'avant qu’une annonce ne l’arrête.',
        ['On suit d’abord la décennie qui précède, car les déséquilibres de 1999-2007 '
         'expliquent pourquoi un même choc a produit des effets si différents.',
         'L’enchaînement de la crise vient ensuite : c’est le mécanisme à savoir '
         'dérouler sans sauter d’étape.',
         'Le policy mix clôt la partie, parce que c’est lui qui transforme une crise '
         'financière en dépression, et lui aussi qui l’arrête.']),
    'H. La crise des dettes souveraines des pays de la zone euro',
    schemas=['s6'],
    sous=(
        C.sous('Une première décennie déséquilibrée',
               meca('Entre 1999 et 2007, le rattrapage des économies périphériques se '
                    'finance par des entrées de capitaux que la monnaie unique rend '
                    'abondantes et bon marché.',
                    [('Le rattrapage exige un investissement supérieur à l’épargne',
                      'CC = S − I : l’écart se traduit par un déficit courant, donc par '
                      'un besoin de financement extérieur, ce qui n’a rien '
                      'd’anormal en soi.'),
                     ('Le taux d’intérêt réel est plus bas là où l’inflation est forte',
                      'Avec un taux nominal commun, un pays dont l’inflation est de 4 % '
                      'emprunte à taux réel nul quand un autre paie 3 % : la politique '
                      'monétaire amplifie les divergences au lieu de les réduire.'),
                     ('Le crédit alimente une bulle immobilière',
                      'La hausse des prix enrichit en apparence les propriétaires et '
                      'améliore la valeur des garanties, ce qui autorise de nouveaux '
                      'crédits : l’accélérateur financier s’entretient.'),
                     ('Les salaires progressent plus vite que la productivité',
                      'Le coût salarial unitaire augmente, la compétitivité-prix se '
                      'dégrade et les exportations sont pénalisées pendant que les '
                      'importations progressent.')],
                    'Les coûts salariaux unitaires du Sud dépassent de quelque 15 '
                    'points la moyenne de la zone pendant que ceux du Nord reculent '
                    'd’environ 12 : les niveaux de vie convergent, les structures '
                    'productives divergent.',
                    hyp=['Si les capitaux avaient financé des investissements '
                         'productifs plutôt que la construction, le déficit courant se '
                         'serait résorbé par la hausse des exportations.',
                         'Si l’Allemagne n’avait pas modéré ses salaires après les '
                         'réformes Hartz de 2003-2005, l’écart de compétitivité se '
                         'serait moins creusé et les excédents du Nord auraient été '
                         'moindres.']),
               'G. La première décennie de l’euro'),
        C.sous('De la crise privée à la crise souveraine',
               meca('La crise des subprimes commence comme une crise de l’endettement '
                    'privé et se transforme en crise des finances publiques.',
                    [('Le retournement immobilier provoque des pertes bancaires',
                      'La hausse des taux déclenche les défauts, les saisies augmentent '
                      'l’offre de logements, les prix baissent et la valeur des '
                      'garanties avec eux.'),
                     ('La titrisation diffuse les pertes sans qu’on sache qui les porte',
                      'L’incertitude installe la méfiance entre institutions '
                      'financières et assèche le financement interbancaire.'),
                     ('L’État recapitalise les banques jugées too big to fail',
                      'Faute d’union bancaire, il supporte seul le coût du sauvetage : '
                      'les pertes privées deviennent publiques.'),
                     ('L’effet de ciseaux dégrade le solde public',
                      'Les dépenses d’indemnisation augmentent pendant que les recettes '
                      'fiscales reculent, et la contraction du PIB alourdit le ratio '
                      'de dette par son dénominateur.')],
                    'Le ratio de dette publique augmente doublement : une dette de 80 '
                    'pour un PIB de 90 donne 88,9 %, là où 60 pour 100 donnait 60 %. '
                    'L’Espagne affichait pourtant 36 % de dette publique en 2007, '
                    'contre 60 % en 2000.',
                    hyp=['Si la surveillance européenne avait porté sur l’endettement '
                         'privé et le solde courant, le cas espagnol aurait été '
                         'détecté : c’est l’objet de la PDM à partir de 2011.',
                         'Si une union bancaire avait existé, la résolution aurait été '
                         'organisée collectivement et le cercle vicieux banques-États '
                         'ne se serait pas refermé.']),
               'subprime',
               schemas=['s6']),
        C.sous('Spreads, boule de neige et anticipations',
               meca('La défiance des investisseurs peut rendre insoutenable une dette '
                    'qui aurait été finançable à des taux plus bas.',
                    [('Les capitaux s’arrêtent brutalement : c’est le sudden stop',
                      'Les pays déficitaires doivent se financer au moment précis où '
                      'les investisseurs deviennent averses au risque.'),
                     ('Les spreads souverains divergent',
                      'La disparition du risque de change intra-zone avait fait '
                      'converger les taux, mais la monnaie commune ne supprime pas le '
                      'risque de défaut.'),
                     ('La charge d’intérêt alimente la dette',
                      'Lorsque le taux d’intérêt nominal dépasse la croissance '
                      'nominale, l’effet boule de neige pousse le ratio à la hausse : '
                      'variation ≈ (i − g) × d − solde primaire.'),
                     ('La défiance se vérifie elle-même',
                      'Des taux plus élevés rendent la dette moins soutenable, ce qui '
                      'justifie après coup la défiance initiale.')],
                    'Le ratio grec passe d’environ 126 % du PIB en 2009 à plus de 180 % '
                    'en 2019, et le PIB recule d’environ 25 % entre 2008 et 2013, avec '
                    'un chômage à 27,6 % en 2014.',
                    hyp=['Si une banque centrale garantissait le financement de l’État, '
                         'le mécanisme ne s’enclencherait pas : c’est l’effet de '
                         'l’annonce de Draghi du 26 juillet 2012, après laquelle la '
                         'Grèce empruntera même à taux négatif sur certaines échéances '
                         'courtes fin 2019.',
                         'Si la dette était détenue par des résidents dans la monnaie '
                         'nationale, la vulnérabilité serait moindre : c’est la '
                         'différence avec un État qui emprunte dans une monnaie qu’il '
                         'ne contrôle pas.']),
               'boule de neige'),
        C.sous('Un policy mix procyclique',
               auteur('Pour Michel Aglietta, en 2014, « ce n’est pas que rien n’a été '
                      'fait, mais toujours trop peu, trop tard ».',
                      'Le reproche porte sur le calendrier plus que sur les '
                      'instruments. La BCE baisse ses taux plus tardivement que la Fed, '
                      'les relève même en 2011 et n’engage ses achats massifs d’actifs '
                      'qu’en 2015, contre la fin de 2008 outre-Atlantique. Les '
                      'politiques budgétaires, contracycliques en 2009, deviennent '
                      'procycliques dès 2010-2011 : elles se resserrent alors que '
                      'l’output gap reste négatif. Blanchard et Leigh montrent en 2013 '
                      'que les multiplicateurs retenus, proches de 0,5, se situaient en '
                      'réalité entre 0,9 et 1,7, de sorte que la contraction du PIB a '
                      'pu empêcher la baisse du ratio de dette recherchée.',
                      'Une politique budgétaire ne se juge pas à son caractère '
                      'restrictif mais à la conjoncture dans laquelle elle intervient : '
                      'c’est la distinction procyclique / contracyclique qu’il faut '
                      'poser d’emblée.'),
               'Aglietta'),
        C.sous('L’aide européenne et sa conditionnalité',
               fait('Le FESF, créé en 2010, dispose de 440 milliards d’euros de '
                    'capacité de prêt ; le MES, permanent depuis 2012, de 500 '
                    'milliards pour un capital souscrit de 700 milliards.',
                    'Ces dispositifs ont substitué un financement collectif à des taux '
                    'de marché prohibitifs, et ont transformé la structure des '
                    'créanciers : en juillet 2015, le FESF détient 141,8 milliards de '
                    'la dette grecque sur 321,7, soit environ 44 %, aux côtés des prêts '
                    'bilatéraux, du FMI et de la BCE. Les difficultés grecques '
                    'deviennent ainsi un problème collectif. Mais la conditionnalité '
                    'attachée à l’aide a imposé des politiques procycliques à une '
                    'économie déjà en récession : les coûts unitaires de production '
                    'reculent de 23,9 % entre 2010 et 2013, pendant que la valeur '
                    'ajoutée recule de 20 % et la production industrielle d’environ '
                    '30,4 %.'),
               'FESF'),
    ))

# ====================================================== 6. règles et optimalité
C.zone('J. Une nouvelle orientation du policy mix européen face à la crise de 2020')
C.branche(
    'Du tournant de 2020 aux règles budgétaires réformées',
    partie(
        'La réponse à la crise sanitaire inverse tous les termes de 2010 : BCE '
        'immédiatement accommodante, règles budgétaires suspendues, dette émise au nom '
        'de l’Union. Cette rupture n’a pourtant pas résolu la question de fond — '
        'comment concilier soutenabilité des dettes et financement des investissements '
        '— que la réforme de 2024 tente de trancher, sans y parvenir tout à fait.',
        ['On part de la surveillance élargie, car elle montre ce que la crise '
         'précédente a appris à l’Europe.',
         'La réponse de 2020 vient ensuite : trois ruptures simultanées dont il faut '
         'mesurer la portée et les limites.',
         'Les règles réformées closent la partie, parce qu’elles reposent la question '
         'du rapport entre discipline et investissement.']),
    'J. Une nouvelle orientation du policy mix européen face à la crise de 2020',
    schemas=['s7'],
    sous=(
        C.sous('Une surveillance élargie mais asymétrique',
               notion('La procédure concernant les déséquilibres macroéconomiques, mise '
                      'en place à partir de 2011, surveille le déficit courant sous '
                      '−4 % du PIB, l’excédent au-dessus de +6 %, la position '
                      'extérieure nette sous −35 %, l’endettement privé consolidé '
                      'au-dessus de 133 % et la dette publique au-delà de 60 %.',
                      dist=('Solde courant et position extérieure nette',
                            'Le solde courant est un flux mesuré sur une période, la '
                            'position extérieure nette un stock mesuré à une date. Des '
                            'déficits répétés dégradent la seconde, mais la '
                            'valorisation des actifs la modifie aussi sans qu’aucun '
                            'flux nouveau intervienne.'),
                      ex='Les seuils sont asymétriques : 4 % pour un déficit contre 6 % '
                         'pour un excédent, et plusieurs pays du Nord ont durablement '
                         'dépassé le second sans mesure correctrice comparable à celles '
                         'imposées au Sud.'),
               'PDM'),
        C.sous('Le PEPP et la flexibilité des achats',
               fait('Annoncé le 18 mars 2020, le programme d’achats d’urgence face à la '
                    'pandémie est porté à 1 350 milliards d’euros en juin puis à 1 850 '
                    'en décembre, et les achats nets cumulés de l’Eurosystème atteignent '
                    'environ 5 000 milliards fin mai 2023, dont 86 % de titres publics.',
                    'La rapidité contraste avec 2008-2015, mais la nouveauté tient '
                    'surtout à la flexibilité : la BCE peut adapter la répartition de '
                    'ses achats entre pays, et renforcer temporairement ses achats de '
                    'titres italiens si les spreads s’écartent. L’objectif est '
                    'd’éviter la fragmentation financière, c’est-à-dire qu’un État '
                    'fragile renonce à soutenir son économie faute de pouvoir '
                    'emprunter. Il faut cependant rappeler que la BCE intervient sur le '
                    'marché secondaire, et non à l’émission : elle ne finance pas '
                    'directement les États.'),
               'PEPP'),
        C.sous('NextGenerationEU : trois ruptures',
               fait('En juillet 2020, les vingt-sept s’accordent sur un plan de 750 '
                    'milliards d’euros aux prix de 2018 : 390 milliards de subventions '
                    'et 360 milliards de prêts, financés par une dette émise au nom de '
                    'l’Union et remboursable jusqu’en 2058.',
                    'Trois ruptures se produisent en même temps. La clause dérogatoire '
                    'générale du Pacte de stabilité est activée pour la première fois, '
                    'le 20 mars 2020, et le restera jusqu’à fin 2023. L’Union mène une '
                    'politique budgétaire conjoncturelle commune d’une ampleur inédite, '
                    'répartie selon les besoins — 82 milliards de subventions pour '
                    'l’Italie, 77 pour l’Espagne, 39 pour la France. Et elle emprunte '
                    'en son nom propre. Les fonds sont conditionnés : au moins 37 % des '
                    'dépenses pour le climat, 20 % pour le numérique, et le respect de '
                    'l’État de droit, comme l’ont montré les retards polonais et '
                    'hongrois. Le dispositif reste toutefois exceptionnel : il ne crée '
                    'pas de budget fédéral permanent, et les pays dits frugaux s’y '
                    'opposent.'),
               'clause derogatoire'),
        C.sous('Pourquoi les anciennes règles ne tenaient plus',
               meca('Les critères de 3 % et 60 %, identiques pour toutes les économies, '
                    'ont produit l’effet inverse de celui recherché.',
                    [('Des seuils régulièrement dépassés perdent leur crédibilité',
                      'En 2009, vingt et un pays européens dépassaient les règles sans '
                      'que les mécanismes correctifs rétablissent la situation.'),
                     ('Ils sont trop lâches en haut de cycle',
                      'Au début des années 2000, les spreads restaient faibles malgré '
                      'les déséquilibres : les marchés ne sanctionnaient pas, et les '
                      'règles non plus.'),
                     ('Ils sont trop serrés en bas de cycle',
                      'Consolider en récession réduit la demande, aggrave la récession '
                      'et peut empêcher la baisse du ratio de dette visée.'),
                     ('Ils ignorent la nature des dépenses',
                      'Capital humain, R&D, infrastructures et transitions augmentent '
                      'la croissance potentielle : les sacrifier pour réduire la dette '
                      'aujourd’hui compromet son désendettement demain.')],
                    'D’où le paradoxe central : en cherchant à réduire immédiatement sa '
                    'dette, un État peut compromettre les investissements qui lui '
                    'permettraient de la réduire durablement.',
                    hyp=['Si les trajectoires étaient individualisées, l’hétérogénéité '
                         'cesserait d’être un problème : c’est l’objet de la réforme de '
                         '2024.',
                         'Si plusieurs États consolidaient simultanément, les effets '
                         'récessifs se transmettraient par les échanges '
                         'intra-européens : la réforme ne traite pas cette '
                         'coordination.']),
               'Six-Pack',
               schemas=['s7']),
        C.sous('La réforme de 2024 et ses contradictions',
               notion('Depuis 2024, chaque État présente un plan budgétaire et '
                      'structurel à moyen terme, avec un ajustement sur quatre ans — '
                      'jusqu’à sept en contrepartie de réformes et d’investissements. '
                      'La garantie de soutenabilité impose une diminution annuelle '
                      'moyenne minimale de 0,5 point de PIB entre 60 et 90 % de dette, '
                      'et de 1 point au-delà.',
                      dist=('Déficit effectif et dépense primaire nette',
                            'Le déficit effectif dépend de la conjoncture et des taux '
                            'd’intérêt, que le gouvernement ne contrôle pas. La dépense '
                            'primaire nette — hors charges d’intérêts et corrigée des '
                            'nouvelles mesures de recettes — mesure ses décisions '
                            'propres.'),
                      ex='Les sanctions peuvent atteindre 0,05 % du PIB par semestre, '
                         'soit environ 1,5 milliard d’euros pour un PIB de 3 000 '
                         'milliards. Mais préserver les investissements sans augmenter '
                         'les recettes reporte l’ajustement sur le fonctionnement et le '
                         'social — or la rémunération des enseignants, comptablement du '
                         'fonctionnement, construit du capital humain.'),
               'depense primaire nette'),
        C.sous('Sortir de l’euro : le calcul qui dissuade',
               meca('Un pays fortement endetté qui réintroduirait une monnaie nationale '
                    'aggraverait le problème qu’il prétend résoudre.',
                    [('Les investisseurs anticipent la dépréciation',
                      'Ils vendent la nouvelle monnaie avant même sa mise en '
                      'circulation, ce qui provoque les sorties de capitaux.'),
                     ('La dépréciation devient effective',
                      'L’anticipation s’est vérifiée elle-même : c’est le mécanisme '
                      'autoréalisateur des crises de deuxième génération.'),
                     ('La dette libellée en euros double en monnaie nationale',
                      'Une dette de 100 milliards d’euros vaut 200 milliards de '
                      'drachmes si la drachme perd la moitié de sa valeur, alors que '
                      'les recettes fiscales, elles, restent nationales.'),
                     ('Le cercle vicieux des monnaies faibles s’enclenche',
                      'Risque d’insolvabilité, méfiance accrue, nouvelles sorties de '
                      'capitaux, nouvelle dépréciation.')],
                    'Le pays cumulerait crise de change, crise de dette, crise de '
                    'financement, crise bancaire et crise sociale : retrouver sa '
                    'monnaie, c’est perdre sa souveraineté économique effective lorsque '
                    'l’on est endetté en devise.',
                    hyp=['Si les engagements étaient convertis juridiquement en monnaie '
                         'nationale, le calcul changerait — mais la conversion '
                         'soulèverait elle-même d’immenses difficultés juridiques et '
                         'financières.',
                         'Si un seul pays sortait, l’irréversibilité de l’euro serait '
                         'remise en cause pour tous : les anticipations se '
                         'reporteraient sur les autres États endettés, ce qui fait de '
                         'la fragmentation un risque systémique.']),
               'drachme'),
    ))

# ====================================================== 7. décrochage européen
C.zone('III. COMMENT ENRAYER LE DÉCROCHAGE EUROPÉEN ?')
C.branche(
    'Le décrochage européen : constat, causes et réponses',
    partie(
        'Le décrochage n’est pas un appauvrissement : le PIB par habitant européen '
        'progresse, mais moins vite qu’ailleurs, et de faibles écarts annuels '
        'produisent des conséquences considérables. L’intérêt du chapitre est '
        'd’écarter les explications les plus répandues pour désigner la vraie cause — '
        'un sous-investissement durable — et de montrer que l’épargne nécessaire '
        'existe déjà en Europe.',
        ['On établit d’abord le constat et son ampleur, car la règle des 70 montre '
         'qu’un écart de 0,6 point par an change tout à long terme.',
         'On écarte ensuite les faux coupables, faute de quoi on traite un autre '
         'sujet que celui du décrochage.',
         'Les causes réelles et les réponses closent la partie : le diagnostic désigne '
         'lui-même les leviers, à commencer par l’allocation de l’épargne.']),
    'III. COMMENT ENRAYER LE DÉCROCHAGE EUROPÉEN ?',
    schemas=['s8'],
    sous=(
        C.sous('Mesurer le décrochage',
               notion('Le décrochage économique désigne une progression du PIB par '
                      'habitant moins rapide que celle d’économies comparables, donc '
                      'une dégradation relative du niveau de vie. Celui de la zone euro '
                      'passe d’environ 85 % du niveau américain au début des années '
                      '2000 à 78,4 % en 2023.',
                      dist=('Décrochage et appauvrissement',
                            'Le PIB par habitant européen continue d’augmenter : ce qui '
                            'recule, c’est sa position relative. Confondre les deux est '
                            'l’erreur la plus fréquente sur ce sujet.'),
                      ex='La règle des 70 en donne la portée : à 1,3 % par an, le '
                         'niveau de vie américain double en environ 54 ans ; à 0,7 %, '
                         'le niveau de vie français met environ 100 ans.'),
               'regle des 70'),
        C.sous('Écarter les faux coupables',
               fait('L’OFCE écarte deux explications courantes : la désindustrialisation '
                    'et la faiblesse du temps de travail européen, environ 1 500 heures '
                    'par an contre 1 800 aux États-Unis.',
                    'La désindustrialisation est réelle, notamment en France, mais '
                    'l’Union conserve globalement une place plus importante pour '
                    'l’industrie dans son économie que les États-Unis : elle ne peut '
                    'donc pas expliquer l’écart de croissance. Le temps de travail, le '
                    'taux d’emploi et le vieillissement pèsent bien sur la quantité de '
                    'travail mobilisée, mais ils relèvent de la croissance extensive. '
                    'Or l’enjeu européen est celui de la croissance intensive, '
                    'c’est-à-dire de l’efficacité des facteurs : il faut chercher la '
                    'cause du côté de la productivité.'),
               'faux coupables'),
        C.sous('La cause : un sous-investissement durable',
               meca('Le rapport Draghi attribue environ 70 % de l’écart de PIB par '
                    'habitant avec les États-Unis aux différences de productivité, '
                    'elles-mêmes issues d’un sous-investissement cumulatif.',
                    [('La demande globale est insuffisamment dynamique',
                      'Faible tension sur le marché du travail, salaires peu '
                      'dynamiques, consommation atone : les débouchés anticipés '
                      'découragent l’investissement.'),
                     ('La part européenne de l’investissement mondial recule',
                      'Environ sept points perdus, surtout depuis 2008 : contrairement '
                      'aux États-Unis, l’Europe ne s’est pas remise de la crise en '
                      'matière d’investissement.'),
                     ('Les dépenses privées de R&D décrochent nettement',
                      '1,5 % du PIB contre 2,8 % aux États-Unis, et environ 4 % du '
                      'chiffre d’affaires des grandes entreprises technologiques '
                      'européennes contre 12 % pour les américaines.'),
                     ('Le positionnement technologique se dégrade',
                      'L’Europe reste spécialisée dans le mid-tech quand les '
                      'innovations radicales d’aujourd’hui déterminent les '
                      'spécialisations de demain.')],
                    'Le retard technologique est donc à la fois une conséquence du '
                    'décrochage passé et une cause du décrochage futur : '
                    'l’enchaînement s’auto-entretient.',
                    hyp=['Si les aides publiques étaient mieux ciblées, leur efficacité '
                         'serait supérieure : Philippe Aghion relève l’effet d’aubaine '
                         'du crédit d’impôt recherche, dont une partie bénéficie à des '
                         'entreprises qui auraient investi de toute façon.',
                         'Si les entreprises européennes n’avaient pas comprimé leurs '
                         'marges — prix de production en hausse de 1,22 % par an en '
                         'Allemagne contre 2,07 % aux États-Unis entre 2000 et 2019 — '
                         'elles auraient disposé de davantage de ressources pour monter '
                         'en gamme.']),
               'La faiblesse des gains de productivité constitue'),
        C.sous('Des entreprises qui ne changent pas d’échelle',
               auteur('Pour Alfred Kammer, en 2025, la difficulté européenne n’est pas '
                      'de créer des entreprises innovantes mais de les faire grandir.',
                      'Comparées par classe d’âge, les entreprises européennes de plus '
                      'de 25 ans sont environ huit fois plus petites que leurs '
                      'homologues américaines en effectifs moyens. Deux causes se '
                      'combinent. Les marchés restent fragmentés : le FMI chiffre les '
                      'barrières non tarifaires intra-européennes à l’équivalent de '
                      'droits de douane de 44 % sur les biens et 110 % sur les '
                      'services, d’où des coûts d’adaptation élevés et des économies '
                      'd’échelle insuffisantes. Et le financement est inadapté : le '
                      'crédit bancaire convient mal à des entreprises sans garanties ni '
                      'profits immédiats, tandis que le capital-risque reste peu '
                      'développé — 145 licornes en Europe en 2024 contre plus de 800 '
                      'aux États-Unis.',
                      'Le problème européen réside moins dans une absence d’innovation '
                      'que dans l’incapacité de ses structures financières à '
                      'transformer ces innovations en entreprises de dimension '
                      'mondiale.'),
               'licorne'),
        C.sous('Le paradoxe de l’épargne européenne',
               meca('L’Union dispose d’une épargne abondante tout en souffrant d’un '
                    'sous-investissement productif : le problème est celui de '
                    'l’allocation, non du volume.',
                    [('L’épargne de la zone euro dépasse son investissement',
                      'CC = S − I : l’excédent courant signifie que l’économie place à '
                      'l’étranger plus qu’elle n’emprunte, soit environ 1 600 '
                      'milliards d’euros d’épargne des ménages en 2025 contre 963 aux '
                      'États-Unis.'),
                     ('Les placements se dirigent vers les marchés américains',
                      'Liquidité, profondeur et rendement corrigé du risque y sont '
                      'supérieurs, faute d’un marché européen d’actifs comparable.'),
                     ('Les entreprises européennes manquent de fonds propres',
                      'Plus une entreprise innovante grandit, plus elle dépend de '
                      'capitaux américains : les financements européens accompagnent la '
                      'création, pas le changement d’échelle.'),
                     ('Les investisseurs de long terme font défaut',
                      'Les actifs des fonds de pension représentent environ 22 % du PIB '
                      'dans l’Union contre 155 % aux États-Unis.')],
                    'L’épargne européenne finance donc les entreprises américaines '
                    'pendant que les entreprises européennes peinent à grandir : d’où '
                    'le rapport Letta de 2024 et l’Union de l’épargne et des '
                    'investissements lancée en mars 2025.',
                    hyp=['Si des obligations européennes communes étaient émises, un '
                         'marché d’actifs sûrs libellés en euros se formerait et '
                         'améliorerait les conditions de financement — mais cela '
                         'suppose une mutualisation de l’endettement.',
                         'Si les épargnants acceptaient davantage de risque, le '
                         'capital-risque se développerait : c’est le deuxième chantier '
                         'd’Antonin Bergeaud en 2026, à côté du capital humain et de '
                         'l’État investisseur.']),
               'Bergeaud'),
        C.sous('Une puissance inadaptée plutôt qu’en déclin',
               auteur('Pour Isabelle Bensidoun et Mathilde Péron, en 2026, l’Union '
                      'n’est pas une puissance en déclin mais une puissance inadaptée.',
                      'L’Union a été conçue pour un monde de coopération, de règles '
                      'communes et de concurrence loyale ; elle évolue désormais entre '
                      'des États-Unis qui pratiquent ouvertement l’America First et une '
                      'Chine devenue concurrent systémique dans les secteurs d’avenir. '
                      'Elle dispose pourtant de trois atouts : une puissance '
                      'régulatrice, un marché intérieur de 450 millions de '
                      'consommateurs, une politique industrielle en construction. Mais '
                      'quatre freins les neutralisent : financements insuffisants, '
                      'contradictions stratégiques, temporalité de décision inadaptée, '
                      'divisions entre États membres.',
                      'La formule déplace la question : le problème européen tient '
                      'autant à sa capacité d’agir collectivement qu’à ses ressources '
                      'disponibles.'),
               'puissance inadaptee',
               schemas=['s8']),
    ))

# ================================================================== schémas
C.schema('s1', 'Les cinq degrés d’intégration de Balassa', 'chaine',
         chaine([
             ('Zone de libre-échange : les obstacles internes tombent',
              'Chaque membre garde sa politique commerciale vis-à-vis des pays tiers, '
              'ce qui oblige à contrôler l’origine des marchandises.'),
             ('Union douanière : un tarif extérieur commun est adopté',
              'Le contrôle d’origine devient inutile, mais la politique commerciale '
              'doit désormais être négociée en commun — achevée en 1968.'),
             ('Marché commun : les facteurs circulent aussi',
              'Capitaux et travailleurs s’ajoutent aux biens et services : l’Acte '
              'unique de 1986 relance ces quatre libertés.'),
             ('Union économique : les politiques sont coordonnées',
              'L’interdépendance créée par la libre circulation rend coûteuses les '
              'politiques divergentes, d’où la coordination puis la monnaie unique.'),
             ('Intégration totale : une autorité supranationale décide',
              'Les politiques économiques sont unifiées. L’Union n’a pas franchi ce '
              'degré : son intégration budgétaire, fiscale et sociale reste partielle.'),
         ]),
         'Lisez la chaîne comme un engrenage, mais un engrenage qui peut s’arrêter : '
         'chaque degré fait apparaître un besoin de coordination supplémentaire, sans '
         'que le suivant soit pour autant automatique. L’Union s’est arrêtée entre le '
         'quatrième et le cinquième, et c’est de là que vient son asymétrie.',
         'Balassa distingue')

C.schema('s2', 'Où va le budget européen ?', 'flux',
         flux([
             ('La contribution assise sur le revenu national brut',
              [('Les États membres', 'une clé proportionnelle au RNB',
                'le budget de l’Union'),
               ('Le budget de l’Union', 'les aides directes et le développement rural',
                'la politique agricole commune, 30,9 %')]),
             ('Les ressources propres traditionnelles',
              [('Les importateurs', 'droits de douane et prélèvements agricoles',
                'le budget de l’Union'),
               ('Le budget de l’Union', 'FEDER et fonds structurels',
                'la politique de cohésion, 30,4 %')]),
             ('L’emprunt commun de 2020',
              [('Les marchés financiers', 'une dette émise au nom de l’Union',
                'NextGenerationEU, 750 Md€'),
               ('NextGenerationEU', '390 Md€ de subventions et 360 Md€ de prêts',
                'les plans nationaux de relance'),
               ('Les plans nationaux', 'au moins 37 % climat et 20 % numérique',
                'les transitions écologique et numérique')]),
         ]),
         'Comparez les deux premiers parcours au troisième : les deux premiers passent '
         'par les États et financent des politiques structurelles permanentes, le '
         'troisième passe par les marchés et finance une relance exceptionnelle. '
         'C’est tout l’enjeu du débat actuel : faire du troisième parcours un '
         'dispositif durable, ce que les pays dits frugaux refusent.',
         'NextGenerationEU')

C.schema('s3', 'Faut-il des champions européens ?', 'compare',
         compare(['L’argument des champions', 'La réponse de Philippon'],
                 [('Le marché pertinent',
                   ['Apprécié à l’échelle européenne, il interdit des fusions que la '
                    'concurrence mondiale justifierait : Alstom-Siemens, 2019',
                    'Le marché effectivement desservi reste européen pour le '
                    'ferroviaire : élargir la définition reviendrait à autoriser une '
                    'rente domestique']),
                  ('La taille et l’innovation',
                   ['Seules de grandes entreprises financent une recherche coûteuse : '
                    'R&D privée à 1,5 % du PIB contre 2,8 % aux États-Unis',
                    'Dominer son marché domestique ne rend pas compétitif : c’est le '
                    '« syndrome du PSG » (2019)']),
                  ('L’état de la concurrence',
                   ['L’Europe serait handicapée par une autorité plus stricte que ses '
                    'rivales',
                    'The Great Reversal (2019) : les marchés américains se sont '
                    'concentrés, les marchés européens se sont ouverts']),
                  ('La durabilité des positions',
                   ['Un champion protégé peut investir à long terme',
                    'Nelson et Winter (1982) : Kodak et Nokia ont été évincés par des '
                    'innovations qu’ils n’avaient pas anticipées']),
                  ('Ce que le chapitre retient',
                   ['Les besoins de financement sont réels : 750 à 800 Md€ par an selon '
                    'Draghi',
                    'Mais les marges comprimées et la fragmentation des marchés pèsent '
                    'davantage que la rigueur de la concurrence']),
                 ]),
         'Lisez la dernière ligne en premier si vous manquez de temps : les deux thèses '
         'ne portent pas sur le même obstacle. L’argument des champions vise la taille, '
         'la réponse de Philippon vise l’efficacité, et le chapitre déplace le débat '
         'vers le financement et l’intégration réelle des marchés.',
         'U inverse')

C.schema('s4', 'Les étapes de l’intégration monétaire européenne', 'frise',
         frise([
             ('1972', 'Serpent monétaire européen : première tentative de limiter les '
                      'fluctuations entre monnaies européennes'),
             ('1979', 'Système monétaire européen : marges de ±2,25 % autour de cours '
                      'pivots exprimés en ECU'),
             ('1986', 'Acte unique européen : relance des quatre libertés, dont la '
                      'libre circulation des capitaux'),
             ('1989', 'Rapport Delors : trois étapes jusqu’à la monnaie unique'),
             ('1992-1993', 'Crises du SME : les marges sont élargies à ±15 % après des '
                           'attaques autoréalisatrices'),
             ('1992', 'Traité de Maastricht : critères de convergence de 3 % et 60 %'),
             ('1997', 'Pacte de stabilité et de croissance : volet préventif et volet '
                      'correctif'),
             ('1999', 'Naissance de l’euro scriptural et création de la BCE'),
             ('2002', 'Mise en circulation des pièces et des billets'),
             ('2012', 'Draghi, 26 juillet : « whatever it takes » et reflux des spreads'),
             ('2020', 'PEPP, clause dérogatoire générale et emprunt commun'),
             ('2024', 'Réforme du Pacte : trajectoires individualisées et dépense '
                      'primaire nette'),
         ]),
         'Repérez la rupture de 1992-1993 : elle sépare deux stratégies opposées face '
         'au triangle de Mundell. Avant, on défend des parités avec des capitaux '
         'libres, et l’on échoue. Après, on supprime la parité elle-même en abandonnant '
         'l’autonomie monétaire nationale. Toute la suite découle de ce choix.',
         'serpent')

C.schema('s5', 'La zone euro est-elle une zone monétaire optimale ?', 'compare',
         compare(['Le critère', 'La zone euro le remplit-elle ?'],
                 [('Mobilité des facteurs — Mundell, 1961',
                   ['La mobilité du travail doit remplacer le taux de change pour '
                    'absorber un choc asymétrique',
                    'Mal remplie : langue, culture, diversité des protections sociales '
                    'et portabilité incomplète des droits freinent la mobilité '
                    'effective']),
                  ('Degré d’ouverture — McKinnon, 1963',
                   ['Plus les économies commercent entre elles, plus la monnaie commune '
                    'rapporte et moins le change sert',
                    'Satisfait : les échanges intra-européens représentent l’essentiel '
                    'du commerce des États membres']),
                  ('Diversification productive — Kenen, 1969',
                   ['Une économie diversifiée amortit un choc sectoriel par ses autres '
                    'branches',
                    'Mal remplie : numérique et pharmacie en Irlande, tourisme en '
                    'Grèce, automobile en Allemagne']),
                  ('Capacité budgétaire commune',
                   ['Des transferts automatiques amortissent le choc à la place du '
                    'change',
                    'Absente : environ 1,6 % du PIB avec NextGenerationEU, contre un '
                    'ordre de grandeur de 25 % pour le budget fédéral américain']),
                  ('Endogénéité ou agglomération ?',
                   ['Frankel et Rose (1998) : l’union intensifie les échanges, '
                    'synchronise les cycles et rend la zone optimale après coup',
                    'Krugman (1993) : l’intégration concentre les activités et accentue '
                    'les spécialisations, donc l’asymétrie des chocs']),
                 ]),
         'Les trois premiers critères donnent le diagnostic, les deux derniers la '
         'controverse. Retenez que la zone euro satisfait un critère sur trois, mais '
         'que la question décisive n’est pas celle du constat : c’est de savoir si '
         'l’intégration rapproche les économies ou les spécialise davantage.',
         'Kenen')

C.schema('s6', 'De la bulle immobilière à la crise souveraine', 'chaine',
         chaine([
             ('Des taux réels faibles alimentent le crédit au Sud',
              'Avec un taux nominal commun, l’inflation plus élevée au Sud y abaisse le '
              'taux réel : le crédit immobilier progresse fortement.'),
             ('Les prix immobiliers montent et la bulle se forme',
              'La hausse enrichit en apparence les propriétaires et améliore la valeur '
              'des garanties : de nouveaux crédits deviennent possibles.'),
             ('Le retournement provoque des pertes bancaires',
              'Défauts de remboursement, saisies, hausse de l’offre de logements et '
              'chute des garanties se cumulent.'),
             ('L’État recapitalise les banques et son déficit se creuse',
              'Faute d’union bancaire, les pertes privées deviennent publiques, pendant '
              'que l’effet de ciseaux dégrade les recettes.'),
             ('Les capitaux s’arrêtent : sudden stop',
              'Les pays déficitaires doivent se financer au moment où l’aversion au '
              'risque est maximale, et les spreads divergent.'),
             ('L’effet boule de neige s’enclenche',
              'Le taux d’intérêt dépasse la croissance nominale : la charge d’intérêt '
              'alimente la dette, qui justifie après coup la défiance.'),
         ]),
         'Chaque maillon est nécessaire : supprimez l’un d’eux et la crise ne se '
         'produit pas. C’est ce qui interdit de réduire la crise européenne à une '
         'indiscipline budgétaire — l’Espagne affichait 36 % de dette publique en '
         '2007 — et ce qui explique pourquoi la surveillance a été élargie à '
         'l’endettement privé en 2011.',
         'subprime')

C.schema('s7', 'Austérité : quand est-elle contre-productive ?', 'arbre',
         arbre('Un État de la zone euro doit réduire son déficit : la consolidation '
               'produira-t-elle l’effet recherché ?',
               [('L’économie fonctionne près de son potentiel, les anticipations sont '
                 'favorables',
                 'La consolidation peut fonctionner : le multiplicateur est faible, les '
                 'primes de risque reculent et l’effet d’éviction se desserre. C’est le '
                 'cas de figure d’Alberto Alesina, qui suppose des investisseurs '
                 'réactifs et des ménages non contraints.'),
                ('L’output gap est négatif et les ménages sont contraints '
                 'financièrement',
                 'La consolidation est procyclique : le multiplicateur est élevé — de '
                 '0,9 à 1,7 selon Blanchard et Leigh — et la contraction du PIB peut '
                 'empêcher la baisse du ratio de dette recherchée.'),
                ('Plusieurs États consolident en même temps',
                 'Les effets récessifs se transmettent par les échanges '
                 'intra-européens : chacun réduit les débouchés des autres et la '
                 'croissance européenne diminue, sans gain budgétaire collectif.'),
                ('L’ajustement porte sur l’investissement public',
                 'La croissance potentielle recule, donc les recettes futures : réduire '
                 'la dette aujourd’hui compromet son désendettement demain. C’est le '
                 'paradoxe que la réforme de 2024 tente de corriger.'),
                ('La banque centrale accompagne et les taux sont contenus',
                 'La consolidation est supportable : l’annonce de Draghi en 2012 montre '
                 'qu’un engagement crédible suffit à faire refluer les primes de '
                 'risque, ce qui change entièrement le calcul.')]),
         'Parcourez les branches dans l’ordre : elles vont du cas favorable au cas le '
         'plus défavorable, puis à la condition qui change tout. L’erreur de '
         '2011-2013 a été de traiter la deuxième situation avec le raisonnement de la '
         'première, sans la cinquième.',
         'Blanchard')

C.schema('s8', 'Le décrochage européen : d’où vient-il vraiment ?', 'compare',
         compare(['Explication avancée', 'Ce que le chapitre en dit'],
                 [('La désindustrialisation',
                   ['L’Europe aurait perdu sa base productive',
                    'Faux coupable : l’Union conserve une place plus importante pour '
                    'l’industrie que les États-Unis']),
                  ('Le temps de travail',
                   ['Environ 1 500 heures par an contre 1 800 aux États-Unis',
                    'Faux coupable : cela relève de la croissance extensive, alors que '
                    'l’enjeu est la croissance intensive']),
                  ('Les chocs conjoncturels',
                   ['Crise de 2008, Brexit, guerre en Ukraine, policy mix moins '
                    'expansionniste',
                    'Explication partielle : trop récente pour une divergence engagée '
                    'dès le début des années 2000']),
                  ('La productivité',
                   ['+45 % aux États-Unis contre +10 % dans la zone euro entre 2002 et '
                    '2025',
                    'Cause principale : environ 70 % de l’écart de PIB par habitant '
                    'selon le rapport Draghi']),
                  ('Le sous-investissement',
                   ['Part européenne de l’investissement mondial en recul d’environ '
                    'sept points depuis 2008',
                    'Cause structurelle : R&D privée à 1,5 % du PIB contre 2,8 %, et '
                    'mauvais positionnement dans les innovations radicales']),
                  ('L’allocation de l’épargne',
                   ['Environ 1 600 Md€ d’épargne des ménages en 2025, contre 963 Md€ '
                    'aux États-Unis',
                    'Levier identifié : le problème n’est pas le volume mais '
                    'l’orientation, d’où l’Union de l’épargne et des investissements']),
                 ]),
         'Lisez les deux premières lignes comme ce qu’il faut écarter, les deux '
         'suivantes comme le diagnostic, les deux dernières comme le levier. La '
         'dernière ligne est la plus utile en conclusion : les ressources existent déjà '
         'en Europe, c’est leur allocation qui fait défaut.',
         'faux coupables')
