# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 7 (clé 27)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('27',
          'L’évolution du système monétaire international depuis le XIXe siècle',
          'Un système monétaire international organise trois choses : la circulation '
          'des monnaies, l’ajustement des balances des paiements et l’alimentation en '
          'liquidités. Chaque régime — étalon-or, entre-deux-guerres, Bretton Woods, '
          'changes flottants — répond à ces trois questions autrement, et chacun cède '
          'quand ses réponses deviennent incompatibles.',
          'Le système monétaire international')

# ===================================================== 1. fonctions du SMI
C.zone()
C.branche(
    'Fonctions du SMI et monnaie internationale',
    partie(
        'Avant d’entrer dans l’histoire, il faut savoir ce qu’un système monétaire '
        'international doit faire. Plihon en retient trois fonctions : organiser la '
        'circulation des monnaies, permettre l’ajustement des balances des paiements, '
        'alimenter le monde en liquidités. Ces trois fonctions donnent la grille qui '
        'servira à juger chacun des régimes historiques du chapitre.',
        ['On part de la définition du SMI, parce qu’elle fixe les trois questions '
         'auxquelles tout régime devra répondre.',
         'On passe ensuite à la monnaie internationale, car la troisième fonction — '
         'fournir des liquidités — suppose qu’une monnaie soit acceptée hors de chez '
         'elle.',
         'Les conditions d’Aglietta et Coudert expliquent alors pourquoi si peu de '
         'monnaies y parviennent, ce qui prépare la domination de la livre puis du '
         'dollar.',
         'Le privilège exorbitant conclut la partie : il nomme l’avantage que '
         'l’émetteur retire de cette position, et donc l’enjeu des rivalités qui '
         'suivront.']),
    'ensemble des regles mecanismes et institutions qui organisent les relations monetaires',
    schemas=['s2', 's5'],
    sous=(
        C.sous('Ce qu’organise un système monétaire international',
               notion('Le système monétaire international désigne l’ensemble des règles, '
                      'mécanismes et institutions qui organisent les relations monétaires '
                      'entre les pays : convertibilité des monnaies, détermination des '
                      'taux de change, ajustement des balances des paiements et fourniture '
                      'de liquidités internationales. C’est l’infrastructure monétaire de '
                      'la mondialisation, au même titre que le droit commercial l’est pour '
                      'les échanges de marchandises.',
                      dist=('Le régime de change',
                            'Le régime de change n’est qu’une pièce du système : il dit '
                            'comment une monnaie donnée se fixe par rapport aux autres, '
                            'alors que le système monétaire international organise aussi '
                            'l’ajustement des déséquilibres et la création de liquidités.'),
                      ex='Dire « le système de Bretton Woods » ne désigne donc pas '
                         'seulement des parités fixes : c’est aussi le FMI, la '
                         'convertibilité-or du dollar et le contrôle des capitaux.'),
               'ensemble des regles mecanismes et institutions qui organisent les relations monetaires'),
        C.sous('Les trois fonctions (Plihon, 2017)',
               notion('Un système monétaire international se juge à trois fonctions. '
                      'Premièrement, assurer l’échange et la circulation des monnaies, ce '
                      'qui suppose de régler la convertibilité et le régime de change. '
                      'Deuxièmement, permettre l’ajustement des balances des paiements, par '
                      'le marché en changes flexibles ou par les politiques économiques en '
                      'changes fixes. Troisièmement, alimenter le monde en liquidités '
                      'internationales : or monétaire, devises, réserves, droits de tirage '
                      'spéciaux.',
                      dist=('La politique monétaire',
                            'La politique monétaire est nationale et vise l’activité et '
                            'les prix d’un pays ; les trois fonctions du SMI sont '
                            'collectives et portent sur les relations entre pays.'),
                      pts=['Première fonction : convertibilité et régime de change.',
                           'Deuxième fonction : qui supporte l’ajustement, le déficitaire '
                           'ou l’excédentaire ?',
                           'Troisième fonction : d’où vient la liquidité, et qui la crée ?']),
               'Plihon',
               schemas=['s2']),
        C.sous('Ce qui fait une monnaie internationale',
               notion('Une monnaie internationale remplit les trois fonctions monétaires '
                      'hors de son espace d’émission : unité de compte, en servant à '
                      'facturer les échanges ; intermédiaire des échanges, en servant de '
                      'véhicule entre deux monnaies tierces ; réserve de valeur, en étant '
                      'détenue par les banques centrales et les investisseurs. Krugman '
                      'distingue en outre les usages privés et les usages publics de cette '
                      'monnaie.',
                      dist=('La monnaie véhiculaire',
                            'La monnaie véhiculaire ne désigne que la fonction '
                            'd’intermédiaire : passer d’une monnaie tierce à une autre '
                            'coûte souvent moins cher en deux étapes via le dollar qu’en '
                            'une seule. Une monnaie peut être véhiculaire sans être une '
                            'grande monnaie de réserve.'),
                      ex='Le dollar intervient dans environ 88 % des transactions du '
                         'marché des changes, chaque opération comptant deux monnaies : '
                         'c’est la mesure de sa fonction de véhicule.'),
               'monnaie vehiculaire',
               schemas=['s5']),
        C.sous('Les quatre conditions d’Aglietta et Coudert',
               notion('Aglietta et Coudert dégagent quatre conditions essentielles pour '
                      'qu’une monnaie s’impose à l’échelle internationale : la pleine '
                      'convertibilité, la taille et la puissance de l’économie émettrice, '
                      'la profondeur et la liquidité de ses marchés financiers, et la '
                      'confiance économique, institutionnelle et politique. Ces quatre '
                      'conditions doivent être réunies simultanément, ce qui explique le '
                      'très petit nombre de candidates.',
                      dist=('Le poids dans le PIB mondial',
                            'Le poids économique ne suffit pas : la Chine pèse lourd dans '
                            'la production mondiale, mais le yuan reste loin de la pleine '
                            'convertibilité, ce qui bloque la première condition.'),
                      ex='Les Treasuries américains illustrent la troisième condition : '
                         'ils sont recherchés pour la profondeur du marché, leur liquidité '
                         'et la confiance accordée à l’État émetteur.'),
               'Aglietta et Coudert',
               schemas=['s5']),
        C.sous('Le privilège exorbitant',
               notion('Le privilège exorbitant désigne l’avantage que retire l’émetteur de '
                      'la monnaie internationale : il finance ses déficits extérieurs dans '
                      'sa propre monnaie, bénéficie d’une demande mondiale d’actifs sûrs '
                      'qui abaisse son coût d’endettement, et ne subit pas le risque de '
                      'change sur ses engagements. L’expression est de Valéry Giscard '
                      'd’Estaing en 1964, reprise par Eichengreen en 2011.',
                      dist=('Le déficit sans pleurs de Rueff',
                            'Jacques Rueff visait le même fait, mais pour le dénoncer : '
                            'pour lui, le « déficit sans pleurs » permettait aux '
                            'États-Unis de payer leurs achats avec une monnaie qu’ils '
                            'créaient, ce qui est une critique, non une description '
                            'neutre.'),
                      ex='Gourinchas et Rey montrent que les États-Unis en tirent des '
                         'effets de valorisation favorables sur leur position extérieure, '
                         'puisqu’ils s’endettent en titres peu rémunérés et détiennent des '
                         'actifs plus rentables.'),
               'privilege exorbitant'),
    ))

# ====================================================== 2. l'étalon-or
C.zone('L ETALON OR UN SYSTEME MONETAIRE INTERNATIONAL AU SERVICE')
C.branche(
    'L’étalon-or et la livre sterling (1879-1914)',
    partie(
        'L’étalon-or est le régime de la première mondialisation. Sa cohérence tient à '
        'trois règles simples — définition de chaque monnaie en or, convertibilité '
        'garantie, liberté de circulation du métal — dont découlent la stabilité des '
        'parités et un ajustement présenté comme automatique. Mais cette mécanique a un '
        'coût intérieur, et une monnaie, la livre sterling, y joue un rôle que la '
        'symétrie officielle ne dit pas.',
        ['Les trois règles viennent d’abord, car elles fixent les parités et rendent '
         'tout le reste possible.',
         'Les points d’or expliquent ensuite pourquoi le change ne peut pas s’écarter '
         'durablement de la parité : c’est l’arbitrage des agents qui le ramène.',
         'Le mécanisme de Hume prolonge cette logique au niveau des balances des '
         'paiements, et montre à quelles conditions l’ajustement se fait seul.',
         'Les débats entre Currency School et Banking School montrent que la règle '
         'métallique était contestée dès l’origine.',
         'Le rôle de la livre sterling conclut : derrière la symétrie des règles, le '
         'système fonctionne autour d’une place et d’une monnaie.']),
    'diffusion de l etalon or au xixe siecle',
    schemas=['s1', 's4'],
    sous=(
        C.sous('Ancrage à l’or : les trois règles',
               notion('L’étalon-or repose sur trois règles complémentaires. Chaque monnaie '
                      'est définie par un poids fixe d’or — la parité-or : 1 livre sterling '
                      'vaut 7,32 grammes d’or, 1 franc environ 0,29032 gramme. Les banques '
                      'centrales s’engagent à convertir la monnaie nationale en or à ce '
                      'taux officiel. Enfin l’or circule librement entre les pays. De ces '
                      'trois règles découlent des parités croisées calculées, et non '
                      'négociées : 1 livre ≈ 25,22 francs, 1 livre ≈ 4,88 dollars.',
                      dist=('Un accord monétaire international',
                            'L’étalon-or n’est pas un traité : il se diffuse par '
                            'convergence d’engagements nationaux, sans institution de '
                            'supervision. C’est ce qui le distingue de Bretton Woods, '
                            'négocié en 1944.'),
                      ex='Un détenteur de livres peut se présenter à la Banque '
                         'd’Angleterre et obtenir 7,32 grammes d’or par livre : c’est cet '
                         'engagement, et non le marché, qui garantit la parité.',
                      note='La convertibilité suppose des réserves métalliques '
                           'suffisantes : c’est la limite qui fera céder le système en '
                           '1914, quand l’économie de guerre l’emportera.'),
               'Parite or'),
        C.sous('Les points d’or et la stabilité du change',
               meca('Un importateur français doit régler 100 livres à Londres ; à la '
                    'parité officielle de 25,22 francs la livre, cela fait 2 522 francs. '
                    'Deux moyens de paiement s’offrent à lui : acheter des livres sur le '
                    'marché des changes, ou expédier de l’or.',
                    [('Le cours de la livre monte au-dessus de sa parité-or.',
                      'Parce que la demande de livres dépasse l’offre : l’importateur '
                      'paierait alors plus de 2 522 francs pour la même dette.'),
                     ('L’importateur compare le surcoût du change au coût de l’expédition '
                      'd’or.',
                      'Parce que la liberté de circulation du métal lui laisse ce choix : '
                      'transport, assurance et fonte ont un prix, mais il est fixe.'),
                     ('Dès que le surcoût du change dépasse ce coût de transport, il règle '
                      'en or.',
                      'Parce qu’il choisit toujours le moyen de paiement le moins coûteux : '
                      'c’est un arbitrage, pas un acte de politique monétaire.'),
                     ('La demande de livres sur le marché des changes retombe.',
                      'Parce qu’une partie des règlements sort du marché et passe par le '
                      'métal : la pression à la hausse sur la livre disparaît.')],
                    'Le change ne peut donc pas s’écarter durablement de la parité : il '
                    'reste enfermé dans une bande étroite, bornée par le point de sortie '
                    'et le point d’entrée d’or, de l’ordre de 25,27 et 25,17 francs '
                    'lorsque les frais représentent environ 0,2 %.',
                    hyp=['Si la circulation de l’or est entravée — contrôle des changes, '
                         'guerre, suspension de la convertibilité — l’arbitrage devient '
                         'impossible et les points d’or cessent de borner le change.',
                         'Si les frais de transport et d’assurance augmentent fortement, '
                         'la bande s’élargit : la stabilité du change n’est pas absolue, '
                         'elle est proportionnée au coût du métal.'],
                    pts=['Les points d’or sont des bornes de marché, pas des règles '
                         'administratives.',
                         'Frais d’environ 0,2 % : bande de l’ordre de 25,17 à 25,27 francs '
                         'pour une parité de 25,22.']),
               'points d entree et de sortie d or'),
        C.sous('L’ajustement des déséquilibres : le mécanisme de Hume',
               meca('Un pays A présente un déficit de sa balance courante : il effectue '
                    'davantage de paiements courants vers l’extérieur qu’il n’en reçoit. '
                    'David Hume décrit en 1752 comment ce déficit se corrige de lui-même — '
                    'le mécanisme dit du price-specie flow, adossé à la théorie '
                    'quantitative de la monnaie.',
                    [('Le déficit exerce une pression à la dépréciation, et les agents '
                      'règlent en or : les réserves métalliques diminuent.',
                      'Parce que, dès que le change atteint le point de sortie d’or, payer '
                      'en métal devient moins coûteux que d’acheter des devises.'),
                     ('La contraction des réserves réduit la masse monétaire.',
                      'Parce que le système repose sur une contrainte métallique : la '
                      'capacité de création monétaire dépend du stock d’or détenu.'),
                     ('La baisse de la masse monétaire fait reculer les prix intérieurs.',
                      'Parce que, dans la théorie quantitative, une réduction de la '
                      'quantité de monnaie se répercute sur le niveau général des prix et '
                      'non sur les volumes.'),
                     ('La baisse des prix nationaux améliore la compétitivité-prix.',
                      'Parce que les produits du pays A deviennent relativement moins '
                      'chers que les produits étrangers, à taux de change inchangé.'),
                     ('Les exportations augmentent et les importations reculent.',
                      'Parce que la demande se déplace vers les produits devenus moins '
                      'chers, de part et d’autre de la frontière.')],
                    'Le déficit commercial se réduit et la balance courante se redresse, '
                    'sans qu’aucune parité officielle n’ait été modifiée. Le mécanisme est '
                    'symétrique : le pays excédentaire reçoit de l’or, sa masse monétaire '
                    'et ses prix augmentent, sa compétitivité se dégrade et son excédent '
                    'se réduit.',
                    hyp=['Si les variations monétaires agissent sur la production, '
                         'l’investissement et l’emploi plutôt que sur les seuls prix, la '
                         'contraction monétaire se traduit par une récession et non par un '
                         'ajustement indolore.',
                         'Si les prix et les salaires ne sont pas assez flexibles à la '
                         'baisse, la compétitivité ne se restaure pas : l’ajustement passe '
                         'alors par les quantités, donc par le chômage.',
                         'Si les banques centrales neutralisent les mouvements d’or en '
                         'jouant sur le taux d’escompte et le crédit, la sortie d’or ne '
                         'réduit pas la circulation monétaire et le mécanisme ne '
                         's’enclenche pas.'],
                    note='Même lorsqu’il fonctionne, cet ajustement a un coût : il fait '
                         'primer l’équilibre extérieur sur la situation intérieure, '
                         'puisque c’est la déflation qui rétablit la compétitivité.'),
               'price specie flow',
               schemas=['s1', 's6']),
        C.sous('Currency School contre Banking School',
               auteur('Deux écoles s’opposent sur la règle d’émission. Pour la Currency '
                      'School, dont Ricardo puis Robert Peel sont les figures, l’émission '
                      'de billets doit être strictement encadrée par les réserves d’or. '
                      'Pour la Banking School, la monnaie doit au contraire suivre les '
                      'besoins du crédit, sous peine d’asphyxier l’activité.',
                      'Le Peel’s Act de 1844 donne raison à la première école : au-delà '
                      'de 14 millions de livres d’émission fiduciaire, chaque billet émis '
                      'doit être couvert par de l’or. La limite apparaît vite : la loi '
                      'encadre les billets, mais ne contrôle pas les dépôts bancaires, qui '
                      'deviennent le principal moyen de paiement. La règle métallique '
                      'borne donc une partie seulement de la création monétaire, ce qui '
                      'nourrit l’argument adverse.',
                      'Le débat entre Currency School et Banking School montre que la '
                      'discipline métallique n’a jamais fait consensus : dès 1844, la '
                      'question posée est déjà celle de l’arbitrage entre stabilité de la '
                      'monnaie et financement de l’activité.',
                      pts=['Currency School : Ricardo, Peel, émission encadrée par l’or.',
                           'Peel’s Act de 1844 : 14 millions de livres d’émission '
                           'fiduciaire, le reste couvert.',
                           'Banking School : la monnaie doit suivre les besoins du crédit.']),
               'Currency School'),
        C.sous('Le rôle de la livre sterling',
               fait('L’étalon-or est officiellement symétrique : toutes les monnaies sont '
                    'définies en or et convertibles. Dans les faits, il fonctionne autour '
                    'de la livre sterling et de la place de Londres. La domination '
                    'britannique est d’abord industrielle — environ 2 % de la production '
                    'manufacturière mondiale en 1760, près de 20 % en 1860 — puis '
                    'commerciale et financière, Londres concentrant le transport maritime, '
                    'les assurances, les banques et les marchés de matières premières.',
                    'Ce décalage entre règles symétriques et domination de fait est la clé '
                    'du chapitre : il montre qu’un système monétaire international repose '
                    'autant sur un rapport de puissance que sur ses règles écrites. On '
                    'retrouvera exactement la même configuration à Bretton Woods, où la '
                    'hiérarchie or-dollar-autres monnaies sera cette fois inscrite dans '
                    'les textes, puis après 1973, où la domination du dollar subsistera '
                    'sans aucune règle pour la fonder.',
                    pts=['2 % de la production manufacturière mondiale en 1760, environ '
                         '20 % en 1860.',
                         'Londres : transport maritime, assurances, banques, marchés de '
                         'matières premières.',
                         'La Banque d’Angleterre pilote de fait le système par son taux '
                         'd’escompte.']),
               'domination economique britannique',
               schemas=['s4']),
    ))

# ============================================== 3. entre-deux-guerres
C.zone('LA PREMIERE GUERRE MONDIALE PROVOQUE L EFFONDREMENT')
C.branche(
    'L’entre-deux-guerres : des désordres monétaires',
    partie(
        'La guerre fait sauter les trois règles de l’étalon-or ; l’après-guerre tente de '
        'les restaurer et échoue. Cette partie explique pourquoi : les économies ont '
        'changé, les objectifs intérieurs comptent désormais, et aucune puissance ne '
        'joue plus le rôle que Londres tenait avant 1914.',
        ['On part de l’effondrement de 1914, car il montre ce que la contrainte '
         'métallique devient quand l’État doit financer une guerre.',
         'Le retour de la livre à sa parité d’avant-guerre, en 1925, sert de contre-'
         'épreuve : restaurer la règle sans restaurer les conditions coûte très cher.',
         'L’étalon de change-or est la tentative suivante, et ses trois fragilités '
         'annoncent sa chute.',
         'La crise de 1929 et la guerre des monnaies concluent : faute de coopération, '
         'chacun cherche l’avantage par la dépréciation, et tout le monde y perd.']),
    'economie de guerre entraine la suspension des regles de l etalon or',
    schemas=['s4'],
    sous=(
        C.sous('L’effondrement de l’étalon-or classique',
               meca('En 1914, les belligérants doivent financer une guerre dont le coût '
                    'excède de très loin leurs recettes fiscales, alors que la règle '
                    'métallique borne leur capacité d’émission.',
                    [('Les États suspendent la convertibilité et bloquent les mouvements '
                      'd’or.',
                      'Parce que maintenir la convertibilité reviendrait à laisser le '
                      'stock d’or quitter le pays au moment où il garantit le financement '
                      'de la guerre.'),
                     ('La contrainte métallique levée, l’émission monétaire finance le '
                      'déficit public.',
                      'Parce que l’emprunt et l’impôt ne suffisent pas : la planche à '
                      'billets devient le financement de dernier ressort.'),
                     ('Les prix s’envolent, de façon très inégale selon les pays.',
                      'Parce que la création monétaire est beaucoup plus forte là où la '
                      'destruction productive et le déficit sont les plus lourds.'),
                     ('Les parités d’avant-guerre perdent toute signification économique.',
                      'Parce que des niveaux de prix devenus très différents ne peuvent '
                      'plus correspondre aux mêmes rapports métalliques.')],
                    'Le système ne peut pas être simplement remis en marche en 1918 : les '
                    'prix ont été multipliés par environ 2,2 au Royaume-Uni, 3,5 en France '
                    'et 6 en Allemagne, et la dette publique a augmenté d’environ 40 '
                    'points de PIB. Restaurer les anciennes parités supposerait de ramener '
                    'les prix à leur niveau d’avant-guerre.',
                    hyp=['Si les hausses de prix avaient été homogènes entre pays, le '
                         'retour aux parités d’avant-guerre aurait été envisageable : '
                         'c’est leur dispersion qui rend la restauration impossible à coût '
                         'nul.',
                         'Si les gouvernements avaient accepté de redéfinir les parités au '
                         'niveau des prix de 1918, l’ajustement aurait été monétaire plutôt '
                         'que déflationniste — c’est le choix que la France fera en 1928 et '
                         'que le Royaume-Uni refusera en 1925.']),
               'suspension de la convertibilite'),
        C.sous('1925 : le retour de la livre à sa parité d’avant-guerre',
               fait('Le Royaume-Uni, sous l’impulsion de Winston Churchill alors '
                    'chancelier de l’Échiquier, rétablit en 1925 la convertibilité de la '
                    'livre à sa parité d’avant-guerre. La livre est de ce fait surévaluée : '
                    'maintenir cette parité impose des taux d’intérêt élevés et une '
                    'politique déflationniste, avec un chômage de l’ordre de 10 à 15 % '
                    'avant même la crise de 1929.',
                    'Le cas sert de démonstration : la règle monétaire n’est pas neutre '
                    'pour l’activité. Keynes le formule dès 1925 dans The Economic '
                    'Consequences of Mr. Churchill — restaurer le prestige de la monnaie '
                    'se paie en chômage. C’est l’argument qui fera basculer la hiérarchie '
                    'des objectifs : à partir de là, l’équilibre intérieur cesse d’être '
                    'subordonné à l’équilibre extérieur.',
                    pts=['Chômage de 10 à 15 % avant même 1929.',
                         'Keynes, The Economic Consequences of Mr. Churchill (1925).',
                         'La défense de la parité attire des capitaux, mais au prix de '
                         'taux élevés.']),
               'Churchill'),
        C.sous('L’étalon de change-or et ses trois fragilités',
               notion('L’étalon de change-or, organisé par la conférence de Gênes en 1922, '
                      'autorise les banques centrales à détenir leurs réserves non '
                      'seulement en or, mais aussi en devises convertibles — livres et '
                      'dollars. L’objectif est d’économiser un métal devenu rare au regard '
                      'du commerce mondial.',
                      dist=('L’étalon-or classique',
                            'Dans l’étalon-or classique, les réserves sont métalliques : '
                            'la contrainte est physique. Dans l’étalon de change-or, une '
                            'partie des réserves est une créance sur un autre pays, donc '
                            'une promesse — ce qui introduit un risque de confiance que le '
                            'régime précédent ignorait.'),
                      pts=['Première fragilité : les objectifs intérieurs priment désormais '
                           'sur la parité.',
                           'Deuxième fragilité : l’ajustement reste asymétrique, il pèse '
                           'sur le pays déficitaire.',
                           'Troisième fragilité : aucune puissance n’assume le rôle de '
                           'leader que Londres tenait avant 1914.'],
                      note='La troisième fragilité est l’argument de Kindleberger : une '
                           'crise d’hégémonie, c’est l’absence d’une puissance capable et '
                           'désireuse de fournir les conditions de la stabilité.'),
               'etalon de change or'),
        C.sous('1929, dévaluations compétitives et guerre des monnaies',
               meca('La crise de 1929 frappe des économies déjà fragiles, dans un système '
                    'où plus personne n’assure la stabilité collective. Chaque pays '
                    'cherche alors à exporter ses difficultés.',
                    [('Les États-Unis relèvent leurs droits de douane avec le tarif '
                      'Hawley-Smoot de 1930, et leurs partenaires ripostent.',
                      'Parce qu’en l’absence de règle commune, protéger le marché '
                      'intérieur apparaît comme la réponse la moins coûteuse à court '
                      'terme.'),
                     ('La Réserve fédérale resserre sa politique et les capitaux sont '
                      'rapatriés vers les États-Unis.',
                      'Parce que la hausse des taux américains rend les placements en '
                      'dollars plus attractifs que les créances européennes.'),
                     ('Les retraits provoquent les crises bancaires de 1931 en Europe '
                      'centrale puis en Allemagne.',
                      'Parce que les banques avaient financé des engagements longs avec des '
                      'capitaux courts venus de l’étranger : leur retrait est un sudden '
                      'stop.'),
                     ('Les pays abandonnent la convertibilité et déprécient leur monnaie '
                      'les uns après les autres.',
                      'Parce que chacun espère regagner par le change la compétitivité que '
                      'la déflation ne lui a pas rendue.')],
                    'Les dépréciations se neutralisent mutuellement, puisque les taux de '
                    'change sont des prix relatifs : tous les pays ne peuvent pas '
                    'déprécier en même temps les uns par rapport aux autres. Le résultat '
                    'est une démondialisation commerciale et financière, sans gain de '
                    'compétitivité durable pour personne.',
                    hyp=['Si une puissance avait accepté d’ouvrir son marché et de prêter '
                         'en dernier ressort, l’enchaînement aurait pu être rompu : c’est '
                         'exactement ce que Kindleberger reproche à la période.',
                         'Si la conférence de Londres de 1933 avait abouti à un accord sur '
                         'la répartition de l’ajustement, les dépréciations n’auraient pas '
                         'été unilatérales — l’échec de cette conférence est le point de '
                         'bascule.'],
                    pts=['Tarif Hawley-Smoot (1930) et représailles.',
                         'Crises bancaires de 1931 : Autriche, Allemagne.',
                         'Échec de la conférence de Londres en 1933.']),
               'Hawley Smoot',
               schemas=['s4']),
    ))

# =================================================== 4. Bretton Woods
C.zone('LA CONFERENCE DE BRETTON WOODS')
C.branche(
    'Bretton Woods (1944-1971)',
    partie(
        'Bretton Woods est une réponse explicite aux désordres précédents : des parités '
        'fixes mais ajustables, une institution pour surveiller et prêter, et un '
        'contrôle des mouvements de capitaux qui rend possible l’autonomie monétaire '
        'nationale. Le système fonctionne vingt-cinq ans, puis cède sur la contradiction '
        'que Triffin avait identifiée dès 1960.',
        ['On commence par l’opposition entre le plan Keynes et le plan White, car elle '
         'contient déjà tout l’enjeu : qui supporte l’ajustement ?',
         'L’architecture retenue en découle : des parités fixes mais ajustables, '
         'adossées au dollar lui-même convertible en or.',
         'Le rôle du dollar montre ensuite comment une règle formelle se double d’une '
         'dépendance de fait.',
         'Le dilemme de Triffin explique enfin pourquoi le système devait céder, et la '
         'suspension de 1971 n’en est que la réalisation.']),
    'au 22 juillet 1944',
    schemas=['s3', 's4'],
    sous=(
        C.sous('Plan Keynes contre plan White',
               auteur('Keynes propose une chambre de compensation internationale, '
                      'l’International Clearing Union, et une unité de compte '
                      'supranationale, le bancor. Son principe décisif est la symétrie de '
                      'l’ajustement : les pays excédentaires devraient eux aussi corriger '
                      'leur position, et non le seul pays déficitaire.',
                      'Le raisonnement de Keynes part du constat de l’entre-deux-guerres : '
                      'si l’ajustement ne pèse que sur le déficitaire, il passe par la '
                      'déflation et le chômage, et l’excédentaire n’a aucune raison de '
                      'changer de comportement. Une unité de compte créée au niveau '
                      'international, détachée de toute monnaie nationale, éviterait en '
                      'outre de faire dépendre la liquidité mondiale d’un seul pays. Le '
                      'plan retenu est celui de Harry Dexter White : il place le dollar au '
                      'centre, ce qui correspond au rapport de force de 1944, les '
                      'États-Unis détenant alors l’essentiel du stock d’or mondial.',
                      'L’opposition entre le plan Keynes et le plan White n’est pas '
                      'technique mais politique : décider qui supporte l’ajustement, c’est '
                      'décider quel pays paie le prix du déséquilibre.',
                      pts=['Négociations dès 1942, conférence du 1er au 22 juillet 1944, '
                           '44 pays.',
                           'Bancor : unité de compte supranationale, jamais adoptée.',
                           'Le plan White l’emporte : le dollar devient le pivot.']),
               'bancor',
               schemas=['s5']),
        C.sous('L’architecture : des parités fixes mais ajustables',
               notion('Le système organise une hiérarchie : l’or, puis le dollar — défini '
                      'par une parité officielle de 35 dollars l’once héritée de 1934 et '
                      'convertible en or pour les banques centrales —, puis les autres '
                      'monnaies, définies par rapport au dollar. Les parités sont fixes '
                      'mais peuvent être modifiées en cas de déséquilibre fondamental, à '
                      'l’intérieur de marges de fluctuation de ± 1 % défendues par les '
                      'banques centrales.',
                      dist=('Les changes fixes de l’étalon-or',
                            'Sous l’étalon-or, la parité est une définition métallique que '
                            'nul ne peut modifier sans rompre la règle. À Bretton Woods, '
                            'elle est une décision révisable : c’est précisément ce qui '
                            'rend l’autonomie des politiques intérieures possible.'),
                      ex='Le FMI est créé pour surveiller ces parités et prêter des '
                         'devises aux pays en difficulté de paiements : c’est l’innovation '
                         'majeure par rapport à l’étalon-or, qui ne disposait d’aucune '
                         'institution.',
                      note='Le contrôle des mouvements de capitaux complète le dispositif : '
                           'c’est lui qui, dans le triangle d’incompatibilité, permet de '
                           'tenir à la fois la fixité du change et l’autonomie monétaire.'),
               '35 dollars l once',
               schemas=['s2']),
        C.sous('Le dollar, pivot du système',
               fait('Bourguinat décrit en 1987 le dollar comme le soleil autour duquel '
                    'gravitent les monnaies satellites. L’Europe de l’après-guerre souffre '
                    'd’abord d’un dollar gap : elle manque de dollars pour financer sa '
                    'reconstruction. Le plan Marshall, de 1948 à 1952, y répond en '
                    'transférant l’équivalent d’environ 10 % du PIB des pays bénéficiaires, '
                    'sous forme de dons à environ 85 %.',
                    'Le cas montre comment la monnaie d’un pays devient un bien dont le '
                    'reste du monde a besoin, et comment son émetteur peut en organiser la '
                    'distribution. Il annonce aussi le retournement : à force d’alimenter '
                    'le monde en dollars, les engagements extérieurs américains finiront '
                    'par dépasser le stock d’or qui les garantit.',
                    pts=['Hiérarchie : or → dollar → autres monnaies.',
                         'Dollar gap puis, à partir des années 1960, abondance de dollars.',
                         'Plan Marshall : environ 10 % du PIB des bénéficiaires, 85 % de '
                         'dons.']),
               'dollar gap'),
        C.sous('Le dilemme de Triffin',
               meca('Le monde a besoin de liquidités internationales pour financer des '
                    'échanges qui croissent plus vite que le stock d’or. Seul le dollar '
                    'peut les fournir, parce qu’il est la seule monnaie convertible en or '
                    'et acceptée partout. Robert Triffin formule en 1960 la contradiction '
                    'qui en résulte.',
                    [('Pour fournir ces liquidités, les États-Unis doivent laisser des '
                      'dollars sortir, donc accepter un déficit extérieur.',
                      'Parce qu’un pays ne peut alimenter le monde en sa propre monnaie '
                      'qu’en dépensant au-dehors plus qu’il ne reçoit.'),
                     ('Chaque dollar détenu à l’étranger est un engagement convertible en '
                      'or sur le Trésor américain.',
                      'Parce que la convertibilité à 35 dollars l’once est la promesse qui '
                      'fonde la confiance dans le système.'),
                     ('Les engagements extérieurs croissent plus vite que le stock d’or '
                      'américain.',
                      'Parce que la demande mondiale de liquidités suit la croissance du '
                      'commerce, alors que la production d’or ne suit pas.'),
                     ('La crédibilité de la promesse de conversion s’affaiblit.',
                      'Parce que chacun comprend que tous les dollars détenus ne pourraient '
                      'pas être convertis simultanément.')],
                    'Le système est pris dans une alternative sans issue : trop peu de '
                    'dollars et le monde manque de liquidités ; trop de dollars et la '
                    'confiance s’effondre. La part américaine de l’or mondial passe de '
                    '66 % en 1946 à 38 % en 1961 puis 24 % en 1971, et la convertibilité '
                    'est suspendue le 15 août 1971.',
                    hyp=['Si la liquidité internationale avait été fournie par un actif '
                         'créé collectivement — le bancor de Keynes, ou les droits de '
                         'tirage spéciaux créés en 1969 — le dilemme aurait été évité : '
                         'c’est tout l’argument en faveur d’une monnaie supranationale.',
                         'Si les États-Unis avaient accepté de corriger leur déficit, la '
                         'confiance aurait été préservée mais le monde aurait manqué de '
                         'liquidités : le dilemme tient précisément à ce qu’aucune des deux '
                         'branches ne soit satisfaisante.'],
                    note='Le marché des eurodollars aggrave la contradiction : des dollars '
                         'circulent hors du contrôle monétaire américain, et la masse de '
                         'créances s’accroît sans que les autorités puissent la limiter.'),
               'dilemme de Triffin',
               schemas=['s3']),
        C.sous('De la suspension de 1971 au flottement',
               meca('À partir du milieu des années 1960, la confiance se dégrade : la '
                    'France convertit massivement ses dollars en or, et les attaques '
                    'spéculatives se multiplient contre une parité que plus personne ne '
                    'croit tenable.',
                    [('Le 15 août 1971, Richard Nixon suspend la convertibilité du dollar '
                      'en or.',
                      'Parce que maintenir la promesse supposerait de céder un stock d’or '
                      'devenu très inférieur aux engagements extérieurs.'),
                     ('Les accords du Smithsonian, en décembre 1971, dévaluent le dollar '
                      'et élargissent les marges de fluctuation.',
                      'Parce que l’on cherche d’abord à sauver le principe des parités '
                      'fixes en ajustant leur niveau.'),
                     ('Les tensions reprennent et les principales monnaies passent au '
                      'flottement en 1973.',
                      'Parce que, sans ancrage métallique, aucune parité n’est plus '
                      'défendable contre des mouvements de capitaux croissants.'),
                     ('Les accords de la Jamaïque, en janvier 1976, entérinent la '
                      'situation.',
                      'Parce qu’il s’agit de légaliser un flottement déjà constaté, non de '
                      'choisir un régime.')],
                    'Le flottement n’a donc pas été adopté comme un idéal théorique : il a '
                    'été subi, puis reconnu. John Connally résume la position américaine '
                    'd’une formule restée célèbre : le dollar est notre monnaie, mais '
                    'c’est votre problème.',
                    hyp=['Si les mouvements de capitaux étaient restés aussi contrôlés '
                         'qu’en 1944, la défense des parités aurait été moins coûteuse : '
                         'c’est la montée de la mobilité qui rend le triangle '
                         'd’incompatibilité contraignant.',
                         'Si un actif de réserve collectif s’était substitué au dollar, la '
                         'suspension de 1971 n’aurait pas emporté tout le système : les '
                         'DTS, créés en 1969, arrivent trop tard et en quantité trop '
                         'faible.'],
                    pts=['15 août 1971 : suspension de la convertibilité.',
                         'Décembre 1971 : accords du Smithsonian.',
                         '1973 : flottement des principales monnaies.']),
               'Nixon',
               schemas=['s4']),
    ))

# ================================================= 5. depuis 1973
C.zone('Le systeme monetaire international depuis l aven')
C.branche(
    'Le SMI depuis les changes flottants (1973 à nos jours)',
    partie(
        'Le flottement devait rendre les ajustements automatiques et libérer les '
        'politiques monétaires. Un demi-siècle plus tard, les taux de change sont '
        'volatils, l’ajustement n’est pas venu seul, et le dollar domine toujours un '
        'système qui n’a plus de règle. Cette partie examine ce bilan, puis les formes '
        'contemporaines de la rivalité monétaire.',
        ['On part des accords de la Jamaïque, car ils fixent le cadre juridique — ou '
         'plutôt son absence.',
         'Le bilan du flottement vient ensuite : il confronte les promesses de Friedman '
         'aux faits observés.',
         'La coopération monétaire montre ce qui subsiste de règle collective : des '
         'accords ponctuels, efficaces mais réversibles.',
         'Le nouveau dilemme de Triffin reprend la contradiction de 1960 sous une forme '
         'déplacée, qui porte désormais sur la qualité de l’actif de réserve.',
         'Les contestations contemporaines — BRICS, monnaies numériques, guerre des '
         'monnaies — concluent sur les conditions d’un système multipolaire.']),
    'Accords de la Jamaique',
    schemas=['s2', 's3', 's4'],
    sous=(
        C.sous('Les accords de la Jamaïque (1976)',
               fait('Les accords de la Jamaïque, en janvier 1976, laissent chaque pays '
                    'libre de choisir son régime de change et démonétisent l’or, qui perd '
                    'son rôle officiel dans le système. Les droits de tirage spéciaux, '
                    'créés en 1969, sont censés devenir le principal actif de réserve : ils '
                    'reposent depuis 2016 sur un panier de cinq devises.',
                    'Ces accords montrent ce qu’est devenu le système : un cadre '
                    'permissif plutôt qu’un ensemble de règles. Triffin ironise en parlant '
                    'd’une comédie bouffonne, tant les engagements sont imprécis. C’est '
                    'l’argument central pour discuter la question « le SMI est-il encore '
                    'un système ? » : il n’impose presque rien, mais la hiérarchie de fait '
                    'entre monnaies subsiste.',
                    pts=['Liberté du choix du régime de change.',
                         'Démonétisation de l’or : il perd son rôle officiel.',
                         'DTS : actif de réserve créé ex nihilo, panier de cinq devises '
                         'depuis 2016.']),
               'accords de la Jamaique Kingston'),
        C.sous('Les promesses déçues du flottement',
               notion('Le flottement reposait sur trois promesses, formulées notamment par '
                      'Milton Friedman : le marché déterminerait le taux de change '
                      'd’équilibre, la spéculation serait stabilisatrice en ramenant les '
                      'cours vers leur valeur fondamentale, et les balances des paiements '
                      's’ajusteraient automatiquement. Le bilan est contrasté : les '
                      'fluctuations sont fortes, la spéculation parfois déstabilisatrice, '
                      'et les déséquilibres extérieurs persistent.',
                      dist=('L’autonomie monétaire retrouvée',
                            'Le flottement devait rendre aux banques centrales leur '
                            'autonomie, conformément au triangle d’incompatibilité. '
                            'Hélène Rey montre en 2015 que cette autonomie reste entamée : '
                            'la mobilité des capitaux transmet le cycle financier de '
                            'l’émetteur de la monnaie clé, de sorte que le trilemme se '
                            'réduit en pratique à un dilemme.'),
                      ex='La peur du flottement décrite par Calvo et Reinhart en est la '
                         'conséquence pratique : des pays officiellement en change '
                         'flottant interviennent en réalité pour limiter les variations de '
                         'leur monnaie.'),
               'Friedman',
               schemas=['s2']),
        C.sous('Coopération monétaire : Plaza, Louvre, swaps',
               fait('La coopération monétaire existe, mais par épisodes. Les accords du '
                    'Plaza, en septembre 1985, organisent une baisse concertée d’un dollar '
                    'jugé trop fort ; ceux du Louvre, en février 1987, cherchent à freiner '
                    'la dépréciation qui a suivi. En 2000, les banques centrales '
                    'interviennent en faveur de l’euro. En 2008-2009, les lignes de swap de '
                    'la Réserve fédérale fournissent des dollars à d’autres banques '
                    'centrales.',
                    'Ces épisodes ont un point commun décisif : ils aboutissent lorsque '
                    'l’ajustement pèse déjà sur l’acteur dominant. Le Plaza n’intervient '
                    'qu’une fois l’appréciation devenue problématique pour l’économie '
                    'américaine elle-même. C’est l’argument à opposer à toute question sur '
                    'la possibilité d’une coopération monétaire durable : elle est réelle, '
                    'mais réversible, parce qu’elle dépend d’une convergence d’intérêts et '
                    'non d’une règle.',
                    pts=['Plaza, septembre 1985 : faire baisser le dollar.',
                         'Louvre, février 1987 : stabiliser après la baisse.',
                         'Swaps de la Fed en 2008-2009 : un prêteur en dernier ressort de '
                         'fait, mais discrétionnaire.']),
               'Accords du Plaza'),
        C.sous('Le nouveau dilemme de Triffin',
               meca('Le dilemme de 1960 portait sur la quantité d’or face aux engagements '
                    'extérieurs américains. Sa version contemporaine porte sur la qualité '
                    'de l’actif de réserve : le monde demande des actifs sûrs libellés en '
                    'dollars, et seuls les États-Unis peuvent en produire.',
                    [('La demande mondiale d’actifs sûrs croît avec les réserves de change '
                      'et l’épargne mondiale.',
                      'Parce que les économies émergentes accumulent des réserves par '
                      'précaution, et que les investisseurs cherchent un actif de '
                      'référence liquide.'),
                     ('Les États-Unis répondent à cette demande en émettant de la dette '
                      'publique.',
                      'Parce que les Treasuries sont les seuls titres à réunir profondeur '
                      'du marché, liquidité et confiance institutionnelle.'),
                     ('L’endettement public américain s’accroît donc à mesure que le monde '
                      'épargne.',
                      'Parce que l’offre d’actifs sûrs et la dette de leur émetteur sont '
                      'la même chose vue des deux côtés du bilan.'),
                     ('Au-delà d’un certain point, cette accumulation entame la confiance '
                      'dans la qualité même de l’actif.',
                      'Parce que la sécurité d’un titre dépend de la capacité de '
                      'l’émetteur à honorer ses engagements, donc de sa soutenabilité '
                      'budgétaire.')],
                    'La contradiction est identique dans sa forme à celle de 1960, mais '
                    'elle ne peut plus se résoudre par une suspension de convertibilité : '
                    'il n’y a plus d’or à refuser. Elle se manifesterait par une perte de '
                    'statut, donc par un déplacement progressif de la demande vers '
                    'd’autres actifs.',
                    hyp=['Si un concurrent réunissait les quatre conditions d’Aglietta et '
                         'Coudert, la demande d’actifs sûrs pourrait se répartir : c’est '
                         'l’hypothèse d’un système multipolaire, et aucune monnaie ne la '
                         'remplit aujourd’hui.',
                         'Si l’indépendance de la banque centrale américaine ou le respect '
                         'des contrats étaient mis en cause, la confiance se dégraderait '
                         'sans qu’aucun déficit n’ait varié : la qualité de l’actif est '
                         'institutionnelle autant que budgétaire.'],
                    pts=['Le dilemme porte désormais sur la qualité, non sur la quantité.',
                         'Déficit courant américain d’environ 4 % du PIB, excédent chinois '
                         'd’ordre comparable.']),
               'hegemonie du dollar persiste malgre la multipolarisation',
               schemas=['s3', 's5']),
        C.sous('Dédollarisation, BRICS et monnaies numériques',
               notion('La contestation du dollar prend trois formes. Institutionnelle : les '
                      'BRICS, dont l’acronyme est forgé par Jim O’Neill en 2001 et que '
                      'l’Afrique du Sud rejoint en 2011, pèsent 32,1 % du PIB mondial en '
                      'parité de pouvoir d’achat en 2023 contre 20 % en 2003. '
                      'Infrastructurelle : la Chine développe des réseaux de paiement et '
                      'des accords de swap entre banques centrales. Technologique : '
                      'monnaies numériques de banque centrale et stablecoins ouvrent des '
                      'circuits parallèles.',
                      dist=('La dollarisation',
                            'La dollarisation est le mouvement inverse : un pays adopte le '
                            'dollar comme monnaie, comme l’Équateur ou le Cambodge. La '
                            'dédollarisation désigne au contraire la réduction du recours '
                            'au dollar dans les échanges et les réserves.'),
                      ex='Le marché des stablecoins est concentré autour de deux acteurs, '
                         'Tether et Circle, qui représentent environ 90 % du marché : la '
                         'contestation technologique du dollar public se fait pour '
                         'l’instant… en dollars privés.',
                      note='Les externalités de réseau jouent contre tout remplacement : '
                           'plus une monnaie ou un système de paiement est utilisé, plus il '
                           'devient attractif, ce qui protège l’occupant du terrain.'),
               'BRICS',
               schemas=['s5']),
        C.sous('La guerre des monnaies 2.0',
               notion('De Boissieu et Schwartz distinguent en 2025 trois formes de '
                      'rivalité monétaire contemporaine. La guerre traditionnelle, par '
                      'dépréciations compétitives, que l’on retrouve dans les tensions '
                      'sino-américaines. La guerre par les politiques monétaires, dont les '
                      'effets externes passent par les capitaux : assouplissement '
                      'quantitatif après 2008, resserrement depuis 2022. La guerre '
                      'd’infrastructures, qui porte sur les systèmes de paiement, les '
                      'sanctions et les circuits de règlement.',
                      dist=('La guerre des monnaies des années 1930',
                            'Dans les années 1930, la rivalité portait sur le seul taux de '
                            'change et se réglait par des dévaluations. Aujourd’hui elle '
                            'porte aussi sur les canaux financiers et sur les '
                            'infrastructures : on peut peser sur un pays sans toucher à sa '
                            'parité.'),
                      pts=['Rivalité par le change : dépréciations compétitives.',
                           'Rivalité par les politiques monétaires : QE puis QT.',
                           'Rivalité par les infrastructures : paiements, sanctions.']),
               'guerre des monnaies',
               schemas=['s2']),
    ))

# ============================================================== schémas
C.schema('s1', 'L’ajustement automatique de Hume', 'chaine',
         chaine([
             ('Déficit de la balance courante',
              'Le pays paie davantage qu’il ne reçoit : sa monnaie subit une pression à la '
              'dépréciation.'),
             ('Sortie d’or vers l’étranger',
              'Au point de sortie d’or, régler en métal coûte moins cher qu’acheter des '
              'devises.'),
             ('Réserves métalliques ↓ → masse monétaire ↓',
              'La création monétaire est bornée par le stock d’or détenu.'),
             ('Baisse des prix intérieurs',
              'Théorie quantitative : moins de monnaie, donc un niveau général des prix '
              'plus bas.'),
             ('Compétitivité-prix ↑',
              'Les produits nationaux deviennent relativement moins chers à parité '
              'inchangée.'),
             ('Exportations ↑, importations ↓ → déficit réduit',
              'Le rééquilibrage se fait sans toucher à la parité officielle.'),
         ]),
         'Lisez la chaîne de haut en bas pour le pays déficitaire, et inversez chaque '
         'flèche pour le pays excédentaire : l’ajustement est symétrique dans le modèle. '
         'Retenez surtout le troisième maillon, le plus fragile : il suppose que la '
         'baisse de la masse monétaire agisse sur les prix et non sur la production.',
         'price specie flow')

C.schema('s2', 'Quatre régimes, quatre arbitrages', 'compare',
         compare(['Étalon-or (1879-1914)', 'Entre-deux-guerres', 'Bretton Woods',
                  'Flottement (depuis 1973)'],
                 [('Détermination des parités',
                   ['Définition métallique de chaque monnaie, parités croisées calculées',
                    'Tentatives de restauration, puis dépréciations unilatérales',
                    'Parités fixes mais ajustables, marges de ± 1 %',
                    'Libre choix du régime depuis la Jamaïque (1976)']),
                  ('Ajustement des déséquilibres',
                   ['Automatique en théorie : mécanisme de Hume',
                    'Asymétrique, à la charge du déficitaire, sans coordination',
                    'Par les politiques économiques, avec prêts du FMI',
                    'Par le marché en principe, par les politiques en pratique']),
                  ('Source des liquidités',
                   ['Stock d’or, limité par la production minière',
                    'Or et devises convertibles (étalon de change-or)',
                    'Dollar convertible en or à 35 dollars l’once',
                    'Dollar sans contrepartie métallique, DTS marginaux']),
                  ('Sommet du triangle sacrifié',
                   ['L’autonomie monétaire',
                    'Aucun arbitrage stable n’est tenu',
                    'La mobilité des capitaux, par le contrôle des changes',
                    'La stabilité du change']),
                  ('Ce qui le fait céder',
                   ['La guerre, qui lève la contrainte métallique',
                    'La crise de 1929 et l’absence de leader',
                    'Le dilemme de Triffin',
                    'Toujours en place, mais contesté']),
                  ]),
         'Lisez ce tableau colonne par colonne pour réviser un régime, ligne par ligne '
         'pour comparer les régimes sur un même critère. La dernière ligne est la plus '
         'utile en dissertation : elle montre que chaque régime cède sur la fonction '
         'qu’il remplissait le moins bien.',
         'trois fonctions')

C.schema('s3', 'Le dilemme de Triffin, hier et aujourd’hui', 'chaine',
         chaine([
             ('Le monde a besoin de liquidités internationales',
              'Les échanges croissent plus vite que le stock d’or disponible.'),
             ('Seule la monnaie clé peut les fournir',
              'Elle est la seule à être acceptée partout et à disposer de marchés '
              'profonds.'),
             ('Son émetteur doit donc accepter un déficit extérieur',
              'On n’alimente le monde en sa propre monnaie qu’en dépensant plus qu’on ne '
              'reçoit.'),
             ('Ses engagements extérieurs dépassent sa contrepartie',
              'Hier le stock d’or ; aujourd’hui la soutenabilité de sa dette publique.'),
             ('La confiance dans l’actif de réserve s’affaiblit',
              'La promesse qui fonde le système devient moins crédible à mesure qu’elle '
              'est répétée.'),
         ]),
         'La même chaîne vaut pour 1960 et pour aujourd’hui : seul change le quatrième '
         'maillon. En 1960 la contrepartie était métallique et le système a cédé par la '
         'suspension de la convertibilité ; aujourd’hui elle est budgétaire et '
         'institutionnelle, de sorte que la crise prendrait la forme d’une perte de '
         'statut progressive.',
         'Triffin')

C.schema('s4', 'Les grandes dates du système monétaire international', 'frise',
         frise([
             ('1752', 'David Hume expose le mécanisme d’ajustement par les flux d’or.'),
             ('1844', 'Peel’s Act : l’émission fiduciaire est plafonnée à 14 millions de '
                      'livres, le reste couvert par l’or.'),
             ('1879-1914', 'Apogée de l’étalon-or, organisé autour de la livre sterling et '
                           'de la place de Londres.'),
             ('1914', 'La guerre entraîne la suspension de la convertibilité et des '
                      'mouvements d’or.'),
             ('1922', 'Conférence de Gênes : l’étalon de change-or admet les devises dans '
                      'les réserves.'),
             ('1925', 'Le Royaume-Uni rétablit la parité d’avant-guerre ; Keynes en '
                      'dénonce le coût.'),
             ('1930-1933', 'Tarif Hawley-Smoot, crises bancaires de 1931, échec de la '
                           'conférence de Londres.'),
             ('1944', 'Bretton Woods : le plan White l’emporte sur le plan Keynes.'),
             ('1960', 'Triffin formule le dilemme de la monnaie internationale.'),
             ('1971', 'Le 15 août, suspension de la convertibilité du dollar en or.'),
             ('1976', 'Accords de la Jamaïque : liberté des régimes, démonétisation de '
                      'l’or.'),
             ('1985-1987', 'Accords du Plaza puis du Louvre : la coopération monétaire par '
                           'épisodes.'),
             ('2008-2009', 'Lignes de swap de la Réserve fédérale : un prêteur en dernier '
                           'ressort de fait.'),
         ]),
         'Lisez la frise en repérant les ruptures plutôt que les dates : 1914, 1944, 1971 '
         'et 1976 marquent chacune le passage d’un régime à un autre. Entre ces bornes, '
         'les événements intermédiaires sont des tentatives de sauvetage du régime en '
         'place.',
         'Conference de Genes')

C.schema('s5', 'Une monnaie peut-elle devenir internationale ?', 'arbre',
         arbre('Les quatre conditions d’Aglietta et Coudert sont-elles réunies '
               'simultanément ?',
               [('La convertibilité n’est pas pleine',
                 'La monnaie peut servir à facturer des échanges bilatéraux, mais elle '
                 'ne peut pas devenir une réserve de valeur mondiale : le cas du yuan, '
                 'dont les mouvements de capitaux restent encadrés.'),
                ('L’économie émettrice est trop petite',
                 'La monnaie peut rester solide et recherchée, sans jamais fournir la '
                 'liquidité dont le monde a besoin : le cas du franc suisse.'),
                ('Les marchés financiers manquent de profondeur',
                 'Les investisseurs ne trouvent pas l’actif sûr et liquide qu’ils '
                 'cherchent, et se replient sur les Treasuries : c’est la limite '
                 'longtemps opposée à l’euro, faute d’actif commun.'),
                ('La confiance institutionnelle est entamée',
                 'La demande se déplace, même sans dégradation des autres conditions : '
                 'c’est le risque que signale le nouveau dilemme de Triffin.'),
                ('Les quatre conditions sont réunies',
                 'Les externalités de réseau font le reste : plus la monnaie est '
                 'utilisée, plus son usage est avantageux, et plus son remplacement '
                 'devient coûteux.')]),
         'Parcourez les branches de haut en bas : chacune bloque sur une condition '
         'différente, ce qui donne quatre candidats écartés pour quatre raisons '
         'distinctes. La dernière branche explique l’inertie observée : une fois les '
         'conditions réunies, la position se renforce d’elle-même.',
         'Aglietta et Coudert')

C.schema('s6', 'Qui supporte l’ajustement ?', 'flux',
         flux([
             ('Sous l’étalon-or : l’ajustement pèse sur le déficitaire',
              [('Pays déficitaire', 'sortie d’or', 'Pays excédentaire'),
               ('Pays déficitaire', 'contraction monétaire et déflation', 'Compétitivité '
                'restaurée'),
               ('Pays excédentaire', 'aucune obligation de corriger', 'Excédent maintenu')]),
             ('Dans le plan Keynes : l’ajustement est partagé',
              [('Pays déficitaire', 'tirage sur l’International Clearing Union',
                'Liquidité obtenue'),
               ('Pays excédentaire', 'pénalité sur les soldes créditeurs', 'Incitation à '
                'dépenser'),
               ('Bancor', 'unité de compte supranationale', 'Aucun pays ne fournit la '
                'liquidité')]),
             ('Depuis 1973 : l’ajustement dépend de la devise de la dette',
              [('Pays endetté en devise étrangère', 'dépréciation', 'Dette alourdie, '
                'ajustement subi'),
               ('Émetteur de la monnaie clé', 'dépréciation', 'Dette inchangée, '
                'compétitivité gagnée')]),
         ]),
         'Comparez les trois parcours : ils répondent tous à la deuxième fonction du SMI, '
         'l’ajustement des balances des paiements, mais en la faisant porter sur des '
         'acteurs différents. C’est la grille la plus directe pour un sujet du type « qui '
         'paie le déséquilibre ? ».',
         'ajustement des balances des paiements')
