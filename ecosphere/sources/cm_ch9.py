# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 9."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('9',
          'Taille et stratégies des entreprises en concurrence imparfaite',
          'Le chapitre part d’un fait — la concentration des entreprises — puis en examine '
          'les formes, les causes et les dangers ; il montre que les PME n’ont pas disparu, '
          'confronte les théories de la firme, analyse le pouvoir de marché et ses abus, et '
          'termine par les politiques de concurrence.',
          'Taille et stratégies des entreprises')

# ======================================== 1. concentration
C.zone()
C.branche(
    'Révolution industrielle et concentration',
    partie(
        'La grande entreprise n’est pas un accident : la révolution industrielle en crée '
        'les conditions, et sa taille lui donne un pouvoir sur le marché. Cette partie '
        'établit le fait, l’illustre, puis en tire le cadre d’analyse : la concurrence '
        'imparfaite.',
        ['La révolution industrielle favorise la croissance des entreprises.',
         'General Electric illustre le passage de l’entreprise industrielle au '
         'conglomérat.',
         'Le cartel de Phoebus montre comment la taille permet de restreindre la '
         'concurrence.',
         'Le passage de la concurrence parfaite à la concurrence imparfaite conclut : '
         'c’est le cadre de tout le chapitre.']),
    'Revolution industrielle et concentration des entreprises',
    schemas=['s1'],
    sous=(
        C.sous('Pourquoi la révolution industrielle agrandit les entreprises',
               meca('La révolution industrielle favorise la croissance des entreprises par '
                    'un enchaînement technique et financier, qui rend la grande taille non '
                    'seulement possible mais avantageuse.',
                    [('Les techniques nouvelles exigent des équipements lourds.',
                      'Parce que machines, énergie et bâtiments représentent des coûts '
                      'fixes considérables.'),
                     ('Ces coûts fixes doivent être répartis sur de grandes séries.',
                      'Parce que le coût unitaire baisse quand la quantité augmente : ce '
                      'sont les économies d’échelle.'),
                     ('La grande entreprise produit donc à moindre coût que la petite.',
                      'Parce qu’elle atteint la taille critique que les coûts fixes '
                      'imposent.'),
                     ('Elle accumule les moyens de croître encore.',
                      'Parce que ses profits financent de nouveaux investissements et son '
                      'accès au crédit est meilleur : la croissance s’auto-entretient.')],
                    'La concentration est donc une conséquence de la technique avant '
                    'd’être une stratégie. Mais la taille atteinte modifie le marché '
                    'lui-même : une entreprise assez grande n’est plus price taker, elle '
                    'influence le prix — ce qui fait entrer l’analyse dans la concurrence '
                    'imparfaite.',
                    hyp=['Si les coûts fixes sont faibles, la petite taille reste '
                         'compétitive : c’est pourquoi les PME subsistent dans de nombreux '
                         'secteurs.',
                         'Si les déséconomies d’échelle apparaissent tôt — coordination, '
                         'bureaucratie — la taille optimale reste modérée.'],
                    pts=['Coûts fixes élevés, donc économies d’échelle.',
                         'Taille critique et autofinancement de la croissance.',
                         'La grande entreprise cesse d’être price taker.']),
               'La revolution industrielle favorise la croissance des entreprises'),
        C.sous('General Electric : de l’industrie au conglomérat',
               fait('General Electric illustre une trajectoire complète : née entreprise '
                    'industrielle autour de l’électricité, elle devient un conglomérat '
                    'présent dans des activités très diverses, de l’industrie lourde aux '
                    'services financiers.',
                    'Le cas est instructif parce qu’il montre les deux logiques de la '
                    'croissance. D’abord la logique industrielle : se développer dans son '
                    'métier, intégrer l’amont et l’aval, exploiter les économies d’échelle. '
                    'Puis la logique financière : diversifier pour répartir les risques et '
                    'placer les capitaux disponibles, ce qui conduit au conglomérat — un '
                    'ensemble d’activités sans lien technique entre elles. La seconde '
                    'logique explique à la fois la puissance atteinte et la fragilité '
                    'ultérieure, puisqu’un conglomérat est difficile à piloter et que le '
                    'marché valorise mal ce qu’il comprend mal.',
                    pts=['Trajectoire : entreprise industrielle, puis conglomérat.',
                         'Deux logiques : industrielle puis financière.',
                         'Le conglomérat réunit des activités sans lien technique.']),
               'L exemple de General Electric'),
        C.sous('Le cartel de Phoebus',
               fait('Le cartel de Phoebus réunit les grands fabricants d’ampoules et '
                    'illustre une restriction de concurrence organisée : les producteurs '
                    's’entendent notamment pour limiter la durée de vie des ampoules. '
                    'C’est l’exemple canonique de l’obsolescence programmée.',
                    'Le cas montre que la concentration ne crée pas seulement du pouvoir '
                    'sur les prix mais sur le produit lui-même. Allonger la durée de vie '
                    'd’une ampoule réduit la demande de renouvellement : il est donc '
                    'rationnel, pour un ensemble de producteurs entendus, de la limiter. '
                    'Le consommateur ne peut pas sanctionner ce comportement, puisque '
                    'aucune offre alternative ne subsiste. L’obsolescence programmée est '
                    'ainsi un abus que seul un petit nombre de producteurs coordonnés peut '
                    'pratiquer : elle suppose la concentration et l’entente.',
                    pts=['Entente sur la durée de vie des ampoules.',
                         'Obsolescence programmée : limiter volontairement la durée '
                         'd’usage.',
                         'L’abus porte sur le produit, non seulement sur le prix.']),
               'Le cartel de Phoebus'),
        C.sous('De la concurrence parfaite à la concurrence imparfaite',
               notion('La concurrence imparfaite désigne toute situation où les hypothèses '
                      'de la concurrence pure et parfaite ne sont pas réunies : les '
                      'entreprises sont peu nombreuses, les produits sont différenciés, '
                      'l’information est imparfaite, l’entrée est entravée.',
                      dist=('Price taker et price maker',
                            'En concurrence parfaite, la firme subit le prix du marché : '
                            'elle n’a aucune stratégie de prix. En concurrence imparfaite, '
                            'elle influence le prix : elle a donc des stratégies — de prix, '
                            'de produit, d’entrée, d’entente. C’est l’existence même de la '
                            'stratégie qui définit le champ du chapitre.'),
                      ex='C’est pourquoi l’étude des entreprises relève de la concurrence '
                         'imparfaite : en concurrence parfaite, l’entreprise n’a pas de '
                         'taille optimale stratégique ni de politique commerciale, elle '
                         'ajuste seulement sa quantité au prix donné.'),
               'De la concurrence parfaite a la concurrence imparfaite',
               schemas=['s1']),
    ))

# ======================================== 2. formes de croissance
C.zone('Les differentes formes de croissance des entreprises')
C.branche(
    'Croissance interne, externe et formes de concentration',
    partie(
        'Croître se fait de deux façons — par ses propres moyens ou en rachetant — et la '
        'concentration prend trois formes selon la position relative des entreprises '
        'réunies. Chaque forme répond à un objectif distinct.',
        ['La croissance interne vient d’abord : se développer par ses propres '
         'investissements.',
         'La croissance externe ensuite : acquérir ou fusionner.',
         'Les trois formes de concentration — horizontale, verticale, conglomérale — '
         'complètent la typologie.',
         'Williamson explique la concentration verticale par les coûts de transaction.']),
    'Les differentes formes de croissance des entreprises',
    schemas=['s2'],
    sous=(
        C.sous('Croissance interne et croissance externe',
               notion('La croissance interne, ou organique, consiste à se développer par '
                      'ses propres investissements : nouvelles capacités, nouveaux '
                      'produits, nouveaux marchés. La croissance externe consiste à '
                      'acquérir ou à fusionner avec d’autres entreprises.',
                      dist=('Interne et externe',
                            'L’interne est plus lente mais maîtrisée : l’entreprise crée '
                            'ce qu’elle sait faire. L’externe est rapide mais risquée : '
                            'elle achète des capacités, des parts de marché et une '
                            'clientèle, mais hérite aussi d’une organisation et d’une '
                            'culture à intégrer.'),
                      ex='Le choix dépend de l’urgence et de la nature de l’avantage '
                         'recherché. Pour entrer sur un marché étranger réglementé, '
                         'l’acquisition d’un acteur local est souvent la seule voie rapide ; '
                         'pour développer une technologie propriétaire, la croissance '
                         'interne préserve l’exclusivité.'),
               'La croissance interne'),
        C.sous('Les trois formes de concentration',
               notion('La concentration horizontale réunit des entreprises du même stade de '
                      'production et du même secteur. La concentration verticale réunit des '
                      'entreprises de stades différents d’une même filière, en amont ou en '
                      'aval. La concentration conglomérale réunit des activités sans lien '
                      'technique.',
                      dist=('Horizontale et verticale',
                            'L’horizontale recherche la part de marché et les économies '
                            'd’échelle : elle augmente directement le pouvoir de marché, '
                            'et c’est elle que surveillent le plus les autorités. La '
                            'verticale recherche la maîtrise de la filière — '
                            'approvisionnement, débouchés, marges intermédiaires — et '
                            'sécurise plus qu’elle ne domine.'),
                      ex='La différenciation verticale, qui distingue les produits par leur '
                         'qualité, ne doit pas être confondue avec la concentration '
                         'verticale, qui réunit des étapes de production : l’une est une '
                         'stratégie de produit, l’autre une stratégie de périmètre.',
                      note='La concentration conglomérale répond à une logique de '
                           'répartition des risques : si les activités ne sont pas '
                           'corrélées, les mauvais résultats de l’une sont compensés par '
                           'les bons d’une autre.'),
               'Les trois grandes formes de concentration'),
        C.sous('Williamson et la concentration verticale',
               auteur('Oliver Williamson explique la concentration verticale par les coûts '
                      'de transaction : internaliser une activité revient à remplacer un '
                      'contrat de marché par une relation hiérarchique, et ce choix dépend '
                      'du coût comparé des deux solutions.',
                      'Le raisonnement part des limites du marché. Recourir à un '
                      'fournisseur extérieur suppose de rechercher l’information, de '
                      'négocier, de rédiger un contrat, de surveiller son exécution et '
                      'd’arbitrer les litiges : ce sont les coûts de transaction. Trois '
                      'facteurs les élèvent. La spécificité des actifs : si '
                      'l’investissement n’a de valeur que dans cette relation, chaque '
                      'partie devient dépendante de l’autre, et le risque de '
                      'renégociation abusive apparaît. L’incertitude : plus l’avenir est '
                      'imprévisible, plus le contrat est incomplet. Et la fréquence des '
                      'transactions, qui multiplie les occasions de conflit. Quand ces '
                      'coûts dépassent ceux de l’organisation interne, l’entreprise '
                      'internalise : la concentration verticale est le résultat de cet '
                      'arbitrage.',
                      'La formule à retenir est que la frontière de la firme se trouve là '
                      'où le coût d’organiser en interne égale le coût de contracter sur '
                      'le marché. C’est la réponse de Williamson à la question de Coase : '
                      'pourquoi existe-t-il des entreprises plutôt que seulement des '
                      'marchés ?',
                      pts=['Coûts de transaction : information, négociation, contrat, '
                           'contrôle.',
                           'Trois facteurs : spécificité des actifs, incertitude, '
                           'fréquence.',
                           'La frontière de la firme résulte d’un arbitrage de coûts.']),
               'Williamson et la concentration verticale',
               schemas=['s2']),
    ))

# ======================================== 3. causes et dangers
C.zone('Les causes de la concentration')
C.branche(
    'Causes et dangers de la concentration',
    partie(
        'Quatre causes poussent à la concentration, et le numérique les amplifie toutes. '
        'Mais la concentration présente des dangers de trois ordres, dont l’un dépasse '
        'l’économie.',
        ['L’innovation vient d’abord : elle exige des moyens que seule la taille '
         'procure.',
         'L’économie numérique du XXIᵉ siècle en est le cas extrême, avec GAFAM, BATX et '
         'NATU.',
         'La concurrence et la mondialisation complètent les causes.',
         'Les dangers fiscal, économique et politique concluent, jusqu’à la question de '
         'la souveraineté numérique.']),
    'Les causes de la concentration',
    schemas=['s3'],
    sous=(
        C.sous('Les quatre causes',
               notion('Quatre causes expliquent la concentration. L’innovation, qui exige '
                      'des dépenses de recherche que seules de grandes entreprises peuvent '
                      'engager et amortir. La concurrence elle-même, qui élimine les moins '
                      'efficaces et pousse à grandir pour résister. La mondialisation, qui '
                      'élargit les marchés et donc la taille optimale. Et l’économie '
                      'numérique, qui combine coûts fixes élevés, coûts marginaux presque '
                      'nuls et effets de réseau.',
                      dist=('Concentration par efficacité et par élimination',
                            'La concentration peut résulter de la supériorité d’une '
                            'entreprise — elle grandit parce qu’elle sert mieux le '
                            'marché — ou de l’élimination de concurrents par des pratiques '
                            'restrictives. Le droit de la concurrence doit distinguer les '
                            'deux, et c’est précisément toute sa difficulté.'),
                      ex='Le paradoxe est que la concurrence produit la concentration : '
                         'les entreprises se concentrent pour affronter la concurrence, et '
                         'cette concentration finit par la réduire. C’est ce qui justifie '
                         'une politique de concurrence, et non seulement un marché libre.'),
               'Les causes de la concentration'),
        C.sous('GAFAM, BATX et NATU',
               fait('Le XXIᵉ siècle voit émerger des groupes d’une taille inédite, que le '
                    'cours désigne par trois acronymes : les GAFAM américaines, les BATX '
                    'chinoises, et les NATU, nouvelles entreprises issues du numérique.',
                    'Leur concentration tient à une structure de coûts particulière, qui '
                    'cumule les trois sources classiques de monopole. Les coûts fixes de '
                    'développement sont élevés, mais le coût marginal de servir un '
                    'utilisateur supplémentaire est presque nul : la taille réduit donc le '
                    'coût unitaire presque sans limite. Les effets de réseau ajoutent que '
                    'l’utilité du service croît avec le nombre d’usagers, ce qui rend la '
                    'position dominante autorenforçante. Et les données accumulées '
                    'constituent un actif que les entrants ne possèdent pas. La conséquence '
                    'est une concentration par verrouillage plus que par simple efficacité, '
                    'et c’est ce qui motive les régulations récentes.',
                    pts=['GAFAM, BATX, NATU : trois familles d’acteurs du numérique.',
                         'Coûts fixes élevés, coût marginal quasi nul.',
                         'Effets de réseau et données : la position se renforce '
                         'd’elle-même.']),
               'XXIe siecle economie numerique'),
        C.sous('Les trois dangers de la concentration',
               notion('La concentration présente trois dangers que le cours distingue. Le '
                      'risque fiscal : les grands groupes internationaux peuvent localiser '
                      'leurs profits là où l’imposition est faible. Le risque économique : '
                      'prix plus élevés, innovation freinée, fournisseurs et distributeurs '
                      'sous pression. Le risque politique et démocratique : le pouvoir '
                      'économique devient capacité d’influence.',
                      dist=('Risque économique et risque politique',
                            'Le premier porte sur l’allocation des ressources et se mesure '
                            'par les prix, les quantités et l’innovation. Le second porte '
                            'sur la capacité d’un acteur privé à peser sur les règles '
                            'qui le gouvernent, par le lobbying, le contrôle de '
                            'l’information ou la dépendance qu’il crée.'),
                      ex='La notion de souveraineté numérique cristallise ce dernier '
                         'risque : lorsque les infrastructures essentielles — cloud, '
                         'systèmes d’exploitation, plateformes — sont contrôlées par des '
                         'acteurs étrangers, la capacité d’un État à faire appliquer ses '
                         'propres règles est en jeu.',
                      note='Le trust désigne historiquement la forme juridique de cette '
                           'concentration abusive, et c’est contre lui qu’ont été écrites '
                           'les premières lois antitrust.'),
               'Les dangers de la concentration',
               schemas=['s3']),
    ))

# ======================================== 4. PME et firmes-réseaux
C.zone('PME firmes reseaux et coexistence des formes d entreprises')
C.branche(
    'PME, ETI et firmes-réseaux',
    partie(
        'La concentration n’a pas fait disparaître les petites entreprises : les formes '
        'coexistent. Cette partie expose les forces et faiblesses des PME, le rôle des '
        'ETI, puis les firmes-réseaux et les effets d’agglomération.',
        ['Les PME n’ont pas disparu : l’explication générale tient à la nature des '
         'activités.',
         'Leurs forces et leurs faiblesses sont symétriques.',
         'Les ETI constituent une forme intermédiaire, et un enjeu français.',
         'Les firmes-réseaux et les districts industriels concluent : la coordination '
         'remplace l’intégration.']),
    'PME firmes reseaux et coexistence des formes d entreprises',
    schemas=['s4'],
    sous=(
        C.sous('Forces et faiblesses des PME',
               notion('Les PME n’ont pas disparu, et leur maintien s’explique par la nature '
                      'des activités : là où les économies d’échelle sont faibles, où la '
                      'demande est locale ou personnalisée, où la réactivité compte plus '
                      'que le volume, la petite taille reste compétitive.',
                      dist=('Forces et faiblesses symétriques',
                            'Les forces des PME sont la souplesse, la rapidité de '
                            'décision, la proximité avec le client et la cohésion interne. '
                            'Leurs faiblesses en sont l’envers : accès au financement plus '
                            'difficile, capacité d’innovation limitée, vulnérabilité à la '
                            'perte d’un client important, et difficulté à exporter. La même '
                            'petite taille produit les deux.'),
                      ex='C’est pourquoi la coexistence est stable : les grandes entreprises '
                         'occupent les activités à fortes économies d’échelle, les PME '
                         'celles où la proximité et l’adaptation l’emportent — et les deux '
                         'sont souvent en relation de sous-traitance.'),
               'Les PME n ont pas disparu'),
        C.sous('Les ETI, forme intermédiaire',
               notion('Les entreprises de taille intermédiaire se situent entre les PME et '
                      'les grands groupes : assez grandes pour exporter, investir et '
                      'innover, assez souples pour conserver une direction resserrée.',
                      dist=('PME, ETI et grande entreprise',
                            'Le seuil n’est pas seulement statistique : il correspond à un '
                            'changement d’organisation. En franchissant la taille d’ETI, '
                            'l’entreprise accède aux marchés d’exportation et au '
                            'financement de marché, mais doit se doter d’une structure '
                            'managériale distincte de la propriété.'),
                      ex='L’enjeu est connu en France : le tissu productif y compte '
                         'relativement peu d’ETI par rapport à l’Allemagne, ce qui pèse sur '
                         'la capacité d’exportation — exactement le raisonnement que Draghi '
                         'développe à l’échelle européenne sur la taille des marchés.'),
               'Les ETI une forme intermediaire'),
        C.sous('Les firmes-réseaux et la production modulaire',
               meca('La firme-réseau est une entreprise qui coordonne sans intégrer : elle '
                    'conserve la conception, la marque et la relation client, et confie la '
                    'production à des partenaires. La production modulaire en est la '
                    'condition technique.',
                    [('Le produit est décomposé en modules aux interfaces standardisées.',
                      'Parce que des spécifications précises permettent de confier chaque '
                      'module à un partenaire distinct.'),
                     ('Chaque module peut être produit par un spécialiste.',
                      'Parce que la spécialisation élève sa productivité : chacun fait ce '
                      'qu’il fait le mieux.'),
                     ('La firme pivot n’a plus besoin de posséder les usines.',
                      'Parce qu’elle coordonne par contrats et cahiers des charges plutôt '
                      'que par la hiérarchie.'),
                     ('Elle concentre ses moyens sur les activités à forte valeur.',
                      'Parce que conception, marque et relation client captent l’essentiel '
                      'de la marge.')],
                    'La firme-réseau est donc l’inverse exact de la concentration '
                    'verticale : là où Williamson montrait pourquoi on internalise, elle '
                    'montre à quelles conditions on peut externaliser. La condition est la '
                    'standardisation des interfaces, qui fait baisser les coûts de '
                    'transaction.',
                    hyp=['Si les interfaces ne sont pas standardisables, la modularité est '
                         'impossible et l’intégration redevient nécessaire.',
                         'Si un fournisseur devient indispensable et irremplaçable, la '
                         'spécificité des actifs réapparaît et avec elle le risque que '
                         'Williamson décrivait.'],
                    pts=['Coordonner sans intégrer.',
                         'Modularité : interfaces standardisées et spécialistes.',
                         'La firme pivot garde conception, marque et relation client.']),
               'Les firmes reseaux', depuis=870),
        C.sous('Marshall, les districts et les deux organisations',
               auteur('Alfred Marshall analyse les districts industriels : des '
                      'concentrations géographiques d’entreprises d’un même secteur, dont '
                      'la proximité engendre des avantages collectifs — les effets '
                      'd’agglomération.',
                      'Trois avantages sont classiquement distingués, et le cours les '
                      'reprend. Un marché du travail spécialisé : les compétences rares '
                      'sont disponibles sur place, ce qui réduit le coût du recrutement '
                      'pour les entreprises et le risque du chômage pour les salariés. Des '
                      'fournisseurs spécialisés, qui s’installent là où la demande est '
                      'concentrée. Et la diffusion des connaissances, par la circulation '
                      'des personnes et des idées : l’innovation d’une entreprise bénéficie '
                      'partiellement aux autres. Ces avantages expliquent qu’une '
                      'concentration géographique s’auto-entretienne, même sans aucune '
                      'concentration capitalistique.',
                      'Le cours en tire une opposition générale entre deux formes '
                      'd’organisation : les entreprises distribuées, qui coordonnent un '
                      'réseau de partenaires, et les entreprises intégrées, qui possèdent '
                      'leurs étapes de production. Amazon illustre une double logique, '
                      'combinant les deux — plateforme ouverte à des vendeurs tiers, et '
                      'logistique intégrée en propre.',
                      pts=['Districts industriels : la proximité crée des avantages '
                           'collectifs.',
                           'Trois effets : travail spécialisé, fournisseurs, diffusion des '
                           'connaissances.',
                           'Entreprises distribuées et entreprises intégrées.'],
                      note='Le lien avec Chandler est direct : la main visible décrivait '
                           'l’avantage de la coordination administrative interne ; les '
                           'districts et les firmes-réseaux montrent qu’une coordination '
                           'externe peut produire des avantages comparables.'),
               'Marshall et les districts industriels',
               schemas=['s4']),
    ))

# ======================================== 5. théories de la firme
C.zone('Theories de la firme et rapports firme marche')
C.branche(
    'Les théories de la firme',
    partie(
        'Pourquoi existe-t-il des entreprises plutôt que seulement des marchés ? La '
        'vision néoclassique ne pose pas la question : l’entreprise y est un automate. '
        'Deux approches y répondent, et leur opposition structure le chapitre.',
        ['La vision néoclassique traditionnelle vient d’abord, avec ses hypothèses.',
         'Ses limites font apparaître l’entreprise comme une boîte noire.',
         'L’approche contractuelle y voit un nœud de contrats, avec Alchian, Demsetz et '
         'la théorie de l’agence.',
         'L’approche transactionnelle y voit une alternative au marché, avec Coase et '
         'Williamson.']),
    'Theories de la firme et rapports firme marche',
    schemas=['s5'],
    sous=(
        C.sous('L’entreprise comme automate',
               notion('Dans la vision néoclassique traditionnelle, le personnage central '
                      'est le producteur, qui maximise son profit sous contrainte de coûts '
                      'et de technologie. L’entreprise n’a pas d’intérieur : elle est un '
                      'automate qui transforme des facteurs en produits selon une fonction '
                      'de production donnée.',
                      dist=('Boîte noire et organisation',
                            'La théorie néoclassique décrit ce que l’entreprise fait — '
                            'choisir des quantités — sans décrire comment elle le fait. Or '
                            'la question de la taille, de la frontière et de '
                            'l’organisation interne n’a pas de réponse dans ce cadre : '
                            'c’est ce vide que les théories de la firme viennent combler.'),
                      ex='Les limites de cette vision sont précises : elle n’explique ni '
                         'pourquoi l’entreprise existe, ni pourquoi elle a cette taille, ni '
                         'pourquoi elle est organisée ainsi, ni pourquoi des conflits '
                         'd’intérêts y apparaissent.',
                      note='C’est là que le travail en équipe entre en jeu : dès que la '
                           'production est collective, la contribution de chacun devient '
                           'difficile à mesurer, ce qui engendre un problème de '
                           'surveillance que le marché ne résout pas.'),
               'La vision neoclassique traditionnelle de l entreprise'),
        C.sous('L’approche contractuelle : un nœud de contrats',
               auteur('L’approche contractuelle, développée notamment par Armen Alchian et '
                      'Harold Demsetz, voit dans l’entreprise un nœud de contrats : elle '
                      'n’est pas une autorité mais un ensemble de relations contractuelles '
                      'volontaires entre apporteurs de facteurs.',
                      'Le point de départ est le travail en équipe. Quand la production est '
                      'collective, on observe le résultat global mais non la contribution '
                      'individuelle : chacun est donc tenté de réduire son effort, puisque '
                      'la perte est partagée. D’où la nécessité d’un surveillant, le '
                      'moniteur, chargé de mesurer les contributions. Mais qui surveille le '
                      'surveillant ? La réponse d’Alchian et Demsetz est qu’on lui donne le '
                      'droit au résidu — le profit — ce qui aligne son intérêt sur '
                      'l’efficacité collective. L’entreprise capitaliste se trouve ainsi '
                      'justifiée par un problème de mesure, non par un pouvoir. La théorie '
                      'de l’agence prolonge le raisonnement : dans toute relation où un '
                      'mandant confie une tâche à un mandataire qu’il ne peut pas observer, '
                      'apparaissent des coûts d’agence, que les contrats cherchent à '
                      'réduire.',
                      'La thèse forte de cette approche est qu’il n’existe pas de différence '
                      'de nature entre la firme et le marché : la firme est un ensemble de '
                      'contrats, comme le marché. C’est précisément ce que l’approche '
                      'transactionnelle refuse.',
                      pts=['Alchian et Demsetz : le travail en équipe et le moniteur.',
                           'Le droit au résidu aligne l’intérêt du surveillant.',
                           'Théorie de l’agence : coûts d’agence et contrats incitatifs.'],
                      note='Les limites de l’approche sont que la relation d’emploi est '
                           'traitée comme un contrat entre égaux, alors qu’elle comporte '
                           'une subordination juridique, et que le pouvoir hiérarchique y '
                           'devient invisible.'),
               'L approche contractuelle de la firme'),
        C.sous('L’approche transactionnelle : une alternative au marché',
               auteur('L’approche transactionnelle, issue de Coase et développée par '
                      'Williamson, voit dans l’entreprise une alternative au marché : deux '
                      'modes de coordination coexistent, le prix et la hiérarchie, et le '
                      'choix entre eux dépend des coûts de transaction.',
                      'Williamson s’inspire de trois sources. Coase, pour l’idée que le '
                      'recours au marché a un coût, ce qui explique l’existence même de la '
                      'firme. Simon, pour la rationalité limitée : les contrats sont '
                      'nécessairement incomplets, puisque les agents ne peuvent pas tout '
                      'prévoir. Et l’hypothèse d’opportunisme : les agents peuvent exploiter '
                      'cette incomplétude à leur avantage. Les trois facteurs déjà cités — '
                      'spécificité des actifs, incertitude, fréquence — déterminent alors '
                      'le mode de coordination optimal : le marché pour des transactions '
                      'standardisées et répétées, la hiérarchie pour des relations '
                      'spécifiques et incertaines, et des formes hybrides entre les deux.',
                      'L’opposition fondamentale entre les deux approches porte donc sur la '
                      'nature de la firme : un nœud de contrats sans spécificité pour '
                      'l’approche contractuelle, un mode de coordination distinct du marché '
                      'pour l’approche transactionnelle. C’est l’axe à poser d’emblée dans '
                      'une dissertation sur la firme.',
                      pts=['Coase : le recours au marché a un coût.',
                           'Simon : rationalité limitée et contrats incomplets.',
                           'Trois modes : marché, hiérarchie, formes hybrides.']),
               'L approche transactionnelle de la firme',
               schemas=['s5']),
        C.sous('Externaliser : avantages et limites',
               notion('La logique des nœuds de contrats conduit à une question pratique : '
                      'jusqu’où externaliser ? Les avantages sont la réduction des coûts '
                      'fixes, l’accès à des spécialistes plus productifs, la flexibilité et '
                      'la concentration sur le cœur de métier.',
                      dist=('Externalisation et délocalisation',
                            'L’externalisation confie une activité à une autre entreprise, '
                            'éventuellement voisine ; la délocalisation déplace une '
                            'activité à l’étranger, éventuellement en la conservant dans le '
                            'groupe. Les deux peuvent se combiner, mais les mécanismes '
                            'économiques diffèrent.'),
                      ex='Les limites sont celles de Williamson : perte de maîtrise '
                         'technique, dépendance à un fournisseur, coûts de coordination et '
                         'de contrôle, risque sur la qualité. S’y ajoutent les coûts liés '
                         'aux salariés, que l’externalisation déplace sans toujours les '
                         'supprimer.'),
               'La logique des n uds de contrats'),
    ))

# ======================================== 6. pouvoir de marché
C.zone('Pouvoir de marche abus de position dominante et differenciation')
C.branche(
    'Pouvoir de marché et abus de position dominante',
    partie(
        'Avoir du pouvoir de marché n’est pas interdit : en abuser l’est. Cette partie '
        'établit la distinction, énumère les formes d’abus, puis remonte aux sources du '
        'pouvoir : concentration, différenciation, discrimination tarifaire.',
        ['La distinction entre position dominante et abus vient d’abord : elle est '
         'juridiquement décisive.',
         'Les formes d’abus suivent, dont les prix prédateurs.',
         'Les sources du pouvoir de marché expliquent d’où il vient.',
         'La différenciation, la concurrence monopolistique et la tarification '
         'différentielle concluent.']),
    'Pouvoir de marche abus de position dominante et differenciation',
    schemas=['s6'],
    sous=(
        C.sous('Position dominante et abus',
               notion('La position dominante n’est pas condamnée : une entreprise peut '
                      'légitimement dominer un marché si elle le doit à son efficacité, à '
                      'son innovation ou à la préférence des consommateurs. C’est l’abus de '
                      'position dominante qui est sanctionné.',
                      dist=('Dominer et abuser',
                            'La domination est un état, constaté par des parts de marché et '
                            'par la capacité à se comporter indépendamment des concurrents. '
                            'L’abus est un comportement : utiliser cette position pour '
                            'évincer des concurrents ou exploiter des clients autrement que '
                            'par les mérites de l’offre.'),
                      ex='La conséquence pratique est importante : les autorités ne '
                         'démantèlent pas une entreprise parce qu’elle est grande, elles '
                         'sanctionnent des pratiques. D’où la difficulté de l’exercice, '
                         'puisqu’il faut prouver que le comportement n’était pas une '
                         'concurrence normale.'),
               'Position dominante et abus de position dominante'),
        C.sous('Les prix prédateurs et les autres abus',
               meca('Les prix prédateurs sont l’abus le plus caractéristique : vendre en '
                    'dessous du coût pour éliminer un concurrent, puis remonter les prix. '
                    'Le mécanisme n’est rentable que si la seconde phase est possible.',
                    [('L’entreprise dominante baisse ses prix sous son coût.',
                      'Parce qu’elle peut supporter des pertes que son concurrent, plus '
                      'petit, ne peut pas supporter.'),
                     ('Le concurrent est contraint de sortir du marché.',
                      'Parce qu’il ne peut pas vendre à perte durablement, faute de '
                      'réserves ou d’activités rentables ailleurs.'),
                     ('L’entreprise remonte ensuite ses prix.',
                      'Parce qu’elle est redevenue seule : la perte initiale était un '
                      'investissement.'),
                     ('Les pertes consenties sont récupérées.',
                      'Parce que les profits de monopole ultérieurs les compensent : c’est '
                      'la condition de rationalité de la stratégie.')],
                    'La pratique est donc doublement anticoncurrentielle : elle élimine un '
                    'concurrent, et elle dissuade les entrées futures, puisque tout '
                    'entrant anticipe le même traitement. Les autres formes d’abus relevées '
                    'par le cours sont les ventes liées, les refus de vente, les remises '
                    'fidélisantes, et l’exploitation d’un avantage historique.',
                    hyp=['Si l’entrée reste facile après l’éviction, la remontée des prix '
                         'rappelle des concurrents et la prédation n’est pas rentable : '
                         'les barrières à l’entrée en sont la condition.',
                         'Si la baisse de prix correspond réellement à une baisse de coût, '
                         'ce n’est pas une prédation mais une concurrence par les prix : '
                         'c’est pourquoi la preuve est difficile.'],
                    pts=['Vendre sous le coût pour évincer, puis remonter les prix.',
                         'La prédation suppose des barrières à l’entrée pour être '
                         'rentable.',
                         'Autres abus : ventes liées, refus de vente, remises '
                         'fidélisantes.']),
               'Les prix predateurs'),
        C.sous('La différenciation des produits',
               notion('La différenciation est une source majeure de pouvoir de marché : en '
                      'rendant son produit différent de celui des concurrents, une '
                      'entreprise se soustrait partiellement à la concurrence par les prix.',
                      dist=('Différenciation verticale et horizontale',
                            'La différenciation verticale porte sur la qualité : tous les '
                            'consommateurs classent les produits dans le même ordre, et '
                            'paient plus cher pour mieux. La différenciation horizontale '
                            'porte sur la variété : les consommateurs n’ont pas le même '
                            'classement, parce que leurs goûts diffèrent.'),
                      ex='La concurrence monopolistique est le modèle qui en rend compte : '
                         'des entreprises nombreuses vendent des produits différenciés, de '
                         'sorte que chacune est en situation de petit monopole sur sa '
                         'variété, tout en subissant la concurrence des autres variétés.',
                      note='La différenciation explique que le pouvoir de marché ne se lise '
                           'pas seulement dans la concentration : un marché peu concentré '
                           'peut comporter des pouvoirs de marché locaux, et un marché '
                           'concentré rester contestable.'),
               'La differenciation des produits', depuis=1600),
        C.sous('Le monopole discriminant',
               meca('Le monopole discriminant pratique la tarification différentielle : '
                    'vendre le même bien à des prix différents selon les clients. La '
                    'logique repose entièrement sur l’élasticité-prix.',
                    [('Le monopoleur identifie des groupes de clients distincts.',
                      'Parce que la discrimination suppose de pouvoir les séparer et '
                      'd’empêcher la revente entre eux.'),
                     ('Il estime l’élasticité-prix de chaque groupe.',
                      'Parce que c’est elle qui dit combien chacun est prêt à payer avant '
                      'de renoncer.'),
                     ('Il fixe un prix élevé au groupe à demande rigide.',
                      'Parce que celui-ci ne renoncera pas : la hausse de prix accroît la '
                      'recette.'),
                     ('Il fixe un prix bas au groupe à demande élastique.',
                      'Parce que celui-ci n’achèterait pas au prix élevé : un prix bas '
                      'ajoute une vente qui n’aurait pas eu lieu.')],
                    'Le résultat est une recette totale supérieure à celle d’un prix '
                    'unique. C’est pourquoi la tarification différentielle n’est pas '
                    'toujours condamnée : en servant des clients qui, au prix unique, '
                    'n’auraient pas acheté, elle peut élargir l’accès au bien — tarifs '
                    'réduits pour les étudiants, les retraités, les heures creuses.',
                    hyp=['Si les groupes peuvent revendre entre eux, l’arbitrage détruit la '
                         'discrimination : l’étanchéité des segments est la condition '
                         'nécessaire.',
                         'Si la discrimination évince des concurrents plutôt que d’élargir '
                         'l’accès, elle devient un abus : le critère est l’effet sur la '
                         'concurrence et sur le consommateur.'],
                    pts=['Même bien, prix différents selon les groupes.',
                         'Le critère est l’élasticité-prix de chaque segment.',
                         'Elle peut élargir l’accès au bien, donc n’est pas toujours '
                         'condamnée.']),
               'Le monopole discriminant et la tarification differentielle',
               schemas=['s6']),
    ))

# ======================================== 7. cartels
C.zone('Les cartels et les ententes')
C.branche(
    'Cartels et ententes',
    partie(
        'L’entente est l’alternative à la concurrence : au lieu de se battre, les '
        'entreprises s’accordent. Mais le cartel est structurellement instable, et toutes '
        'les ententes ne sont pas illégales.',
        ['Collusion, entente et cartel sont d’abord distingués.',
         'Emmanuel Combe en donne les caractéristiques empiriques.',
         'Le dilemme du prisonnier explique l’instabilité des cartels, et fonde la '
         'procédure de clémence.',
         'Les ententes licites concluent : technologiques et verticales.']),
    'Les cartels et les ententes',
    schemas=['s7'],
    sous=(
        C.sous('Collusion, entente, cartel',
               notion('La collusion désigne toute coordination des comportements entre '
                      'concurrents. L’entente est un accord, explicite ou tacite. Le cartel '
                      'est une entente organisée et durable, portant typiquement sur les '
                      'prix, les quantités, la répartition des marchés ou des clients.',
                      dist=('Entente explicite et collusion tacite',
                            'L’entente explicite repose sur un accord démontrable — '
                            'réunions, échanges, documents. La collusion tacite résulte '
                            'd’un parallélisme de comportements sans accord prouvé : chacun '
                            'anticipe la réaction des autres et s’abstient de baisser ses '
                            'prix. La seconde est économiquement équivalente et '
                            'juridiquement beaucoup plus difficile à sanctionner.'),
                      ex='Emmanuel Combe a étudié empiriquement les cartels : leurs '
                         'caractéristiques récurrentes sont un nombre limité de '
                         'participants, un produit homogène, une demande peu élastique, et '
                         'une surveillance mutuelle organisée.'),
               'Collusion entente et cartel'),
        C.sous('L’instabilité des cartels',
               meca('Le cartel est structurellement instable, et le dilemme du prisonnier '
                    'en donne la raison. La matrice des gains montre que chaque membre a '
                    'intérêt à tricher, quelle que soit la conduite des autres.',
                    [('Le cartel fixe un prix élevé et des quotas de production.',
                      'Parce que la restriction de l’offre élève le prix et le profit '
                      'collectif.'),
                     ('Chaque membre a intérêt à produire plus que son quota.',
                      'Parce qu’il vend au prix élevé maintenu par les autres : son profit '
                      'individuel augmente.'),
                     ('Si tous trichent, le prix s’effondre.',
                      'Parce que l’offre totale dépasse ce que le prix élevé supposait : '
                      'chacun se retrouve moins bien qu’avec le cartel.'),
                     ('Le cartel doit donc surveiller et sanctionner ses membres.',
                      'Parce que sans mécanisme de contrôle, la défection est la stratégie '
                      'rationnelle.')],
                    'On obtient le paradoxe du cartel : collectivement préférable à la '
                    'concurrence pour ses membres, il est individuellement rationnel de le '
                    'rompre. C’est précisément ce que la procédure de clémence exploite : '
                    'en offrant une immunité ou une réduction de sanction au premier qui '
                    'dénonce, les autorités transforment la suspicion mutuelle en incitation '
                    'à parler.',
                    hyp=['Si le cartel peut détecter la triche rapidement et punir '
                         'crédiblement, il devient stable : la surveillance mutuelle est '
                         'la condition de sa durée.',
                         'Si le jeu est répété indéfiniment, la coopération peut se '
                         'maintenir par la menace de représailles futures.'],
                    pts=['Chaque membre gagne à tricher : la défection est rationnelle.',
                         'Paradoxe du cartel : collectivement bon, individuellement '
                         'fragile.',
                         'La procédure de clémence exploite cette instabilité.']),
               'L instabilite des cartels le dilemme du prisonnier',
               schemas=['s7']),
        C.sous('Les ententes licites',
               notion('Toutes les ententes ne sont pas illégales : certaines sont autorisées '
                      'parce que leurs gains d’efficacité compensent la restriction de '
                      'concurrence. Le cours distingue les ententes technologiques et les '
                      'ententes verticales.',
                      dist=('Entente horizontale et entente verticale',
                            'L’entente horizontale réunit des concurrents directs et vise '
                            'presque toujours à restreindre la concurrence : elle est '
                            'suspecte par nature. L’entente verticale lie un producteur à '
                            'ses distributeurs et peut être justifiée — garantir la qualité '
                            'du service, protéger une image, organiser un réseau.'),
                      ex='Les ententes technologiques — mise en commun de brevets, '
                         'normalisation, recherche conjointe — sont tolérées parce qu’elles '
                         'permettent des innovations qu’aucun acteur ne financerait seul, et '
                         'parce que la normalisation profite aux consommateurs par '
                         'l’interopérabilité.',
                      note='Le cas du commerce en ligne et des pure players illustre la '
                           'difficulté contemporaine : les restrictions de vente en ligne '
                           'imposées par un producteur à ses distributeurs peuvent protéger '
                           'un réseau sélectif légitime ou cloisonner le marché, et la '
                           'preuve du parallélisme des comportements reste le point le plus '
                           'difficile pour les autorités.'),
               'Toutes les ententes ne sont pas illegales'),
    ))

# ======================================== 8. barrières à l'entrée
C.zone('Les barrieres a l entree definition generale')
C.branche(
    'Barrières à l’entrée et marchés contestables',
    partie(
        'Le pouvoir de marché ne dure que si l’entrée est entravée. Cette partie recense '
        'les barrières — de coût, technologiques, stratégiques, réglementaires — puis '
        'expose la théorie des marchés contestables, qui déplace le critère de jugement.',
        ['La définition générale et les coûts fixes viennent d’abord.',
         'Les barrières technologiques suivent : avance, brevets, monopole naturel, '
         'effets de réseau.',
         'Les barrières stratégiques et réglementaires complètent le recensement.',
         'La théorie des marchés contestables conclut : ce qui compte est la libre '
         'entrée, non le nombre d’acteurs.']),
    'Les barrieres a l entree definition generale',
    schemas=['s8'],
    sous=(
        C.sous('Les barrières de coût et technologiques',
               notion('Une barrière à l’entrée est tout élément qui rend l’entrée d’un '
                      'nouveau concurrent difficile ou non rentable. Les coûts fixes en '
                      'sont la forme la plus simple : il faut engager une dépense '
                      'considérable avant la première vente.',
                      dist=('Barrière tolérée et barrière condamnable',
                            'Les coûts fixes constituent une barrière tolérée par la '
                            'théorie économique : ils ne résultent d’aucun comportement '
                            'fautif, mais de la technique. Les barrières stratégiques — '
                            'prix prédateurs, accords d’exclusivité — résultent d’un '
                            'comportement et sont condamnables.'),
                      ex='Les barrières technologiques sont de trois sortes : l’avance '
                         'technologique accumulée, les brevets qui protègent légalement '
                         'l’innovation, et le monopole naturel lorsque les rendements '
                         'croissants rendent la duplication absurde. S’y ajoutent les '
                         'effets de réseau et l’avantage du premier entrant, qui rendent la '
                         'position du pionnier difficilement contestable.'),
               'Les barrieres a l entree definition generale'),
        C.sous('Les barrières stratégiques et réglementaires',
               notion('Les barrières stratégiques sont érigées par l’entreprise en place : '
                      'prix prédateurs, qui constituent une atteinte double à la '
                      'concurrence — éviction du présent et dissuasion de l’avenir — et '
                      'accords d’exclusivité, qui réservent les distributeurs ou les '
                      'fournisseurs.',
                      dist=('Barrière réglementaire et protection légitime',
                            'Une réglementation peut protéger un intérêt public — sécurité, '
                            'santé, qualification professionnelle — tout en restreignant '
                            'l’entrée. Les professions réglementées en sont l’exemple : la '
                            'barrière est réelle, sa justification discutée.'),
                      ex='L’ubérisation est ambivalente, et le cours le souligne : elle '
                         'conteste des rentes protégées par la réglementation, ce qui '
                         'profite aux consommateurs, mais contourne aussi des protections '
                         'du travail et des exigences de qualification.'),
               'Les barrieres reglementaires et institutionnelles'),
        C.sous('Les marchés contestables',
               auteur('Baumol, Panzar et Willig formulent la théorie des marchés '
                      'contestables : ce qui discipline une entreprise n’est pas le nombre '
                      'de concurrents présents, mais la possibilité d’une entrée.',
                      'Un marché est contestable lorsque l’entrée et la sortie sont libres '
                      'et sans coût irrécupérable. Dans ce cas, un monopole lui-même est '
                      'contraint de se comporter comme en concurrence : s’il fixe un prix '
                      'excessif, un entrant peut s’installer, prendre le marché et '
                      'repartir — c’est la stratégie dite du hit and run. La seule menace '
                      'de cette entrée suffit à maintenir le prix au niveau concurrentiel. '
                      'Le critère pertinent devient donc la contestabilité, et non la '
                      'structure observée.',
                      'La portée pratique est considérable : elle déplace la politique de '
                      'concurrence de la surveillance des parts de marché vers la '
                      'suppression des barrières à l’entrée. C’est la vision moderne de la '
                      'libre entrée, et c’est elle qui fonde l’approche élargie de la '
                      'concurrence défendue par Emmanuel Combe.',
                      pts=['Baumol, Panzar et Willig : la contestabilité.',
                           'Hit and run : entrer, prendre le marché, repartir.',
                           'La menace d’entrée suffit à discipliner le prix.'],
                      note='La condition est exigeante : il faut qu’il n’existe aucun coût '
                           'irrécupérable à l’entrée, ce qui est rare dès qu’il y a des '
                           'investissements spécifiques. Les coûts fixes non récupérables '
                           'sont donc la vraie barrière.'),
               'La theorie des marches contestables',
               schemas=['s8']),
    ))

# ======================================== 9. SCP
C.zone('La naissance de l economie industrielle')
C.branche(
    'Le modèle SCP et les deux approches de la concurrence',
    partie(
        'L’économie industrielle propose un cadre d’analyse — structure, comportement, '
        'performance — dont les limites conduisent à deux conceptions opposées de la '
        'concurrence et de sa politique.',
        ['La naissance de l’économie industrielle pose le cadre.',
         'Le modèle SCP et ses trois dimensions fournissent la grille.',
         'L’indice de Lerner mesure le pouvoir de marché, et les limites du modèle '
         'apparaissent.',
         'Combe oppose enfin l’approche standard et l’approche élargie de la '
         'concurrence.']),
    'La naissance de l economie industrielle',
    schemas=['s9'],
    sous=(
        C.sous('Le modèle SCP',
               notion('Le modèle SCP — structure, comportement, performance — est le cadre '
                      'fondateur de l’économie industrielle. Il énonce que la structure du '
                      'marché détermine les comportements des entreprises, qui déterminent '
                      'à leur tour la performance économique.',
                      dist=('Structure, comportement, performance',
                            'La structure désigne le nombre d’entreprises, la '
                            'différenciation des produits et les barrières à l’entrée. Le '
                            'comportement désigne les stratégies de prix, de produit, de '
                            'publicité, d’entente. La performance désigne les prix, les '
                            'marges, l’efficacité et l’innovation obtenues.'),
                      ex='L’indice de Lerner mesure le pouvoir de marché par l’écart entre '
                         'le prix et le coût marginal, rapporté au prix : nul en '
                         'concurrence parfaite, il croît avec le pouvoir de marché. Il '
                         'donne donc une mesure de la performance au sens du modèle.'),
               'Le modele SCP', depuis=2280),
        C.sous('Les limites du modèle SCP',
               notion('Le modèle est critiqué pour son caractère parfois trop mécanique : '
                      'la causalité va de la structure au comportement, alors que les '
                      'entreprises peuvent transformer la structure par leur stratégie.',
                      dist=('Causalité descendante et rétroaction',
                            'Dans le modèle initial, la structure est donnée et détermine '
                            'tout le reste. Or une stratégie — innovation, publicité, prix '
                            'prédateurs, fusion — modifie le nombre d’acteurs, la '
                            'différenciation et les barrières : le comportement agit sur la '
                            'structure, et la flèche se retourne.'),
                      ex='L’exemple le plus net est le numérique : une entreprise qui '
                         'investit massivement pour accumuler des utilisateurs crée '
                         'elle-même l’effet de réseau qui la protégera. La structure n’est '
                         'alors pas une donnée mais un résultat.'),
               'Les limites du modele SCP'),
        C.sous('Combe : approche standard et approche élargie',
               auteur('Emmanuel Combe distingue deux approches de la concurrence, qui '
                      'conduisent à deux politiques différentes. L’approche standard '
                      'raisonne sur la structure, l’approche élargie sur la contestabilité.',
                      'L’approche standard identifie la concurrence au nombre d’acteurs : '
                      'un marché concentré est présumé peu concurrentiel, et la politique '
                      'consiste à empêcher la concentration et à surveiller les parts de '
                      'marché. L’approche élargie objecte qu’un marché concentré peut être '
                      'très concurrentiel si l’entrée est libre, et qu’un marché atomisé '
                      'peut être peu concurrentiel si les positions sont protégées. Le '
                      'critère central devient alors la contestabilité : la question n’est '
                      'pas combien d’entreprises sont présentes, mais si une nouvelle peut '
                      'entrer. La politique de concurrence change d’objet — elle vise les '
                      'barrières plutôt que la taille.',
                      'Les nouvelles politiques de concurrence s’inspirent de cette '
                      'approche : plutôt que d’interdire la grande taille, elles imposent '
                      'l’interopérabilité, l’accès aux infrastructures essentielles et la '
                      'portabilité des données — autant de mesures qui restaurent la '
                      'contestabilité.',
                      pts=['Approche standard : la structure et les parts de marché.',
                           'Approche élargie : la contestabilité et la libre entrée.',
                           'La politique vise alors les barrières, non la taille.']),
               'Les deux approches de la concurrence selon Emmanuel Combe',
               schemas=['s9']),
    ))

# ======================================== 10. politiques de concurrence
C.zone('Le cadre legal des politiques de concurrence')
C.branche(
    'Les politiques de concurrence',
    partie(
        'Les politiques de concurrence organisent la surveillance du pouvoir de marché. '
        'Cette partie expose leurs cadres juridiques, leurs quatre domaines d’action, le '
        'problème du marché pertinent, et les instruments récents jusqu’au démantèlement.',
        ['Les cadres légaux viennent d’abord : antitrust américain, droit européen, '
         'autorités françaises.',
         'Les quatre grands domaines donnent le périmètre de l’action.',
         'Le contrôle des concentrations et le marché pertinent en montrent la '
         'difficulté.',
         'Le Digital Markets Act et le démantèlement concluent.']),
    'Le cadre legal des politiques de concurrence',
    schemas=['s10'],
    sous=(
        C.sous('Les cadres légaux',
               fait('Trois cadres se superposent. Aux États-Unis, les lois antitrust, dont '
                    'le Sherman Act de 1890, visent les trusts et les restrictions de '
                    'commerce. En Europe, le droit de la concurrence est au service du '
                    'marché commun : il traite les ententes, les abus de position '
                    'dominante, les concentrations et les aides d’État. En France, des '
                    'autorités spécialisées — Autorité de la concurrence — instruisent et '
                    'sanctionnent.',
                    'La différence d’origine éclaire la différence d’esprit. L’antitrust '
                    'américain naît d’une préoccupation politique autant qu’économique : '
                    'empêcher la concentration du pouvoir privé. Le droit européen naît '
                    'de la construction du marché commun : il s’agit d’empêcher que des '
                    'entreprises ou des États ne recloisonnent le marché unique par des '
                    'ententes ou des subventions. D’où une spécificité européenne, la '
                    'surveillance des aides d’État, qui n’a pas d’équivalent américain de '
                    'même ampleur.',
                    pts=['Sherman Act (1890) : première loi antitrust.',
                         'Europe : au service du marché commun.',
                         'Spécificité européenne : la surveillance des aides d’État.']),
               'Le cadre legal des politiques de concurrence'),
        C.sous('Les quatre domaines et le marché pertinent',
               notion('La politique de concurrence couvre quatre grands domaines : les '
                      'ententes, les abus de position dominante, le contrôle des '
                      'concentrations, et la surveillance des aides d’État. Le contrôle des '
                      'concentrations consiste à autoriser, interdire ou conditionner une '
                      'fusion avant qu’elle n’ait lieu.',
                      dist=('Contrôle a priori et sanction a posteriori',
                            'Les ententes et les abus sont sanctionnés après coup, une fois '
                            'la pratique constatée. Les concentrations sont examinées avant, '
                            'parce qu’une fusion est très difficile à défaire : c’est un '
                            'contrôle préventif, fondé sur des anticipations.'),
                      ex='Le problème du marché pertinent est la difficulté centrale : pour '
                         'dire si une entreprise est dominante, il faut d’abord définir le '
                         'marché. Définir largement — tous les transports — conduit à des '
                         'parts faibles ; définir étroitement — le train à grande vitesse '
                         'sur une ligne — conduit à des parts élevées. La décision dépend '
                         'donc de la délimitation.',
                      note='La position européenne sur les aides d’État est particulière : '
                           'une subvention nationale peut fausser la concurrence entre '
                           'États membres, et doit donc être notifiée et justifiée.'),
               'Les quatre grands domaines de la politique de concurrence'),
        C.sous('Le Digital Markets Act et le démantèlement',
               fait('Le Digital Markets Act est l’instrument européen conçu pour les '
                    'plateformes structurantes. Il vise des acteurs désignés, leur impose '
                    'des obligations et leur interdit certaines pratiques, sous peine de '
                    'sanctions proportionnelles au chiffre d’affaires mondial.',
                    'Sa logique est préventive et structurelle : plutôt que de prouver un '
                    'abus au cas par cas, ce qui prend des années, il interdit a priori des '
                    'comportements typiques — favoriser ses propres services dans ses '
                    'classements, interdire aux utilisateurs professionnels de proposer '
                    'ailleurs de meilleures conditions, empêcher l’interopérabilité, '
                    'exploiter les données des entreprises utilisatrices pour les '
                    'concurrencer. Le démantèlement reste l’arme ultime : il s’applique '
                    'aux cas extrêmes, et le cours en rappelle les précédents — la '
                    'séparation d’AT&T, la procédure contre Microsoft — ainsi que l’ironie '
                    'de l’histoire, puisque certaines refusions des années 1990 ont '
                    'reconstitué des ensembles que l’on avait séparés.',
                    pts=['DMA : obligations et interdictions a priori.',
                         'Pratiques visées : auto-préférence, entraves à '
                         'l’interopérabilité.',
                         'Démantèlement : AT&T, Microsoft — l’arme ultime.']),
               'Le DMA Digital Markets Act',
               schemas=['s10']),
    ))

# ======================================== 11. bilan
C.zone('Ce que les economistes nous apprennent sur l entreprise')
C.branche(
    'Ce que l’entreprise apprend aux économistes',
    partie(
        'La conclusion du chapitre renverse la question : qu’apprend-on sur la méthode '
        'économique en étudiant l’entreprise ? Trois constats, puis une réflexion sur la '
        'généralisation.',
        ['L’entreprise n’a pas qu’un seul objectif : le profit ne résume pas ses '
         'finalités.',
         'Elle est un lieu de coopération et de conflit à la fois.',
         'Sa rationalité est limitée, et son organisation dépend de sa taille.',
         'La force et la faiblesse de la méthode économique concluent : généraliser, et '
         'trop généraliser.']),
    'Ce que les economistes nous apprennent sur l entreprise',
    schemas=['s11'],
    sous=(
        C.sous('Coopération, conflit et objectifs multiples',
               notion('L’entreprise n’a pas qu’un seul objectif : à la maximisation du '
                      'profit s’ajoutent la croissance, la part de marché, la pérennité, la '
                      'réputation, et désormais des objectifs sociaux et environnementaux. '
                      'Elle est par ailleurs à la fois un lieu de coopération et un lieu de '
                      'conflit.',
                      dist=('Coopération et conflit',
                            'La coopération est nécessaire : produire ensemble exige de '
                            'coordonner des compétences complémentaires. Le conflit est '
                            'tout aussi structurel : le partage de la valeur ajoutée oppose '
                            'des intérêts, et les décisions arbitrent entre des objectifs '
                            'incompatibles. Les deux coexistent par nature, et non par '
                            'accident.'),
                      ex='L’élargissement des objectifs de l’entreprise rejoint ce que le '
                         'chapitre 8 établissait sur les parties prenantes : dès que l’on '
                         'reconnaît plusieurs mandants, l’objectif unique disparaît et '
                         'l’arbitrage devient inévitable.'),
               'L entreprise comme lieu de cooperation et de conflit'),
        C.sous('Simon, Taylor, Toyota : des rationalités différentes',
               auteur('Herbert Simon montre que la rationalité de l’entreprise est '
                      'limitée : l’information, le temps et les capacités de calcul étant '
                      'bornés, elle ne cherche pas la décision optimale mais une décision '
                      'satisfaisante.',
                      'La conséquence est que l’organisation compte. Si les agents étaient '
                      'parfaitement rationnels, l’organisation serait indifférente : toute '
                      'structure aboutirait à la même décision. Comme ils ne le sont pas, '
                      'la façon de répartir l’information, les décisions et le contrôle '
                      'modifie le résultat. Le cours illustre ce point par la comparaison '
                      'du taylorisme et du toyotisme, qui incarnent deux rationalités '
                      'différentes : le taylorisme concentre la décision au sommet et '
                      'prescrit l’exécution ; le toyotisme distribue l’information et '
                      'l’initiative au plus près du poste de travail. Les deux sont '
                      'rationnels, mais ne font pas la même hypothèse sur l’endroit où se '
                      'trouve le savoir utile.',
                      'La taille transforme enfin l’organisation : une petite entreprise ne '
                      's’organise pas comme une grande. Chandler en donne la formulation '
                      'classique avec l’opposition entre la forme U, unitaire et organisée '
                      'par fonctions, et la forme M, multidivisionnelle et organisée par '
                      'produits ou par marchés.',
                      pts=['Simon : rationalité limitée, décision satisfaisante.',
                           'Taylorisme et toyotisme : deux hypothèses sur le savoir '
                           'utile.',
                           'Chandler : forme U fonctionnelle, forme M '
                           'multidivisionnelle.']),
               'Herbert Simon et la rationalite limitee'),
        C.sous('La force et la faiblesse de la méthode économique',
               notion('Les économistes cherchent des régularités et construisent des '
                      'théories générales : c’est leur force, puisqu’une théorie générale '
                      'permet de prévoir et de comparer. C’est aussi leur faiblesse, '
                      'puisqu’elle risque de trop généraliser.',
                      dist=('Généraliser et trop généraliser',
                            'Généraliser consiste à dégager un mécanisme valable au-delà du '
                            'cas observé : la théorie de l’agence vaut pour toute relation '
                            'mandant-mandataire, ce qui en fait sa puissance. Trop '
                            'généraliser consiste à appliquer ce mécanisme là où ses '
                            'hypothèses ne tiennent pas — traiter une relation de travail '
                            'subordonnée comme un simple contrat entre égaux, par exemple.'),
                      ex='La théorie de l’agence est l’exemple retenu par le cours : '
                         'extrêmement féconde pour analyser la gouvernance, elle devient '
                         'réductrice si elle prétend décrire toute l’entreprise, en '
                         'laissant hors champ le pouvoir, la coopération et le sens du '
                         'travail.',
                      note='C’est pourquoi l’étude de l’entreprise est un bon révélateur de '
                           'la méthode économique : plusieurs théories concurrentes y '
                           'coexistent, chacune éclairant un aspect et aveugle sur un '
                           'autre.'),
               'La force et la faiblesse de la methode economique',
               schemas=['s11']),
    ))

# ============================================================== schémas
C.schema('s1', 'Pourquoi les entreprises grandissent', 'chaine',
         chaine([
             ('Les techniques industrielles exigent des équipements lourds',
              'Machines, énergie et bâtiments représentent des coûts fixes '
              'considérables.'),
             ('Ces coûts fixes doivent être répartis sur de grandes séries',
              'Le coût unitaire baisse avec la quantité : ce sont les économies '
              'd’échelle.'),
             ('La grande entreprise produit à moindre coût que la petite',
              'Elle atteint la taille critique que les coûts fixes imposent.'),
             ('Ses profits financent de nouveaux investissements',
              'Son accès au crédit est meilleur : la croissance s’auto-entretient.'),
             ('Sa taille lui donne un pouvoir sur le prix',
              'Elle cesse d’être price taker : elle devient price maker.'),
             ('L’analyse entre dans la concurrence imparfaite',
              'L’entreprise a désormais des stratégies : prix, produit, entrée, '
              'entente.'),
         ]),
         'Les trois premiers maillons sont techniques, les trois derniers stratégiques. Le '
         'maillon 5 est la bascule du chapitre : c’est parce que la taille confère un '
         'pouvoir sur le prix que l’entreprise devient un objet d’étude stratégique, et '
         'non un simple automate.',
         'La revolution industrielle favorise la croissance des entreprises')

C.schema('s2', 'Les trois formes de concentration', 'compare',
         compare(['Horizontale', 'Verticale', 'Conglomérale'],
                 [('Entreprises réunies',
                   ['Même stade, même secteur',
                    'Stades différents d’une même filière',
                    'Activités sans lien technique']),
                  ('Objectif',
                   ['Part de marché et économies d’échelle',
                    'Maîtrise de la filière, sécurisation des approvisionnements et '
                    'débouchés',
                    'Répartition des risques et placement des capitaux']),
                  ('Effet sur le pouvoir de marché',
                   ['Direct : moins de concurrents',
                    'Indirect : contrôle de l’accès des concurrents aux intrants',
                    'Faible sur un marché donné, fort en capacité financière']),
                  ('Explication théorique',
                   ['Économies d’échelle et coûts fixes',
                    'Coûts de transaction (Williamson)',
                    'Diversification du risque']),
                  ('Surveillance des autorités',
                   ['La plus étroite : contrôle des concentrations',
                    'Examinée pour les effets de verrouillage',
                    'Moins surveillée, sauf effets de levier financier']),
                  ]),
         'La quatrième ligne donne la clé théorique : chaque forme a son explication '
         'propre, et Williamson ne sert qu’à la verticale. Confondre les trois conduit à '
         'expliquer une fusion par un mécanisme qui ne la concerne pas.',
         'Les trois grandes formes de concentration')

C.schema('s3', 'Causes et dangers de la concentration', 'compare',
         compare(['Causes', 'Dangers'],
                 [('Dimension économique',
                   ['Économies d’échelle, innovation coûteuse, concurrence qui élimine',
                    'Prix plus élevés, innovation freinée, pression sur les '
                    'fournisseurs']),
                  ('Dimension internationale',
                   ['Mondialisation : marchés élargis, donc taille optimale plus grande',
                    'Risque fiscal : localisation des profits là où l’impôt est faible']),
                  ('Dimension numérique',
                   ['Coûts fixes élevés, coût marginal nul, effets de réseau, données',
                    'Verrouillage du marché par les effets de réseau et les données']),
                  ('Dimension politique',
                   ['Soutien public à des champions nationaux',
                    'Influence sur les règles, souveraineté numérique en jeu']),
                  ('Acteurs cités',
                   ['GAFAM, BATX, NATU',
                    'Le trust comme forme historique de l’abus']),
                  ]),
         'Lisez les deux colonnes ligne à ligne : chaque cause produit le danger en face '
         'd’elle. C’est pourquoi la politique de concurrence ne peut pas interdire la '
         'concentration sans renoncer à ses avantages — elle doit en traiter les abus.',
         'Les dangers de la concentration')

C.schema('s4', 'Intégrer ou coordonner : deux organisations', 'compare',
         compare(['Entreprise intégrée', 'Firme-réseau', 'District industriel'],
                 [('Mode de coordination',
                   ['Hiérarchie interne : la main visible',
                    'Contrats et cahiers des charges',
                    'Proximité géographique et relations informelles']),
                  ('Ce qu’elle possède',
                   ['Ses usines et ses étapes de production',
                    'La conception, la marque, la relation client',
                    'Rien en commun : des entreprises indépendantes']),
                  ('Condition de fonctionnement',
                   ['Capacité à organiser et à contrôler en interne',
                    'Interfaces standardisées et modularité du produit',
                    'Marché du travail spécialisé et circulation des savoirs']),
                  ('Avantage',
                   ['Maîtrise technique et sécurité d’approvisionnement',
                    'Flexibilité et concentration sur les activités à forte valeur',
                    'Effets d’agglomération partagés sans coût d’intégration']),
                  ('Risque',
                   ['Rigidité et coûts d’organisation croissants',
                    'Dépendance à un fournisseur, perte de savoir-faire',
                    'Spécialisation excessive du territoire']),
                  ('Référence',
                   ['Chandler', 'Production modulaire', 'Marshall']),
                  ]),
         'La troisième ligne est décisive : chaque forme a sa condition d’existence. La '
         'firme-réseau n’est possible que si les interfaces sont standardisables, sans quoi '
         'les coûts de transaction de Williamson ramènent à l’intégration.',
         'Deux formes d organisation des entreprises')

C.schema('s5', 'Pourquoi existe-t-il des entreprises ?', 'compare',
         compare(['Vision néoclassique', 'Approche contractuelle',
                  'Approche transactionnelle'],
                 [('Nature de la firme',
                   ['Un automate qui maximise le profit',
                    'Un nœud de contrats entre apporteurs de facteurs',
                    'Un mode de coordination alternatif au marché']),
                  ('Question posée',
                   ['Quelle quantité produire ?',
                    'Comment inciter chacun à l’effort ?',
                    'Faut-il faire ou faire faire ?']),
                  ('Problème central',
                   ['Aucun : l’intérieur n’est pas analysé',
                    'La mesure des contributions dans le travail en équipe',
                    'Les coûts de transaction du recours au marché']),
                  ('Auteurs',
                   ['Théorie du producteur', 'Alchian, Demsetz, théorie de l’agence',
                    'Coase, Williamson, inspiré de Simon']),
                  ('Solution avancée',
                   ['Égaliser recette marginale et coût marginal',
                    'Un moniteur, titulaire du droit au résidu',
                    'Internaliser quand les actifs sont spécifiques et l’avenir '
                    'incertain']),
                  ('Place du pouvoir',
                   ['Absente', 'Réduite à un contrat volontaire',
                    'Reconnue : la hiérarchie est un mode de gouvernance']),
                  ]),
         'La dernière ligne porte l’opposition fondamentale : la firme est-elle un marché '
         'déguisé ou autre chose que le marché ? Toute dissertation sur la firme se '
         'construit sur cette question, et les deux premières colonnes montrent pourquoi '
         'elle n’était même pas posée avant Coase.',
         'Opposition fondamentale entre les deux approches')

C.schema('s6', 'D’où vient le pouvoir de marché, et quand devient-il un abus ?', 'arbre',
         arbre('Une entreprise dispose d’un pouvoir de marché : d’où vient-il, et '
               'qu’est-ce qui serait condamnable ?',
               [('De la concentration',
                 'Peu d’entreprises sur le marché, donc moins de pression '
                 'concurrentielle. Légitime si elle vient de l’efficacité, surveillée par '
                 'le contrôle des concentrations.'),
                ('De la différenciation des produits',
                 'Verticale par la qualité, horizontale par la variété : chaque '
                 'entreprise devient un petit monopole sur sa variété. Parfaitement '
                 'légitime.'),
                ('Des barrières à l’entrée',
                 'Coûts fixes, brevets, effets de réseau, réglementation. Tolérées '
                 'lorsqu’elles résultent de la technique, condamnables lorsqu’elles sont '
                 'érigées stratégiquement.'),
                ('De la discrimination tarifaire',
                 'Prix différents selon l’élasticité de chaque segment. Non condamnée '
                 'quand elle élargit l’accès au bien, abusive quand elle évince.'),
                ('D’une entente avec les concurrents',
                 'Prix, quotas, répartition des marchés. Condamnée par principe, sauf '
                 'ententes technologiques ou verticales justifiées.'),
                ('De pratiques d’éviction',
                 'Prix prédateurs, ventes liées, refus de vente, remises fidélisantes, '
                 'accords d’exclusivité. C’est l’abus de position dominante proprement '
                 'dit.')]),
         'Les six branches se classent en deux groupes : les trois premières sont des '
         'sources structurelles, légitimes en principe ; les trois dernières sont des '
         'comportements, dont la licéité dépend de leurs effets. C’est exactement la '
         'distinction entre dominer et abuser.',
         'Les sources du pouvoir de marche')

C.schema('s7', 'Le cartel : collectivement bon, individuellement fragile', 'chaine',
         chaine([
             ('Les concurrents s’accordent sur un prix élevé et des quotas',
              'La restriction de l’offre élève le prix et le profit collectif.'),
             ('Chaque membre vend au prix élevé maintenu par les autres',
              'Son intérêt individuel est donc de produire au-delà de son quota.'),
             ('Tricher est rationnel quel que soit le choix des autres',
              'C’est la structure du dilemme du prisonnier : la défection domine.'),
             ('Si tous trichent, l’offre dépasse la demande au prix fixé',
              'Le prix s’effondre : chacun est moins bien qu’avec le cartel.'),
             ('Le cartel doit donc surveiller et sanctionner ses membres',
              'Sans mécanisme de contrôle crédible, il se défait de lui-même.'),
             ('Les autorités exploitent cette instabilité',
              'La procédure de clémence offre l’immunité au premier qui dénonce : la '
              'suspicion devient une incitation à parler.'),
         ]),
         'Le maillon 3 est la raison pour laquelle les cartels ne durent pas longtemps '
         'sans organisation. Le maillon 6 est l’instrument le plus efficace de la '
         'politique de concurrence : il ne combat pas le cartel de l’extérieur, il '
         'retourne sa logique interne contre lui.',
         'L instabilite des cartels le dilemme du prisonnier')

C.schema('s8', 'Les barrières à l’entrée : tolérées ou condamnables ?', 'compare',
         compare(['Barrières structurelles', 'Barrières stratégiques',
                  'Barrières réglementaires'],
                 [('Origine',
                   ['La technique et les coûts',
                    'Le comportement de l’entreprise en place',
                    'La loi et la réglementation']),
                  ('Exemples',
                   ['Coûts fixes, monopole naturel, effets de réseau, avantage du premier '
                    'entrant',
                    'Prix prédateurs, accords d’exclusivité, remises fidélisantes',
                    'Professions réglementées, autorisations, normes']),
                  ('Statut juridique',
                   ['Tolérées : elles ne résultent d’aucune faute',
                    'Condamnables : ce sont des abus de position dominante',
                    'Légitimes si elles protègent un intérêt public, discutées sinon']),
                  ('Réponse publique',
                   ['Régulation sectorielle, accès aux infrastructures essentielles',
                    'Sanction a posteriori, contrôle des pratiques',
                    'Réexamen périodique de la justification']),
                  ('Ce qui les affaiblit',
                   ['Le progrès technique qui réduit les coûts fixes',
                    'La vigilance des autorités et la procédure de clémence',
                    'L’ubérisation, ambivalente : elle conteste des rentes mais contourne '
                    'des protections']),
                  ]),
         'La troisième ligne est celle qui décide juridiquement. La dernière relie le '
         'tableau à la théorie des marchés contestables : tout ce qui abaisse une barrière '
         'restaure la discipline du marché, même sans augmenter le nombre d’acteurs '
         'présents.',
         'Les barrieres a l entree definition generale')

C.schema('s9', 'Le modèle SCP et sa remise en cause', 'chaine',
         chaine([
             ('La structure du marché est donnée',
              'Nombre d’entreprises, différenciation des produits, barrières à '
              'l’entrée.'),
             ('Elle détermine les comportements des entreprises',
              'Stratégies de prix, de produit, de publicité, d’entente.'),
             ('Les comportements déterminent la performance',
              'Prix, marges, efficacité, innovation : l’indice de Lerner mesure l’écart '
              'entre prix et coût marginal.'),
             ('Mais les stratégies transforment la structure',
              'Une fusion, une innovation, une campagne publicitaire modifient la '
              'concentration et les barrières.'),
             ('La causalité se retourne donc',
              'La structure n’est plus une donnée mais un résultat : le modèle est trop '
              'mécanique.'),
             ('Le critère pertinent devient la contestabilité',
              'Combe : ce n’est pas le nombre d’acteurs présents qui compte, mais la '
              'possibilité d’une entrée.'),
         ]),
         'Les trois premiers maillons sont le modèle, les trois suivants sa critique. Le '
         'maillon 6 est la conséquence pratique : la politique de concurrence cesse de '
         'viser la taille pour viser les barrières.',
         'Le modele SCP')

C.schema('s10', 'Les instruments de la politique de concurrence', 'compare',
         compare(['Ententes', 'Abus de position dominante',
                  'Contrôle des concentrations', 'Aides d’État et DMA'],
                 [('Moment de l’intervention',
                   ['A posteriori, après constatation',
                    'A posteriori, sur plainte ou enquête',
                    'A priori, avant la fusion',
                    'A priori, par notification ou obligation permanente']),
                  ('Difficulté principale',
                   ['Prouver l’accord, surtout s’il est tacite',
                    'Distinguer l’abus de la concurrence normale',
                    'Définir le marché pertinent',
                    'Apprécier la distorsion de concurrence']),
                  ('Instrument efficace',
                   ['Procédure de clémence',
                    'Sanctions proportionnelles au chiffre d’affaires',
                    'Engagements et cessions imposés',
                    'Interdictions a priori de pratiques typiques']),
                  ('Exemple du cours',
                   ['Cartel de Phoebus et obsolescence programmée',
                    'Prix prédateurs, ventes liées, refus de vente',
                    'Fusions examinées, autorisées sous conditions',
                    'Digital Markets Act, surveillance des aides d’État']),
                  ('Sanction ultime',
                   ['Amende et nullité de l’accord', 'Amende et injonctions',
                    'Interdiction de la fusion',
                    'Démantèlement : AT&T, Microsoft']),
                  ]),
         'La deuxième ligne est la plus instructive : chaque instrument bute sur un '
         'problème de preuve ou de délimitation. C’est ce qui explique le DMA — interdire '
         'a priori des pratiques typiques évite d’avoir à prouver l’abus au cas par cas.',
         'Les quatre grands domaines de la politique de concurrence')

C.schema('s11', 'Ce que l’entreprise apprend aux économistes', 'arbre',
         arbre('Étudier l’entreprise révèle autant sur la méthode économique que sur '
               'l’entreprise : qu’en retenir ?',
               [('L’entreprise n’a pas qu’un seul objectif',
                 'Profit, mais aussi croissance, part de marché, pérennité, réputation, '
                 'objectifs sociaux et environnementaux. L’objectif unique est une '
                 'simplification.'),
                ('Elle est à la fois coopération et conflit',
                 'Produire ensemble exige de coordonner ; partager la valeur ajoutée '
                 'oppose des intérêts. Les deux coexistent par nature.'),
                ('Sa rationalité est limitée',
                 'Simon : on cherche une décision satisfaisante, non optimale. C’est '
                 'pourquoi l’organisation modifie le résultat.'),
                ('Son organisation dépend de sa taille',
                 'Chandler : forme U fonctionnelle pour une activité, forme M '
                 'multidivisionnelle quand les produits et les marchés se multiplient.'),
                ('Les économistes cherchent des régularités',
                 'La force de la méthode : une théorie générale permet de prévoir et de '
                 'comparer — la théorie de l’agence vaut pour toute relation '
                 'mandant-mandataire.'),
                ('Mais ils risquent de trop généraliser',
                 'La faiblesse : appliquer un mécanisme là où ses hypothèses ne tiennent '
                 'pas, par exemple traiter la relation de travail comme un contrat entre '
                 'égaux.')]),
         'Les quatre premières branches portent sur l’objet, les deux dernières sur la '
         'méthode. Le couple final est la leçon épistémologique du chapitre : généraliser '
         'est la force de l’économie, et son risque permanent.',
         'La force et la faiblesse de la methode economique')
