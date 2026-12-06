# -*- coding: utf-8 -*-
"""« Visualisations stratégiques » : mise a jour des themes existants par les
chapitres 7 et 8 de deuxieme annee.

Aucune visualisation nouvelle n'est creee. Seuls les themes auxquels l'un des
deux chapitres apporte reellement un mecanisme, un auteur ou une donnee sont
completes, et toujours sur des noeuds existants : la structure graphique des
visualisations reste inchangee.

Format :
  'cle-visualisation': {
     'ch':      [27] / [28] / [27, 28],
     'lecture': [(titre, texte), ...],          # cles de lecture ajoutees
     'noeuds':  {'id-noeud': {'mec': [...], 'aut': [...], 'faits': [...],
                              'dos': [...]}, ...}
  }
"""

MAJ = {}


def v(cle, ch, lecture=None, noeuds=None):
    MAJ[cle] = {'ch': ch,
                'lecture': [[t, e] for (t, e) in (lecture or [])],
                'noeuds': noeuds or {}}


def n(mec=None, aut=None, faits=None, dos=None):
    return {'mec': [{'t': t, 'e': e} for (t, e) in (mec or [])],
            'aut': [{'n': a, 'i': i} for (a, i) in (aut or [])],
            'faits': [{'f': f, 'p': p} for (f, p) in (faits or [])],
            'dos': list(dos or [])}


# ======================================================= vz-financement
v('vz-financement', [27, 28],
  lecture=[("Réguler par statut ou par activité",
            "Le chapitre 8 de deuxième année déplace le point d’application de la régulation. Les règles de Bâle visent les banques, mais l’intermédiation financière non bancaire porte environ 51 % des actifs financiers mondiaux en 2024, et elle exerce les mêmes fonctions : transformation de maturité, transformation de liquidité, effet de levier. Réguler par statut déplace donc le risque au lieu de le réduire ; seule une supervision par activité suit le risque là où il se forme."),
           ("Efficience informationnelle n’est pas optimalité de l’allocation",
            "Deux propositions souvent confondues doivent être séparées. Au sens de Fama, l’efficience signifie que les prix reflètent l’information disponible : c’est une proposition sur l’information. Le paradoxe de Lucas montre que les capitaux ne vont pas là où ils sont rares, et les quatre difficultés propres au financement de l’innovation expliquent pourquoi des projets socialement rentables restent sans financement privé : le prix dit l’information disponible, non l’utilité sociale du projet.")],
  noeuds={
   'monnaie': n(
     mec=[("Les trois fonctions à l’échelle internationale",
           "Une monnaie internationale remplit les trois fonctions hors de son espace d’émission : unité de compte en servant à facturer, intermédiaire des échanges en servant de véhicule entre deux monnaies tierces, réserve de valeur en étant détenue par les banques centrales et les investisseurs. Une monnaie peut remplir l’une sans les autres : seul le dollar les cumule aujourd’hui.")],
     faits=[("Le dollar intervient dans environ 88 % des transactions du marché des changes et représente environ 60 % des prêts internationaux.",
             "Le premier chiffre mesure la fonction de véhicule, le second l’exposition des débiteurs : c’est ce second chiffre qui fait du dollar un enjeu prudentiel et pas seulement monétaire.")],
     dos=['n11-fonctions-monnaie', 'n21-monnaie-internationale']),
   'bc': n(
     mec=[("Un prêteur en dernier ressort international de fait",
           "Aucune institution n’exerce formellement cette fonction à l’échelle mondiale : elle est assurée par l’émetteur de la monnaie clé. Lors de la crise de 2008-2009, les lignes de swap de la Réserve fédérale ont fourni des dollars à d’autres banques centrales. Le dispositif est efficace mais discrétionnaire et sélectif, et il engendre un aléa moral.")],
     faits=[("Le filet de sécurité financier international comporte quatre niveaux : réserves nationales, swaps et prêts bilatéraux, accords régionaux comme le Mécanisme européen de stabilité, prêts du FMI et allocations de droits de tirage spéciaux.",
             "L’empilement explique que la réponse à une crise dépende autant de l’accès à un swap que de la qualité du dossier présenté au FMI.")],
     dos=['n11-preteur-dernier-ressort', 'n11-independance-bc']),
   'besoin': n(
     mec=[("Du besoin de financement au solde courant",
           "Dans le cadre simplifié, CC = S − I : un déficit courant signifie que l’investissement national excède l’épargne nationale. La décomposition X − M = (S − I) + (T − G) ajoute que le solde de la nation est la somme de celui des agents privés et de celui des administrations — d’où la possibilité d’un déficit public coexistant avec un excédent courant.")],
     faits=[("Dans les années 1960, la Corée du Sud dispose d’une épargne domestique inférieure à 10 % du PIB et emprunte chaque année l’équivalent d’environ 10 % de son PIB à l’extérieur.",
             "L’épargne extérieure peut donc financer un décollage : la question n’est pas l’existence du besoin mais la devise, la maturité et l’usage des fonds.")],
     dos=['n12-besoin-capacite', 'n20-epargne-investissement-ouverte']),
   'canaux': n(
     mec=[("Deux circuits que le décloisonnement a rapprochés",
           "Le financement direct met en relation l’émetteur et l’investisseur, sur le marché primaire pour les titres nouveaux et sur le marché secondaire pour les titres existants ; le financement intermédié passe par une banque qui collecte des dépôts et exerce la transformation de maturité. Un même placement peut désormais associer une obligation, une devise et un dérivé : la frontière est devenue analytique plutôt qu’institutionnelle.")],
     dos=['n12-financement-direct-indirect', 'n12-intermediation']),
   'efficience': n(
     mec=[("Ce que l’efficience ne dit pas",
           "Un marché efficient au sens informationnel peut parfaitement orienter l’épargne vers les actifs les plus liquides plutôt que vers les projets les plus productifs. Le paradoxe de Lucas le montre : les rendements marginaux décroissants prédisent un flux des pays riches vers les pays pauvres, et les flux observés sont bien inférieurs, le risque institutionnel et la qualité du capital humain n’étant pas compensés par le rendement attendu.")],
     aut=[("Robert Lucas",
           "En 1990, il met en évidence l’écart entre les flux de capitaux prédits par le raisonnement néoclassique et ceux que l’on observe vers les pays pauvres.")],
     faits=[("Les États-Unis représentent environ la moitié de la capitalisation boursière mondiale en 2025, avec une capitalisation supérieure à 200 % du PIB contre moins de 100 % en Europe.",
             "La profondeur des marchés est donc elle-même un déterminant de l’allocation : l’épargne mondiale se dirige vers les places où elle peut ressortir.")],
     dos=['n12-efficience', 'n12-allocation-epargne']),
   'financiarisation': n(
     mec=[("L’horizon plutôt que le volume",
           "La valeur actionnariale oriente la gestion vers le cours et les dividendes, c’est-à-dire vers une anticipation. Ce qui change pour les entreprises financées n’est pas le volume disponible mais le profil des apporteurs : la stabilité d’un financement dépend de l’horizon et de la stratégie de l’investisseur, non du montant apporté.")],
     aut=[("Henri Bourguinat",
           "Trois stades se succèdent : économie internationale d’endettement, économie internationale de marchés financiers, puis économie internationale de spéculation où les opérateurs prennent position sur les prix futurs, parfois en s’endettant."),
          ("Dominique Plihon",
           "Son analyse de 2025 porte sur la place prise par les acteurs financiers dans les décisions productives.")],
     faits=[("Les ETF indiciels dépassent 15 000 milliards de dollars d’actifs en 2025 ; on recense environ 30 000 hedge funds fin 2022, dont plus de 65 % aux États-Unis, pour plus de 5 000 milliards de dollars d’actifs fin 2024.",
             "La composition des détenteurs s’est déplacée vers des acteurs dont l’horizon est plus court, ce qui pèse sur les projets dont les résultats sont lointains.")],
     dos=['n12-financiarisation', 'n8-valeur-actionnariale', 'n26-court-long-terme']),
   'instabilite': n(
     mec=[("Trois mécanismes amplificateurs",
           "La transformation de maturité oblige à vendre dans l’urgence en cas de retrait ; la transformation de liquidité crée une vulnérabilité au retrait massif lorsque la liquidité promise excède celle des actifs ; l’effet de levier amplifie les pertes autant que les gains. Ces trois mécanismes ont aggravé la crise de 2008, et ils s’exercent aujourd’hui hors du périmètre bancaire.")],
     aut=[("Pierre-Noël Giraud",
           "La valeur d’un actif financier dépend des revenus futurs attendus : un changement d’anticipations la modifie rapidement, et le crédit amplifie cette variation.")],
     faits=[("Dans les économies émergentes, les intermédiaires financiers non bancaires réalisent environ 80 % des entrées de capitaux de portefeuille dans le périmètre considéré.",
             "La rapidité des retournements contemporains s’explique donc par la composition des flux autant que par leur montant.")],
     dos=['n12-bulles', 'n13-risque-systemique', 'n12-speculation']),
   'regulation': n(
     mec=[("Trois difficultés propres à la régulation financière",
           "Localiser les risques d’abord, car une perte se diffuse bien au-delà des emprunteurs initiaux. Réguler des produits techniques et transfrontaliers ensuite, car les expositions sont difficiles à reconstituer et les autorités se disputent les spécialistes avec les firmes. Suivre le déplacement de l’activité enfin, car un compartiment bien surveillé perd son objet si les opérations migrent ailleurs.")],
     faits=[("En 2024, l’intermédiation financière non bancaire représente 256 800 milliards de dollars sur 503 700 milliards d’actifs financiers, soit environ 51 % du total au sens large.",
             "Une majorité des actifs financiers mondiaux est donc portée par des acteurs que les règles de Bâle ne visent pas : le renforcement des banques après 2008 a déplacé l’exposition sans la réduire.")],
     dos=['n12-regulation-financiere', 'n27-regulation', 'n13-regulation-macroprudentielle']),
  })

# ======================================================= vz-crises
v('vz-crises', [28],
  lecture=[("Vulnérabilité d’abord, déclencheur ensuite",
            "Le chapitre 8 de deuxième année ajoute au cycle une distinction décisive : la vulnérabilité s’accumule pendant l’expansion — montée du levier, du crédit, de l’endettement extérieur — tandis que le déclencheur varie d’un épisode à l’autre. Les trois générations de crises de change le montrent : parité intenable chez Krugman en 1979, anticipation d’un arbitrage politique chez Obstfeld en 1994, dettes courtes en devises chez Krugman en 1998. C’est cette régularité qui rend la prévention plus efficace que le traitement.")],
  noeuds={
   'credit': n(
     mec=[("L’accélérateur financier",
           "Le crédit amplifie le cycle par la valeur des garanties : la hausse du prix des actifs augmente la capacité d’emprunt, qui soutient la demande d’actifs, qui en relève le prix. En expansion, les prêteurs desserrent leurs conditions ; au retournement, ils les durcissent au moment où le besoin est le plus grand. Un comportement procyclique accentue les phases du cycle, et il résulte d’un cadre réglementaire plutôt que d’une fatalité.")],
     faits=[("Reinhart et Rogoff rapprochent la mobilité internationale des capitaux et la fréquence des crises bancaires : les phases de forte mobilité, avant 1914 et depuis les années 1980, coïncident avec les épisodes les plus nombreux.",
             "La corrélation ne condamne pas l’ouverture : elle désigne la variable à encadrer, à savoir la structure des engagements accumulés.")],
     dos=['n13-cycle-credit', 'n12-financiarisation']),
   'limites': n(
     mec=[("Trois problèmes, trois réponses",
           "Un manque temporaire de devises appelle une liquidité de court terme, une dette insoutenable une restructuration, une fragilité persistante des réformes de structure. Prêter à un débiteur insolvable ne fait que reporter le problème, puisque la solvabilité dépend du coût du nouveau financement et du traitement de la dette existante.")],
     faits=[("Sur 131 défauts souverains depuis 1900, la croissance est inférieure de 3,6 points la première année, et la production par habitant reste inférieure d’environ 17 % à sa trajectoire estimée dix ans après.",
             "Le défaut n’est donc pas une sortie de la contrainte : son coût se compte en décennies, ce qui justifie des dispositifs préventifs plutôt que curatifs.")],
     dos=['n13-alea-moral-sauvetages', 'n13-surendettement']),
   'regime': n(
     mec=[("De la crise de cycle à la crise de régime monétaire",
           "Une crise de régime se reconnaît à ce que l’ajustement ne suffit plus : la configuration elle-même devient intenable. Le dilemme de Triffin en donne l’exemple historique le plus net — fournir au monde la liquidité dont il a besoin suppose des engagements extérieurs croissants, qui finissent par miner la confiance dans la convertibilité, et la suspension de 1971 puis le flottement en découlent.")],
     faits=[("Les crises de change se qualifient statistiquement par une dépréciation annuelle supérieure à 15 % ; le Mexique de 1994-1995 voit sa formation brute de capital reculer de 30,9 %, et la Thaïlande de 1997-1998 subit une crise jumelle.",
             "La crise jumelle associe crise bancaire et crise de change, chacune aggravant l’autre : la devise des engagements bancaires est donc une variable prudentielle autant que monétaire.")],
     dos=['n20-crise-change', 'n13-instabilite-financiere']),
  })

# ======================================================= vz-gouvernance
v('vz-gouvernance', [27, 28],
  lecture=[("Trois modes de production d’un bien public monétaire, tous incomplets",
            "Les chapitres 7 et 8 de deuxième année donnent un contenu précis à la question de la gouvernance. Le mode hégémonique, par les lignes de swap de la Réserve fédérale, est efficace mais discrétionnaire et nourrit l’aléa moral. Le mode coopératif — Gênes 1922, Londres 1933, Plaza 1985, Louvre 1987, G20 de 2009 — fonctionne lorsque les intérêts convergent et se défait sinon. Le mode institutionnel, porté par le FMI et les accords régionaux, se heurte à la contestation de sa conditionnalité et désormais à la fragmentation des créanciers.")],
  noeuds={
   'institutions': n(
     mec=[("Ce qu’un système monétaire international doit organiser",
           "Trois questions se posent à tout système : comment les parités sont déterminées, comment les déséquilibres extérieurs sont ajustés, et d’où vient la liquidité internationale. Les régimes successifs — étalon-or de 1879 à 1914, entre-deux-guerres, Bretton Woods de 1944 à 1973, flottement depuis les accords de la Jamaïque de janvier 1976 — se distinguent par leurs réponses à ces trois questions.")],
     aut=[("John Maynard Keynes",
           "Son plan proposait une chambre de compensation internationale et une unité de compte supranationale, le bancor, avec un ajustement symétrique pesant aussi sur les pays excédentaires ; c’est le plan de Harry White qui fut retenu."),
          ("Robert Triffin",
           "Fournir au monde la liquidité dont il a besoin suppose des engagements extérieurs croissants de l’émetteur, qui finissent par excéder sa contrepartie en or et par miner la confiance.")],
     dos=['n21-systeme-monetaire-international', 'n21-bretton-woods', 'n21-fmi']),
   'dollar': n(
     mec=[("Le nouveau dilemme de Triffin",
           "Le dilemme classique portait sur la quantité d’or face aux engagements extérieurs américains ; sa version contemporaine porte sur la qualité de l’actif de réserve. Fournir au monde les actifs sûrs qu’il demande suppose un endettement américain croissant, dont l’accumulation finit par peser sur la confiance accordée à ces mêmes actifs : la contradiction est interne à la fonction.")],
     faits=[("Le dollar intervient dans environ 88 % des transactions du marché des changes ; la position extérieure nette des États-Unis atteint environ − 90 % du PIB, avec un privilège de rendement évalué par Kenneth Rogoff entre 0,5 et 1 % du PIB.",
             "La domination est disproportionnée au regard du poids économique relatif des États-Unis : elle tient aux externalités de réseau et à la profondeur des marchés, non à une obligation institutionnelle.")],
     dos=['n21-hegemonie-dollar', 'n20-position-exterieure-nette']),
   'bpm': n(
     mec=[("La stabilité financière comme bien public mondial",
           "Elle présente les deux caractéristiques requises : non-excluabilité, puisque l’interconnexion fait qu’une perte née sur un segment du crédit atteint des créanciers du monde entier ; non-rivalité, puisque la protection d’un pays n’en prive aucun autre. Le paradoxe est que les instruments les plus efficaces restent nationaux — réserves, réserve obligatoire non rémunérée, plafonds sur les engagements en devises — alors que le bien à produire est collectif.")],
     dos=['n21-biens-publics-mondiaux', 'n13-risque-systemique']),
   'fragmentation': n(
     mec=[("La fragmentation des créanciers publics",
           "La coordination des restructurations se complique lorsque les prêteurs ne partagent plus un cadre commun de négociation. Certains pays recherchent ces financements parce que leurs conditions macroéconomiques peuvent être moins explicites, mais ces prêts comportent leurs propres clauses et peuvent être coûteux : la fragmentation change le titulaire de la contrainte, elle ne la supprime pas.")],
     faits=[("Selon Horn et al. (2023), la Chine a fourni plus de 170 milliards de dollars de liquidités d’urgence liées aux swaps entre 2000 et 2021 et environ 70 milliards de prêts de sauvetage ; ses créances publiques sur les émergents atteignent environ 350 milliards de dollars vers 2017 et dépassent celles des membres du Club de Paris à partir du milieu des années 2010.",
             "L’architecture issue de 1945 n’est donc plus le seul cadre de la négociation souveraine, ce qui pèse sur l’efficacité du filet de sécurité international.")],
     dos=['n17-fragmentation-geoeconomique', 'n27-dependance']),
   'multilateralisme': n(
     mec=[("Une coopération monétaire réelle mais réversible",
           "Les épisodes réussis ont en commun que l’ajustement pesait déjà sur l’acteur dominant : les accords du Plaza de septembre 1985 organisent une baisse concertée du dollar lorsque l’appréciation devient problématique pour les États-Unis eux-mêmes. Les échecs — Gênes 1922, Londres 1933 — butent sur la répartition du coût de l’ajustement. La coopération est donc moins une affaire de volonté que de convergence d’intérêts.")],
     dos=['n21-cooperation-internationale', 'n21-coordination-politiques']),
  })

# ======================================================= vz-mondialisation
v('vz-mondialisation', [27, 28],
  lecture=[("La dimension financière a sa propre histoire de régimes",
            "Les chapitres 7 et 8 de deuxième année ajoutent une périodisation que la seule ouverture commerciale ne révèle pas. La première mondialisation se déploie sous l’étalon-or, de 1879 à 1914, qui fixe les parités au prix de l’autonomie monétaire. L’hypermondialisation s’accompagne au contraire d’un flottement généralisé et d’une mobilité des capitaux qui réduit le trilemme à un dilemme. La fréquence des crises bancaires suit cette mobilité : les phases de forte ouverture financière, avant 1914 et depuis les années 1980, sont les plus instables.")],
  noeuds={
   'premiere': n(
     mec=[("L’étalon-or comme régime monétaire de la première mondialisation",
           "De 1879 à 1914, les grandes monnaies sont définies par un poids d’or et convertibles, ce qui fixe arithmétiquement les parités. L’ajustement est automatique dans le principe : un déficit extérieur provoque une sortie d’or, donc une contraction monétaire, donc une baisse des prix qui rétablit la compétitivité. Mais les banques centrales ont pu neutraliser partiellement ces effets, et la Banque d’Angleterre a joué un rôle central dans le fonctionnement effectif du système.")],
     faits=[("La discipline avait un coût réel : l’ajustement passait par la contraction de l’activité et des prix, donc par le chômage.",
             "C’est ce coût, politiquement intenable après l’extension du suffrage, qui explique l’échec des tentatives de restauration dans l’entre-deux-guerres.")],
     dos=['n21-etalon-or', 'n17-premiere-mondialisation']),
   'finance': n(
     mec=[("Le sudden stop",
           "Un sudden stop est une chute brutale des entrées de capitaux étrangers, qui peut s’accompagner d’une fuite des fonds déjà placés. En changes fixes, il impose de vendre des réserves puis de dévaluer ; en changes flottants, la dépréciation renchérit en monnaie nationale les dettes libellées en devises, dégrade les bilans et peut provoquer de nouvelles sorties.")],
     faits=[("Le dollar représente environ 60 % des prêts internationaux, et l’intermédiation financière non bancaire porte environ 51 % des actifs financiers mondiaux en 2024.",
             "La dimension financière de la mondialisation se caractérise donc par deux concentrations : celle de la devise d’endettement et celle des acteurs hors du périmètre bancaire régulé.")],
     dos=['n17-mobilite-capital', 'n12-intermediation']),
   'rodrik': n(
     mec=[("Du trilemme de Rodrik au dilemme de Rey",
           "Le triangle monétaire oppose stabilité du change, mobilité des capitaux et autonomie monétaire : deux objectifs au plus. Hélène Rey montre en 2015 que la mobilité réduit en pratique ce trilemme à un dilemme, puisque même en changes flottants l’autonomie monétaire est entamée par la transmission du cycle financier de l’émetteur de la monnaie clé.")],
     aut=[("Hélène Rey",
           "La mobilité internationale des capitaux transmet le cycle financier de l’émetteur de la monnaie clé aux autres économies : le choix du régime de change ne suffit pas à préserver l’autonomie monétaire.")],
     dos=['n20-triangle-incompatibilite', 'n15-contrainte-exterieure']),
  })

# ======================================================= vz-developpement
v('vz-developpement', [28],
  lecture=[("La devise de la dette, variable décisive du financement du développement",
            "Le chapitre 8 de deuxième année ajoute une condition que l’analyse du rattrapage laisse souvent implicite. L’épargne extérieure peut financer un décollage : la Corée du Sud des années 1960 emprunte chaque année l’équivalent d’environ 10 % de son PIB avec une épargne domestique inférieure à 10 %. Mais la même ouverture détruit lorsque la dette est libellée en devise et de maturité courte, puisque toute dépréciation alourdit le remboursement. Ce n’est pas la mobilité des capitaux qui fait le danger, c’est la structure des engagements.")],
  noeuds={
   'cercle': n(
     mec=[("Rompre le cercle par l’épargne extérieure",
           "Une épargne intérieure trop faible limite l’investissement, donc la production future, donc l’épargne disponible. L’accès aux capitaux internationaux permet de rompre la boucle, puisqu’un pays peut investir plus qu’il n’épargne et couvrir l’écart par le reste du monde — mais il contracte alors une dette dont la devise et la maturité commandent le risque.")],
     faits=[("Dans les années 1960, la Corée du Sud dispose d’une épargne domestique inférieure à 10 % du PIB et emprunte chaque année l’équivalent d’environ 10 % de son PIB ; sa croissance rapide fait ensuite diminuer son ratio d’endettement.",
             "L’endettement extérieur n’est donc pas un piège en soi : il le devient lorsque les fonds ne créent pas les revenus du remboursement.")],
     dos=['n3-cercle-vicieux', 'n12-besoin-capacite']),
   'dependance': n(
     mec=[("Deux dépendances distinctes : la devise et les créanciers",
           "La dépendance monétaire joue par la devise de la dette : emprunter dans une monnaie que l’on n’émet pas transforme toute dépréciation en alourdissement du remboursement. La dépendance envers les créanciers joue par la conditionnalité et par le moment du refinancement. Les instruments qui les réduisent diffèrent : marché obligataire intérieur pour l’une, diversification des créanciers pour l’autre.")],
     faits=[("Le Sri Lanka suspend en avril 2022 les paiements sur une partie de sa dette extérieure, les seuls intérêts absorbant plus de 70 % de ses recettes publiques ; en Afrique subsaharienne, le service de la dette atteint environ 20 % des dépenses publiques dans près de la moitié des pays.",
             "La contrainte évince les dépenses publiques ordinaires : elle prive l’État de tout arbitrage budgétaire avant même tout défaut.")],
     dos=['n3-dependance', 'n27-souverainete']),
   'ajustement': n(
     mec=[("La conditionnalité et son calibrage",
           "Les réformes demandées portent typiquement sur la base fiscale et le recouvrement, la supervision bancaire, la transparence des comptes, les règles sectorielles et un filet de protection sociale. Le rythme détermine leurs effets autant que leur contenu : en pleine récession, une hausse rapide des impôts ou une baisse des dépenses comprime la demande, reproche adressé par Krugman et Stiglitz aux programmes de 1997-1998.")],
     aut=[("John Williamson",
           "Le Consensus de Washington désigne un ensemble de recommandations élaborées en 1989 à propos de l’Amérique latine, puis l’orientation des programmes de libéralisation de cette période."),
          ("Gita Gopinath",
           "En 2019, elle soutient que des contrôles ciblés sur les flux de capitaux peuvent servir d’instrument prudentiel lorsque des financements étrangers trop faciles encouragent l’endettement.")],
     dos=['n3-ajustement', 'n3-consensus', 'n21-fmi']),
  })

# ======================================================= vz-entreprise
v('vz-entreprise', [28],
  lecture=[("La gouvernance par le cours, c’est la gouvernance par une anticipation",
            "Le chapitre 8 de deuxième année relie la gouvernance d’entreprise à l’instabilité financière. La valeur actionnariale se mesure par le cours de l’action et les dividendes ; or la valeur d’un actif financier dépend des revenus futurs attendus, de sorte qu’un changement d’anticipations la modifie rapidement et que le crédit amplifie cette variation. Le critère retenu pour décider est donc lui-même une grandeur volatile — et la stabilité du financement dépend moins du montant apporté que de l’horizon de l’apporteur.")],
  noeuds={
   'gouvernance': n(
     mec=[("Piloter par une anticipation",
           "La valeur actionnariale désigne une gestion orientée vers la valeur créée pour les actionnaires, mesurée par le cours et les dividendes. Comme cette valeur dépend des revenus futurs attendus, gouverner par le cours revient à piloter l’entreprise par une anticipation, sensible à toute révision et amplifiée par le crédit.")],
     aut=[("Pierre-Noël Giraud",
           "La valeur d’un actif financier est fondée sur les revenus futurs attendus : un changement d’anticipations la modifie rapidement, et le crédit amplifie cette variation.")],
     dos=['n8-valeur-actionnariale', 'n12-efficience']),
   'financiarisation': n(
     mec=[("Le déplacement de l’horizon",
           "Le décloisonnement a fait coexister financement direct et financement intermédié, et un même placement peut combiner une obligation, une devise et un dérivé. Ce qui change pour l’entreprise n’est pas le volume disponible mais le profil de ses apporteurs : la stabilité d’un financement dépend de l’horizon et de la stratégie de l’investisseur.")],
     faits=[("Les ETF indiciels dépassent 15 000 milliards de dollars d’actifs en 2025 ; les hedge funds comptent environ 30 000 fonds fin 2022 pour plus de 5 000 milliards de dollars d’actifs fin 2024.",
             "La composition des détenteurs s’est déplacée vers des acteurs dont l’horizon est plus court, au détriment des projets dont les résultats sont lointains.")],
     dos=['n8-financiarisation', 'n26-court-long-terme']),
   'capitalismes': n(
     aut=[("Henri Bourguinat",
           "Trois stades se succèdent : économie internationale d’endettement, où les grandes banques prêtent au-delà des frontières ; économie internationale de marchés financiers, où entreprises et États émettent des titres ; économie internationale de spéculation, où les opérateurs prennent position sur les prix futurs."),
          ("Dominique Plihon",
           "Son analyse de 2025 porte sur la place prise par les acteurs financiers dans les décisions productives.")],
     faits=[("Les fonds souverains atteignent environ 179 véhicules et plus de 16 000 milliards de dollars d’actifs ; parmi les 2 000 plus grandes entreprises mondiales, la part de celles à participation publique dominante serait passée d’environ 10 % à 20 %.",
             "Au capitalisme actionnarial se superpose donc un retour de l’État par la propriété, dont la logique peut être patrimoniale comme pour le fonds norvégien, ou stratégique.")],
     dos=['n8-capitalisme-actionnarial', 'n27-regulation']),
  })

# ======================================================= vz-court-long
v('vz-court-long', [28],
  lecture=[("L’horizon du financeur commande ce qui peut être financé",
            "Le chapitre 8 de deuxième année donne un contenu empirique à l’opposition des horizons. La stabilité d’un financement dépend du profil de l’investisseur, de son horizon et de sa stratégie ; or dans les économies émergentes les intermédiaires financiers non bancaires réalisent environ 80 % des entrées de capitaux de portefeuille. Les projets dont les bénéfices sont différés — innovation, transition écologique — sont donc structurellement défavorisés, non parce que l’épargne manque, mais parce que son horizon ne correspond pas au leur.")],
  noeuds={
   'incertitude': n(
     mec=[("Pourquoi l’innovation est difficile à financer",
           "Quatre caractéristiques se cumulent : des montants élevés, qui créent un décalage entre les besoins d’investissement et les ressources mobilisées ; des délais longs, les innovations radicales demandant parfois plusieurs années avant de dégager un rendement ; le peu de revenus établis et de garanties dont disposent les start-up ; et des externalités, une partie des bénéfices revenant à la collectivité sans être rémunérée par le marché. Le rendement privé est donc inférieur au rendement social, et des projets socialement rentables restent sans financement privé.")],
     aut=[("Joseph Schumpeter",
           "Le crédit donne à l’entrepreneur les moyens d’introduire de nouvelles combinaisons productives : la monnaie agit ainsi sur la production, contre l’hypothèse de neutralité.")],
     dos=['n12-finance-croissance', 'n4-transition']),
   'interference': n(
     mec=[("La procyclicité comme interférence du court terme",
           "L’accélérateur financier rend la finance procyclique : en expansion les prêteurs desserrent leurs conditions, au retournement ils les durcissent au moment où le besoin est le plus grand. Le court terme abîme donc le long terme par un canal précis — le financement se raréfie exactement lorsque les projets de long terme auraient besoin d’être soutenus.")],
     dos=['n13-cycle-credit', 'n12-financiarisation']),
   'arbitrages': n(
     mec=[("Corriger l’allocation sans remplacer le marché",
           "Le cours désigne deux financements complémentaires : le financement public, dont l’horizon est long et qui prend en compte les retombées collectives, et le capital-risque, par prise de participation dans de jeunes entreprises, les gains sur les projets qui réussissent compensant les pertes sur ceux qui échouent. S’y ajoutent le prêt bonifié, accordé à un taux préférentiel, et l’obligation verte, dont les fonds sont affectés à des projets présentant un bénéfice environnemental. Aucun de ces instruments ne crée d’épargne : ils en modifient l’allocation.")],
     dos=['n4-transition', 'n12-allocation-epargne']),
  })

# ======================================================= vz-polycrise
v('vz-polycrise', [27, 28],
  lecture=[("La dimension monétaire et financière de la polycrise",
            "Les chapitres 7 et 8 de deuxième année ajoutent deux fragilités structurelles aux crises recensées. Monétaire d’abord : le nouveau dilemme de Triffin veut que fournir au monde les actifs sûrs qu’il demande suppose un endettement américain croissant, qui finit par peser sur la confiance accordée à ces mêmes actifs. Financière ensuite : l’intermédiation non bancaire porte environ 51 % des actifs financiers mondiaux hors du périmètre des règles de Bâle, de sorte que le renforcement des banques après 2008 a déplacé l’exposition sans la réduire.")],
  noeuds={
   'economique': n(
     mec=[("Une vulnérabilité financière déplacée, non réduite",
           "Trois mécanismes amplificateurs — transformation de maturité, transformation de liquidité, effet de levier — avaient aggravé la crise de 2008. Ils s’exercent aujourd’hui majoritairement hors du périmètre bancaire régulé, tout en exposant les banques qui prêtent à ces fonds, détiennent leurs titres ou leur vendent des dérivés.")],
     faits=[("En 2024, l’intermédiation financière non bancaire représente 256 800 milliards de dollars sur 503 700 milliards d’actifs financiers, soit environ 51 % du total au sens large.",
             "Le risque systémique tient donc à une architecture plutôt qu’à un secteur : la finance de l’ombre n’est pas le principal risque, elle en est le principal véhicule.")],
     dos=['n13-risque-systemique', 'n12-regulation-financiere']),
   'geopolitique': n(
     mec=[("Fragmentation monétaire et fragmentation des créanciers",
           "Deux fragmentations se superposent. Monétaire : les externalités de réseau rendent coûteux le remplacement d’une monnaie dominante, de sorte qu’un système multipolaire supposerait plusieurs monnaies réunissant les quatre conditions d’Aglietta et Coudert — convertibilité, taille de l’économie émettrice, profondeur et liquidité des marchés, confiance économique, institutionnelle et politique. Des créanciers : la coordination des restructurations se complique lorsque les prêteurs ne partagent plus un cadre commun de négociation.")],
     faits=[("Les créances publiques chinoises sur les économies émergentes atteignent environ 350 milliards de dollars vers 2017 et dépassent celles des membres du Club de Paris à partir du milieu des années 2010.",
             "La dépendance ne disparaît pas avec la diversification : chaque prêteur attache ses propres clauses, et certaines sont moins explicites que d’autres.")],
     dos=['n17-fragmentation-geoeconomique', 'n21-hegemonie-dollar']),
   'gouvernance': n(
     mec=[("Un bien public mondial dont les instruments sont nationaux",
           "La stabilité financière est non excluable, puisqu’une perte née sur un segment du crédit atteint des créanciers du monde entier, et non rivale, puisque la protection d’un pays n’en prive aucun autre. Mais les instruments les plus efficaces — réserves de change, réserve obligatoire non rémunérée, plafonds sur les engagements en devises — relèvent de la décision nationale : d’où la tentation du passager clandestin.")],
     dos=['n21-biens-publics-mondiaux', 'n13-regulation-macroprudentielle']),
  })

# ======================================================= vz-firmes-etats
v('vz-firmes-etats', [28],
  lecture=[("La souveraineté se joue aussi sur la structure de la dette",
            "Le chapitre 8 de deuxième année complète l’analyse du rapport de force par une variable financière. Ce qui réduit la souveraineté d’un État endetté n’est pas le niveau de sa dette mais sa structure : une dette libellée en devise étrangère, des échéances rapprochées, des créanciers dont les conditions s’imposent au refinancement. La dette publique française est détenue à 55 % par des non-résidents mais libellée en euros ; le Japon, bien plus endetté, l’est à 87 % auprès de résidents et en monnaie nationale.")],
  noeuds={
   'souverainete': n(
     mec=[("Trois conditions de la perte de souveraineté",
           "Une dette libellée en devise étrangère, des échéances rapprochées, et des créanciers dont les conditions s’imposent au moment du refinancement. La résidence des créanciers et la devise de la dette sont deux questions distinctes : un État peut emprunter à l’étranger dans sa propre monnaie, comme la Grèce le faisait en euros, et c’est seulement l’endettement en devise qui transforme une dépréciation en alourdissement du remboursement.")],
     faits=[("La dette publique française est détenue à 55 % par des non-résidents, contre environ 30 % en moyenne de référence, 25 % aux États-Unis et 13 % au Japon.",
             "La comparaison isole la variable décisive : ce n’est pas la part des non-résidents, mais la devise de la dette et le poids de son service.")],
     dos=['n27-souverainete', 'n15-dette-publique', 'n19-souverainete-economique']),
   'filtrage': n(
     mec=[("Encadrer les entrées plutôt que les sorties",
           "Trois instruments encadrent les flux les plus volatils : la réserve obligatoire non rémunérée, qui immobilise une fraction des capitaux entrants ; la taxation de certains flux entrants, qui renchérit les placements de portefeuille ; les plafonds macroprudentiels sur les dettes en devises. Leur logique est temporelle : agir en amont limite le stock à refinancer, agir pendant la crise ne fait que gagner du temps.")],
     faits=[("Le Chili et la Colombie ont pratiqué la réserve obligatoire non rémunérée sur les capitaux entrants ; le Brésil a taxé certains flux entrants, notamment à partir de 2009.",
             "Ces expériences fondent la réhabilitation des contrôles ciblés comme instrument prudentiel chez Hélène Rey en 2015 et Gita Gopinath en 2019.")],
     dos=['n13-regulation-macroprudentielle', 'n17-mobilite-capital']),
   'arbitrage': n(
     mec=[("Un levier accessible : emprunter en monnaie nationale",
           "Une dépréciation n’augmente alors pas mécaniquement le montant dû, et les paiements dépendent moins des réserves de devises. Entre 2000 et 2024, la dette intérieure prend davantage de place dans les économies émergentes. Mais sa contribution à la stabilité dépend de la profondeur du marché, du coût des emprunts et de la capacité des banques à supporter leur exposition à l’État.")],
     dos=['n19-souverainete-economique', 'n12-actions-obligations']),
  })

# ======================================================= vz-environnement
v('vz-environnement', [28],
  lecture=[("Financer la transition : un problème d’allocation avant d’être un problème de volume",
            "Le chapitre 8 de deuxième année déplace la question du montant vers la structure. Les coûts de la transition sont immédiats et ses bénéfices différés, ce qui écarte des projets pourtant rentables à long terme ; s’y ajoutent le décalage entre les besoins d’investissement et les ressources mobilisées, et des externalités telles qu’une partie des bénéfices revient à la collectivité sans être rémunérée par le marché. Les dispositifs que le cours recense — financement public à horizon long, capital-risque, prêt bonifié, obligation verte — corrigent l’allocation sans créer d’épargne, et la Banque de France rappelle que leur crédibilité dépend de critères transparents et de la traçabilité des fonds, faute de quoi le risque d’écoblanchiment apparaît.")],
  noeuds={
   'instruments': n(
     mec=[("Orienter l’épargne, et non seulement le prix du carbone",
           "Aux instruments de prix s’ajoutent des instruments de financement : le financement public raisonne à horizon long et prend en compte les retombées collectives, le prêt bonifié accorde un taux préférentiel à une activité que l’on veut favoriser, et l’obligation verte affecte les fonds levés à des projets présentant un bénéfice environnemental. Les critères de ce qui est « vert » variant selon les pays et les instruments, la Banque de France souligne l’importance de critères transparents et de la traçabilité des fonds, sans quoi apparaît un risque d’écoblanchiment.")],
     dos=['n4-transition', 'n12-allocation-epargne']),
   'arbitrage': n(
     mec=[("L’horizon des investisseurs comme contrainte propre",
           "La stabilité d’un financement dépend du profil du créancier, de son horizon et de sa stratégie, non du montant apporté. Les investisseurs de long terme — assureurs, fonds de pension, fonds souverains patrimoniaux — supportent des rendements différés que les flux de portefeuille n’acceptent pas : la transition est donc défavorisée par la composition de l’épargne autant que par son volume.")],
     dos=['n26-court-long-terme', 'n12-finance-croissance']),
  })

# ======================================================= vz-innovation-emploi
v('vz-innovation-emploi', [28],
  lecture=[("Le crédit comme condition de l’innovation",
            "Le chapitre 8 de deuxième année ajoute la contrainte de financement à l’analyse de la destruction créatrice. Quatre caractéristiques rendent l’innovation difficile à financer : des montants élevés, des délais longs, le peu de revenus établis et de garanties dont disposent les start-up, et des externalités qui rendent le rendement privé inférieur au rendement social. C’est ce qui fonde le rôle du crédit chez Schumpeter, et celui du capital-risque et des dispositifs publics aujourd’hui.")],
  noeuds={
   'invention': n(
     mec=[("Franchir l’étape du financement",
           "Le passage de l’invention à l’innovation suppose des ressources que l’entreprise n’a pas nécessairement : une jeune entreprise sans revenus établis ni garanties ne peut par définition autofinancer son projet. Le crédit donne à l’entrepreneur les moyens d’introduire de nouvelles combinaisons productives, ce qui fait agir la monnaie sur la production contre l’hypothèse de neutralité.")],
     aut=[("Joseph Schumpeter",
           "Le crédit est la condition de l’innovation : il permet à l’entrepreneur de mobiliser des ressources avant toute épargne constituée à cette fin.")],
     dos=['n12-finance-croissance', 'n12-autofinancement']),
   'institutions': n(
     mec=[("Les dispositifs qui corrigent l’écart entre rendement privé et rendement social",
           "Le cours désigne deux financements complémentaires : le financement public, dont l’horizon est long et qui prend en compte les retombées collectives, et le capital-risque, qui prend des participations dans de jeunes entreprises, les gains sur les projets qui réussissent compensant les pertes sur ceux qui échouent. Le prêt bonifié complète le dispositif en accordant un taux préférentiel à une activité que l’on veut favoriser. Ces instruments ne créent pas d’épargne : ils en modifient l’allocation.")],
     dos=['n12-finance-croissance', 'n12-allocation-epargne']),
  })
