# -*- coding: utf-8 -*-
"""Sujets de dissertation corrigés — deuxième année, chapitre 8 (3/3)."""

S3 = []

S3.append({
 'title': 'Les marchés financiers sont-ils efficients ?',
 'problematique': 'Si le prix d’un actif est censé résumer l’information '
   'disponible et orienter l’épargne vers les projets les plus productifs, '
   'comment expliquer que les marchés portent des cours à des niveaux que '
   'les profits attendus ne suffisent pas à justifier ?',
 'mobiliser': '2ᵉ année ch. 8 (efficience informationnelle de Fama, cinq '
   'fonctions des marchés, diversification et ETF indiciels, bulle '
   'spéculative et spéculation à crédit, valeur des actifs selon Giraud, '
   'accélérateur financier, paradoxe de Lucas) · 2ᵉ année ch. 7 (spéculation '
   'stabilisatrice chez Friedman, valeur fondamentale du change) · 1ʳᵉ année '
   'ch. 4 (marchés et imperfections) · Auteurs : Fama, Giraud, Bourguinat, '
   'Lucas',
 'commentaire': 'Le sujet exige de définir l’efficience au sens exact de Fama '
   '— informationnelle — et de ne pas la confondre avec l’optimalité de '
   'l’allocation. Trois temps : la fonction informationnelle du prix est '
   'réelle et utile ; elle est limitée par la formation même de la valeur et '
   'par les comportements ; les faits d’allocation internationale tranchent.',
 'intro': 'Selon Eugene Fama, un marché est efficient sur le plan '
   'informationnel lorsque les prix reflètent l’information disponible, de '
   'sorte qu’il est difficile d’obtenir un rendement supérieur en exploitant '
   'cette information. L’affirmation est forte, car elle fait du prix un '
   'instrument d’allocation : si le prix dit l’information, l’épargne se '
   'dirige vers les projets les plus productifs. Or Pierre-Noël Giraud '
   'rappelle qu’un actif financier a pour valeur ce que les investisseurs '
   'attendent de ses revenus futurs — un changement d’anticipations la modifie '
   'donc rapidement, et le crédit amplifie cette variation. L’efficience '
   'repose ainsi sur une information portant sur un avenir qui n’existe pas '
   'encore. Faut-il en conclure que les prix de marché n’informent pas, ou '
   'qu’ils informent imparfaitement sur une grandeur elle-même incertaine ?',
 'plan': [
  'I. La fonction informationnelle des prix est réelle, et elle est utile',
  'A. Le marché départage des projets que nul ne pourrait comparer autrement',
  '1) Au sens de Fama, l’efficience informationnelle signifie que les prix reflètent l’information disponible et qu’il est difficile d’en tirer un rendement supérieur.',
  '2) Les marchés fournissent de l’information par les prix et permettent de comparer des projets très différents, selon les cinq fonctions recensées par le cours.',
  '3) Ils organisent aussi la liquidité, en permettant de vendre un titre sans attendre son échéance, ce qui abaisse le coût du financement.',
  'B. Ils remplissent des fonctions que le crédit bancaire ne couvre pas',
  '1) Le financement direct met en relation l’émetteur et l’investisseur sur les marchés primaire — émission de titres nouveaux — et secondaire — échange de titres existants.',
  '2) Le financement intermédié passe par une banque qui collecte des dépôts et accorde des crédits, exerçant la transformation de maturité.',
  '3) Le décloisonnement a conduit à la coexistence et à la combinaison des deux circuits : l’opposition héritée des années 1980 n’a plus de portée opératoire.',
  'C. La diversification repose sur la même logique de prix',
  '1) Diversifier consiste à combiner des actifs imparfaitement corrélés afin de réduire l’exposition à une entreprise, un secteur ou un pays.',
  '2) Les ETF indiciels permettent cette diversification à faible coût : le secteur dépasse 15 000 milliards de dollars d’actifs en 2025.',
  '3) Les marchés permettent enfin le transfert de risque par les dérivés, qu’il s’agisse de couverture ou de spéculation.',
  'II. Mais la formation même de la valeur limite l’efficience',
  'A. La valeur d’un actif porte sur un avenir incertain',
  '1) Giraud montre que la valeur dépend des revenus futurs attendus, et qu’un changement d’anticipations la modifie rapidement.',
  '2) Le crédit amplifie cette variation, puisqu’il permet de prendre des positions supérieures au capital engagé.',
  '3) La bulle spéculative en résulte : les anticipations de profits futurs peuvent devenir excessivement optimistes et pousser le cours à des niveaux difficiles à justifier.',
  'B. Le crédit transforme une anticipation en dynamique de prix',
  '1) La spéculation à crédit suit un enchaînement précis : anticipation de gains, emprunt, position supérieure aux fonds propres, amplification de la hausse puis de la chute.',
  '2) Les épisodes le confirment : après le Plaza de 1985, la baisse des taux japonais nourrit une bulle immobilière et boursière qui éclate au début des années 1990 ; aux États-Unis, l’éclatement de la bulle Internet est suivi d’entrées de capitaux, de conditions de financement favorables et d’une montée du crédit immobilier jusqu’aux subprimes.',
  '3) L’accélérateur financier institutionnalise cette procyclicité : en expansion, revenus et valeur des garanties augmentent, les emprunteurs sont jugés plus solides et le crédit s’étend ; au retournement, la confiance recule, les garanties se dévalorisent et la solvabilité se dégrade.',
  'C. Les mécanismes de l’intermédiation non bancaire aggravent ces écarts',
  '1) La transformation de maturité oblige à vendre dans l’urgence en cas de retrait, ce qui déconnecte le prix de la valeur.',
  '2) La transformation de liquidité crée une vulnérabilité au retrait massif lorsque la liquidité promise excède celle des actifs détenus.',
  '3) L’effet de levier amplifie les pertes autant que les gains, et ces trois mécanismes avaient aggravé la crise de 2008.',
  'III. Les faits d’allocation internationale tranchent la question',
  'A. Le paradoxe de Lucas contredit la prédiction néoclassique',
  '1) Les rendements marginaux décroissants veulent que le capital soit plus productif là où il est rare, et circule donc des pays riches vers les pays pauvres.',
  '2) Robert Lucas constate en 1990 que les flux observés sont bien inférieurs à cette prédiction : c’est le paradoxe de Lucas.',
  '3) Les explications avancées renvoient au risque institutionnel, à la qualité du capital humain et aux infrastructures : le prix ne compense pas ces écarts.',
  'B. Les flux vont des pays à capacité de financement vers ceux qui ont un besoin, indépendamment du niveau de développement',
  '1) Les États-Unis sont emprunteurs nets au XIXe siècle puis créanciers au XXe, le Japon, l’Allemagne et la Chine suivant des trajectoires comparables.',
  '2) Les marchés financiers mondiaux restent très concentrés : les États-Unis représentent environ la moitié de la capitalisation mondiale en 2025.',
  '3) La capitalisation américaine atteint plus de 200 % du PIB contre moins de 100 % en Europe : l’allocation reflète la profondeur des marchés autant que la productivité des projets.',
  'C. L’efficience informationnelle n’implique donc pas l’optimalité de l’allocation',
  '1) Le prix peut résumer l’information disponible tout en orientant l’épargne vers les actifs les plus liquides plutôt que vers les projets les plus productifs.',
  '2) Les financements les plus difficiles à obtenir sont précisément ceux dont les rendements sont les plus incertains, comme l’innovation ou la transition.',
  '3) La réponse institutionnelle consiste alors à corriger l’allocation par des dispositifs explicites : financement public à horizon long, capital-risque, prêt bonifié et obligation verte.',
 ],
 'conclusion': 'Les marchés financiers sont efficients au sens précis que lui '
   'donne Fama — les prix reflètent l’information disponible et il est '
   'difficile d’en tirer un rendement supérieur — et cette propriété n’est pas '
   'mince, puisqu’elle permet de départager des projets que nul ne saurait '
   'comparer autrement. Mais cette efficience ne garantit pas l’optimalité de '
   'l’allocation, et c’est la confusion à éviter. Trois constats l’établissent. '
   'La valeur d’un actif porte sur des revenus futurs attendus, ce qui rend '
   'les prix sensibles à toute révision d’anticipations, amplifiée par le '
   'crédit. La spéculation à crédit et l’accélérateur financier transforment '
   'ensuite cette sensibilité en dynamique cumulative, comme l’ont montré la '
   'bulle japonaise d’après le Plaza et la bulle Internet. L’allocation '
   'internationale, enfin, contredit la prédiction néoclassique : le paradoxe '
   'de Lucas montre que le capital ne va pas là où il est rare, et la moitié '
   'de la capitalisation mondiale reste concentrée aux États-Unis. Le prix dit '
   'l’information ; il ne dit pas l’utilité sociale du projet, ce qui justifie '
   'les dispositifs publics qui corrigent l’allocation sans prétendre remplacer '
   'le marché.',
})

S3.append({
 'title': 'Comment prévenir les crises de change plutôt que les guérir ?',
 'problematique': 'Si les crises de change naissent de vulnérabilités '
   'accumulées avant le retournement, pourquoi les politiques de prévention '
   'ont-elles été si longtemps négligées au profit des interventions '
   'd’urgence ?',
 'mobiliser': '2ᵉ année ch. 8 (trois générations de crises de change, '
   'réserves de change, réserve obligatoire non rémunérée, taxation des flux '
   'entrants, outils macroprudentiels, filet de sécurité, dette intérieure) · '
   '2ᵉ année ch. 7 (trilemme, dilemme de Rey, régimes de change) · 2ᵉ année '
   'ch. 6 (dévaluation) · Auteurs : Krugman (1979, 1998), Obstfeld (1994), '
   'Rey (2015), Gopinath (2019)',
 'commentaire': 'Le sujet est un sujet de politique économique : il faut '
   'raisonner sur l’efficacité comparée des instruments, pas seulement '
   'décrire les crises. Trois temps : le diagnostic — la vulnérabilité '
   'précède le déclencheur ; les instruments de prévention et leur logique '
   'temporelle ; les obstacles doctrinaux et institutionnels qui ont retardé '
   'leur adoption.',
 'intro': 'En septembre 1992, la livre sterling quitte le système monétaire '
   'européen ; en 1994-1995, le Mexique voit sa formation brute de capital '
   'reculer de 30,9 % ; en 1997-1998, la Thaïlande subit une crise jumelle. '
   'Dans les trois cas, l’intervention s’est produite après le retournement, '
   'et dans les trois cas la vulnérabilité était antérieure. Or la '
   'classification des crises de change en trois générations — Krugman en '
   '1979, Obstfeld en 1994, Krugman à nouveau en 1998 — montre que le '
   'déclencheur varie mais que la fragilité préexiste toujours. Si tel est le '
   'cas, la prévention devrait être plus efficace que le traitement. Reste à '
   'comprendre pourquoi elle a été si longtemps considérée comme un archaïsme.',
 'plan': [
  'I. Le diagnostic est établi : la vulnérabilité précède le déclencheur',
  'A. Les trois générations de crises ont des points de départ distincts',
  '1) Première génération, Krugman 1979 : une parité fixe devient incompatible avec la politique économique ou les déséquilibres, les réserves s’épuisent et la dévaluation devient inévitable — Mexique 1994-1995.',
  '2) Deuxième génération, Obstfeld 1994 : les marchés anticipent que les autorités préféreront l’activité à la parité, et la défense devient trop coûteuse — livre sterling en septembre 1992.',
  '3) Troisième génération, Krugman 1998 : banques et entreprises accumulent des dettes courtes en devises pour financer des actifs incertains, et la dépréciation dégrade les bilans — Thaïlande 1997-1998.',
  'B. Les trois configurations partagent la même mécanique de bilan',
  '1) La dépréciation renchérit en monnaie nationale les dettes libellées en devises, et le dollar représente environ 60 % des prêts internationaux.',
  '2) Le sudden stop — chute brutale des entrées de capitaux, parfois accompagnée d’une fuite des fonds déjà placés — transforme la fragilité en crise ouverte.',
  '3) La crise jumelle associe crise bancaire et crise de change, chacune aggravant l’autre.',
  'C. Les signaux sont observables avant le retournement',
  '1) La montée du levier, du crédit ou de l’endettement extérieur signale une vulnérabilité, même si la date du retournement reste incertaine.',
  '2) La maturité et la devise des engagements donnent la mesure de l’exposition, puisqu’elles déterminent le montant à refinancer en cas de retrait.',
  '3) Les seuils statistiques existent : une dépréciation annuelle supérieure à 15 % sert de repère pour qualifier une crise de change.',
  'II. Les instruments de prévention existent, et leur logique est temporelle',
  'A. Les réserves de change constituent la première protection',
  '1) Elles servent à intervenir sur le marché, à honorer des paiements extérieurs et à rassurer les créanciers.',
  '2) Leur niveau optimal dépend de l’exposition à un retrait brutal, donc de la dette courte, des engagements en devises et de la stabilité des créanciers.',
  '3) En 2014, les réserves estimées nécessaires dépassaient les réserves observées dans la plupart des pays représentés : l’accumulation a un coût de rendement, ce qui limite cette voie.',
  'B. Trois instruments encadrent les flux les plus volatils',
  '1) La réserve obligatoire non rémunérée immobilise une fraction des capitaux entrants, ce qui réduit le rendement des placements courts — Chili et Colombie.',
  '2) La taxation de certains flux entrants renchérit les placements de portefeuille, freine les afflux et limite l’appréciation — Brésil, notamment à partir de 2009.',
  '3) Les outils macroprudentiels plafonnent les dettes en devises ou imposent des exigences de liquidité, en particulier pour les emprunteurs rémunérés en monnaie nationale.',
  'C. Encadrer les entrées est plus efficace que freiner les sorties',
  '1) Agir en amont limite l’accumulation de dettes courtes et en devises, donc le montant à refinancer si les prêteurs se retirent.',
  '2) Agir pendant la crise ne fait que gagner du temps sur une dette déjà contractée : la différence d’efficacité est de nature temporelle, non d’intensité.',
  '3) Le financement en monnaie nationale prolonge la même logique : une dépréciation n’augmente pas mécaniquement le montant dû, et la dette intérieure prend davantage de place entre 2000 et 2024.',
  'III. Les obstacles sont doctrinaux et institutionnels',
  'A. Les contrôles de capitaux ont longtemps été disqualifiés',
  '1) Le Consensus de Washington, élaboré par John Williamson en 1989 à propos de l’Amérique latine, a orienté les programmes vers la libéralisation.',
  '2) Les travaux récents ont rouvert le débat : Hélène Rey montre en 2015 que la mobilité des capitaux réduit en pratique le trilemme à un dilemme.',
  '3) Gita Gopinath soutient en 2019 que des contrôles ciblés peuvent servir d’instrument prudentiel lorsque des financements étrangers trop faciles encouragent l’endettement.',
  'B. Le filet de sécurité reste conçu pour le traitement plus que pour la prévention',
  '1) Quatre niveaux d’intervention existent : réserves nationales, swaps et prêts bilatéraux, accords régionaux comme le Mécanisme européen de stabilité, prêts du FMI et allocations de DTS.',
  '2) Trois problèmes appellent trois réponses distinctes : manque temporaire de devises, dette insoutenable, fragilité persistante — confondre les trois conduit à prêter à un débiteur insolvable.',
  '3) L’ajustement demandé doit être calibré : en pleine récession, une hausse rapide des impôts ou une baisse des dépenses comprime la demande, reproche adressé par Krugman et Stiglitz aux programmes de 1997-1998.',
  'C. La prévention suppose enfin une coopération que rien n’impose',
  '1) Les politiques monétaires des grandes économies produisent des effets externes : la remontée des taux américains déclenche des sorties de capitaux des émergents.',
  '2) La concertation observée en 2008-2009, avec les swaps de la Fed et le G20 de Londres, montre que la coopération fonctionne mais reste discrétionnaire.',
  '3) La solution durable passe donc par des dispositifs permanents — lignes de liquidité préqualifiées, supervision par activité, développement des marchés obligataires intérieurs — plutôt que par des interventions négociées dans l’urgence.',
 ],
 'conclusion': 'Prévenir une crise de change coûte moins cher que la guérir, '
   'et la raison en est purement temporelle : encadrer les entrées limite '
   'l’accumulation de dettes courtes en devises, tandis que freiner les '
   'sorties pendant la crise ne fait que gagner du temps sur une dette déjà '
   'contractée. Les instruments sont connus et ont été éprouvés — réserve '
   'obligatoire non rémunérée au Chili et en Colombie, taxation des flux '
   'entrants au Brésil, plafonds macroprudentiels sur les engagements en '
   'devises — et la trajectoire de la dette intérieure entre 2000 et 2024 '
   'montre qu’un financement en monnaie nationale est un levier accessible. '
   'Si la prévention a tardé, c’est pour deux raisons. La première est '
   'doctrinale : la libéralisation promue à partir du Consensus de Washington '
   'faisait des contrôles un archaïsme, et il a fallu Hélène Rey en 2015 puis '
   'Gita Gopinath en 2019 pour leur rendre le statut d’instrument prudentiel. '
   'La seconde est institutionnelle : le filet de sécurité international est '
   'organisé pour répondre aux crises, non pour empêcher les fragilités de se '
   'former. Tant que les dispositifs permanents resteront moins développés que '
   'les interventions d’urgence, la prévention dépendra de la décision '
   'nationale, donc de la volonté de renoncer à des entrées de capitaux '
   'immédiatement favorables.',
})

S3.append({
 'title': 'La stabilité financière internationale est-elle un bien public mondial ?',
 'problematique': 'Si la stabilité financière bénéficie à tous sans qu’aucun '
   'État n’ait intérêt à en supporter seul le coût, par quels mécanismes '
   'peut-elle être produite en l’absence d’autorité mondiale ?',
 'mobiliser': '2ᵉ année ch. 8 (risque systémique, interconnexion, filet de '
   'sécurité, FMI et DTS, difficultés de la régulation, IFNB, créanciers '
   'chinois) · 2ᵉ année ch. 7 (coopération monétaire, swaps de la Fed, '
   'dilemme de Triffin, DTS) · 2ᵉ année ch. 4 (biens publics mondiaux, '
   'institutions) · Auteurs : Kindleberger, Triffin, Rey, Horn et al. (2023)',
 'commentaire': 'Le sujet appelle à qualifier précisément la stabilité au '
   'regard des deux critères du bien public — non-rivalité et '
   'non-excluabilité — puis à examiner les trois modes de production '
   'observés : hégémonique, coopératif, institutionnel. La discussion sur le '
   'passager clandestin et sur l’aléa moral est au cœur du sujet.',
 'intro': 'La crise des subprimes a montré qu’un problème né sur un segment '
   'du crédit immobilier américain se diffuse bien au-delà des emprunteurs '
   'initiaux, par le jeu des créanciers et des contreparties. Personne ne peut '
   'donc être exclu des effets d’une crise financière, et la protection dont '
   'bénéficie un pays n’en prive aucun autre : la stabilité financière '
   'internationale présente bien les deux caractéristiques d’un bien public '
   'mondial, la non-rivalité et la non-excluabilité. Mais un bien public n’est '
   'pas produit spontanément : chacun a intérêt à en bénéficier sans en payer '
   'le prix. La question est donc moins de qualifier la stabilité que '
   'd’identifier qui peut la produire, et à quelles conditions.',
 'plan': [
  'I. La stabilité financière présente bien les caractéristiques d’un bien public mondial',
  'A. L’interconnexion rend l’exclusion impossible',
  '1) Une perte concentrée dans un fonds atteint ses créanciers et ses contreparties : les banques qui lui prêtent, détiennent ses titres ou lui vendent des dérivés.',
  '2) La crise des subprimes a montré qu’un problème se diffuse bien au-delà des emprunteurs initiaux : localiser les risques est la première difficulté de la régulation.',
  '3) L’intermédiation financière non bancaire porte environ 51 % des actifs financiers mondiaux en 2024, et dans les émergents ces intermédiaires réalisent environ 80 % des entrées de capitaux de portefeuille.',
  'B. Les effets externes des politiques nationales sont massifs',
  '1) Une remontée des taux américains déclenche des sorties de capitaux des économies émergentes, sans qu’aucune décision n’ait été prise par celles-ci.',
  '2) Hélène Rey montre en 2015 que la mobilité des capitaux réduit le trilemme à un dilemme : même en changes flottants, l’autonomie monétaire est entamée.',
  '3) Le dilemme de Triffin décrit une tension structurelle du même ordre : fournir au monde la liquidité dont il a besoin suppose des engagements extérieurs croissants, qui finissent par peser sur la confiance.',
  'C. Nul n’a cependant intérêt à en supporter seul le coût',
  '1) L’accumulation de réserves protège l’économie qui la pratique, mais elle a un coût de rendement et laisse la vulnérabilité collective inchangée.',
  '2) Les règles de Bâle visent les banques, alors que l’activité peut se déplacer vers d’autres intermédiaires : réguler par statut déplace le risque au lieu de le réduire.',
  '3) Autorités et firmes se disputent par ailleurs les spécialistes capables de reconstituer des expositions transfrontalières complexes : la deuxième difficulté de la régulation est un problème de moyens.',
  'II. Sa production repose aujourd’hui sur trois mécanismes imparfaits',
  'A. La production hégémonique : un prêteur en dernier ressort de fait',
  '1) Les swaps de la Réserve fédérale ont fourni des dollars à d’autres banques centrales lors de la crise de 2008-2009, assurant une fonction mondiale sans mandat mondial.',
  '2) Cette fourniture reste discrétionnaire et sélective : elle dépend de la décision de l’émetteur de la monnaie clé, non d’un droit des bénéficiaires.',
  '3) Elle engendre de surcroît un aléa moral : un agent protégé modifie son comportement lorsqu’il ne supporte qu’une partie des conséquences de ses décisions.',
  'B. La production coopérative : des engagements réversibles',
  '1) Le G20 de Londres en 2009 a coordonné des engagements de relance et de renforcement des ressources du FMI.',
  '2) Les accords régionaux, comme le Mécanisme européen de stabilité, mutualisent une capacité de prêt entre pays voisins.',
  '3) Mais la coopération se relâche lorsque les intérêts divergent : l’histoire monétaire montre une alternance de phases de concertation et de phases de concurrence.',
  'C. La production institutionnelle : le filet de sécurité et ses limites',
  '1) Quatre niveaux le composent : réserves nationales, swaps et prêts bilatéraux, accords régionaux, prêts du FMI et allocations de droits de tirage spéciaux.',
  '2) Trois problèmes appellent trois réponses distinctes : manque temporaire de devises, dette insoutenable, fragilité persistante.',
  '3) La conditionnalité est le prix de cette assurance, et son calibrage est contesté : Krugman et Stiglitz reprochent aux programmes de 1997-1998 d’avoir comprimé la demande en pleine récession.',
  'III. La fragmentation des créanciers rend la coordination plus difficile',
  'A. L’émergence de nouveaux prêteurs publics redistribue le pouvoir',
  '1) La Chine est devenue un créancier public majeur : plus de 170 milliards de dollars de liquidités d’urgence liées aux swaps entre 2000 et 2021 selon Horn et al., et environ 70 milliards de prêts de sauvetage.',
  '2) Ses créances publiques sur les émergents atteignent environ 350 milliards de dollars vers 2017 et dépassent celles des membres du Club de Paris à partir du milieu des années 2010.',
  '3) La coordination des restructurations en devient plus complexe, puisque les créanciers ne partagent plus un cadre commun de négociation.',
  'B. Les fonds souverains ajoutent une dimension stratégique',
  '1) On recense environ 179 véhicules et plus de 16 000 milliards de dollars d’actifs, après une multiplication par sept de leur nombre en une vingtaine d’années.',
  '2) Leur logique peut être patrimoniale, comme pour le fonds norvégien, ou stratégique, comme pour les investissements chinois ciblés.',
  '3) Parmi les 2 000 plus grandes entreprises mondiales, la part de celles à participation publique dominante serait passée d’environ 10 % à 20 % : la frontière entre investissement et politique se brouille.',
  'C. La réponse passe donc par une régulation par activité plutôt que par statut',
  '1) La troisième difficulté de la régulation est le déplacement de l’activité : même un compartiment bien surveillé perd son objet si les opérations migrent ailleurs.',
  '2) Superviser les fonctions — transformation de maturité, transformation de liquidité, levier — plutôt que les acteurs permettrait de suivre le risque là où il se forme.',
  '3) Les instruments préventifs nationaux conservent leur rôle, puisque la réserve obligatoire non rémunérée du Chili ou la taxation brésilienne des flux entrants réduisent la vulnérabilité sans attendre un accord mondial.',
 ],
 'conclusion': 'La stabilité financière internationale est bien un bien '
   'public mondial : l’interconnexion rend l’exclusion impossible, puisqu’une '
   'perte née sur un segment du crédit américain atteint des créanciers du '
   'monde entier, et la protection d’un pays n’en prive aucun autre. Elle '
   'souffre donc du défaut propre à tous les biens publics, le passager '
   'clandestin, aggravé ici par un paradoxe : les instruments les plus '
   'efficaces sont nationaux — réserves, réserve obligatoire non rémunérée, '
   'plafonds sur les dettes en devises — alors que le bien à produire est '
   'collectif. Les trois modes de production observés sont tous incomplets. Le '
   'mode hégémonique, par les swaps de la Fed, est discrétionnaire et nourrit '
   'l’aléa moral. Le mode coopératif, illustré par le G20 de 2009, est '
   'réversible dès que les intérêts divergent. Le mode institutionnel, porté '
   'par le FMI et les accords régionaux, se heurte à la contestation de sa '
   'conditionnalité et désormais à la fragmentation des créanciers, la Chine '
   'ayant dépassé le Club de Paris au milieu des années 2010. Le progrès le '
   'plus accessible n’est donc pas une nouvelle institution, mais un '
   'changement de méthode : superviser les fonctions financières plutôt que '
   'les statuts, afin que le risque ne se déplace plus à mesure qu’on le '
   'régule.',
})

S3.append({
 'title': 'Le capitalisme actionnarial a-t-il transformé le financement de l’économie ?',
 'problematique': 'Si la montée de la valeur actionnariale a modifié les '
   'critères de décision des entreprises, cette transformation a-t-elle changé '
   'la nature du financement ou seulement la répartition de ses fruits ?',
 'mobiliser': '2ᵉ année ch. 8 (valeur actionnariale, financement direct et '
   'intermédié, décloisonnement, ETF indiciels, hedge funds, horizon des '
   'investisseurs, financement de l’innovation, fonds souverains) · 2ᵉ année '
   'ch. 1 (globalisation financière) · 1ʳᵉ année ch. 9 (entreprise et '
   'gouvernance) · Auteurs : Giraud, Fama, Plihon (2025), Mazzucato',
 'commentaire': 'Le sujet porte sur une transformation institutionnelle : il '
   'faut en identifier les canaux précis plutôt que de dénoncer la '
   'financiarisation en général. Trois temps : la transformation est réelle et '
   'ses canaux sont identifiables ; elle a modifié l’horizon des décisions ; '
   'mais elle ne suffit pas à expliquer les difficultés de financement, qui '
   'relèvent aussi de la nature des projets.',
 'intro': 'La valeur actionnariale désigne une gestion orientée vers la '
   'valeur créée pour les actionnaires, mesurée par le cours de l’action et '
   'les dividendes. Formulée comme un principe de gouvernance, elle a des '
   'effets concrets sur le financement : elle change les critères selon '
   'lesquels une entreprise décide d’investir, de distribuer ou de racheter ses '
   'propres titres. Or les marchés financiers mondiaux se sont '
   'considérablement approfondis — les États-Unis représentent environ la '
   'moitié de la capitalisation mondiale en 2025, avec plus de 200 % du PIB '
   'contre moins de 100 % en Europe. Faut-il en conclure que le capitalisme '
   'actionnarial a transformé le financement de l’économie, ou qu’il a surtout '
   'modifié la répartition des ressources entre les apporteurs de capitaux ?',
 'plan': [
  'I. La transformation est réelle, et ses canaux sont identifiables',
  'A. Le décloisonnement a rapproché les circuits de financement',
  '1) Le financement direct met en relation l’émetteur et l’investisseur sur le marché primaire — titres nouveaux — et le marché secondaire — titres existants.',
  '2) Le financement intermédié passe par une banque qui collecte des dépôts, accorde des crédits et exerce la transformation de maturité.',
  '3) Le décloisonnement a conduit à leur coexistence et à leur combinaison : un même placement peut associer une obligation, une devise et un dérivé.',
  'B. La composition des investisseurs s’est modifiée',
  '1) Les ETF indiciels permettent une diversification à faible coût et dépassent 15 000 milliards de dollars d’actifs en 2025.',
  '2) Les hedge funds comptent environ 30 000 fonds fin 2022, dont plus de 65 % aux États-Unis, et plus de 5 000 milliards de dollars d’actifs fin 2024.',
  '3) Le poids des flux privés et des intermédiaires non bancaires s’est accru au détriment des banques centrales et des investisseurs de long terme.',
  'C. Les critères de décision des entreprises s’en trouvent déplacés',
  '1) La valeur actionnariale oriente la gestion vers la valeur créée pour les actionnaires, mesurée par le cours et les dividendes.',
  '2) Pierre-Noël Giraud rappelle que la valeur d’un actif dépend des revenus futurs attendus : la gouvernance par le cours revient à piloter l’entreprise par une anticipation.',
  '3) Dominique Plihon analyse en 2025 la place prise par les acteurs financiers dans les décisions productives, ce qui prolonge l’analyse des trois stades de Bourguinat.',
  'II. Elle a surtout modifié l’horizon des décisions de financement',
  'A. La stabilité d’un financement dépend du profil du créancier',
  '1) Le cours souligne que la stabilité dépend du profil de l’investisseur, de son horizon et de sa stratégie, non du seul montant apporté.',
  '2) Les investisseurs de long terme — assureurs, fonds de pension, fonds souverains patrimoniaux — supportent des rendements différés que d’autres n’acceptent pas.',
  '3) Les flux de portefeuille se retournent au contraire rapidement, et dans les émergents les intermédiaires non bancaires réalisent environ 80 % de ces entrées.',
  'B. La procyclicité du financement s’est accentuée',
  '1) L’accélérateur financier rend la finance procyclique : les conditions se desserrent en expansion et se durcissent au retournement.',
  '2) Les mécanismes de l’intermédiation non bancaire — transformation de maturité, transformation de liquidité, levier — amplifient ces mouvements.',
  '3) Ces trois mécanismes ont aggravé la crise de 2008, et l’activité s’est depuis déplacée vers un périmètre que les règles de Bâle ne visent pas.',
  'C. La répartition des ressources entre apporteurs de capitaux s’est redessinée',
  '1) Les revenus du capital versés à l’étranger ou reçus de l’étranger entrent directement dans le solde courant, selon l’identité comptable rappelée par le cours.',
  '2) La position extérieure nette est modifiée par la valorisation des actifs, et non seulement par le cumul des soldes courants.',
  '3) Les États-Unis en tirent un privilège de rendement évalué par Kenneth Rogoff entre 0,5 et 1 % du PIB, malgré une position extérieure nette d’environ − 90 %.',
  'III. Mais elle n’explique pas à elle seule les difficultés de financement',
  'A. Certains projets sont difficiles à financer par nature',
  '1) L’innovation suppose des montants élevés, d’où un décalage entre les besoins d’investissement et les ressources mobilisées, et les innovations radicales demandent parfois plusieurs années avant de dégager un rendement.',
  '2) Elle produit par ailleurs des externalités positives, puisque les connaissances bénéficient à d’autres que l’innovateur : le rendement privé est inférieur au rendement social.',
  '3) Les mêmes caractéristiques se retrouvent dans la transition écologique, où les coûts sont immédiats et les bénéfices différés.',
  'B. Les dispositifs publics corrigent ces défaillances sans supprimer le marché',
  '1) Le financement public raisonne à horizon long et prend en compte les retombées collectives, ce qui permet de soutenir des projets que le calcul privé écarte.',
  '2) Les prêts bonifiés abaissent le coût du financement en dessous des conditions de marché pour certains projets prioritaires.',
  '3) Le capital-risque prend des participations dans de jeunes entreprises, les gains sur les projets qui réussissent compensant les pertes sur ceux qui échouent, et l’obligation verte affecte les fonds levés à des projets présentant un bénéfice environnemental.',
  'C. La question reste celle de l’allocation plutôt que du volume',
  '1) Le paradoxe de Lucas montre que le capital ne va pas là où il est le plus rare, le risque institutionnel et la qualité du capital humain l’emportant sur le rendement marginal.',
  '2) L’efficience informationnelle au sens de Fama ne garantit donc pas l’optimalité de l’allocation : le prix dit l’information disponible, non l’utilité sociale du projet.',
  '3) La montée des fonds souverains — environ 179 véhicules, plus de 16 000 milliards de dollars — montre que la puissance publique revient dans l’allocation par la propriété autant que par la réglementation.',
 ],
 'conclusion': 'Le capitalisme actionnarial a transformé le financement de '
   'l’économie, mais pas là où on le dit généralement. Il n’a pas réduit le '
   'volume disponible : les marchés se sont approfondis, les ETF indiciels '
   'dépassent 15 000 milliards de dollars et la capitalisation américaine '
   'excède 200 % du PIB. Ce qu’il a changé, c’est l’horizon et la répartition. '
   'L’horizon d’abord, puisque la stabilité d’un financement dépend du profil '
   'de l’investisseur, et que le poids des flux de portefeuille s’est accru au '
   'détriment des apporteurs de long terme, jusqu’à représenter environ 80 % '
   'des entrées dans les émergents. La répartition ensuite, puisque la '
   'valorisation des actifs modifie la position extérieure nette et procure '
   'aux États-Unis un privilège de rendement de 0,5 à 1 % du PIB. Mais il '
   'serait inexact de lui imputer toutes les difficultés de financement : '
   'l’innovation et la transition écologique sont difficiles à financer par '
   'leur nature même — incertitude du résultat, délais longs, actifs '
   'peu de revenus établis et de garanties, externalités — et le paradoxe de '
   'Lucas rappelle que '
   'le capital ne va pas spontanément là où il manque. La transformation à '
   'l’œuvre est donc moins une financiarisation subie qu’un déplacement des '
   'critères d’allocation, auquel répondent des dispositifs publics explicites '
   'et, désormais, le retour de l’État par la propriété.',
})
