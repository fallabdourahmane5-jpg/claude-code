# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 2 (clé 22)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('22',
          'Les acteurs de la mondialisation économique : FMN et États',
          'Deux acteurs se font face. La firme multinationale arbitre en permanence '
          'entre exporter, produire à l’étranger ou faire produire par d’autres ; l’État '
          'cherche à retenir la valeur sur son territoire. Le chapitre suit cette '
          'confrontation des stratégies de firmes aux politiques d’attractivité, puis à '
          'la politique industrielle et à ses formes contemporaines.',
          'Firmes multinationales et États')

# ============================================ 1. les FMN et leurs stratégies
C.zone()
C.branche(
    'Les firmes multinationales et leurs stratégies',
    partie(
        'Avant de juger les effets des firmes multinationales, il faut comprendre ce qui '
        'les fait agir. Une firme arbitre d’abord entre marché et organisation, choisit '
        'ensuite un mode d’internationalisation, un type d’investissement, et aboutit à '
        'une production fragmentée entre plusieurs pays.',
        ['On part de l’arbitrage de Coase, parce qu’il explique pourquoi la firme '
         'internalise certaines opérations plutôt que de passer par le marché.',
         'Les formes d’internationalisation en découlent : exporter, faire à l’étranger '
         'ou faire faire sont trois réponses au même arbitrage.',
         'Les logiques d’investissement direct précisent ensuite ce que la firme cherche '
         'à l’étranger : un marché ou un coût.',
         'Les chaînes de valeur mondiales en sont l’aboutissement : la production est '
         'découpée, et la valeur se concentre à ses extrémités.']),
    'Coase',
    schemas=['s1', 's2'],
    sous=(
        C.sous('Taille de la firme et coûts de transaction',
               auteur('Ronald Coase pose en 1937 la question fondatrice : pourquoi des '
                      'firmes existent-elles, plutôt qu’une multitude de contrats de '
                      'marché ? Sa réponse est que recourir au marché a un coût — trouver '
                      'le partenaire, négocier, rédiger et faire respecter le contrat — et '
                      'que la firme internalise l’opération quand ce coût dépasse celui de '
                      'l’organisation interne.',
                      'L’arbitrage est continu et réversible : la frontière de la firme se '
                      'déplace à mesure que les coûts relatifs changent. Baisse des coûts '
                      'de communication et de transport, standardisation des composants et '
                      'sécurisation des contrats internationaux abaissent le coût du '
                      'marché, ce qui pousse à externaliser et à « faire faire ». À '
                      'l’inverse, la protection d’un savoir-faire ou la difficulté à '
                      'spécifier la qualité attendue pousse à internaliser. Le critère de '
                      'Coase explique donc aussi bien l’intégration que la sous-traitance.',
                      'La taille d’une firme n’est pas une donnée technique mais le '
                      'résultat d’un arbitrage entre le coût du marché et le coût de '
                      'l’organisation : c’est le même critère qui explique qu’une firme '
                      'produise elle-même ou fasse produire ailleurs.',
                      pts=['Coase (1937) : la firme existe parce que le marché a un coût.',
                           'Shareholder value : la gestion s’oriente vers la valeur créée '
                           'pour l’actionnaire.',
                           'Stakeholder value : la responsabilité s’élargit aux parties '
                           'prenantes.']),
               'Coase'),
        C.sous('Les formes d’internationalisation',
               notion('Une firme qui veut servir un marché étranger dispose de trois '
                      'options : exporter depuis son pays, produire sur place dans une '
                      'unité qu’elle contrôle, ou faire produire par une entreprise '
                      'locale. Au sens de la CNUCED, une firme multinationale possède un '
                      'siège social dans un pays et contrôle des activités de production '
                      'dans d’autres.',
                      dist=('Les degrés de contrôle',
                            'Au-delà de 50 % du capital, la société étrangère est une '
                            'filiale ; entre 10 et 50 %, c’est une société affiliée ; '
                            'en dessous de 10 %, l’opération relève de l’investissement '
                            'de portefeuille et non de la multinationalisation.'),
                      ex='Le choix de « faire faire » n’annule pas la responsabilité : le '
                         'devoir de vigilance impose aux donneurs d’ordres de contrôler '
                         'les conditions de production de leurs sous-traitants.'),
               'CNUCED'),
        C.sous('Les logiques de l’investissement direct',
               notion('Un investissement direct à l’étranger peut prendre trois modalités : '
                      'la création ex nihilo, dite greenfield, la prise de participation ou '
                      'la fusion-acquisition. Il obéit à deux logiques distinctes. L’IDE '
                      'horizontal duplique à l’étranger une production existante pour se '
                      'rapprocher du consommateur. L’IDE vertical délocalise une étape du '
                      'processus pour en abaisser le coût.',
                      dist=('Horizontal et vertical',
                            'L’IDE horizontal répond à une logique de marché : il remplace '
                            'des exportations. L’IDE vertical répond à une logique de '
                            'coût : il crée au contraire des flux d’échanges, puisque la '
                            'pièce produite à l’étranger revient dans le processus.'),
                      ex='Michael Porter décrit en 1986 l’évolution historique des firmes, '
                         'de la firme primaire à la firme globale ; Robert Reich ajoute en '
                         '1991 la firme réseau, qui coordonne sans posséder.'),
               'greenfield',
               schemas=['s1']),
        C.sous('Les chaînes de valeur mondiales',
               meca('La décomposition internationale des processus productifs découpe la '
                    'fabrication d’un bien en étapes réparties entre plusieurs pays. '
                    'Richard Baldwin montre en 2006 que la baisse des coûts de '
                    'coordination a rendu ce découpage possible.',
                    [('La firme identifie les étapes séparables du processus.',
                      'Parce qu’une étape ne peut être délocalisée que si l’on sait en '
                      'spécifier le résultat et le contrôler à distance.'),
                     ('Chaque étape est localisée là où son coût est le plus bas.',
                      'Parce que les avantages comparatifs ne jouent plus au niveau du '
                      'produit mais au niveau de la tâche.'),
                     ('Les pays en développement accèdent à l’industrialisation par une '
                      'étape, sans maîtriser tout le processus.',
                      'Parce qu’il suffit désormais d’être compétitif sur un segment : '
                      'c’est la grande convergence décrite par Baldwin en 2016.'),
                     ('La valeur ajoutée se concentre aux extrémités de la chaîne.',
                      'Parce que la conception en amont et le service en aval sont peu '
                      'substituables, alors que l’assemblage l’est beaucoup : c’est la '
                      'courbe du sourire de Stan Shih.')],
                    'Un pays peut donc exporter beaucoup en capturant peu de valeur. Le '
                    'label « made in » perd en signification, et l’INSEE mesure la part de '
                    'valeur ajoutée réellement domestique dans les exportations.',
                    hyp=['Si les coûts de coordination remontent — tensions '
                         'géopolitiques, énergie, risque logistique — le découpage '
                         'devient moins rentable et les chaînes se raccourcissent.',
                         'Si une étape est irremplaçable, la position dans la chaîne '
                         'devient un moyen de pression : la fragmentation crée des '
                         'dépendances autant que des gains.']),
               'Baldwin',
               schemas=['s2']),
    ))

# ============================================ 2. effets des stratégies
C.zone('dumping')
C.branche(
    'Les effets des stratégies de firmes',
    partie(
        'Les stratégies des firmes ont des effets que les États subissent : concurrence '
        'jugée déloyale, recul de l’emploi industriel, chocs concentrés sur certains '
        'territoires. Cette partie examine ces effets sans les confondre, car leurs '
        'causes diffèrent et appellent des réponses différentes.',
        ['Le dumping vient d’abord : il nomme la concurrence dont la loyauté est '
         'contestée, et le droit international en donne une définition étroite.',
         'La désindustrialisation est ensuite ramenée à ses causes, dont la plupart sont '
         'internes et non commerciales.',
         'Les chocs chinois fournissent le cas d’école de l’effet commercial, mesuré par '
         'les travaux empiriques.',
         'Les gagnants et les perdants concluent, en montrant que les mêmes personnes '
         'gagnent comme consommateurs ce qu’elles perdent comme travailleurs.']),
    'dumping',
    schemas=['s3'],
    sous=(
        C.sous('Dumping et concurrence déloyale',
               notion('Le dumping au sens strict consiste à vendre à l’exportation à un '
                      'prix inférieur à celui pratiqué sur le marché intérieur. Le terme '
                      'est souvent étendu à d’autres pratiques : le dumping monétaire, qui '
                      'maintient une monnaie sous-évaluée ; les dumpings social, fiscal et '
                      'environnemental, qui tirent avantage de normes moins exigeantes.',
                      dist=('Le dumping et l’avantage comparatif',
                            'Un coût du travail plus faible n’est pas en soi du dumping : '
                            'c’est un avantage comparatif. Le dumping suppose une pratique '
                            'de prix ou une norme délibérément abaissée en dessous de ce '
                            'que l’économie pourrait soutenir.'),
                      ex='L’Organe de règlement des différends de l’OMC traite ces '
                         'contestations : seule la définition étroite y est opposable, ce '
                         'qui explique que les dumpings social ou environnemental relèvent '
                         'du débat politique plus que du droit commercial.'),
               'dumping'),
        C.sous('La désindustrialisation et ses causes',
               meca('La part de l’industrie dans l’emploi recule dans tous les pays '
                    'avancés depuis les années 1970. Attribuer ce recul au seul commerce '
                    'extérieur est l’erreur la plus courante : plusieurs causes se '
                    'cumulent, et la principale est interne.',
                    [('Les gains de productivité sont plus rapides dans l’industrie que '
                      'dans les services.',
                      'Parce que la mécanisation et l’automatisation s’y appliquent plus '
                      'facilement : produire autant demande moins d’emplois.'),
                     ('La structure de la demande se déplace vers les services.',
                      'Parce qu’à mesure que le revenu augmente, la part consacrée aux '
                      'biens diminue : c’est la loi d’Engel, prolongée par le déversement '
                      'sectoriel de Fourastié.'),
                     ('Les entreprises industrielles externalisent leurs fonctions de '
                      'service.',
                      'Parce qu’un emploi de nettoyage ou de comptabilité sorti de '
                      'l’entreprise industrielle est statistiquement reclassé dans les '
                      'services, sans qu’aucune production n’ait disparu.'),
                     ('Les délocalisations et la concurrence des importations ajoutent un '
                      'effet propre, concentré sur certains territoires.',
                      'Parce que l’effet commercial ne se répartit pas uniformément : il '
                      'frappe des bassins d’emploi spécialisés.')],
                    'La désindustrialisation est donc surtout un phénomène structurel, '
                    'auquel le commerce ajoute des chocs locaux persistants, amplifiés par '
                    'des multiplicateurs d’emploi : la perte d’un emploi industriel en '
                    'entraîne d’autres dans les services locaux.',
                    hyp=['Si l’on raisonne en valeur ajoutée plutôt qu’en emploi, le '
                         'recul de l’industrie apparaît beaucoup plus faible : la mesure '
                         'commande la conclusion.',
                         'Si la mobilité des travailleurs entre secteurs et territoires '
                         'est forte, les chocs locaux se résorbent ; El Mouhoub Mouhoud '
                         'souligne en 2017 que les effets de compensation existent, par la '
                         'compétitivité et la baisse des prix, mais qu’ils ne bénéficient '
                         'pas aux mêmes personnes.']),
               'desindustrialisation', depuis=1566),
        C.sous('Les chocs chinois',
               fait('Les travaux de David Autor et de ses coauteurs, à partir de 2013, '
                    'mesurent l’effet du premier choc chinois sur l’emploi industriel '
                    'américain : l’exposition à la concurrence chinoise explique une part '
                    'significative des pertes d’emplois, et ces pertes se révèlent '
                    'durables dans les bassins concernés. Clément Malgouyres conduit en '
                    '2018 un travail comparable pour la France.',
                    'Ces études sont décisives parce qu’elles déplacent le débat du terrain '
                    'idéologique au terrain empirique : elles ne disent pas que le commerce '
                    'détruit l’emploi en général, mais que ses effets sont concentrés et '
                    'persistants. Le deuxième choc chinois change de nature : il porte sur '
                    'la haute technologie et les industries de la transition énergétique, '
                    'et le protectionnisme américain détourne une partie des exportations '
                    'chinoises vers l’Europe.',
                    pts=['Premier choc : emplois industriels, effets locaux durables.',
                         'Deuxième choc : haute technologie et transition énergétique.',
                         'Détournement des flux chinois vers l’Europe.']),
               'Autor'),
        C.sous('Gagnants et perdants',
               notion('La mondialisation ne produit pas des gagnants et des perdants par '
                      'catégories séparées : elle traverse les mêmes individus. Lionel '
                      'Fontagné résume l’arbitrage en 2021 par l’opposition entre la '
                      'feuille de paye et le caddie — ce que l’on perd comme travailleur '
                      'exposé, on le regagne en partie comme consommateur.',
                      dist=('Nomades et sédentaires',
                            'Pierre-Noël Giraud oppose les activités nomades, '
                            'délocalisables et mises en concurrence mondiale, et les '
                            'activités sédentaires, abritées. Le clivage ne recoupe ni la '
                            'qualification ni le secteur : il porte sur l’exposition.'),
                      ex='Dans les pays en développement, l’implantation de firmes '
                         'étrangères apporte capital et transferts de technologie, mais '
                         'elle comporte deux risques : l’enfermement dans les segments de '
                         'bas de gamme et l’éviction des producteurs locaux.'),
               'Fontagne',
               schemas=['s3']),
    ))

# ============================================ 3. compétitivité et attractivité
C.zone('La recherche de la competitivite entreprises nations')
C.branche(
    'Compétitivité et politiques d’attractivité',
    partie(
        'Face aux stratégies des firmes, les États cherchent à retenir ou attirer la '
        'production. Mais la notion de compétitivité nationale est contestée dans son '
        'principe même, et la concurrence pour attirer peut se retourner contre ceux qui '
        'la mènent.',
        ['On commence par la critique de Krugman, car elle oblige à définir ce qu’on '
         'entend par compétitivité d’une nation.',
         'On distingue ensuite compétitivité-prix et compétitivité hors prix, qui '
         'n’appellent pas les mêmes politiques.',
         'L’attractivité et la concurrence fiscale concluent : chaque État a intérêt à '
         'abaisser sa fiscalité, et tous y perdent ensemble.']),
    'Krugman',
    schemas=['s4'],
    sous=(
        C.sous('La compétitivité d’une nation existe-t-elle ?',
               auteur('Paul Krugman conteste l’assimilation d’une nation à une entreprise. '
                      'Une entreprise qui perd sa compétitivité disparaît ; un pays, lui, '
                      'ne fait pas faillite : son niveau de vie dépend d’abord de sa '
                      'productivité intérieure, et non de sa position relative vis-à-vis '
                      'de ses partenaires.',
                      'Le raisonnement repose sur deux observations. D’abord, les échanges '
                      'internationaux ne sont pas un jeu à somme nulle : deux pays peuvent '
                      'améliorer simultanément leur niveau de vie, ce qui est impossible '
                      'entre deux entreprises qui se disputent un marché. Ensuite, la '
                      'part des échanges extérieurs dans l’activité reste minoritaire pour '
                      'les grandes économies, de sorte que la croissance du niveau de vie '
                      'y dépend surtout de la productivité domestique. Krugman en tire que '
                      'l’obsession de la compétitivité peut conduire à de mauvaises '
                      'politiques, centrées sur le commerce extérieur plutôt que sur la '
                      'productivité.',
                      'Raisonner sur la compétitivité d’une nation comme sur celle d’une '
                      'entreprise est une erreur d’analogie : le niveau de vie d’un pays '
                      'dépend de sa productivité, pas de sa place dans un classement.',
                      pts=['Un pays ne fait pas faillite : l’analogie avec la firme est '
                           'trompeuse.',
                           'Le commerce n’est pas un jeu à somme nulle.',
                           'La productivité intérieure commande le niveau de vie.']),
               'Krugman'),
        C.sous('Compétitivité-prix et compétitivité hors prix',
               notion('La compétitivité-prix désigne la capacité à proposer des prix plus '
                      'bas que les concurrents ; elle dépend des coûts, et notamment du '
                      'coût salarial unitaire, qui rapporte le coût du travail à la '
                      'productivité. La compétitivité hors prix désigne la capacité à '
                      'vendre malgré un prix plus élevé, grâce à la qualité, à '
                      'l’innovation, au service ou à l’image de marque.',
                      dist=('Le coût du travail et le coût salarial unitaire',
                            'Un salaire élevé n’implique pas un coût unitaire élevé : si '
                            'la productivité augmente plus vite que le salaire, le coût '
                            'par unité produite baisse. C’est le rapport, non le niveau, '
                            'qui détermine la compétitivité-prix.'),
                      ex='Le crédit d’impôt recherche et le crédit d’impôt pour la '
                         'compétitivité et l’emploi illustrent les deux voies : le premier '
                         'vise la compétitivité hors prix par l’innovation, le second la '
                         'compétitivité-prix par le coût du travail.'),
               'cout salarial unitaire'),
        C.sous('Attractivité et concurrence fiscale',
               meca('Chaque État cherche à attirer les investissements mobiles. Charles-'
                    'Albert Michalet parle dès 1999 d’une séduction des nations : les '
                    'territoires se mettent en concurrence pour accueillir la production.',
                    [('Un État abaisse son taux d’imposition pour attirer les activités '
                      'mobiles.',
                      'Parce que les bases fiscales les plus mobiles réagissent fortement '
                      'à l’écart de taux entre pays.'),
                     ('Ses partenaires subissent une perte de base et répliquent.',
                      'Parce que ne pas répondre reviendrait à laisser partir les '
                      'activités concernées.'),
                     ('Les taux baissent partout sans que les positions relatives '
                      'changent.',
                      'Parce que l’avantage recherché était relatif : il disparaît dès que '
                      'tout le monde l’obtient.'),
                     ('Les recettes publiques diminuent dans tous les pays.',
                      'Parce que la base imposable n’a pas augmenté à l’échelle mondiale : '
                      'seuls les taux ont baissé.')],
                    'La concurrence fiscale a donc la structure d’un dilemme du '
                    'prisonnier : la stratégie individuellement rationnelle conduit à un '
                    'résultat collectivement défavorable. D’où la réforme fiscale '
                    'internationale de l’OCDE, dont le pilier 2 instaure un taux minimal '
                    'de 15 %.',
                    hyp=['Si les États parviennent à coordonner leurs taux, le piège se '
                         'referme : c’est précisément ce que vise un taux plancher '
                         'commun.',
                         'Si l’attractivité dépend surtout d’infrastructures et de '
                         'compétences plutôt que de la fiscalité, l’enjeu de la '
                         'concurrence fiscale se réduit : le cours oppose les stratégies '
                         'low cost aux stratégies de qualité.']),
               'dilemme du prisonnier',
               schemas=['s4']),
    ))

# ============================================ 4. politique industrielle
C.zone('La politique industrielle et ses justifications')
C.branche(
    'La politique industrielle',
    partie(
        'La politique industrielle est le troisième registre de l’action publique, après '
        'la compétitivité et l’attractivité. Elle ne se contente pas d’améliorer '
        'l’environnement des entreprises : elle oriente la spécialisation. Cette partie '
        'en donne les justifications, les formes et les modèles contemporains.',
        ['Les justifications viennent d’abord : sans défaillance de marché identifiée, '
         'l’intervention n’a pas de fondement économique.',
         'Les formes en découlent : horizontale ou verticale, offensive ou défensive, '
         'selon que l’on vise l’environnement général ou des secteurs précis.',
         'Les modèles contemporains montrent enfin comment ces formes se combinent dans '
         'les politiques d’innovation actuelles.']),
    'La politique industrielle et ses justifications',
    schemas=['s5'],
    sous=(
        C.sous('Pourquoi intervenir ?',
               notion('Quatre arguments justifient une politique industrielle. Les '
                      'externalités positives de la recherche : une innovation bénéficie à '
                      'd’autres que celui qui l’a financée, de sorte que le marché en '
                      'produit trop peu. Les asymétries d’information, qui freinent le '
                      'financement des projets risqués et justifient le soutien au '
                      'capital-risque. Le protectionnisme éducateur des industries '
                      'naissantes, formulé par Friedrich List en 1841. La construction '
                      'dynamique des avantages comparatifs, enfin : ils se bâtissent au '
                      'lieu d’être subis.',
                      dist=('La politique industrielle et la politique de concurrence',
                            'La politique de concurrence vise à préserver un marché '
                            'ouvert ; la politique industrielle oriente la spécialisation, '
                            'quitte à soutenir des acteurs précis. Les deux peuvent entrer '
                            'en tension, par exemple lorsque la constitution d’un '
                            'champion suppose une concentration.'),
                      ex='L’argument de List ne vaut que si la protection est temporaire et '
                         'conditionnée : à défaut, elle produit une rente et décourage '
                         'l’effort qu’elle devait susciter.'),
               'List'),
        C.sous('Horizontale ou verticale ?',
               notion('Une politique industrielle horizontale améliore l’environnement '
                      'général des entreprises, sans désigner de gagnant : formation, '
                      'infrastructures, fiscalité de la recherche, simplification. Une '
                      'politique verticale cible au contraire un secteur ou une '
                      'technologie, par des subventions, des commandes publiques ou des '
                      'participations.',
                      dist=('Offensive et défensive',
                            'Le clivage horizontal-vertical porte sur le ciblage, le '
                            'clivage offensif-défensif sur l’intention : conquérir une '
                            'position nouvelle ou protéger une activité menacée. Une '
                            'politique verticale peut être de l’une ou l’autre sorte.'),
                      ex='Le filtrage des investissements étrangers et la sécurisation des '
                         'chaînes de valeur relèvent d’une politique verticale défensive : '
                         'elle ne vise pas à créer un secteur, mais à en garder le '
                         'contrôle.'),
               'politique horizontale',
               schemas=['s5']),
        C.sous('Les modèles contemporains d’innovation',
               auteur('Mariana Mazzucato soutient que l’État n’est pas seulement un '
                      'correcteur de défaillances mais un entrepreneur : il prend les '
                      'risques initiaux que le marché refuse, et finance les recherches '
                      'dont les applications ne sont pas encore identifiées.',
                      'Son argument s’appuie sur la généalogie des technologies : les '
                      'briques de base des innovations les plus rentables ont souvent été '
                      'financées sur fonds publics, bien avant toute perspective '
                      'commerciale. Le modèle DARPA en fournit la méthode : des programmes '
                      'de rupture, à haut risque, pilotés par des objectifs plutôt que par '
                      'des procédures. Philippe Aghion et Élie Cohen nuancent en '
                      'soulignant la nécessité d’articuler une impulsion descendante, qui '
                      'fixe les directions, et une dynamique ascendante, qui laisse la '
                      'concurrence sélectionner les projets.',
                      'L’État entrepreneur ne corrige pas seulement les défaillances du '
                      'marché : il prend les risques en amont que le calcul privé écarte, '
                      'à condition d’articuler le pilotage par objectifs et la sélection '
                      'concurrentielle des projets.',
                      pts=['Mazzucato : l’État prend les risques initiaux.',
                           'Modèle DARPA : programmes de rupture pilotés par objectifs.',
                           'Aghion et Cohen : articuler le descendant et l’ascendant.']),
               'Mazzucato'),
    ))

# ============================================ 5. débats contemporains
C.zone('friendshoring')
C.branche(
    'Les débats contemporains sur la souveraineté',
    partie(
        'Le retour de la politique industrielle s’accompagne d’un vocabulaire nouveau — '
        'souveraineté, relocalisation, friendshoring — et de critiques précises. Cette '
        'partie rassemble les auteurs qui permettent de discuter ces politiques plutôt '
        'que de les constater.',
        ['Guillou ouvre la discussion en montrant les limites d’une souveraineté conçue '
         'comme autosuffisance.',
         'Agarwal formalise la contrainte sous la forme d’un trilemme, ce qui oblige à '
         'choisir.',
         'Mulder et Yellen apportent la perspective historique et la version officielle '
         'de la relocalisation entre alliés.',
         'Les peurs anciennes concluent en rappelant que ce débat a déjà eu lieu.']),
    'friendshoring',
    transversal=True,
    schemas=['s6'],
    sous=(
        C.sous('Guillou : le mythe du potager',
               auteur('Sarah Guillou critique une conception de la souveraineté entendue '
                      'comme autosuffisance — l’image du potager, où l’on produirait soi-'
                      'même tout ce que l’on consomme.',
                      'Le raisonnement tient en deux objections. D’abord un argument de '
                      'coût : produire soi-même ce que l’on importait revient à renoncer '
                      'aux gains de la spécialisation, et le surcoût se répercute sur '
                      'l’ensemble de l’économie. Ensuite un argument de sécurité : '
                      'l’autosuffisance ne supprime pas la vulnérabilité, elle la déplace '
                      'vers les intrants nécessaires à la production nationale. La '
                      'souveraineté utile n’est donc pas l’autarcie mais la maîtrise des '
                      'dépendances critiques : identifier les points de passage obligés et '
                      'diversifier les sources.',
                      'La souveraineté économique ne consiste pas à tout produire mais à '
                      'identifier et sécuriser les dépendances critiques : viser '
                      'l’autosuffisance, c’est payer cher une vulnérabilité seulement '
                      'déplacée.',
                      pts=['Autosuffisance : renoncement aux gains de la spécialisation.',
                           'La vulnérabilité se déplace vers les intrants.',
                           'Objectif pertinent : diversifier les dépendances critiques.']),
               'Guillou'),
        C.sous('Agarwal : le trilemme de la politique industrielle',
               auteur('Ruchir Agarwal formule en 2023 un trilemme : une politique '
                      'industrielle ne peut pas atteindre simultanément trois objectifs — '
                      'la sécurité des approvisionnements, l’efficacité économique et le '
                      'respect des engagements internationaux.',
                      'La logique est celle de tout trilemme : chaque couple d’objectifs '
                      'est accessible, mais au prix du troisième. Sécuriser et rester '
                      'efficace suppose de subventionner massivement, donc d’entrer en '
                      'conflit avec les règles commerciales. Sécuriser en respectant ces '
                      'règles suppose d’accepter un surcoût durable, donc de renoncer à '
                      'l’efficacité. Rester efficace et respecter les règles revient à '
                      'accepter la dépendance. Le trilemme ne dit pas quelle combinaison '
                      'choisir : il interdit de prétendre les tenir toutes les trois.',
                      'Toute politique industrielle arbitre entre sécurité, efficacité et '
                      'respect des règles internationales : on ne peut pas tenir les trois, '
                      'et annoncer le contraire est un procédé rhétorique.',
                      pts=['Trois objectifs, deux accessibles au plus.',
                           'Sécurité + efficacité : conflit avec les règles.',
                           'Efficacité + règles : dépendance assumée.']),
               'Agarwal',
               schemas=['s6']),
        C.sous('Mulder : les vagues de nationalisation',
               fait('Nicholas Mulder replace les politiques actuelles dans une série '
                    'historique : les vagues de nationalisation et de reprise en main '
                    'industrielle se succèdent, généralement à la suite de chocs '
                    'géopolitiques ou de crises majeures.',
                    'La perspective historique sert d’antidote à deux illusions '
                    'symétriques. Elle interdit de présenter le retour de l’État comme une '
                    'nouveauté radicale, puisque le mouvement a des précédents nombreux. '
                    'Elle interdit aussi d’y voir un simple retour en arrière, puisque '
                    'chaque vague répond à un contexte propre et emploie des instruments '
                    'différents. L’intérêt pour la dissertation est de pouvoir dater et '
                    'comparer au lieu de commenter l’actualité.',
                    pts=['Les reprises en main industrielles suivent les chocs.',
                         'Ni nouveauté radicale, ni simple retour en arrière.',
                         'Permet de comparer des vagues plutôt que de commenter '
                         'l’actualité.']),
               'Mulder'),
        C.sous('Yellen : le friendshoring et ses limites',
               notion('Le friendshoring désigne la relocalisation des approvisionnements '
                      'auprès de pays alliés plutôt que dans le pays même. Janet Yellen en '
                      'fait un principe explicite de la politique américaine : sécuriser '
                      'les chaînes de valeur sans renoncer aux gains de la division '
                      'internationale du travail.',
                      dist=('Le reshoring et le nearshoring',
                            'Le reshoring ramène la production dans le pays, le '
                            'nearshoring la rapproche géographiquement, le friendshoring '
                            'la déplace selon un critère politique d’alliance. Les trois '
                            'ne répondent pas aux mêmes risques.'),
                      ex='La limite tient au périmètre : la liste des pays « amis » est '
                         'elle-même instable, et un approvisionnement garanti par une '
                         'alliance dépend de la durée de cette alliance.',
                      note='Le friendshoring est aussi une réponse au trilemme d’Agarwal : '
                           'il tente de concilier sécurité et efficacité, en reportant le '
                           'coût sur les règles multilatérales.'),
               'Yellen'),
        C.sous('Des peurs anciennes',
               fait('Le débat sur les délocalisations n’est pas nouveau. Le rapport '
                    'Arthuis, présenté au Sénat en 1993, annonçait entre 3 et 5 millions '
                    'd’emplois industriels français menacés par les délocalisations — ce '
                    'qui aurait signifié la disparition de l’essentiel de l’industrie '
                    'française. La même peur s’exprime aux États-Unis : lors de la '
                    'campagne de 1992, Ross Perot critique le futur ALENA en évoquant un '
                    '« bruit de succion géant » aspirant les emplois américains vers le '
                    'Mexique.',
                    'Ces précédents servent à relativiser sans nier. Ils montrent que la '
                    'crainte précède souvent le phénomène et en exagère l’ampleur '
                    'immédiate, ce qui invite à la prudence sur les prévisions actuelles : '
                    'les études empiriques ont ensuite montré que l’ampleur réelle des '
                    'délocalisations était beaucoup plus limitée. Mais ils rappellent '
                    'aussi que les effets réels, lorsqu’ils se sont matérialisés, ont été '
                    'concentrés sur des territoires précis — ce que les travaux d’Autor '
                    'ont établi vingt ans plus tard.',
                    pts=['Rapport Arthuis, 1993 : 3 à 5 millions d’emplois annoncés comme '
                         'menacés.',
                         'Ross Perot, 1992 : le « bruit de succion géant » vers le '
                         'Mexique.',
                         'La crainte précède le phénomène, mais les effets locaux se sont '
                         'vérifiés.']),
               'rapport Arthuis', depuis=0),
    ))

# ============================================================== schémas
C.schema('s1', 'Exporter, faire à l’étranger ou faire faire ?', 'arbre',
         arbre('Une firme veut servir un marché étranger : par quelle voie ?',
               [('Les coûts de transport et les barrières sont faibles',
                 'L’exportation suffit : la firme produit chez elle et vend à '
                 'l’étranger. C’est la configuration de la dimension internationale '
                 'décrite par Michalet.'),
                ('Il faut être proche du consommateur ou franchir une barrière '
                 'commerciale',
                 'L’investissement direct horizontal s’impose : la firme duplique sa '
                 'production sur place, ce qui remplace des exportations par de la '
                 'production locale.'),
                ('Une étape du processus coûte beaucoup moins cher ailleurs',
                 'L’investissement direct vertical découpe le processus : la firme '
                 'délocalise cette étape, ce qui crée de nouveaux flux d’échanges '
                 'intra-firme.'),
                ('Le savoir-faire est protégeable par contrat et le marché est fiable',
                 'La firme « fait faire » : sous-traitance ou licence. Le devoir de '
                 'vigilance lui laisse toutefois la responsabilité des conditions de '
                 'production.')]),
         'Chaque branche correspond à une valeur différente du critère de Coase : le '
         'coût du marché comparé au coût de l’organisation. Retenez que la quatrième '
         'branche n’exonère pas la firme : externaliser déplace la production, pas la '
         'responsabilité.',
         'faire faire')

C.schema('s2', 'La courbe du sourire : où se loge la valeur', 'chaine',
         chaine([
             ('Conception, recherche et développement',
              'Forte valeur ajoutée : l’étape est peu substituable et protégée par la '
              'propriété intellectuelle.'),
             ('Production des composants',
              'Valeur intermédiaire : des compétences spécifiques, mais plusieurs '
              'fournisseurs possibles.'),
             ('Assemblage et montage final',
              'Valeur la plus faible : l’étape est la plus substituable, et c’est elle '
              'qui est le plus souvent délocalisée.'),
             ('Logistique et distribution',
              'La valeur remonte : la maîtrise des circuits confère un pouvoir de '
              'négociation.'),
             ('Marketing, marque et services après-vente',
              'Forte valeur ajoutée : la marque et la relation client sont les actifs les '
              'moins imitables.'),
         ]),
         'Le nom vient de la forme obtenue en portant la valeur ajoutée sur un graphique '
         'suivant ces étapes : haute aux extrémités, basse au milieu. En dissertation, '
         'elle explique qu’un pays puisse exporter beaucoup en capturant peu, et pourquoi '
         'la montée en gamme consiste à se déplacer vers les extrémités.',
         'courbe du sourire')

C.schema('s3', 'Pourquoi l’emploi industriel recule : quatre causes', 'compare',
         compare(['Nature de la cause', 'Mécanisme', 'Portée'],
                 [('Gains de productivité',
                   ['Interne', 'Produire autant demande moins de travail',
                    'Toutes les économies avancées, cause principale']),
                  ('Déformation de la demande',
                   ['Interne', 'La part des services croît avec le revenu : loi d’Engel',
                    'Générale et progressive']),
                  ('Externalisation des services',
                   ['Statistique', 'Un emploi reclassé dans les services sans disparaître',
                    'Effet de mesure, non de production']),
                  ('Concurrence internationale',
                   ['Externe', 'Importations et délocalisations',
                    'Effet réel mais concentré sur certains bassins']),
                  ]),
         'Lisez la colonne « nature » : trois causes sur quatre sont internes ou '
         'statistiques. C’est l’argument à opposer à toute dissertation qui imputerait la '
         'désindustrialisation au seul commerce — sans pour autant nier la quatrième '
         'ligne, dont les travaux d’Autor ont établi la réalité locale.',
         'desindustrialisation')

C.schema('s4', 'La concurrence fiscale comme dilemme du prisonnier', 'chaine',
         chaine([
             ('Chaque État peut maintenir son taux ou l’abaisser',
              'La base fiscale la plus mobile réagit fortement aux écarts de taux.'),
             ('Abaisser est individuellement avantageux, quel que soit le choix des '
              'autres',
              'Si les autres maintiennent, on attire ; s’ils abaissent, ne pas suivre '
              'ferait perdre la base.'),
             ('Tous abaissent donc leur taux',
              'La stratégie dominante conduit chacun au même choix.'),
             ('Les positions relatives sont inchangées',
              'L’avantage recherché était relatif : il disparaît lorsqu’il est général.'),
             ('Les recettes publiques baissent partout',
              'La base imposable mondiale n’a pas augmenté : seuls les taux ont reculé.'),
             ('La coordination rétablit l’issue collectivement préférable',
              'D’où le taux minimal de 15 % du pilier 2 de la réforme de l’OCDE.'),
         ]),
         'Le schéma montre que la concurrence fiscale n’est pas une erreur de '
         'raisonnement des États, mais le résultat d’une structure d’incitations. C’est '
         'pourquoi la solution ne peut être que coopérative : le dernier maillon est la '
         'seule issue au piège décrit par les cinq premiers.',
         'dilemme du prisonnier')

C.schema('s5', 'Politique industrielle : deux axes, quatre cases', 'compare',
         compare(['Horizontale', 'Verticale'],
                 [('Logique offensive',
                   ['Formation, recherche, infrastructures pour élever le potentiel '
                    'général',
                    'Ciblage d’une technologie d’avenir : subventions, commandes '
                    'publiques, participations']),
                  ('Logique défensive',
                   ['Simplification et allègements pour limiter les départs d’activités',
                    'Filtrage des investissements étrangers, sécurisation des chaînes, '
                    'sauvetage d’un secteur']),
                  ('Justification principale',
                   ['Externalités générales, asymétries d’information',
                    'Industries naissantes, dépendances critiques']),
                  ('Risque propre',
                   ['Effet dilué et difficile à évaluer',
                    'Capture par les intérêts en place, rente durable']),
                  ]),
         'Croisez les deux premières lignes : une politique industrielle se situe '
         'toujours dans l’une des quatre cases, et le débat porte rarement sur le '
         'principe mais sur la case choisie. La dernière ligne donne l’objection à '
         'anticiper dans chaque cas.',
         'politique horizontale')

C.schema('s6', 'Le trilemme de la politique industrielle', 'arbre',
         arbre('Sécurité des approvisionnements, efficacité économique, respect des '
               'règles internationales : lesquels retenir ?',
               [('Sécurité et efficacité',
                 'Il faut subventionner massivement pour rendre la production '
                 'domestique compétitive : le conflit se déplace vers les règles '
                 'commerciales multilatérales.'),
                ('Sécurité et respect des règles',
                 'Il faut accepter un surcoût durable, répercuté sur les '
                 'consommateurs et les entreprises utilisatrices : l’efficacité est '
                 'sacrifiée.'),
                ('Efficacité et respect des règles',
                 'C’est la configuration antérieure : la dépendance aux '
                 'approvisionnements extérieurs est assumée, ce que les ruptures '
                 'récentes ont rendu politiquement difficile.'),
                ('Une voie intermédiaire : le friendshoring',
                 'Il tente de concilier sécurité et efficacité en déplaçant les '
                 'approvisionnements vers des pays alliés, mais il reporte le coût sur '
                 'les règles multilatérales et dépend de la stabilité des alliances.')]),
         'Parcourez les trois premières branches : chacune abandonne un objectif, ce qui '
         'rend le choix explicite. La quatrième est la réponse américaine, et sa '
         'faiblesse est précisément celle que le trilemme annonçait.',
         'Agarwal')
