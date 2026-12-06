# -*- coding: utf-8 -*-
"""Deuxième année — chapitre 7 (ch. 27), troisième partie.

Changes flottants et leurs démentis, coopération monétaire, dédollarisation
et guerre des monnaies 2.0, MNBC, dysfonctionnements du SMI, suprématie du
dollar, concurrents possibles et scénarios d'avenir.
"""
from fc_base import lot, c

L = lot(27)

# ------------------------------------------------- promesses du flottement

c('Quels quatre avantages les défenseurs du flottement en attendent-ils ?',
  'La détermination du taux d’équilibre par le marché, une spéculation stabilisatrice, l’ajustement automatique des balances des paiements et l’autonomie monétaire retrouvée.',
  x='Milton Friedman en est le principal défenseur : le marché adapterait mieux les changes aux fondamentaux que les autorités.',
  t='mec', b=2512)

c('Quels deux risques le change fixe fait-il courir selon les flexibilistes ?',
  'La surévaluation, lorsque la parité dépasse la compétitivité réelle du pays, et la sous-évaluation, lorsqu’elle est maintenue artificiellement basse pour favoriser les exportations.',
  x='Le flottement supprimerait ce risque d’erreur administrative en confiant la détermination au marché.',
  t='dist', b=2487)

c('Pourquoi la spéculation est-elle censée être stabilisatrice chez Friedman ?',
  'Parce que les opérateurs corrigeraient les écarts entre le cours observé et le niveau d’équilibre, en achetant ce qui est sous-évalué et en vendant ce qui est surévalué.',
  x='En ramenant les monnaies vers leur valeur fondamentale, ils favoriseraient aussi l’ajustement des échanges internationaux.',
  t='aut', b=2493)

c('Quels démentis l’expérience postérieure à 1973 apporte-t-elle aux promesses du flottement ?',
  'Les changes connaissent d’amples fluctuations, les comportements mimétiques amplifient les variations, les déséquilibres deviennent structurels et les capitaux transmettent les chocs.',
  x='Chacun des quatre arguments flexibilistes trouve ainsi son démenti terme à terme.',
  t='mec', b=2550)

c('Quels pays illustrent la persistance des déséquilibres extérieurs sous changes flottants ?',
  'Les États-Unis par leurs déficits récurrents, l’Allemagne, le Japon et la Chine par leurs excédents durables.',
  x='Le taux de change n’a donc pas joué le rôle de variable d’ajustement automatique qu’on lui prêtait.',
  t='fait', b=2534)
c('Comment Aglietta et Coudert décrivent-ils la période ouverte par le flottement ?',
  'Comme une « orgie d’endettement », dans Le dollar et le système monétaire international (2014), qui rouvre l’ère des crises financières.',
  x='L’intensification des mouvements de capitaux et le développement de la finance mondialisée en sont les ressorts.',
  t='aut', b=2554)

c('Pourquoi les pays émergents sont-ils les plus exposés dans le nouveau régime de change ?',
  'Ils s’endettent en devises, voient leur dette extérieure s’alourdir quand leur monnaie faiblit, et subissent des sorties massives quand les taux américains montent.',
  x='Ces mouvements peuvent déboucher sur des crises de change, bancaires ou de dette souveraine.',
  t='mec', b=2558)

# -------------------------------------------------- coopération monétaire

c('Qu’est-ce qui change dans la régulation monétaire entre Bretton Woods et le SMI contemporain ?',
  'On passe de parités défendues sous contrôle des capitaux à des changes déterminés par le marché, dans un contexte de forte mobilité des investissements de portefeuille.',
  x='Sous l’ancien régime, un déficit persistant pouvait épuiser les réserves ; désormais le taux de change devient lui-même la variable d’ajustement.',
  t='dist', b=2576)

c('Pourquoi le dollar se déprécie-t-il entre 1976 et 1980 ?',
  'Les États-Unis connaissent la stagflation après les chocs pétroliers, et l’inflation réduit la compétitivité-prix de leurs entreprises.',
  x='Le recyclage des pétrodollars entretient néanmoins une demande d’actifs américains qui amortit le mouvement.',
  t='mec', b=2581)

c('Quelle conséquence internationale majeure a l’appréciation du dollar entre 1980 et 1985 ?',
  'Elle alourdit le poids des dettes libellées en dollars dans les pays en développement et contribue aux crises souveraines, dont celle du Mexique en 1982.',
  x='Paul Volcker, président de la Fed depuis 1979, mène alors une politique monétaire très restrictive contre l’inflation.',
  t='mec', b=2589)

c('Que désignent les termes de faucons et de colombes au sein d’une banque centrale ?',
  'Les premiers privilégient la lutte contre l’inflation, les seconds accordent davantage d’importance au soutien de l’activité et de l’emploi.',
  x='La Fed possède un double mandat — stabilité des prix et emploi maximal — qui rend cet arbitrage permanent.',
  t='dist', b=2590)

c('Quel est l’objet des accords du Plaza de 1985, puis du Louvre en 1987 ?',
  'Faire déprécier un dollar jugé excessivement fort en 1985, puis freiner sa baisse devenue trop ample en 1987.',
  x='Les cinq grandes puissances du G5 coordonnent leurs interventions : la coopération réussit dans les deux sens, mais reste ponctuelle.',
  t='fait', b=2595)

c('Quelles deux contraintes définissent le serpent monétaire européen de 1972 ?',
  'Le tunnel, qui limite à ± 2,25 % l’écart de chaque monnaie avec le dollar, et le serpent, qui plafonne à 2,25 % l’écart entre deux monnaies européennes.',
  x='Les accords de Bâle du 10 avril 1972 l’instituent ; la seconde contrainte équivaut à une bande de ± 1,125 % autour d’un cours central commun.',
  t='mec', b=2609)

c('Qu’apporte le Système monétaire européen de 1979 par rapport au dispositif précédent ?',
  'Il remplace la référence au dollar par l’ECU, panier de monnaies européennes, avec des marges généralement de ± 2,25 % autour des cours pivots bilatéraux.',
  x='L’objectif est de stabiliser les changes pour favoriser les échanges et l’intégration européenne.',
  t='fait', b=2616)

c('Quelle asymétrie le SME révèle-t-il au profit du mark ?',
  'L’Allemagne représente près de 30 % du PIB communautaire au début des années 1980, son inflation est plus faible et sa monnaie attire les capitaux.',
  x='Les partenaires doivent donc aligner leur politique monétaire sur la sienne pour défendre leur parité.',
  t='mec', b=2620)

c('Comment la crise du SME de 1992-1993 conduit-elle à la monnaie unique ?',
  'La libéralisation des capitaux rend les attaques spéculatives irrésistibles — la livre, attaquée notamment par George Soros, quitte le mécanisme en 1992 — et justifie le projet d’union monétaire.',
  x='Le traité de Maastricht avait déjà prévu l’Union économique et monétaire la même année.',
  t='mec', b=2630)

c('Qu’appellent Reinhart et Calvo la « peur du flottement » ?',
  'La réticence de nombreux pays en développement à laisser leur monnaie varier librement.',
  x='Certains choisissent la dollarisation : exclusive, comme en Équateur depuis 2000, ou non exclusive, comme au Cambodge.',
  t='def', b=2638)

c('Qui forge l’acronyme BRIC, et quand le groupe s’élargit-il ?',
  'Jim O’Neill, chez Goldman Sachs en 2001 ; l’Afrique du Sud rejoint le groupe en 2011, qui s’élargit de nouveau à partir de 2024.',
  x='La Chine concentre toutefois l’essentiel de la puissance industrielle, commerciale et financière de l’ensemble.',
  t='fait', b=2650)

c('Quelle part du PIB mondial les économies regroupées sous l’acronyme BRIC représentaient-elles en 1820 ?',
  '54,7 %, contre 19,5 % en 1973, selon Angus Maddison.',
  x='L’économie mondiale : une perspective millénaire (2001) montre ainsi que le rattrapage contemporain est aussi un retour.',
  t='fait', b=2654)

c('Pour quelles deux raisons les BRICS veulent-ils réduire leur dépendance au dollar ?',
  'Une raison économique, limiter la transmission des politiques monétaires américaines, et une raison géopolitique, échapper aux sanctions financières.',
  x='Une monnaie unique reste peu crédible du fait de leurs divergences structurelles et conjoncturelles.',
  t='mec', b=2660)

c('Quelles infrastructures financières la Chine développe-t-elle pour internationaliser sa monnaie ?',
  'La BAII, la Nouvelle banque de développement des BRICS, des accords de swap entre banques centrales, le système de paiements CIPS et l’initiative BRICS Pay.',
  x='CIPS offre une alternative partielle aux infrastructures dominées par l’Occident, mais BRICS Pay ne remplace pas encore SWIFT.',
  t='fait', b=2668)

# ------------------------------------------------ guerre des monnaies 2.0

c('Quelles trois formes de rivalité monétaire Boissieu et Schwartz distinguent-ils ?',
  'La guerre traditionnelle des changes, la guerre par les politiques monétaires, et la guerre 2.0 entre monnaies privées numériques et monnaies publiques.',
  x='La nouvelle guerre des monnaies (2025) montre ainsi que la rivalité s’est déplacée du taux de change vers les infrastructures de paiement.',
  t='aut', b=2685)

c('De quoi la doctrine Miran est-elle le nom aux États-Unis ?',
  'D’une stratégie utilisant la pression commerciale et monétaire pour réduire la surévaluation supposée du dollar et soutenir la réindustrialisation.',
  x='La Chine est symétriquement accusée de maintenir un yuan sous-évalué pour préserver la compétitivité de ses exportations.',
  t='def', b=2700)

c('Quels coûts une dépréciation compétitive comporte-t-elle aujourd’hui ?',
  'Le renchérissement des importations et des intrants, l’inflation importée, la perturbation des chaînes de valeur mondiales et le risque de sorties massives de capitaux.',
  x='La stratégie des années 1930 est donc beaucoup plus coûteuse dans une économie aux productions fragmentées.',
  t='mec', b=2702)

c('Qu’est-ce que le quantitative easing ?',
  'L’achat massif de titres par la banque centrale, destiné à augmenter la liquidité et à réduire notamment les taux d’intérêt à long terme.',
  x='Après 2008, la Fed abaisse ses taux jusqu’à des niveaux proches de zéro avant de recourir à ces mesures non conventionnelles.',
  t='def', b=2711)

c('Qui dénonce en 2010 une nouvelle guerre des monnaies, et pour quel motif ?',
  'Guido Mantega, ministre brésilien des Finances, parce que l’appréciation du réal provoquée par les entrées de capitaux pénalise les exportateurs.',
  x='Le Conseil d’analyse économique souligne en 2014 que ces rivalités résultent surtout de politiques monétaires aux objectifs nationaux différents.',
  t='aut', b=2715)

c('Qu’est-ce que le quantitative tightening engagé à partir de 2022 ?',
  'La réduction du bilan de la banque centrale, notamment par le non-renouvellement de certains titres arrivant à échéance.',
  x='Là où les politiques expansionnistes attiraient les capitaux vers les émergents, le resserrement provoque le mouvement inverse, tout aussi déstabilisateur.',
  t='def', b=2720)

c('Pourquoi le Bitcoin ne remplit-il qu’imparfaitement les fonctions de la monnaie ?',
  'Sa forte volatilité en fait surtout un actif spéculatif plutôt qu’un moyen de paiement ou une réserve de valeur fiable.',
  x='Son offre plafonnée à 21 millions d’unités contribue à sa rareté, mais ne garantit pas la stabilité de son prix.',
  t='mec', b=2733)

c('Quelles trois formes de confiance monétaire Aglietta et Orléan distinguent-ils ?',
  'La confiance méthodique, par anticipation de l’acceptation des autres ; la confiance hiérarchique, garantie par une institution ; la confiance éthique, fondée sur des valeurs reconnues.',
  x='La monnaie, entre violence et confiance (2002) éclaire la fragilité des cryptoactifs, dépourvus de garant institutionnel.',
  t='aut', b=2736)

c('Qu’est-ce qu’un stablecoin, et à quoi les principaux sont-ils adossés ?',
  'Un cryptoactif conçu pour maintenir une valeur stable par rapport à un actif de référence, généralement une devise ; USDT et USDC sont adossés au dollar.',
  x='Leur stabilité dépend de la qualité des réserves, de la liquidité des actifs et de la confiance dans l’émetteur.',
  t='def', b=2742)

c('Qu’est-ce que la tokenisation ?',
  'La représentation numérique d’un droit sur un actif — action, obligation, bien immobilier — au moyen de jetons enregistrés sur une infrastructure numérique.',
  x='BlackRock lance en 2024 un fonds monétaire tokenisé, qui illustre l’intérêt des grands acteurs financiers.',
  t='def', b=2757)

c('Comment les stablecoins peuvent-ils servir la puissance monétaire américaine ?',
  'Adossés au dollar, ils en étendent l’usage dans les paiements numériques et leurs émetteurs détiennent des actifs américains, ce qui soutient la demande de dette du Trésor.',
  x='Scott Bessent défend cette stratégie en 2025, et la loi GENIUS établit un cadre fédéral pour les stablecoins de paiement.',
  t='mec', b=2767)

c('Qu’appelle Éric Monnet le cryptomercantilisme ?',
  'Une stratégie combinant innovation financière privée et préservation de l’hégémonie monétaire américaine.',
  x='Sa note du Grand Continent (mars 2025) montre que les stablecoins en dollars serviraient à la fois la monnaie de réserve et la puissance financière.',
  t='aut', b=2775)

c('Quels risques le développement des stablecoins comporte-t-il ?',
  'Crises de liquidité, pertes de confiance, faillites d’émetteurs, risques de cybersécurité, absence de garantie publique et fragilisation de la souveraineté monétaire d’autres États.',
  x='Aucune protection équivalente à celle des dépôts bancaires traditionnels ne les couvre.',
  t='mec', b=2782)

c('Comment les approches européenne et américaine des cryptoactifs s’opposent-elles ?',
  'L’Union européenne encadre le secteur par le règlement MiCA et prépare un euro numérique ; les États-Unis donnent la priorité au développement privé des stablecoins.',
  x='La première défend la protection des utilisateurs et la souveraineté monétaire, les seconds l’innovation financière et le rôle du dollar.',
  t='dist', b=2801)

# ------------------------------------------------------------------ MNBC

c('Qu’est-ce qu’une monnaie numérique de banque centrale ?',
  'Une forme numérique de monnaie émise par une banque centrale et constituant une créance sur celle-ci.',
  x='Elle existe en version de détail, accessible au public, et de gros, réservée aux institutions financières et aux transactions tokenisées.',
  t='def', b=2790)

c('Quels projets de MNBC le cours retient-il comme illustrations ?',
  'La plateforme de règlements transfrontaliers mBridge, associant notamment la Chine, Hong Kong, la Thaïlande et les Émirats arabes unis, et le projet d’euro numérique.',
  x='Les États ne répondent donc pas de la même manière à la numérisation monétaire : certains privilégient l’innovation privée, d’autres la monnaie publique.',
  t='fait', b=2795)

c('Quels trois objectifs stratégiques la BCE assigne-t-elle à l’euro numérique ?',
  'Préserver l’accès du public à une monnaie publique sûre, permettre le règlement d’une finance tokenisée, et renforcer la souveraineté monétaire européenne.',
  x='Le troisième objectif répond au fait que la majorité des stablecoins sont libellés en dollars.',
  t='mec', b=2818)

c('Quelle part du marché des stablecoins Tether et Circle représentent-ils ?',
  'Environ 90 % à eux deux.',
  x='Cette concentration peut favoriser des situations oligopolistiques, des rentes dans les services de paiement et une dépendance à quelques entreprises privées.',
  t='fait', b=2828)

c('Quel exemple montre qu’une infrastructure de paiement peut devenir un instrument de pression politique ?',
  'En août 2025, des sanctions américaines visant des juges de la Cour pénale internationale ont restreint leur accès à des services de paiement américains.',
  x='L’Europe dépend en effet largement de réseaux dominés par Visa, Mastercard et American Express.',
  t='fait', b=2851)

c('À quelles deux logiques le yuan numérique répond-il ?',
  'Une logique monétaire, proposer une alternative publique aux cryptomonnaies privées et renforcer l’usage du renminbi ; une logique politique, contrôler la circulation et tracer les transactions.',
  x='Le projet est avancé dès 2019, expérimenté lors des Jeux olympiques de Pékin en 2022, puis diffusé plus largement à partir de 2023.',
  t='mec', b=2870)

c('Quel argument les banques commerciales opposent-elles à l’euro numérique, et que lui répond le cours ?',
  'Elles craignent une fuite de leurs dépôts qui réduirait le crédit, raisonnement fondé sur le multiplicateur traditionnel ; or les crédits créent les dépôts.',
  x='L’enjeu réel est celui des profits : les dépôts à vue, peu ou pas rémunérés, constituent une ressource avantageuse.',
  t='mec', b=2880)

c('Quelles limites le projet d’euro numérique retient-il face aux résistances bancaires ?',
  'Une distribution par des intermédiaires, un plafond de détention envisagé autour de 3 000 euros, et l’absence de rémunération.',
  x='Il n’est donc conçu ni comme un instrument de placement, ni comme un nouveau canal majeur de relance monétaire.',
  t='fait', b=2885)

c('Que propose Mark Carney en 2019 avec la monnaie hégémonique synthétique ?',
  'Une unité fondée sur un panier de monnaies numériques, susceptible de constituer une alternative à la domination du dollar.',
  x='L’idée se rapproche de celle de DTS numériques ; un tel panier réduirait surtout délais, coûts et risques de règlement, sans supprimer le risque de change.',
  t='aut', b=2910)

# ------------------------------------------ dysfonctionnements et dollar

c('Quelles quatre fonctions le SMI contemporain remplit-il imparfaitement ?',
  'Fournir des liquidités internationales, favoriser l’ajustement des balances des paiements, assurer la stabilité monétaire et financière, et organiser la coopération.',
  x='Crises de balance des paiements persistantes, domination du dollar, gouvernance contestée du FMI, volatilité des capitaux et suraccumulation de réserves en sont les symptômes.',
  t='mec', b=2928)

c('Quelle part des importations mondiales les États-Unis représentent-ils ?',
  'Environ 14 à 15 % du commerce mondial d’importations.',
  x='Le contraste avec les parts du dollar dans les réserves et les opérations de change montre une domination monétaire disproportionnée par rapport au poids économique.',
  t='fait', b=2939)

c('Quels ordres de grandeur le cours retient-il pour les soldes courants de 2025 ?',
  'Un déficit américain d’environ 4 % du PIB, contre environ 2 % en 2019, et un excédent chinois proche de 4 % du PIB.',
  x='Ces écarts révèlent une circulation internationale des capitaux qui ne suit pas les besoins théoriques de financement des économies.',
  t='fait', b=2950)

c('Que met en évidence le paradoxe de Lucas (1990) ?',
  'Contrairement à la prédiction néoclassique, les pays riches attirent une part considérable de l’épargne mondiale au lieu de financer les pays pauvres.',
  x='Pétrodollars placés en actifs américains, achats de bons du Trésor par les banques centrales excédentaires et réserves chinoises en sont les canaux.',
  t='aut', b=2958)

c('Que montrent les soldes courants observés au regard de la théorie du cycle de vie ?',
  'Une mésallocation : les États-Unis, moins vieillissants, sont déficitaires, tandis que le Japon, la Corée du Sud et l’Allemagne, plus âgés, sont excédentaires.',
  x='La logique d’Ando et Modigliani voudrait l’inverse ; le FMI intègre néanmoins la démographie dans son évaluation des déséquilibres.',
  t='mec', b=2986)

c('Pourquoi la diversité des régimes de change complique-t-elle la coopération monétaire ?',
  'Faute de règle commune, les engagements ne se rapportent à aucune référence partagée, et les tensions géopolitiques poussent à développer des solutions alternatives.',
  x='La mondialisation monétaire connaît donc des dynamiques de fragmentation comparables à celles de la mondialisation commerciale.',
  t='mec', b=2992)

c('Quels chiffres mesurent la domination du dollar dans le SMI contemporain ?',
  '58,5 % des réserves mondiales en 2022, 88 % des opérations de change, 65,5 % des émissions de dettes internationales, 52 % des prêts internationaux et 45,4 % des paiements SWIFT.',
  x='La part de 88 % s’explique par une convention : chaque transaction de change compte ses deux monnaies, le total atteignant donc 200 %.',
  t='fait', b=3023)

c('Que signifie l’expression « Bretton Woods II » ?',
  'La persistance de l’hégémonie du dollar après 1971, et non un retour au système de changes fixes de 1944.',
  x='Depuis la fin de ce système, aucun accord international n’impose au dollar d’être la monnaie de référence : il l’est de fait.',
  t='dist', b=3009)

c('Quels trois facteurs expliquent la suprématie durable du dollar ?',
  'Les externalités de réseau, la profondeur des marchés financiers américains, et l’absence de concurrent crédible.',
  x='Camille Grekou le montre dans « Un dollar contesté, mais toujours pas détrôné » : le processus est cumulatif, donc difficile à renverser.',
  t='mec', b=3032)

c('Qu’est-ce que la profondeur d’un marché financier, par opposition à sa liquidité ?',
  'La capacité d’absorber des transactions de grande ampleur sans provoquer de fortes variations de prix ; la liquidité désigne la rapidité de revente.',
  x='Les marchés américains cumulent liquidité, profondeur et diversité, des actifs les plus sûrs aux plus risqués.',
  t='dist', b=3045)

c('Quelles limites propres empêchent le yuan et l’euro de remplacer le dollar ?',
  'Le yuan souffre d’une convertibilité limitée et de marchés insuffisamment ouverts ; l’euro, d’une fragmentation financière et d’une offre limitée d’actifs sûrs communs.',
  x='Les autres devises possèdent une assise économique ou financière insuffisante.',
  t='dist', b=3051)

c('En quoi consiste le nouveau dilemme de Triffin formulé par Gourinchas et Rey ?',
  'La contradiction ne porte plus sur la convertibilité en métal, mais sur la fourniture d’actifs sûrs : la demande mondiale finance une dette dont l’accumulation peut miner la confiance.',
  x='La dette publique américaine approche 120 % du PIB, avec une trajectoire pouvant atteindre environ 170 % à l’horizon 2055.',
  t='mec', b=3058)

c('Quels trois scénarios découlent du nouveau dilemme de Triffin ?',
  'Le dollar reste une valeur refuge ; les stablecoins renforcent la demande privée de dollars ; une crise de confiance frappe la dette américaine.',
  x='Le deuxième scénario fait coexister une dédollarisation des réserves officielles et une dollarisation des nouveaux instruments privés.',
  t='mec', b=3075)

c('Que sont les déficits jumeaux américains ?',
  'La coexistence d’un déficit budgétaire et d’un déficit courant, qui fragilise la position financière du pays.',
  x='Si les investisseurs doutent de la soutenabilité de la dette, le statut de valeur refuge des actifs américains peut être remis en cause.',
  t='def', b=3094)

# --------------------------------------- diversification et scénarios

c('Comment la part du dollar dans les réserves officielles a-t-elle évolué depuis 2000 ?',
  'Elle est passée d’environ 70 % à un niveau proche de 60 %, sans profiter principalement à l’euro, qui reste autour de 20 %.',
  x='La baisse alimente surtout des devises dites non traditionnelles : dollar canadien, dollar australien, renminbi et monnaies de moindre importance.',
  t='fait', b=3106)

c('Quelles réserves d’or la Chine et la Russie ont-elles accumulées, et pourquoi ?',
  'La Chine passe d’environ 1 000 à près de 2 300 tonnes ; la Russie renforce les siennes à partir de 2014 pour réduire sa vulnérabilité aux sanctions financières.',
  x='Le métal reste attractif par sa rareté, sa durabilité, la confiance qu’il inspire et l’absence de risque de contrepartie quand il est détenu physiquement.',
  t='fait', b=3117)

c('Quelles limites l’or présente-t-il comme actif de réserve ?',
  'Il reste exposé aux fluctuations de prix, aux coûts de conservation et à certains risques de saisie ou de transport.',
  x='Sa qualité principale est de ne constituer la dette d’aucun autre agent, à la différence d’un titre souverain.',
  t='mec', b=3124)

c('Quelles six conditions une devise doit-elle réunir pour devenir internationale ?',
  'Une économie émettrice de grande taille, un poids commercial important, des marchés profonds et liquides, la convertibilité et l’ouverture financière, un usage comme ancrage, et la stabilité institutionnelle.',
  x='Une devise ne le devient donc pas du seul fait que son pays émetteur est une grande puissance économique.',
  t='mec', b=3131)

c('Quels atouts favorisent l’internationalisation du renminbi ?',
  'Une économie de très grande taille, une place centrale dans le commerce mondial, d’importants investissements internationaux, des prêts aux pays en développement et les nouvelles routes de la soie.',
  x='Ces éléments diffusent la monnaie chinoise, sans suffire à en faire une monnaie internationale dominante.',
  t='fait', b=3142)

c('Quel est le principal obstacle à l’internationalisation du yuan ?',
  'Une convertibilité incomplète : la Chine maintient des contrôles sur les mouvements de capitaux et hésite à libéraliser totalement son système financier.',
  x='Une ouverture complète pourrait provoquer des sorties importantes d’épargne chinoise vers les marchés étrangers.',
  t='mec', b=3152)

c('Quelle part du financement des entreprises non financières chinoises provenait du crédit bancaire en 2019 ?',
  'Près des trois quarts, soit environ 72 % du total.',
  x='Cette forte intermédiation permet aux autorités de conserver une influence sur l’allocation du crédit, mais limite la profondeur des marchés de capitaux.',
  t='fait', b=3161)

c('Quelles exigences institutionnelles freinent encore l’attractivité du yuan comme réserve de valeur ?',
  'Les investisseurs recherchent sécurité juridique, prévisibilité des règles, transparence financière et protection des droits de propriété.',
  x='Le capitalisme politique chinois et le contrôle des autorités sur les marchés peuvent réduire cette attractivité.',
  t='mec', b=3166)

c('Quelle nuance historique le cours apporte-t-il sur les conditions financières de l’internationalisation ?',
  'Les États-Unis eux-mêmes ne disposaient pas, au début du XXe siècle, de marchés aussi sûrs et structurés qu’aujourd’hui : la création de la Fed en 1913 y a contribué.',
  x='Le yuan pourrait donc acquérir progressivement ces caractéristiques, au prix de transformations institutionnelles majeures.',
  t='mec', b=3181)

c('Quels atouts font de l’euro le concurrent le plus crédible du dollar ?',
  'Une convertibilité complète, une zone économique importante, un poids élevé dans le commerce, une banque centrale crédible et un usage international déjà développé.',
  x='Il n’a cependant pas été conçu pour dominer le monde : son objectif initial était de construire une union monétaire régionale.',
  t='fait', b=3189)

c('Quel est le premier obstacle à l’internationalisation de l’euro ?',
  'La fragmentation des marchés financiers : la zone n’a pas de marché unique de dette souveraine, chaque État émettant ses propres titres de risque inégal.',
  x='Bunds, OAT, BTP et obligations espagnoles ne présentent pas le même niveau de risque, ce que traduisent les spreads.',
  t='mec', b=3200)

c('Qu’est-ce qu’un spread souverain dans la zone euro ?',
  'L’écart entre le rendement d’une obligation d’État et celui d’une référence, généralement le Bund allemand à dix ans.',
  x='Son existence reflète la fragmentation financière et les différences de risque perçu entre les États membres.',
  t='def', b=3207)

c('Quel écart sépare l’Europe et les États-Unis en matière d’actifs souverains sûrs ?',
  'Environ 37 % du PIB en Europe, contre environ 89 % aux États-Unis.',
  x='Le développement d’une dette européenne commune pourrait accroître cette offre et renforcer l’attractivité internationale de la monnaie unique.',
  t='fait', b=3211)

c('Quel est le second obstacle à l’internationalisation de l’euro ?',
  'La confiance dans la pérennité de la zone : l’absence d’union budgétaire pleinement fédérale et l’impossibilité pour un État de dévaluer entretiennent un risque de crise.',
  x='La zone euro ne constitue pas une zone monétaire optimale parfaitement intégrée.',
  t='mec', b=3217)

c('Que sont les eurobonds, et quels effets en attend-on ?',
  'Des titres de dette émis conjointement au niveau européen, qui accroîtraient l’offre d’actifs sûrs, la profondeur des marchés et l’attractivité de la monnaie.',
  x='Le plan de relance post-Covid en a constitué une étape, mais certains États dits frugaux restent réticents à une mutualisation accrue.',
  t='def', b=3224)

c('Quelle formule Hélène Rey et Ludovic Subran opposent-ils à « Our dollar, your problem » ?',
  '« Our euro, your solution », titre de leur note du Conseil d’analyse économique de mars 2026.',
  x='Ils plaident pour renforcer la capacité européenne à fournir des actifs sûrs et à développer ses infrastructures financières.',
  t='aut', b=3233)

c('Qu’est-ce que le polycentrisme monétaire envisagé par Jean-François Ponsot ?',
  'Une organisation du SMI autour de plusieurs pôles, sans qu’une seule devise exerce de façon incontestée l’ensemble des fonctions internationales.',
  x='Le dollar y reste important mais recule, l’euro consolide son rôle, le yuan progresse chez les émergents et les systèmes de paiement se diversifient.',
  t='def', b=3241)

c('Quelle limite le scénario polycentrique comporte-t-il ?',
  'La multipolarisation peut s’accompagner d’une fragmentation des échanges et d’une concurrence accrue entre blocs monétaires.',
  x='Il ne s’agirait pas d’un remplacement du dollar, mais d’une répartition plus large des fonctions monétaires internationales.',
  t='mec', b=3249)

c('Que soutient Jacques Mistral dans Guerre et paix entre les monnaies (2021) ?',
  'Que l’intégration européenne peut construire une coopération monétaire durable et faire de sa monnaie un pôle essentiel d’un système multipolaire.',
  x='Cela suppose une intégration financière accrue, des actifs sûrs communs, une capacité de financement renforcée et une consolidation politique.',
  t='aut', b=3254)

c('À combien Kenneth Rogoff évalue-t-il l’avantage financier de l’émetteur de la monnaie internationale ?',
  'À environ 0,5 à 1 % du PIB américain par an, dans Our Dollar, Your Problem (2025).',
  x='Il provient de conditions d’emprunt favorables et de rendements extérieurs supérieurs à ceux versés sur les engagements.',
  t='fait', b=3265)

c('Quels trois risques menacent la continuité de l’hégémonie du dollar ?',
  'L’insoutenabilité de la dette publique, l’affaiblissement de l’indépendance de la Fed, et la remise en cause du rôle d’assureur international des États-Unis.',
  x='Les externalités de réseau, la profondeur des marchés et les stablecoins adossés au dollar peuvent au contraire prolonger la situation actuelle.',
  t='mec', b=3271)

c('Qu’est-ce que la dominance budgétaire ?',
  'La situation dans laquelle les contraintes de financement public influencent fortement la conduite de la politique monétaire, au risque de compromettre la stabilité des prix.',
  x='Des pressions politiques sur la Fed suscitent des inquiétudes de cette nature, qui pourraient affaiblir la confiance dans la monnaie.',
  t='def', b=3284)

c('Qu’est-ce qu’une ligne de swap entre banques centrales ?',
  'Un accord permettant à deux banques centrales d’échanger temporairement des monnaies afin de fournir des liquidités aux établissements de leur juridiction.',
  x='Ces dispositifs répondent aux pénuries de dollars, mais leur accès peut être sélectif, ce qui pose la question de la coopération en période de rivalités.',
  t='def', b=3291)

c('Comment Jacques Mistral périodise-t-il l’histoire du SMI ?',
  'En reliant quatre dimensions : l’ouverture de l’économie mondiale, la nature du capitalisme, l’organisation des puissances et les régimes monétaires.',
  x='Bimétallisme avant 1870, étalon-or jusqu’en 1914, instabilité jusqu’en 1944, Bretton Woods jusqu’en 1979, changes flexibles jusqu’en 2009, puis incertitude.',
  t='aut', b=3305)

c('Quelle contradiction majeure caractérise le SMI contemporain ?',
  'L’économie mondiale devient multipolaire, alors que son organisation monétaire reste largement centrée sur une seule devise.',
  x='Quatre difficultés en découlent : domination disproportionnée, déséquilibres persistants, risques de fragmentation et nouveau dilemme de Triffin.',
  t='mec', b=3331)

c('De quoi dépend finalement l’avenir du système monétaire international ?',
  'Moins de la concurrence entre devises que de la capacité des puissances à fournir des actifs sûrs, à préserver la confiance dans leurs institutions et à organiser une coopération.',
  x='Trois scénarios restent ouverts : polycentrisme, montée de l’euro ou maintien de l’hégémonie américaine, éventuellement renforcée par les stablecoins.',
  t='mec', b=3342)

# ------------------------------- parties restées sans carte (bilan, plan)

c('Quelle question générale structure l’étude du système monétaire international ?',
  'Comment les grandes puissances ont organisé, depuis le XIXe siècle, la convertibilité, l’ajustement des balances et la fourniture de liquidités, et pourquoi chaque système est entré en crise.',
  x='Les trois fonctions d’un SMI fournissent donc la grille de lecture commune à l’étalon-or, à Bretton Woods et au régime contemporain.',
  t='mec', b=1)

c('Quels sont les cinq traits fondamentaux du système de Bretton Woods ?',
  'Changes fixes mais ajustables à ± 1 %, dollar convertible à 35 dollars l’once, autres monnaies rattachées au dollar, surveillance et financement du FMI, domination américaine.',
  x='Le dollar gap initial s’y ajoute : la pénurie de liquidités est le premier problème du système, avant l’excès.',
  t='mec', b=2142)

c('Quelles cinq idées retenir de Bretton Woods pour une dissertation ?',
  'Le système naît de l’échec de l’entre-deux-guerres, traduit un rapport de puissance, cherche à concilier stabilité et autonomie, reste asymétrique, et porte une contradiction structurelle.',
  x='La dernière idée est la plus importante : le monde a besoin de dollars, mais leur diffusion fragilise la confiance dans leur conversion.',
  t='mec', b=2144)

c('Quelle chronologie essentielle retenir sur la naissance et la crise de Bretton Woods ?',
  '1942 début des négociations, juillet 1944 conférence, 1944 création du FMI et de la BIRD, 1945 entrée en vigueur, 1947 lettre de Snyder, fin des années 1940 dollar gap, 1960 Triffin.',
  x='La publication de Gold and the Dollar Crisis intervient donc quand le système commence seulement à fonctionner pleinement.',
  t='fait', b=2155)
