# -*- coding: utf-8 -*-
"""Deuxième année — chapitre 7 (ch. 27), première partie.

Introduction au SMI, étalon-or, mécanisme de Hume, livre sterling,
Première Guerre mondiale, années 1920, Gênes, crise de 1929 et guerre des
monnaies des années 1930.
"""
from fc_base import lot, c

L = lot(27)

# ---------------------------------------------------------------- le SMI

c('Que désigne le système monétaire international ?',
  'L’ensemble des règles, mécanismes et institutions qui organisent les relations monétaires entre pays.',
  x='Il porte sur la convertibilité, les taux de change, l’ajustement des balances des paiements et la fourniture de liquidités.',
  t='def', b=17)

c('Quelles sont les trois fonctions d’un SMI selon Dominique Plihon ?',
  'Assurer la circulation des monnaies, permettre l’ajustement des balances des paiements et alimenter l’économie mondiale en liquidités internationales.',
  x='Les trois questions correspondantes : comment les monnaies s’échangent-elles, comment corriger les déséquilibres, comment régler les transactions ?',
  t='mec', b=134)

c('Quelles sont les trois situations possibles en matière de convertibilité d’une monnaie ?',
  'La convertibilité totale, la convertibilité partielle — restreinte notamment sur les mouvements de capitaux — et l’inconvertibilité.',
  x='La convertibilité ne suffit pas : le SMI doit aussi fixer le régime de change, fixe ou flexible.',
  t='dist', b=141)

c('Qu’appelle-t-on liquidités internationales ?',
  'Des actifs suffisamment liquides et largement acceptés pour régler les transactions internationales et faire face aux besoins de financement extérieur.',
  x='Elles prennent la forme d’or monétaire, de devises internationales, de réserves officielles de change et de DTS.',
  t='def', b=185)

c('Quelle tension fondamentale pèse sur la fourniture de liquidités internationales ?',
  'Il faut en fournir assez pour accompagner l’expansion des échanges, sans que leur création excessive ne fragilise la confiance dans la monnaie internationale.',
  x='C’est la matrice du dilemme de Triffin, que l’on retrouvera pour la livre sterling puis pour le dollar.',
  t='mec', b=197)

c('Pourquoi dit-on que le SMI est un système profondément asymétrique ?',
  'Parce que toutes les monnaies n’y occupent pas la même place : certaines ne circulent qu’à l’intérieur de leur pays, d’autres servent de référence mondiale.',
  x='Le dollar est utilisé pour les transactions commerciales, demandé par les investisseurs, détenu en réserves officielles et pris comme référence sur les marchés.',
  t='mec', b=28)

c('Comment une hausse des taux directeurs de la Fed se transmet-elle aux économies émergentes ?',
  'Les capitaux quittent leur territoire, leur monnaie se déprécie, leur dette en dollars devient plus coûteuse et leur stabilité financière est fragilisée.',
  x='Une décision prise pour un problème intérieur américain peut ainsi provoquer des déséquilibres ailleurs.',
  t='mec', b=48)

c('Sur quels deux éléments complémentaires repose la puissance monétaire américaine ?',
  'Sur l’émission du dollar et sur celle d’actifs financiers réputés sûrs, les Treasuries.',
  x='Les titres du Trésor sont recherchés pour la profondeur du marché américain, leur liquidité et la confiance accordée à l’État émetteur.',
  t='mec', b=65)

c('Quels deux biens publics internationaux le leader hégémonique monétaire est-il censé fournir ?',
  'La stabilité monétaire internationale et la stabilité financière internationale.',
  x='La première permet les échanges, la seconde assure le fonctionnement des marchés et la disponibilité de liquidités en période de tension.',
  t='mec', b=75)

c('Quelle formule John Connally emploie-t-il en 1971 pour résumer l’asymétrie du SMI ?',
  '« Le dollar est notre monnaie, mais c’est votre problème. »',
  x='Le secrétaire américain au Trésor assume ainsi que Washington conduise sa politique monétaire sans considération pour ses effets extérieurs.',
  t='aut', b=84)

c('Qui emploie en 1964 l’expression « privilège exorbitant », et à quel propos ?',
  'Valéry Giscard d’Estaing, pour dénoncer les avantages que les États-Unis tirent du rôle international du dollar.',
  x='Barry Eichengreen reprend l’expression dans Un privilège exorbitant (2011), consacré au déclin du dollar et à l’avenir du SMI.',
  t='aut', b=90)

c('Pourquoi le pays émetteur de la monnaie internationale finance-t-il plus facilement ses déséquilibres extérieurs ?',
  'Parce qu’il règle ses paiements dans sa propre monnaie, sans devoir se procurer systématiquement des devises étrangères.',
  x='Les non-résidents acceptent de détenir cette monnaie et les investisseurs internationaux demandent ses actifs.',
  t='mec', b=95)

c('En quoi l’émetteur de la monnaie internationale est-il protégé du risque de change ?',
  'Il emprunte principalement dans sa propre monnaie : une dépréciation n’alourdit donc pas le montant de sa dette.',
  x='Un pays endetté en devise étrangère voit au contraire sa charge augmenter dès que sa monnaie faiblit.',
  t='mec', b=106)

c('De quoi dépend la domination internationale d’une monnaie, et pourquoi n’est-elle jamais acquise ?',
  'Elle dépend de la puissance économique, financière et politique du pays émetteur, et de la confiance que les autres pays lui accordent — deux conditions révocables.',
  x='Elle se perd quand l’émetteur perd sa suprématie, que sa situation financière se dégrade, ou qu’une autre puissance peut fournir liquidités et actifs crédibles.',
  t='mec', b=124)

c('Comment Paul Krugman (1992) classe-t-il les usages d’une monnaie internationale ?',
  'En croisant les trois fonctions monétaires avec la distinction entre usages privés et usages publics.',
  x='Le dollar sert simultanément à facturer du pétrole, acheter des obligations américaines, constituer des réserves et défendre une parité.',
  t='aut', b=208)
c('Détenir des réserves en dollars suppose-t-il de détenir des billets américains ?',
  'Non : les réserves sont le plus souvent placées dans des actifs financiers liquides libellés dans cette monnaie.',
  x='Dépôts bancaires, obligations et titres du Trésor en constituent les supports habituels.',
  t='dist', b=244)

c('Quelles quatre conditions une devise doit-elle réunir pour devenir monnaie internationale, selon Aglietta et Coudert ?',
  'La pleine convertibilité, la taille de l’économie émettrice, la profondeur et la liquidité de ses marchés financiers, et la confiance économique, institutionnelle et politique.',
  x='Le cas du yuan le montre : une très grande économie ne suffit pas si les mouvements de capitaux restent encadrés.',
  t='mec', b=314)

c('Par quels deux mécanismes une monnaie internationale se diffuse-t-elle hors de son pays d’émission ?',
  'Par les importations du pays émetteur, qu’il règle dans sa propre monnaie, et par les sorties de capitaux de ses entreprises et investisseurs.',
  x='Une monnaie internationale doit être largement disponible à l’extérieur : sa stabilité seule n’y suffit pas.',
  t='mec', b=264)

c('Qu’est-ce qu’un marché financier profond, et en quoi diffère-t-il d’un marché liquide ?',
  'Un marché profond comporte une quantité importante d’actifs et d’intervenants ; un marché liquide permet d’acheter ou de vendre rapidement, à faible coût.',
  x='Les deux qualités sont nécessaires pour accueillir les placements internationaux, et les dérivés y ajoutent la couverture des risques.',
  t='dist', b=275)

c('Qu’appelle-t-on l’arsenalisation du dollar ?',
  'L’utilisation de la puissance monétaire comme instrument géopolitique : sanctions financières, restrictions d’accès aux circuits de paiement, gel d’avoirs.',
  x='Ces pratiques incitent certains pays à réduire leur dépendance, sans suffire à remettre en cause la domination américaine.',
  t='def', b=304)

# ------------------------------------------------------------- étalon-or

c('Quelle est la particularité institutionnelle de l’étalon-or par rapport à Bretton Woods ?',
  'Il ne résulte d’aucun accord international et aucune institution n’en organise le fonctionnement : il repose sur des engagements nationaux convergents.',
  x='Les pays adoptent progressivement des règles communes fondées sur la définition de leur monnaie en or et sur sa convertibilité.',
  t='dist', b=363)

c('Pourquoi les États adoptent-ils l’étalon-or au XIXe siècle ?',
  'Pour stabiliser les relations de change, auparavant perturbées par la variation de valeur des monnaies et l’incertitude sur les moyens de paiement.',
  x='Chaque monnaie reçoit une valeur officielle en or, ce qui permet de calculer les taux de change entre monnaies.',
  t='mec', b=365)

c('Quel pays est le pionnier de l’adoption de l’étalon-or ?',
  'Le Royaume-Uni ; les grandes puissances européennes, puis la Russie, le Japon et l’Inde rejoignent ensuite le système.',
  x='La chronologie de l’adoption illustre l’extension géographique de la première mondialisation.',
  t='fait', b=380)

c('Que défend la Currency School en matière de création monétaire ?',
  'Que la stabilité de la monnaie exige de limiter l’émission de billets en fonction des réserves métalliques détenues.',
  x='Ses références sont David Ricardo et Robert Peel : une émission excessive ferait monter les prix et fragiliserait la valeur de la monnaie.',
  t='aut', b=405)

c('Qu’institue le Peel’s Act de 1844 ?',
  'L’obligation de couvrir par des réserves d’or toute émission de billets dépassant un plafond fiduciaire autorisé.',
  x='Ce plafond est fixé à 14 millions de livres : la loi n’exige donc pas une couverture intégrale de chaque billet émis.',
  t='fait', b=422)

c('Quelle limite le Peel’s Act rencontre-t-il ?',
  'Il n’encadre pas toutes les formes de monnaie et de crédit, en particulier les dépôts bancaires.',
  x='La création monétaire ne se réduit donc pas à l’émission des billets, ce que la Banking School souligne.',
  t='mec', b=429)

c('Que soutient la Banking School contre la Currency School ?',
  'Que l’émission doit répondre aux besoins de financement de l’activité, sans être strictement proportionnelle aux variations du stock d’or.',
  x='Elle insiste sur le rôle du crédit, les besoins des entreprises et la demande de monnaie liée aux transactions.',
  t='aut', b=439)

c('À quel débat contemporain le cours rapproche-t-il l’opposition entre Currency School et Banking School ?',
  'À celui sur les stablecoins : faut-il imposer une couverture stricte des unités émises par des actifs de réserve ?',
  x='Dans les deux cas, la question est de savoir si la confiance exige une contrainte externe sur l’émission.',
  t='mec', b=444)

c('Qu’est-ce que la parité-or d’une monnaie ?',
  'La quantité officielle de métal correspondant à une unité monétaire.',
  x='1 livre sterling = 7,32 g, 1 dollar ≈ 1,50 g, 1 franc ≈ 0,29032 g d’or fin : ces définitions donnent les taux de change croisés.',
  t='def', b=451)

c('À combien de dollars correspond la livre sterling sous l’étalon-or classique ?',
  'Environ 4,88 dollars, par calcul de parité croisée entre leurs définitions métalliques respectives.',
  x='La livre vaut 7,32 g d’or et le dollar environ 1,50 g : le rapport des deux poids donne le taux de change.',
  t='fait', b=467)

c('Quelles sont les trois règles fondamentales de l’étalon-or ?',
  'Définition officielle de chaque monnaie en métal, engagement de convertibilité des autorités monétaires, et liberté de circulation internationale de l’or.',
  x='Leur combinaison assure la stabilité des parités : chacune prise isolément n’y suffirait pas.',
  t='mec', b=487)

c('À quoi servent les points d’entrée et de sortie d’or ?',
  'Ils délimitent les fluctuations du taux de change : dès que le règlement métallique devient moins coûteux que l’achat de devises, les agents envoient du métal.',
  x='La stabilité des changes repose donc sur l’arbitrage des agents, non sur une intervention publique.',
  t='mec', b=533)

c('Quelles valeurs le cours retient-il pour illustrer les points d’or entre franc et livre sterling ?',
  'Une parité centrale de 25,22 francs pour une livre, un point supérieur à environ 25,27 francs et un point inférieur à environ 25,17 francs.',
  x='L’écart tient aux coûts de transport et d’assurance du métal, d’environ 0,2 %.',
  t='fait', b=538)

c('Que deviennent les parités-or des grandes monnaies entre 1879 et 1914 ?',
  'Elles sont globalement conservées, ce qui réduit fortement le risque de change.',
  x='Cette stabilité facilite les échanges commerciaux, les investissements internationaux et les placements de capitaux à l’étranger.',
  t='fait', b=555)

# -------------------------------------------------------- mécanisme de Hume

c('Comment David Hume décrit-il l’ajustement d’un pays déficitaire sous l’étalon-or ?',
  'Le déficit provoque une sortie de métal, donc une contraction monétaire, une baisse des prix, un gain de compétitivité puis la correction du déséquilibre.',
  x='Le raisonnement date de 1752 et porte le nom de price-specie flow mechanism.',
  t='mec', b=568)

c('À quelle théorie monétaire le mécanisme de Hume est-il associé ?',
  'À la théorie quantitative de la monnaie : les variations de la masse monétaire se répercutent sur le niveau général des prix.',
  x='C’est la troisième étape de l’enchaînement, celle qui transforme la contraction monétaire en baisse des prix.',
  t='mec', b=582)

c('En quoi l’ajustement décrit par Hume est-il présenté comme symétrique ?',
  'Le pays excédentaire reçoit du métal, connaît une expansion monétaire et une hausse des prix qui dégrade sa compétitivité et réduit son excédent.',
  x='Le système se corrigerait donc de lui-même, sans modification des parités officielles.',
  t='mec', b=614)

c('Sur quelles trois hypothèses restrictives le rééquilibrage automatique repose-t-il ?',
  'Une relation stable entre quantité de monnaie et prix, une flexibilité suffisante des prix et des salaires, et l’absence de neutralisation des mouvements de métal.',
  x='Les variations monétaires peuvent en réalité affecter la production, l’investissement et l’emploi, et les banques centrales peuvent agir sur le crédit.',
  t='mec', b=648)

c('Qu’appelle-t-on, avec Jacques Rueff, la « régulation par la faillite » ?',
  'L’idée que la discipline monétaire de l’étalon-or corrige les déséquilibres au prix de baisses de prix et de salaires, de défaillances d’entreprises et d’une contraction de l’activité.',
  x='La formule souligne que le rétablissement de l’équilibre extérieur peut dégrader fortement la situation intérieure.',
  t='aut', b=672)

c('Comment la loi du prix unique renforce-t-elle la contrainte pesant sur les producteurs en changes fixes ?',
  'Elle les expose aux prix internationaux sans possibilité de compter sur une dépréciation : la seule variable d’ajustement devient la réduction de leurs coûts.',
  x='La concurrence rapproche les prix exprimés dans une même monnaie, sous réserve des coûts de transport et des obstacles commerciaux.',
  t='mec', b=686)

c('Quelles transformations rendent l’étalon-or de moins en moins soutenable à la fin du XIXe siècle ?',
  'La croissance de la taille des entreprises, qui rigidifie les prix, et le développement du syndicalisme, qui rend les baisses de salaires plus difficiles à imposer.',
  x='Or l’ajustement déflationniste suppose précisément de pouvoir réduire les coûts de production.',
  t='mec', b=699)

c('Quelle hiérarchie des objectifs l’étalon-or impose-t-il, et pourquoi devient-elle contestée au XXe siècle ?',
  'Il place la défense de la parité et l’équilibre extérieur au premier rang, alors que les gouvernements accordent une importance croissante à l’emploi, à la croissance et à la protection sociale.',
  x='Cette contradiction entre équilibre extérieur et équilibre intérieur devient particulièrement visible dans l’entre-deux-guerres.',
  t='mec', b=714)

# ---------------------------------------------------------- livre sterling

c('Pourquoi dit-on que l’étalon-or est officiellement symétrique mais pratiquement sterling ?',
  'Parce que l’or reste la référence officielle, alors que les transactions internationales sont le plus souvent réglées par des créances et lettres de change libellées en livres.',
  x='Le métal circule relativement peu par rapport aux instruments de paiement britanniques.',
  t='dist', b=736)

c('Comment évolue la part britannique dans la production manufacturière mondiale au XIXe siècle ?',
  'Elle passe d’environ 2 % en 1760 à 10 % en 1830, puis à 20 % en 1860.',
  x='Le pays devient un importateur massif de matières premières : il utilise environ la moitié de la production mondiale de coton.',
  t='fait', b=766)

c('Sur quels services internationaux repose la puissance britannique, au-delà de l’industrie ?',
  'Le transport maritime, les assurances, le négoce, les services bancaires et les marchés de matières premières, organisés depuis Londres.',
  x='Ces activités sont donc fréquemment facturées et réglées dans la monnaie britannique.',
  t='mec', b=777)

c('Quelle part de l’épargne britannique est placée à l’étranger pendant la première mondialisation ?',
  'De 40 à 50 %, et en 1914 le pays détient plus de 40 % du stock mondial d’investissements extérieurs.',
  x='Les deux indicateurs sont distincts : le premier porte sur la destination de l’épargne, le second sur un stock accumulé. États-Unis et Argentine en sont de grands bénéficiaires.',
  t='fait', b=795)

c('Comment le Royaume-Uni dégage-t-il un excédent courant malgré un déficit commercial ?',
  'Ses recettes de transport maritime, d’assurance, d’intérêts, de dividendes et de profits extérieurs compensent largement le solde négatif des marchandises.',
  x='Sur 1866-1870, un déficit commercial de 65 millions de dollars laisse place à un excédent courant de 41 millions.',
  t='mec', b=816)

c('En quoi la position extérieure britannique forme-t-elle un cercle vertueux ?',
  'Les excédents courants financent de nouveaux placements à l’étranger, qui engendrent à leur tour des revenus alimentant l’excédent suivant.',
  x='Ce mécanisme cumulatif explique que le pays puisse simultanément être excédentaire, exporter des capitaux et diffuser sa monnaie.',
  t='mec', b=824)

c('En quoi consiste le privilège exorbitant britannique sous l’étalon-or ?',
  'Ses partenaires acceptant sa monnaie, le pays peut régler de nombreux paiements sans exporter de métal, et limite donc ses sorties d’or.',
  x='C’est la forme historique de l’avantage dont bénéficiera ensuite le dollar.',
  t='mec', b=835)

c('Comment le raisonnement de Triffin s’applique-t-il par analogie à la livre sterling ?',
  'Son internationalisation exige une large diffusion à l’étranger, mais celle-ci accroît les engagements de conversion du pays émetteur au-delà de ses réserves métalliques.',
  x='La condition de sa domination peut ainsi devenir la source de sa fragilité.',
  t='mec', b=846)

c('Quelles trois étapes conduisent de la diffusion de la livre à un risque de confiance ?',
  'La diffusion internationale, l’augmentation des engagements de conversion, puis le doute sur la capacité de la Banque d’Angleterre à honorer la convertibilité.',
  x='Les détenteurs étrangers peuvent alors demander leur or, ce qui réduit les réserves et fragilise encore la confiance.',
  t='mec', b=857)

c('Que montre Alexander Gerschenkron avec l’avantage du retard ?',
  'Que les pays s’industrialisant plus tard peuvent adopter directement les technologies récentes et investir dans les secteurs nouveaux.',
  x='Les pionniers restent au contraire spécialisés dans les activités des premières phases de l’industrialisation.',
  t='aut', b=886)

c('Comment appliquer l’avantage du retard au déclin relatif britannique ?',
  'Le Royaume-Uni garde son avance dans les secteurs de la première révolution industrielle, tandis que les États-Unis et l’Allemagne investissent ceux de la deuxième.',
  x='Le rattrapage industriel s’explique donc par la structure de spécialisation autant que par les performances d’ensemble.',
  t='mec', b=894)

c('Comment la Première Guerre mondiale accélère-t-elle le déclin financier britannique ?',
  'Les dépenses militaires et l’endettement public progressent, et le pays mobilise ou liquide une partie de ses avoirs à l’étranger.',
  x='Grand créancier international avant 1914, il ne dispose plus après la guerre de la même capacité à financer le reste du monde.',
  t='mec', b=904)

c('Qu’appelle-t-on, avec Charles Kindleberger, un vide hégémonique ?',
  'Une situation où l’ancien leader n’a plus les moyens d’assurer son rôle et où la puissance montante ne souhaite pas encore en assumer les responsabilités.',
  x='Aucune puissance ne garantit alors la stabilité monétaire et financière internationale, ce qui contribue aux désordres de l’entre-deux-guerres.',
  t='aut', b=917)

# ------------------------------------------------ Première Guerre mondiale

c('Pourquoi les États suspendent-ils la convertibilité-or pendant la Première Guerre mondiale ?',
  'Parce que la contrainte métallique limite leur capacité d’émission alors qu’ils doivent financer des dépenses militaires considérables.',
  x='Ils restreignent en même temps les mouvements internationaux de métal : le système perd deux de ses trois fondements.',
  t='mec', b=935)

c('Quelle hiérarchie des priorités la guerre impose-t-elle aux autorités monétaires ?',
  'Elles placent la mobilisation économique et militaire avant les règles monétaires internationales, en recourant à l’emprunt et à la création monétaire.',
  x='La guerre montre que les contraintes de l’étalon-or sont abandonnées dès qu’elles contredisent les priorités nationales.',
  t='mec', b=949)

c('Pourquoi l’inflation s’installe-t-elle pendant la Première Guerre mondiale ?',
  'L’appareil productif est réorienté vers l’armement, ce qui réduit l’offre de biens de consommation, tandis que la dépense publique et la création monétaire soutiennent la demande.',
  x='L’inflation tient donc autant aux contraintes de production qu’au financement monétaire et budgétaire du conflit.',
  t='mec', b=956)

c('Par combien les prix à la consommation sont-ils multipliés entre 1914 et 1919 ?',
  'Par 2,2 au Royaume-Uni, par 3,5 en France et par 6 en Allemagne.',
  x='Les économies sortent donc du conflit avec des niveaux de prix très divergents, alors que les anciennes parités-or avaient été fixées avant cette inflation.',
  t='fait', b=973)

c('Pourquoi le retour aux parités d’avant 1914 devient-il problématique après la guerre ?',
  'Parce qu’un pays dont les prix intérieurs ont beaucoup augmenté retrouverait une monnaie trop forte, et perdrait donc en compétitivité.',
  x='Le choix se pose alors entre déflation interne et acceptation d’une nouvelle parité plus faible.',
  t='mec', b=981)

c('De combien la dette publique progresse-t-elle en moyenne dans les pays européens belligérants ?',
  'D’environ 40 points de pourcentage du PIB.',
  x='Les États doivent ensuite financer cette dette, en assurer le service, reconstruire et lutter contre l’inflation, ce qui complique la stabilisation.',
  t='fait', b=989)

c('Pourquoi une politique déflationniste est-elle dangereuse pour un État très endetté ?',
  'Parce que la baisse des prix accroît le poids réel des dettes libellées en valeur nominale.',
  x='Le retour aux anciennes parités devient ainsi coûteux économiquement et politiquement.',
  t='mec', b=997)

c('Quelle part du stock mondial d’or monétaire les États-Unis détiennent-ils en 1920 ?',
  'Environ 30 %.',
  x='L’or monétaire désigne le métal détenu à des fins monétaires, notamment en réserves officielles, et non celui destiné à la bijouterie.',
  t='fait', b=1020)

c('Pourquoi la puissance économique américaine ne fait-elle pas immédiatement des États-Unis le leader du SMI ?',
  'Parce qu’ils ne souhaitent pas encore assumer pleinement les responsabilités d’un leader monétaire international.',
  x='C’est cette réticence qui produit la crise d’hégémonie analysée par Charles Kindleberger.',
  t='mec', b=1025)

# ------------------------------------------------------------ années 1920

c('Quelle décision monétaire Winston Churchill prend-il en 1925 ?',
  'Il rétablit la convertibilité-or de la livre sterling à sa parité d’avant-guerre, soit environ 7,32 grammes par unité.',
  x='L’objectif est de restaurer la confiance, de réaffirmer le rôle international de la monnaie et de préserver la position financière de Londres.',
  t='fait', b=1032)

c('Pourquoi le retour à l’ancienne parité impose-t-il au Royaume-Uni une politique déflationniste ?',
  'Parce que ses prix ont fortement augmenté pendant la guerre : la monnaie redevient trop forte au regard de la compétitivité de l’économie.',
  x='Les autorités cherchent donc à réduire prix et coûts intérieurs par une politique monétaire restrictive, plutôt que de dévaluer.',
  t='mec', b=1044)

c('Quel est le niveau du chômage britannique dans les années 1920 ?',
  'Fréquemment entre 10 et 15 %, soit environ un million de personnes à la veille de la crise de 1929.',
  x='Il est donc déjà élevé avant la Grande Dépression, et ne peut s’expliquer par elle seule.',
  t='fait', b=1058)

c('Que reproche Keynes à la politique de Churchill en 1925 ?',
  'D’obliger l’économie britannique à s’adapter à une monnaie trop chère, au prix d’une contraction de la demande, d’une dégradation de l’activité, de chômage et de tensions sociales.',
  x='The Economic Consequences of Mr. Churchill paraît la même année que la décision qu’il critique.',
  t='aut', b=1078)

c('Quelle hiérarchie des objectifs Keynes oppose-t-il à celle de l’étalon-or ?',
  'Il place la stabilité économique intérieure et l’autonomie des politiques avant la défense de la parité, et refuse une déflation socialement coûteuse.',
  x='Une monnaie forte n’est donc pas nécessairement favorable si sa défense exige une récession et un chômage élevé.',
  t='aut', b=1097)

c('Par combien l’endettement total public et privé allemand est-il multiplié entre 1913 et 1919 ?',
  'Par 31.',
  x='Le pays espérait financer une partie de ses engagements par la victoire ; la défaite laisse la dette, la reconstruction et les réparations.',
  t='fait', b=1110)

c('Que reproche Keynes au traité de Versailles dans Les Conséquences économiques de la paix (1919) ?',
  'Il juge que les conditions imposées à l’Allemagne risquent de compromettre sa reconstruction et de déstabiliser l’Europe.',
  x='Les réparations augmentent en effet les besoins de financement d’un pays déjà exsangue.',
  t='aut', b=1116)

c('En quoi l’occupation de la Ruhr en 1923 aggrave-t-elle la crise allemande ?',
  'L’occupation franco-belge et la résistance passive désorganisent la production d’une région industrielle majeure, et l’État finance le soutien aux travailleurs mobilisés.',
  x='Ces difficultés budgétaires conduisent à recourir massivement à la création monétaire.',
  t='mec', b=1121)

c('Qu’appelle-t-on la monétisation du déficit public ?',
  'Le financement des dépenses publiques par création de monnaie, notamment à travers l’intervention de la banque centrale.',
  x='Elle devient massive en Allemagne en 1923, quand recettes fiscales et emprunts ne suffisent plus.',
  t='def', b=1129)

c('Pourquoi l’hyperinflation devient-elle cumulative ?',
  'Parce que les agents anticipent de nouvelles hausses de prix et se défont au plus vite de leur monnaie, ce qui accélère sa vitesse de circulation.',
  x='L’État doit alors émettre toujours davantage pour financer des dépenses dont le montant nominal augmente sans cesse.',
  t='mec', b=1136)

c('À quelle vitesse les prix progressent-ils en Allemagne en novembre 1923 ?',
  'Ils doublent approximativement toutes les 50 heures.',
  x='Un bien à 100 marks en vaut environ 200 après 50 heures, 400 après 100 heures et 800 après 150 heures.',
  t='fait', b=1154)

c('Quelle part des dépenses publiques allemandes la création monétaire finance-t-elle en octobre 1923 ?',
  'Environ 99 %, les recettes fiscales ne représentant plus qu’une part infime.',
  x='Le chiffre mesure l’effondrement complet du financement budgétaire traditionnel.',
  t='fait', b=1161)

c('Comment Friedman explique-t-il l’hyperinflation allemande, et quelle nuance le cours ajoute-t-il ?',
  'Une inflation durable suppose une expansion monétaire excessive, mais les déséquilibres réels, budgétaires et les anticipations jouent également un rôle.',
  x='Il ne faut donc pas réduire toute l’explication à la seule émission de billets.',
  t='aut', b=1144)

c('Quelle réforme met fin à l’hyperinflation allemande, et à quel taux de conversion ?',
  'L’introduction du Rentenmark le 15 novembre 1923, sur la base de 1 000 milliards d’anciens marks pour une nouvelle unité.',
  x='Le Reichsmark lui succède en 1924 ; la réforme s’accompagne de mesures de stabilisation budgétaire et monétaire.',
  t='fait', b=1177)

c('Quel événement politique de novembre 1923 illustre les effets de la crise monétaire allemande ?',
  'La tentative de putsch d’Adolf Hitler à Munich.',
  x='L’épisode montre qu’une crise monétaire peut devenir une crise économique, sociale et politique.',
  t='fait', b=1193)

c('Quelle stratégie monétaire la France adopte-t-elle, à l’inverse du Royaume-Uni ?',
  'Elle stabilise sa monnaie à une parité-or plus faible, en acceptant une dépréciation durable plutôt qu’un ajustement déflationniste.',
  x='La stabilisation aboutit au franc Poincaré en 1928.',
  t='mec', b=1208)

c('De combien la valeur-or du franc est-elle réduite lors de la stabilisation de 1928 ?',
  'Elle est divisée par environ 5 par rapport à sa définition antérieure.',
  x='Le pays n’a donc pas besoin d’imposer une déflation comparable à celle que subit le Royaume-Uni pour défendre son ancienne parité.',
  t='fait', b=1214)

c('Quels niveaux de chômage le cours compare-t-il entre France et Royaume-Uni avant 1929 ?',
  'Environ 4 % en France, contre 10 à 15 % au Royaume-Uni.',
  x='L’écart ne s’explique pas uniquement par le choix monétaire : les structures économiques et les situations nationales diffèrent aussi.',
  t='fait', b=1223)

# -------------------------------------------------------------- Gênes 1922

c('Quels obstacles rendent difficile le retour à l’étalon-or classique après 1918 ?',
  'La divergence des niveaux de prix, la répartition inégale des réserves métalliques, l’affaiblissement financier des puissances européennes et la divergence des politiques monétaires.',
  x='Restaurer les anciennes parités supposerait donc d’imposer de lourds sacrifices économiques.',
  t='mec', b=1239)

c('Que cherche à instaurer la conférence de Gênes de 1922 ?',
  'Un étalon de change-or, c’est-à-dire un régime de changes relativement stables qui limite la dépendance exclusive au métal.',
  x='Elle vise à reconstruire la coopération monétaire internationale désorganisée par la guerre.',
  t='fait', b=1248)

c('Sur quelles trois références repose l’étalon de change-or issu de Gênes ?',
  'L’or, la livre sterling et le dollar américain, les banques centrales pouvant détenir des devises internationales en réserves.',
  x='Le métal conserve son rôle d’actif de référence, mais il n’est plus la seule forme de réserve admise.',
  t='mec', b=1262)

c('Quel avantage l’étalon de change-or procure-t-il par rapport à l’étalon-or classique ?',
  'Il économise le métal : les échanges internationaux peuvent croître sans augmentation équivalente des réserves mondiales d’or.',
  x='Le système répond ainsi à la troisième fonction du SMI, l’alimentation en liquidités internationales.',
  t='mec', b=1276)

c('Quelle est la première fragilité de l’étalon de change-or ?',
  'Il ne correspond plus aux priorités des gouvernements, désormais attentifs à la croissance, à l’emploi et à la protection des populations contre les crises.',
  x='Le maintien d’une parité-or peut en effet exiger des politiques déflationnistes contraires à ces objectifs.',
  t='mec', b=1282)

c('Comment Keynes qualifie-t-il l’or en 1923, et que reproche-t-il à l’attachement métallique ?',
  'Il parle d’une « relique barbare » et dénonce des contraintes monétaires susceptibles d’aggraver les difficultés économiques intérieures.',
  x='A Tract on Monetary Reform développe aussi l’image des « menottes dorées » pesant sur les politiques économiques.',
  t='aut', b=1294)

c('Qu’est-ce que la stérilisation, et en quoi fausse-t-elle le mécanisme de Hume ?',
  'C’est l’opération par laquelle une banque centrale neutralise l’effet d’une variation de ses réserves extérieures sur la liquidité intérieure.',
  x='Un pays excédentaire peut ainsi accumuler du métal sans accepter l’inflation qui devrait réduire son excédent.',
  t='def', b=1318)

c('Quelle part des réserves mondiales d’or les États-Unis et la France détiennent-ils en 1932 ?',
  'Près de 70 % à eux deux.',
  x='Les pays excédentaires accumulent donc les réserves quand les déficitaires en manquent : le métal n’est pas réparti pour permettre un ajustement équilibré.',
  t='fait', b=1326)

c('Quelle est la troisième fragilité de l’étalon de change-or selon Kindleberger ?',
  'L’absence de leader hégémonique : la Grande-Bretagne ne peut plus jouer son rôle d’avant 1914 et les États-Unis ne souhaitent pas encore l’assumer.',
  x='Internationalisation incomplète du dollar, priorité donnée aux problèmes intérieurs et instabilité financière américaine en sont les signes.',
  t='aut', b=1337)

# --------------------------------------------------------------- 1929-1936

c('Quelle mesure protectionniste américaine de 1930 le cours retient-il ?',
  'Le tarif Hawley-Smoot, qui relève les droits de douane sur de nombreux produits importés.',
  x='Les partenaires riposten par leurs propres restrictions, et les échanges mondiaux s’effondrent.',
  t='fait', b=1361)

c('Quels instruments protectionnistes se développent après 1929, au-delà des droits de douane ?',
  'Les quotas, les contingentements, les restrictions quantitatives et les accords commerciaux préférentiels entre certains pays.',
  x='La première mondialisation laisse ainsi place à une démondialisation commerciale.',
  t='fait', b=1366)

c('Comment la politique de la Fed à la fin des années 1920 contribue-t-elle à la démondialisation financière ?',
  'En relevant ses taux pour limiter la spéculation, elle provoque le retour des capitaux américains qui finançaient l’Europe centrale.',
  x='L’Allemagne et l’Autriche dépendaient fortement de ces financements internationaux.',
  t='mec', b=1379)
c('Quelles économies connaissent de graves tensions financières en 1931 ?',
  'Plusieurs économies d’Europe centrale, notamment l’Allemagne et l’Autriche, où des crises bancaires éclatent.',
  x='Ces crises sont aggravées par l’arrêt brutal des entrées de capitaux étrangers.',
  t='fait', b=1390)

c('Que décide le Royaume-Uni en septembre 1931, et avec quel effet sur sa monnaie ?',
  'Il abandonne la convertibilité-or de la livre sterling, qui perd environ 30 % de sa valeur en quelques mois.',
  x='La dépréciation peut soutenir les exportations britanniques, mais les partenaires y voient une perte de compétitivité imposée.',
  t='fait', b=1418)

c('Pourquoi l’abandon de l’or par le Royaume-Uni produit-il un effet d’entraînement ?',
  'Parce que le pilier historique du système démontre qu’il est possible de renoncer à une parité devenue trop contraignante.',
  x='Les autres États peuvent dès lors être incités à suivre la même stratégie : c’est le début d’une guerre monétaire.',
  t='mec', b=1427)

c('Quelles décisions monétaires Roosevelt prend-il en 1933 et 1934 ?',
  'Il suspend en 1933 la convertibilité intérieure du dollar en or, puis modifie officiellement sa valeur métallique en 1934.',
  x='L’objectif est de lutter contre la déflation et de soutenir une économie où l’activité s’effondre et le chômage augmente.',
  t='fait', b=1438)

c('Comment le prix officiel de l’or évolue-t-il lors de la dévaluation américaine ?',
  'Il passe de 20,67 à 35 dollars l’once : il faut désormais davantage de dollars pour la même quantité de métal.',
  x='Cette parité de 35 dollars deviendra la référence du système de Bretton Woods.',
  t='fait', b=1442)

c('Quelle est l’ampleur exacte de la dévaluation du dollar de 1934 ?',
  'La monnaie conserve environ 59,1 % de son ancienne valeur-or : la dévaluation est donc d’environ 40,9 %.',
  x='Il faut distinguer cette baisse de la hausse du prix du métal en dollars, d’environ 69,3 % : les deux grandeurs ne se confondent pas.',
  t='form', b=1449)

c('Quels pays composent le bloc-or après les dévaluations britannique et américaine ?',
  'La France, la Belgique, les Pays-Bas, la Suisse et la Pologne, selon les étapes.',
  x='Ces pays maintiennent leur monnaie liée au métal, mais les dévaluations des autres dégradent leur compétitivité relative.',
  t='fait', b=1472)

c('Quand la France abandonne-t-elle sa parité-or, et dans quel contexte politique ?',
  'En 1936, sous le Front populaire ; la Belgique avait déjà dévalué en 1935.',
  x='Cet abandon progressif des anciennes parités confirme l’échec de la reconstruction monétaire de l’entre-deux-guerres.',
  t='fait', b=1488)

c('Qu’est-ce qu’une politique de beggar-thy-neighbor ?',
  'Une dévaluation destinée à améliorer la compétitivité nationale au détriment des partenaires, d’où le nom de politique d’appauvrissement du voisin.',
  x='Lorsqu’une économie est en récession, les entreprises cherchent des débouchés extérieurs que la dévaluation leur ouvre.',
  t='def', b=1495)

c('Pourquoi les dévaluations compétitives successives perdent-elles leur efficacité ?',
  'Parce que tous les pays ne peuvent pas améliorer simultanément leur compétitivité relative les uns par rapport aux autres.',
  x='L’escalade désorganise le commerce international sans amélioration collective durable.',
  t='mec', b=1511)

c('Quelles zones monétaires apparaissent avec la fragmentation du SMI dans les années 1930 ?',
  'La zone sterling, la zone dollar, le bloc-or et la zone mark, cette dernière reposant sur des accords bilatéraux et des contrôles de change.',
  x='Le système cesse ainsi de fonctionner comme un ensemble cohérent de règles communes.',
  t='fait', b=1530)

c('Qu’est-ce que le contrôle des changes ?',
  'L’ensemble des restrictions imposées par les autorités sur l’achat, la vente, la détention ou le transfert de devises.',
  x='Il vise à limiter les sorties de capitaux, préserver les réserves et protéger la monnaie nationale, au prix de la liberté de circulation.',
  t='def', b=1539)

c('Quelles trois raisons expliquent l’échec du système monétaire de l’entre-deux-guerres ?',
  'L’incompatibilité entre stabilité extérieure et stabilité intérieure, l’asymétrie des mécanismes d’ajustement, et l’absence de leader hégémonique.',
  x='Les pays poursuivent des objectifs nationaux divergents et aucune puissance ne garantit durablement la stabilité du système.',
  t='mec', b=1576)

c('Quelle conviction l’expérience des années 1930 fait-elle naître pour l’après-guerre ?',
  'Qu’un système monétaire international stable doit reposer sur des règles négociées, des institutions de coopération et la conciliation de la stabilité extérieure avec la croissance et le plein emploi.',
  x='C’est le programme que les Alliés tenteront de réaliser à Bretton Woods en 1944.',
  t='mec', b=1577)
