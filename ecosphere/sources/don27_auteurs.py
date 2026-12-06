# -*- coding: utf-8 -*-
"""Auteurs du chapitre 7 de deuxième année (clé 27).

AUTEURS : fiches complètes. Un auteur déjà présent dans la section reçoit le
nouveau chapitre et, le cas échéant, ses œuvres manquantes.
AJOUT : auteurs déjà présents qui doivent simplement être rattachés au chapitre.
MAJ : phrase ajoutée à la fiche d'un auteur déjà présent, lorsque le chapitre
apporte une contribution que sa fiche ne mentionnait pas.
"""

AUTEURS = [
 {'name': "Robert Triffin", 'dates': "1911-1993",
  'courant': "Économie monétaire internationale", 'chapters': [27],
  'idea': "Le dilemme de la monnaie internationale : la liquidité mondiale se "
          "paie d’une perte de confiance",
  'oeuvres': ["Gold and the Dollar Crisis (1960)"],
  'detail': "Triffin met en évidence en 1960 la contradiction fondamentale du "
            "système de Bretton Woods. Pour que le dollar remplisse son rôle "
            "international, il doit être largement diffusé hors des États-Unis : "
            "le monde a besoin de liquidités pour financer ses échanges. Mais "
            "chaque dollar détenu à l’étranger est un engagement potentiel de "
            "conversion en or. Lorsque les avoirs officiels étrangers dépassent "
            "les réserves d’or américaines, la convertibilité cesse d’être "
            "crédible. La part américaine de l’or mondial passe de 66 % en 1946 "
            "à 38 % en 1961 puis 24 % en 1971, pendant que les engagements "
            "augmentent. Le raisonnement vaut par analogie pour la livre "
            "sterling avant 1914. Triffin critiquera aussi les accords de la "
            "Jamaïque de 1976, qu’il compare à une « comédie bouffonne ».",
  'phrase': "Le dilemme de Triffin est le mécanisme le plus rentable du "
            "chapitre : il explique la chute de Bretton Woods, éclaire le déclin "
            "de la livre sterling et se réécrit aujourd’hui sous la forme de la "
            "demande mondiale d’actifs sûrs américains."},

 {'name': "David Hume", 'dates': "1711-1776",
  'courant': "Économie classique", 'chapters': [27],
  'idea': "Le price-specie flow mechanism : les mouvements d’or rééquilibrent "
          "automatiquement les balances des paiements",
  'oeuvres': ["Of the Balance of Trade (1752)"],
  'detail': "Hume décrit en 1752 un mécanisme d’ajustement automatique sous "
            "étalon métallique. Un pays en déficit extérieur voit l’or sortir, "
            "ce qui réduit sa masse monétaire ; par la théorie quantitative, "
            "ses prix intérieurs baissent, sa compétitivité-prix s’améliore, ses "
            "exportations progressent et le déficit se résorbe. Le mécanisme "
            "joue symétriquement pour le pays excédentaire, qui s’enrichit en or, "
            "connaît une expansion monétaire, voit ses prix monter et son "
            "excédent se réduire. Le modèle suppose la flexibilité des prix et "
            "des salaires et l’absence de neutralisation des mouvements d’or par "
            "les banques centrales — deux hypothèses que l’histoire démentira.",
  'phrase': "Hume donne le modèle de référence de l’autorégulation monétaire : "
            "le citer permet ensuite d’en montrer les hypothèses, ce qui est "
            "exactement ce qu’attend un correcteur."},

 {'name': "Jacques Rueff", 'dates': "1896-1978",
  'courant': "Libéralisme monétaire", 'chapters': [27],
  'idea': "La régulation par la faillite et le « déficit sans pleurs » du pays "
          "émetteur de la monnaie internationale",
  'oeuvres': ["L’âge de l’inflation (1963)"],
  'detail': "Rueff développe deux idées majeures pour le chapitre. La première "
            "est la « régulation par la faillite » : sous l’étalon-or, "
            "l’ajustement extérieur passe par la déflation, la baisse des "
            "salaires, les faillites et le chômage. Le système rétablit "
            "l’équilibre, mais le coût social de cette discipline peut être "
            "considérable. La seconde est le « merveilleux secret du déficit sans "
            "pleurs » : le pays qui émet la monnaie internationale finance son "
            "déficit extérieur en émettant des titres que le reste du monde "
            "souhaite détenir, sans la contrainte qui pèse sur les autres États. "
            "Rueff fut l’un des critiques les plus constants du privilège du "
            "dollar sous Bretton Woods.",
  'phrase': "Rueff fournit les deux formules du chapitre : « régulation par la "
            "faillite » pour le coût de l’étalon-or, « déficit sans pleurs » pour "
            "le privilège du dollar."},

 {'name': "Barry Eichengreen", 'dates': "1952-",
  'courant': "Histoire monétaire internationale", 'chapters': [27],
  'idea': "Le privilège exorbitant du dollar, son origine historique et les "
          "conditions de sa remise en cause",
  'oeuvres': ["Un privilège exorbitant. Le déclin du dollar et l’avenir du "
              "système monétaire international (2011)"],
  'detail': "Eichengreen reprend et analyse l’expression employée par Valéry "
            "Giscard d’Estaing en 1964. Le privilège exorbitant recouvre quatre "
            "avantages : les transactions internationales réglées dans sa propre "
            "monnaie dispensent les entreprises américaines du risque de change ; "
            "les déficits extérieurs se financent par l’émission d’actifs que le "
            "reste du monde veut détenir ; la demande mondiale de titres du "
            "Trésor abaisse le coût de l’endettement américain ; et la structure "
            "du patrimoine extérieur — actions et IDE à l’actif, dette au passif "
            "— produit des effets de valorisation favorables. Eichengreen montre "
            "que ce privilège n’est pas acquis : il dépend de l’absence de "
            "concurrent crédible autant que de la puissance américaine.",
  'phrase': "Eichengreen permet de passer du constat de la domination du dollar "
            "à son analyse : le privilège est un fait financier mesurable, que "
            "Rogoff évalue à 0,5 à 1 % du PIB américain par an."},

 {'name': "Harry Dexter White", 'dates': "1892-1948",
  'courant': "Négociateur du système de Bretton Woods", 'chapters': [27],
  'idea': "Un système monétaire international centré sur l’or et sur le dollar, "
          "avec des changes fixes mais ajustables",
  'oeuvres': ["Plan américain pour un fonds de stabilisation (1942-1944)"],
  'detail': "Haut fonctionnaire du Trésor américain, White porte à Bretton Woods "
            "le projet qui l’emportera sur celui de Keynes. Il refuse la création "
            "d’une monnaie supranationale et conserve un rôle central à l’or, "
            "dont les États-Unis détiennent alors environ les deux tiers du stock "
            "monétaire mondial. Le système repose sur un dollar convertible en or "
            "à 35 dollars l’once, sur des parités fixes mais ajustables en cas de "
            "déséquilibre fondamental et sur une institution internationale "
            "chargée de surveiller les changements de parité. L’effort "
            "d’ajustement y reste principalement supporté par les pays "
            "déficitaires, ce qui constitue la différence majeure avec le plan "
            "Keynes.",
  'phrase': "L’opposition Keynes-White montre que l’architecture d’un système "
            "monétaire ne dépend pas de considérations techniques mais du rapport "
            "de puissance entre États."},

 {'name': "Valéry Giscard d’Estaing", 'dates': "1926-2020",
  'courant': "Politique économique française", 'chapters': [27],
  'idea': "Le « privilège exorbitant » que confère au pays émetteur l’usage "
          "international de sa monnaie",
  'oeuvres': ["Déclarations de 1964 sur le rôle international du dollar"],
  'detail': "Ministre des Finances en 1964, Giscard d’Estaing forge l’expression "
            "« privilège exorbitant » pour dénoncer la situation dans laquelle le "
            "pays émetteur de la monnaie internationale finance ses déficits dans "
            "sa propre monnaie, tandis que ses partenaires doivent se procurer "
            "des devises. La formule résume la critique française du système de "
            "Bretton Woods, qui conduira la France à demander la conversion de "
            "ses dollars en or et contribuera aux tensions de la fin des années "
            "1960. Elle sera reprise par Barry Eichengreen comme titre de "
            "référence sur le sujet.",
  'phrase': "Une formule politique devenue un concept d’analyse : elle nomme "
            "l’asymétrie que tout le chapitre cherche à expliquer."},

 {'name': "Robert Peel", 'dates': "1788-1850",
  'courant': "Currency School", 'chapters': [27],
  'idea': "Encadrer l’émission de billets par les réserves métalliques pour "
          "garantir la valeur de la monnaie",
  'oeuvres': ["Bank Charter Act (1844)"],
  'detail': "Peel fait adopter en 1844 le Bank Charter Act, qui traduit dans la "
            "loi les principes de la Currency School défendus notamment par "
            "Ricardo. Au-delà d’une émission fiduciaire autorisée de 14 millions "
            "de livres, tout billet supplémentaire émis par la Banque "
            "d’Angleterre doit être couvert par des réserves d’or. L’objectif est "
            "d’empêcher une création monétaire excessive et de garantir la "
            "confiance dans la livre sterling. La loi montre cependant sa limite "
            "dès l’origine : elle n’encadre pas les dépôts bancaires, alors que "
            "la création monétaire ne se réduit pas à l’émission de billets.",
  'phrase': "Le Peel’s Act est le moment où une doctrine monétaire devient une "
            "règle de droit : il permet d’illustrer concrètement le débat entre "
            "Currency School et Banking School."},

 {'name': "Winston Churchill", 'dates': "1874-1965",
  'courant': "Politique économique britannique", 'chapters': [27],
  'idea': "Le retour de la livre sterling à sa parité-or d’avant-guerre en 1925",
  'oeuvres': ["Décision de rétablissement de la convertibilité-or (1925)"],
  'detail': "Chancelier de l’Échiquier, Churchill décide en 1925 de rétablir la "
            "convertibilité-or de la livre à sa parité d’avant 1914, soit 7,32 "
            "grammes d’or. L’objectif est de restaurer la confiance dans la "
            "monnaie britannique et de préserver la position financière de "
            "Londres. Mais les prix britanniques ont fortement augmenté pendant la "
            "guerre : la livre devient trop forte au regard de la compétitivité "
            "réelle de l’économie. Les autorités mènent alors une politique "
            "monétaire restrictive destinée à comprimer prix et salaires, au prix "
            "d’un chômage fréquemment compris entre 10 et 15 % et d’environ un "
            "million de chômeurs à la veille de 1929.",
  'phrase': "La décision de 1925 est le meilleur exemple historique du conflit "
            "entre équilibre extérieur et équilibre intérieur : le chômage "
            "britannique est élevé avant même la Grande Dépression."},

 {'name': "John Connally", 'dates': "1917-1993",
  'courant': "Politique monétaire américaine", 'chapters': [27],
  'idea': "« Le dollar est notre monnaie, mais c’est votre problème » : "
          "l’asymétrie assumée du système monétaire international",
  'oeuvres': ["Déclaration de 1971 comme secrétaire américain au Trésor"],
  'detail': "Secrétaire au Trésor de Richard Nixon, Connally résume en 1971 "
            "l’attitude américaine face aux partenaires qui dénoncent la "
            "« douce négligence » des États-Unis. Plutôt que de mener la "
            "politique monétaire restrictive qu’exigerait la défense de la parité "
            "du dollar, l’administration privilégie le soutien à l’activité "
            "intérieure. La formule énonce la contradiction du leader hégémonique "
            "monétaire : responsable de sa propre stabilité économique, il "
            "détermine pourtant la stabilité du système entier, et choisit ses "
            "objectifs intérieurs lorsque les deux divergent.",
  'phrase': "La citation la plus efficace du chapitre : elle condense en huit "
            "mots l’asymétrie du SMI et la rupture de 1971."},

 {'name': "Pierre-Olivier Gourinchas", 'dates': "1967-",
  'courant': "Macroéconomie internationale", 'chapters': [27, 28],
  'idea': "Le nouveau dilemme de Triffin : la demande mondiale d’actifs sûrs "
          "américains fragilise à terme ce qu’elle soutient",
  'oeuvres': ["Travaux avec Hélène Rey sur la position extérieure américaine "
              "et le nouveau dilemme de Triffin (2011)"],
  'detail': "Avec Hélène Rey, Gourinchas montre d’abord que la structure du "
            "patrimoine extérieur américain — actions et investissements directs "
            "à l’actif, titres de dette au passif — produit des effets de "
            "valorisation favorables : les États-Unis peuvent enregistrer un "
            "déficit courant sans dégradation équivalente de leur position "
            "extérieure nette. Les deux auteurs formulent ensuite le nouveau "
            "dilemme de Triffin : la contrainte ne porte plus sur la "
            "convertibilité en or mais sur la fourniture d’actifs sûrs. La "
            "demande mondiale pousse les États-Unis à émettre une dette publique "
            "croissante, proche de 120 % du PIB, dont l’accumulation pourrait "
            "éroder la confiance dans les titres qui fondent l’hégémonie du "
            "dollar.",
  'phrase': "Gourinchas et Rey permettent de montrer que la contradiction "
            "identifiée par Triffin en 1960 n’a pas disparu avec la "
            "convertibilité-or : elle a changé d’objet."},

 {'name': "Kenneth Rogoff", 'dates': "1953-",
  'courant': "Macroéconomie et finance internationale", 'chapters': [27, 28],
  'idea': "La domination du dollar peut se maintenir, mais elle devient plus "
          "fragile ; son privilège se mesure",
  'oeuvres': ["Our Dollar, Your Problem (2025)",
              "This Time Is Different, avec Carmen Reinhart (2009)"],
  'detail': "Rogoff évalue l’avantage financier que les États-Unis tirent du rôle "
            "international du dollar à environ 0,5 à 1 % du PIB par an : ils "
            "empruntent à des conditions favorables et détiennent à l’étranger "
            "des actifs plus rémunérateurs que leurs engagements. Il souligne que "
            "cette domination peut durer grâce aux externalités de réseau, à la "
            "profondeur des marchés américains et au développement des stablecoins "
            "adossés au dollar, mais qu’elle comporte trois risques : "
            "l’insoutenabilité de la dette publique, l’affaiblissement de "
            "l’indépendance de la Fed et la remise en cause du rôle d’assureur "
            "international des États-Unis. Avec Carmen Reinhart, il a par ailleurs "
            "montré la récurrence historique des crises financières.",
  'phrase': "Rogoff chiffre le privilège exorbitant et énonce les trois "
            "conditions de sa disparition : c’est la référence à placer en "
            "troisième partie d’un sujet sur l’avenir du dollar."},

 {'name': "Jim O’Neill", 'dates': "1957-",
  'courant': "Économie des pays émergents", 'chapters': [27],
  'idea': "L’acronyme BRIC et le déplacement du centre de gravité de l’économie "
          "mondiale",
  'oeuvres': ["Building Better Global Economic BRICs, Goldman Sachs (2001)"],
  'detail': "O’Neill forge en 2001 l’acronyme BRIC pour désigner le Brésil, la "
            "Russie, l’Inde et la Chine, rejointes par l’Afrique du Sud en 2011. "
            "Le groupe pèse 32,1 % du PIB mondial en parité de pouvoir d’achat en "
            "2023, contre 20 % en 2003, tandis que la part du G7 passe de 41,5 % à "
            "29,9 % : les BRICS dépassent le G7 dans cette mesure. Angus Maddison "
            "rappelle toutefois que ces mêmes économies représentaient 54,7 % du "
            "PIB mondial en 1820 et 19,5 % en 1973 : la montée actuelle peut "
            "s’interpréter comme un rattrapage. Les BRICS restent très "
            "asymétriques, la Chine concentrant l’essentiel de leur puissance.",
  'phrase': "Les BRICS illustrent l’écart entre puissance économique et pouvoir "
            "monétaire : leur poids commercial ne suffit pas à produire une "
            "monnaie internationale."},

 {'name': "George Soros", 'dates': "1930-",
  'courant': "Finance de marché", 'chapters': [27, 28],
  'idea': "Une parité peut être renversée par les marchés lorsque son maintien "
          "devient trop coûteux pour les autorités",
  'oeuvres': ["Spéculation contre la livre sterling (septembre 1992)"],
  'detail': "En septembre 1992, Soros prend position massivement contre la livre "
            "sterling au sein du mécanisme de change européen. Le raisonnement est "
            "celui des crises de deuxième génération d’Obstfeld : les taux "
            "allemands sont élevés après la réunification, l’économie britannique "
            "est faible, et les spéculateurs anticipent que Londres préférera "
            "soutenir son activité plutôt que défendre sa parité. L’anticipation "
            "augmente le coût de la défense et finit par se vérifier : la livre "
            "quitte le mécanisme de change européen. L’épisode montre qu’avec la "
            "libre circulation des capitaux, la crédibilité d’une parité compte "
            "autant que les fondamentaux.",
  'phrase': "Soros donne le visage concret d’un modèle théorique : l’attaque de "
            "1992 est l’illustration canonique d’une crise autoréalisatrice."},

 {'name': "André Orléan", 'dates': "1950-",
  'courant': "Économie des conventions", 'chapters': [27],
  'idea': "La monnaie repose sur trois formes de confiance : méthodique, "
          "hiérarchique et éthique",
  'oeuvres': ["La monnaie, entre violence et confiance, avec Michel Aglietta "
              "(2002)"],
  'detail': "Avec Michel Aglietta, Orléan montre que la monnaie n’est pas un "
            "simple instrument technique mais une institution sociale fondée sur "
            "la confiance. La confiance méthodique est celle de l’habitude : "
            "chacun accepte la monnaie parce qu’il anticipe que les autres "
            "l’accepteront. La confiance hiérarchique est garantie par une "
            "institution, en général la banque centrale, qui stabilise le "
            "système. La confiance éthique repose sur des valeurs et une "
            "légitimité collectivement reconnues. Cette grille permet d’expliquer "
            "pourquoi le Bitcoin, qui ne bénéficie d’aucune garantie "
            "institutionnelle, remplit mal les fonctions de la monnaie.",
  'phrase': "Les trois formes de confiance sont l’outil le plus adapté pour "
            "traiter les cryptoactifs et les monnaies numériques sans se limiter "
            "à la technique."},

 {'name': "Jacques Mistral", 'dates': "1947-",
  'courant': "Économie politique internationale", 'chapters': [27],
  'idea': "L’évolution du SMI suit les transformations du capitalisme et des "
          "rapports de puissance",
  'oeuvres': ["Guerre et paix entre les monnaies (2021)"],
  'detail': "Mistral propose une périodisation qui relie quatre dimensions : "
            "l’ouverture de l’économie mondiale, la nature du capitalisme, "
            "l’organisation des puissances et les régimes monétaires. Au "
            "bimétallisme de 1840-1870 succèdent l’étalon-or de la première "
            "mondialisation, l’instabilité de 1914-1944, Bretton Woods et "
            "l’hégémonie américaine de 1944-1979, les changes flexibles de la "
            "mondialisation financière, puis depuis 2009 une période d’incertitude "
            "entre coopération et guerre des monnaies. Il défend par ailleurs "
            "l’idée que l’euro peut devenir un pôle essentiel d’un système "
            "multipolaire, à condition d’approfondir l’intégration financière et "
            "de développer des actifs sûrs communs.",
  'phrase': "Mistral fournit la conclusion la plus solide : les transformations "
            "monétaires ne sont jamais indépendantes des rapports de puissance."},

 {'name': "Jean-François Ponsot", 'dates': "1970-",
  'courant': "Économie monétaire internationale", 'chapters': [27],
  'idea': "Le polycentrisme monétaire : une répartition des fonctions "
          "internationales entre plusieurs pôles plutôt qu’un remplacement du "
          "dollar",
  'oeuvres': ["« Les pays du Sud entre dollarisation et dédollarisation », "
              "L’Économie politique (mai 2024)"],
  'detail': "Ponsot envisage une organisation du système monétaire international "
            "autour de plusieurs pôles, sans qu’une seule devise exerce "
            "l’ensemble des fonctions internationales de manière incontestée. Le "
            "dollar demeurerait important mais sa domination reculerait, l’euro "
            "consoliderait son rôle régional et international, le yuan "
            "progresserait dans les échanges des économies émergentes et les "
            "systèmes de paiement se diversifieraient. Il ne s’agirait donc pas "
            "d’un remplacement, mais d’une répartition plus large des fonctions "
            "monétaires. La limite de ce scénario est qu’une multipolarisation "
            "peut aussi s’accompagner d’une fragmentation entre blocs monétaires "
            "concurrents.",
  'phrase': "Le polycentrisme est le scénario intermédiaire à opposer aux deux "
            "thèses extrêmes : ni maintien inchangé du dollar, ni remplacement "
            "par une autre devise."},

 {'name': "Camille Grekou", 'dates': "",
  'courant': "Économie internationale", 'chapters': [27],
  'idea': "Trois facteurs expliquent la résilience du dollar : externalités de "
          "réseau, marchés profonds, absence de concurrent crédible",
  'oeuvres': ["« Un dollar contesté, mais toujours pas détrôné », "
              "L’Économie mondiale 2021 (2020)"],
  'detail': "Grekou explique pourquoi la domination du dollar persiste alors que "
            "le poids économique relatif des États-Unis recule. Une monnaie "
            "internationale est d’abord un bien de réseau : plus elle est "
            "utilisée, plus les coûts de transaction baissent et la liquidité "
            "augmente, ce qui attire de nouveaux utilisateurs et rend le "
            "remplacement difficile. Elle suppose ensuite des marchés financiers "
            "liquides, profonds et diversifiés, que seuls les États-Unis offrent "
            "à cette échelle avec les bons du Trésor. Elle exige enfin qu’une "
            "autre devise réunisse les mêmes caractéristiques : or le yuan souffre "
            "d’une convertibilité limitée et l’euro d’une fragmentation "
            "financière.",
  'phrase': "Grekou donne la réponse en trois points à la question « pourquoi le "
            "dollar tient-il ? », qui structure à elle seule une sous-partie."},

 {'name': "Christian de Boissieu", 'dates': "1947-",
  'courant': "Économie monétaire et financière", 'chapters': [27],
  'idea': "Trois formes de guerre des monnaies : par le change, par les "
          "politiques monétaires, par les monnaies numériques",
  'oeuvres': ["La nouvelle guerre des monnaies, avec Philippe Schwartz (2025)"],
  'detail': "De Boissieu et Schwartz distinguent trois rivalités monétaires "
            "contemporaines. La guerre traditionnelle des changes repose sur les "
            "dépréciations ou dévaluations compétitives, dont les tensions "
            "sino-américaines offrent l’exemple actuel. La guerre par les "
            "politiques monétaires naît des effets internationaux des décisions "
            "des banques centrales : le quantitative easing américain après 2008 "
            "pousse les capitaux vers les émergents, le resserrement engagé en "
            "2022 produit le mouvement inverse. La guerre des monnaies 2.0 oppose "
            "enfin les monnaies privées numériques aux monnaies publiques, et "
            "porte autant sur les infrastructures de paiement que sur les devises "
            "elles-mêmes.",
  'phrase': "La typologie en trois formes évite le contresens courant : la guerre "
            "des monnaies d’aujourd’hui n’est plus celle des années 1930."},
]

# auteurs déjà présents dans la section, rattachés au chapitre 27
AJOUT = [
 "Dominique Plihon", "Paul Krugman", "Michel Aglietta", "David Ricardo",
 "Alexander Gerschenkron", "Charles Kindleberger", "John Maynard Keynes",
 "Milton Friedman", "Robert Mundell", "Paul Volcker", "Angus Maddison",
 "Éric Monnet", "Mark Carney", "Hélène Rey", "Carmen Reinhart",
 "Guillermo Calvo", "Henri Bourguinat", "Franklin Delano Roosevelt",
 "John Hicks",
]

# phrase ajoutée à la fiche d'un auteur déjà présent
MAJ = {
 "John Maynard Keynes":
   "Au chapitre 7, Keynes intervient deux fois : en 1925 contre le retour de la "
   "livre à sa parité d’avant-guerre, dans The Economic Consequences of Mr. "
   "Churchill, puis en 1944 à Bretton Woods avec le plan bancor et "
   "l’International Clearing Union, qui proposait une monnaie supranationale et "
   "un ajustement symétrique entre pays déficitaires et excédentaires.",
 "Dominique Plihon":
   "Dans Les taux de change (2017), Plihon énonce les trois fonctions que tout "
   "système monétaire international doit remplir : assurer la circulation des "
   "monnaies, permettre l’ajustement des balances des paiements et garantir "
   "l’alimentation en liquidités internationales.",
 "Paul Krugman":
   "Krugman (1992) distingue, pour chacune des trois fonctions de la monnaie, un "
   "usage privé et un usage public de la monnaie internationale : le dollar sert "
   "aussi bien à facturer du pétrole qu’à constituer les réserves officielles "
   "d’une banque centrale.",
 "Charles Kindleberger":
   "Appliquée au système monétaire international, l’analyse de Kindleberger "
   "explique les désordres de l’entre-deux-guerres par un vide hégémonique : le "
   "Royaume-Uni n’a plus les moyens d’assurer la stabilité, les États-Unis n’en "
   "veulent pas encore la responsabilité.",
 "Michel Aglietta":
   "Avec Virginie Coudert, Le dollar et le système monétaire international "
   "(2014), Aglietta identifie les quatre conditions d’une monnaie "
   "internationale — convertibilité, taille de l’économie, profondeur des "
   "marchés, confiance — et décrit l’« orgie d’endettement » qui suit le passage "
   "aux changes flottants.",
 "Robert Mundell":
   "Le triangle d’incompatibilité explique le maintien des changes flottants "
   "depuis 1973 : attachées à la mobilité des capitaux et à l’autonomie de leur "
   "politique monétaire, les grandes économies doivent accepter la flexibilité "
   "de leur taux de change.",
 "Milton Friedman":
   "Défenseur des changes flexibles, Friedman soutient que le marché détermine "
   "le taux de change d’équilibre et que la spéculation y est stabilisatrice. "
   "L’expérience depuis 1973 a largement démenti ces deux propositions.",
 "Hélène Rey":
   "Avec Pierre-Olivier Gourinchas, Rey formule le nouveau dilemme de Triffin et "
   "montre, dans la note du CAE « Our euro, your solution », comment "
   "l’internationalisation de l’euro supposerait une offre européenne d’actifs "
   "sûrs communs.",
 "Henri Bourguinat":
   "Dans Les vertiges de la finance internationale (1987), Bourguinat décrit le "
   "dollar de 1944 comme « le soleil autour duquel s’organisent les autres "
   "monnaies satellites » : l’image résume la hiérarchie monétaire de Bretton "
   "Woods.",
 "Paul Volcker":
   "Le choc Volcker engagé en 1979 illustre l’asymétrie du SMI : la lutte contre "
   "l’inflation américaine apprécie le dollar, alourdit le service des dettes "
   "libellées en dollars et contribue à la crise de la dette des pays en "
   "développement.",
}
