# -*- coding: utf-8 -*-
"""Quiz IA — chapitre 9 de deuxième année, premier lot.

Sous-parties c29-01 à c29-07 : introduction, projet européen, convergence et
Brexit, système politique, budget et politiques structurelles, Pologne et
nouvelles priorités, politique de la concurrence.
"""

from cm_base import trouver
from don29_sp import SP

Q = []
_N = [0]
_DEB = {s['cle']: s['a'] for s in SP['29']}


def q(sp, niv, typ, texte, ancre, depuis=None, **kw):
    """Ajoute une question. L’ancre est cherchée depuis le début de la
    sous-partie, de sorte que le bloc visé appartienne bien à celle-ci."""
    _N[0] += 1
    d = {'id': 'ch29-q%03d' % _N[0], 'ch': 29, 'sp': sp, 'niv': niv,
         'type': typ, 'q': texte,
         'b': trouver('29', ancre, _DEB[sp] if depuis is None else depuis)}
    d.update(kw)
    Q.append(d)
    return d


# ===================================================== c29-01 introduction
q('c29-01', 'connaitre', 'qcm',
  "Quel poids économique l’Union européenne représente-t-elle en 2025 ?",
  '450 millions',
  opts=["Environ 300 millions d’habitants et 10 % du PIB mondial",
        "Environ 450 millions d’habitants, 21 000 milliards de dollars de PIB et environ 17 % du PIB mondial",
        "Environ 600 millions d’habitants et 25 % du PIB mondial",
        "Environ 450 millions d’habitants mais moins de 10 % du commerce mondial"],
  ans=1,
  exp="Vingt-sept États membres, environ 450 millions d’habitants, 21 000 "
      "milliards de dollars de PIB en 2025, soit environ 17 % du PIB mondial "
      "et 15 % du commerce international. Ces ordres de grandeur servent à "
      "rappeler, avant toute discussion du décrochage, que l’Union reste l’un "
      "des trois grands pôles de l’économie mondiale.",
  why=["Ce serait sous-estimer très largement le poids démographique et "
       "économique de l’Union.",
       "C’est l’ordre de grandeur retenu par le cours.",
       "Ni la population ni la part dans le PIB mondial ne correspondent.",
       "La part dans le commerce international atteint environ 15 %."])

q('c29-01', 'comprendre', 'vf',
  "Les vingt-sept États membres de l’Union européenne partagent tous l’euro.",
  'Membres de la zone euro',
  ans=False,
  exp="Vingt et un États sur vingt-sept partagent la monnaie unique en 2026. "
      "La distinction est décisive : la Pologne, étude de cas du chapitre, "
      "réussit son rattrapage tout en conservant le zloty. Un sujet sur l’intégration "
      "européenne ne se réduit donc pas à un sujet sur l’euro.",
  src="Union européenne et zone euro : deux périmètres distincts.")

q('c29-01', 'connaitre', 'qcm',
  "Que récompense le prix Nobel de la paix décerné à l’Union européenne en 2012 ?",
  'Prix Nobel de la paix 2012',
  opts=["La création de la monnaie unique",
        "La réussite du marché intérieur",
        "La transformation en coopération durable d’un continent déchiré par deux guerres mondiales",
        "La politique de cohésion en faveur des régions les plus pauvres"],
  ans=2,
  exp="Le prix est décerné au moment même de la crise des dettes "
      "souveraines. Il rappelle que le premier acquis européen est politique "
      "et non économique : la déclaration Schuman de 1950 visait à rendre la "
      "guerre « non seulement impensable, mais matériellement impossible ».",
  why=["L’euro n’est pas l’objet de cette distinction.",
       "Le marché intérieur est un moyen, non la fin reconnue par le prix.",
       "Exact : la paix est le premier acquis de la construction européenne.",
       "La cohésion est une politique parmi d’autres, pas l’objet du prix."])

q('c29-01', 'comprendre', 'qcmm',
  "Quels problèmes économiques l’introduction du chapitre identifie-t-elle pour l’Union européenne ?",
  'B. Les trois grands problèmes',
  opts=["Une croissance durablement faible",
        "Des dépendances stratégiques, notamment énergétiques et technologiques",
        "Le caractère sous-optimal de la zone monétaire",
        "Une population active en forte expansion",
        "Une absence totale de politique industrielle commune"],
  ans=[0, 1, 2],
  exp="Les trois difficultés ne sont pas indépendantes : l’hétérogénéité des "
      "économies complique les politiques communes, qui pèsent à leur tour "
      "sur la croissance. Le vieillissement démographique limite au contraire "
      "la progression de la population active, et une politique industrielle "
      "européenne existe, même si elle reste en construction.",
  why=["Exact : la croissance européenne est durablement inférieure à celle "
       "de ses rivaux.",
       "Exact : énergie, technologies et matériaux critiques.",
       "Exact : la zone euro ne remplit qu’un critère d’optimalité sur trois.",
       "Faux : le vieillissement limite la population active.",
       "Faux : PIIEC et NZIA en témoignent, même si leurs moyens sont "
       "limités."])

q('c29-01', 'raisonner', 'courte',
  "Pourquoi l’hétérogénéité des économies européennes complique-t-elle la conduite de politiques communes ?",
  'C. L’hétérogénéité des économies européennes',
  ans={'modele':
       "Les États membres diffèrent par leurs structures productives, leurs "
       "rythmes de croissance, leurs taux d’inflation, leurs niveaux "
       "d’endettement et leurs modèles sociaux. Or la politique monétaire est "
       "unique : la BCE ne peut pas fixer un taux directeur par pays. Une "
       "même décision est donc adaptée à certaines économies et inadaptée à "
       "d’autres, et peut même amplifier les divergences — comme dans les "
       "années 2000, lorsque des taux réels faibles au Sud ont alimenté le "
       "crédit et l’inflation là où elle était déjà la plus forte. "
       "L’hétérogénéité se traduit donc en chocs asymétriques, que la "
       "politique commune ne peut pas traiter pays par pays.",
       'cles': [
         {'f': ['structure', 'specialisation', 'productif'],
          'l': "l’hétérogénéité des structures productives"},
         {'f': ['taux directeur', 'bce', 'un seul taux'],
          'l': "l’impossibilité d’un taux par pays"},
         {'f': ['asymetrique', 'choc'],
          'l': "les chocs asymétriques"},
         {'f': ['divergence', 'amplifi', 'taux reel'],
          'l': "l’amplification possible des divergences"}]},
  exp="Le lien entre hétérogénéité et chocs asymétriques est la colonne "
      "vertébrale de la deuxième partie du chapitre : il explique pourquoi la "
      "zone euro a besoin de mécanismes d’ajustement de substitution — "
      "mobilité du travail ou transferts budgétaires — dont elle ne dispose "
      "pas à l’échelle requise.")

q('c29-01', 'connaitre', 'qcm',
  "Quelles dépendances structurelles Branko Milanovic souligne-t-il à propos de l’Europe ?",
  'Milanovic',
  opts=["La dépendance énergétique et la contrainte démographique",
        "La dépendance alimentaire et la dépendance militaire",
        "La dépendance aux matières premières agricoles uniquement",
        "La dépendance financière vis-à-vis de la Chine"],
  ans=0,
  exp="Les États-Unis disposent de capacités nationales de production "
      "d’énergie, ce qui les a bien moins exposés à la crise énergétique. "
      "Quant au vieillissement, l’immigration pourrait partiellement le "
      "compenser, mais les contestations politiques rendent difficile "
      "l’organisation d’une politique migratoire commune.",
  why=["Exact : énergie et démographie sont les deux dépendances relevées.",
       "La dépendance militaire est réelle mais n’est pas celle que "
       "Milanovic met en avant ici.",
       "La dépendance énergétique dépasse largement l’agriculture.",
       "Le cours ne retient pas une dépendance financière vis-à-vis de la "
       "Chine."])

# ================================================= c29-02 projet et étapes
q('c29-02', 'connaitre', 'qcm',
  "Que propose Robert Schuman dans sa déclaration du 9 mai 1950 ?",
  'solidarite de fait',
  opts=["La création immédiate d’une monnaie commune",
        "La suppression de tous les droits de douane européens",
        "Un marché commun de l’agriculture",
        "De placer la production franco-allemande de charbon et d’acier sous une haute autorité commune"],
  ans=3,
  exp="Le charbon et l’acier sont les intrants de l’industrie lourde et de "
      "l’armement. Les mettre en commun retire aux États la maîtrise "
      "exclusive de ce qui rend la guerre possible : l’objectif est de la "
      "rendre « non seulement impensable, mais matériellement impossible ». "
      "La CECA naît de cette proposition en 1951.",
  why=["La monnaie unique ne viendra qu’un demi-siècle plus tard.",
       "L’union douanière ne sera achevée qu’en 1968.",
       "La PAC sera mise en œuvre en 1962, après le traité de Rome.",
       "Exact : c’est la proposition fondatrice de la CECA."])

q('c29-02', 'connaitre', 'ordre',
  "Remettez dans l’ordre chronologique les grandes étapes de la construction européenne.",
  'CECA',
  ans=["Déclaration Schuman, en 1950",
       "Création de la CECA, en 1951",
       "Traité de Rome et Communauté économique européenne, en 1957",
       "Achèvement de l’union douanière, en 1968",
       "Acte unique européen et relance des quatre libertés, en 1986",
       "Traité de Maastricht et critères de convergence, en 1992",
       "Naissance de l’euro scriptural, en 1999"],
  exp="La chronologie montre le rythme réel de l’intégration : onze ans entre "
      "le traité de Rome et l’union douanière, près de trente ans entre le "
      "traité de Rome et la relance du marché commun par l’Acte unique. "
      "C’est ce rythme que François Perroux résume en 1974 : « Gagnant en "
      "extension, l’Europe perd en intensité. »")

q('c29-02', 'connaitre', 'ordre',
  "Classez les cinq degrés d’intégration économique de Béla Balassa, du moins au plus intégré.",
  'Balassa distingue',
  ans=["Zone de libre-échange",
       "Union douanière",
       "Marché commun",
       "Union économique et monétaire",
       "Intégration économique totale"],
  exp="Chaque degré ajoute un élément au précédent : tarif extérieur commun, "
      "puis libre circulation des facteurs, puis harmonisation des "
      "politiques, puis autorité supranationale. L’Union européenne se situe "
      "entre le quatrième et le cinquième degré : elle a unifié sa monnaie "
      "mais pas ses budgets.")

q('c29-02', 'comprendre', 'qcm',
  "Qu’est-ce qui distingue une union douanière d’une zone de libre-échange ?",
  'Union douanière : zone de libre',
  opts=["L’adoption d’un tarif extérieur commun vis-à-vis des pays tiers",
        "La libre circulation des travailleurs",
        "L’harmonisation des politiques budgétaires",
        "L’existence d’une monnaie commune"],
  ans=0,
  exp="Dans une zone de libre-échange, chaque membre conserve sa politique "
      "commerciale vis-à-vis de l’extérieur, ce qui oblige à contrôler "
      "l’origine des marchandises. Le tarif extérieur commun rend ce "
      "contrôle inutile mais impose de négocier la politique commerciale en "
      "commun.",
  why=["Exact : c’est l’élément ajouté par l’union douanière.",
       "La libre circulation des facteurs caractérise le marché commun.",
       "L’harmonisation relève de l’union économique.",
       "La monnaie commune relève de l’union économique et monétaire."])

q('c29-02', 'comprendre', 'assoc',
  "Associez chaque degré d’intégration de Balassa à l’élément qui le caractérise.",
  'Marché commun : union',
  ans=[["Zone de libre-échange", "suppression des obstacles commerciaux entre les membres"],
       ["Union douanière", "tarif extérieur commun vis-à-vis des pays tiers"],
       ["Marché commun", "libre circulation des biens, services, capitaux et travailleurs"],
       ["Union économique", "coordination et harmonisation des politiques économiques"],
       ["Intégration totale", "unification des politiques et autorité supranationale"]],
  exp="La progression obéit à une logique d’engrenage : chaque étape fait "
      "apparaître un besoin de coordination supplémentaire. Le marché commun "
      "accroît l’interdépendance et appelle une coordination monétaire ; "
      "l’union monétaire appelle à son tour une coordination budgétaire. "
      "Cette progression n’est cependant ni automatique ni inéluctable.")

q('c29-02', 'raisonner', 'vf',
  "Selon François Perroux, l’Union européenne, en gagnant en extension, perd en intensité.",
  'Gagnant en extension',
  ans=True,
  exp="C’est la formule de Perroux en 1974. Chaque adhésion accroît "
      "l’hétérogénéité des "
      "situations, multiplie les intérêts à concilier dans les domaines "
      "restés unanimes et augmente les besoins de convergence financés par un "
      "budget plafonné. La thèse doit toutefois être nuancée : la politique "
      "de cohésion a produit une convergence réelle, et chaque élargissement "
      "a été accompagné d’une réforme institutionnelle.",
  src="Perroux (1974) sur la tension entre extension et intensité.")

q('c29-02', 'connaitre', 'qcm',
  "Quelle distinction sépare l’élargissement de l’approfondissement ?",
  'Approfondissement : renforcement',
  opts=["L’élargissement concerne la monnaie, l’approfondissement le commerce",
        "L’élargissement étend l’Union à de nouveaux membres, l’approfondissement renforce l’intégration entre les membres existants",
        "L’élargissement est économique, l’approfondissement est politique",
        "Les deux termes sont synonymes dans le vocabulaire européen"],
  ans=1,
  exp="Les cinq étapes de Balassa mesurent l’approfondissement, pas "
      "l’extension géographique : une Union plus vaste n’est pas une Union "
      "plus intégrée. Les deux mouvements peuvent entrer en concurrence, "
      "puisque l’élargissement accroît l’hétérogénéité que "
      "l’approfondissement doit surmonter.",
  why=["La distinction ne porte pas sur les domaines concernés.",
       "Exact : largeur contre profondeur de l’intégration.",
       "L’approfondissement est d’abord économique, même s’il appelle une "
       "dimension politique.",
       "Les deux notions sont au contraire soigneusement distinguées."])

# ============================================ c29-03 convergence et Brexit
q('c29-03', 'comprendre', 'qcm',
  "Qu’est-ce qui distingue la convergence réelle de la convergence nominale ?",
  'Convergence économique',
  opts=["La convergence réelle porte sur les prix, la nominale sur la production",
        "La convergence réelle concerne les pays, la nominale les régions",
        "La convergence réelle porte sur les niveaux de vie et la productivité, la nominale sur l’inflation, les taux d’intérêt et les finances publiques",
        "Les deux notions désignent le même phénomène mesuré différemment"],
  ans=2,
  exp="La distinction est décisive pour juger l’intégration européenne : les "
      "critères de Maastricht portent sur la convergence nominale, tandis que "
      "la politique de cohésion vise la convergence réelle. Les deux peuvent "
      "diverger : la première décennie de l’euro associe un rapprochement des "
      "niveaux de vie et une divergence des structures productives.",
  why=["Les deux notions sont inversées dans cette proposition.",
       "L’échelle géographique n’est pas le critère de distinction.",
       "Exact : niveaux de vie d’un côté, variables monétaires et "
       "budgétaires de l’autre.",
       "Elles peuvent au contraire évoluer en sens opposé."])

q('c29-03', 'connaitre', 'qcm',
  "Que montre l’analyse du vote du Brexit par Thomas Piketty ?",
  'Piketty',
  opts=["Le vote a suivi un clivage régional entre Nord et Sud",
        "Près de 70 % des 30 % les moins favorisés ont voté pour la sortie, contre environ 25 % des 10 % les plus favorisés",
        "Les électeurs les plus âgés ont massivement voté pour la sortie, sans autre clivage",
        "Le vote a reproduit le clivage traditionnel entre les deux grands partis"],
  ans=1,
  exp="Le clivage ne recoupe pas les partis mais la position dans la "
      "hiérarchie des niveaux de vie : le référendum se lit comme une "
      "réaction des perdants de l’ouverture. Dani Rodrik en donne la clé "
      "théorique avec son triangle d’incompatibilité entre "
      "hyperglobalisation, souveraineté nationale et démocratie.",
  why=["Le clivage géographique existe, mais ce n’est pas celui que Piketty "
       "met en avant.",
       "Exact : le vote a une forte dimension économique et sociale.",
       "L’âge a joué, mais l’analyse retenue porte sur le niveau de vie.",
       "Le vote a au contraire traversé les partis."])

q('c29-03', 'appliquer', 'qcm',
  "Par quel canal principal le Brexit a-t-il pesé sur l’économie britannique ?",
  'augmentation de l’incertitude économique',
  opts=["Par une pénurie immédiate de main-d’œuvre dans l’industrie",
        "Par l’incertitude économique et réglementaire, qui a fait reporter ou annuler des projets d’investissement",
        "Par une dépréciation de la livre rendant les importations impossibles",
        "Par la seule perte du passeport financier des banques de la City"],
  ans=1,
  exp="On retrouve le principe de l’accélérateur : les variations de "
      "l’activité se répercutent, amplifiées, sur l’investissement. Les "
      "effets sont difficiles à isoler, puisque l’entrée en vigueur du Brexit "
      "coïncide avec la crise sanitaire de 2020 — ce qui n’empêche pas Bloom "
      "et ses coauteurs d’estimer la perte entre 6 et 8 % du PIB.",
  why=["Des tensions sur la main-d’œuvre ont existé, mais ce n’est pas le "
       "canal principal retenu.",
       "Exact : l’incertitude freine l’investissement.",
       "La livre s’est dépréciée, mais ce n’est pas le mécanisme mis en "
       "avant.",
       "La question du passeport financier n’épuise pas l’effet mesuré."])

q('c29-03', 'connaitre', 'qcm',
  "À combien Bloom et ses coauteurs estiment-ils en 2025 le coût du Brexit ?",
  '6 à 8',
  opts=["Entre 1 et 2 % du PIB britannique",
        "Entre 6 et 8 % du PIB britannique",
        "Entre 15 et 20 % du PIB britannique",
        "Un gain net de 2 % du PIB britannique"],
  ans=1,
  exp="Le chiffre permet de passer de l’analyse politique du vote à son "
      "évaluation économique. Il illustre le triangle de Rodrik : le choix de "
      "la souveraineté contre l’intégration a un coût économique mesurable.",
  why=["L’estimation est nettement plus élevée.",
       "Exact : c’est l’ordre de grandeur retenu.",
       "Aucune estimation du cours ne va jusque-là.",
       "Les travaux cités concluent à une perte, non à un gain."])

q('c29-03', 'comprendre', 'qcm',
  "Que soutient le triangle d’incompatibilité politique de Dani Rodrik ?",
  'Rodrik',
  opts=["Hyperglobalisation, souveraineté nationale et démocratie ne peuvent être poursuivies simultanément",
        "Libre circulation des capitaux, change fixe et politique monétaire autonome sont incompatibles",
        "Croissance, plein emploi et stabilité des prix sont incompatibles",
        "Concurrence, innovation et protection sociale sont incompatibles"],
  ans=0,
  exp="Pousser l’intégration économique très loin suppose soit de renoncer à "
      "la souveraineté nationale, en transférant les décisions à un niveau "
      "supranational, soit de restreindre la démocratie, en soustrayant les "
      "règles économiques au débat national. Le Brexit se lit comme le choix "
      "de la souveraineté contre l’intégration.",
  why=["Exact : c’est le triangle politique de Rodrik.",
       "C’est le triangle d’incompatibilité de Mundell, monétaire et non "
       "politique.",
       "Aucun de ces trois objectifs n’est posé en triangle par le cours.",
       "Cette incompatibilité n’est pas formulée ainsi."])

# ============================================= c29-04 système politique
q('c29-04', 'connaitre', 'assoc',
  "Associez chaque institution européenne à la logique dont elle relève.",
  'La logique fédérale ou supranationale',
  ans=[["Commission européenne", "logique supranationale, monopole de l’initiative législative"],
       ["Parlement européen", "logique supranationale, 720 députés élus au suffrage direct"],
       ["Banque centrale européenne", "logique supranationale, politique monétaire commune"],
       ["Conseil européen et Conseil de l’Union", "logique intergouvernementale, représentation des États"]],
  exp="La construction européenne associe les deux logiques : les "
      "institutions supranationales disposent d’un pouvoir propre, tandis que "
      "les institutions intergouvernementales permettent aux États de "
      "défendre leurs intérêts. C’est pourquoi l’approfondissement du "
      "fédéralisme budgétaire rencontre des réticences durables.")

q('c29-04', 'connaitre', 'qcm',
  "Quelles conditions définissent la majorité qualifiée au Conseil de l’Union européenne ?",
  '55 %',
  opts=["La majorité simple des États membres",
        "L’unanimité des États de la zone euro",
        "L’accord de 55 % des États membres représentant au moins 65 % de la population",
        "Les deux tiers des États membres, sans condition de population"],
  ans=2,
  exp="Ce mode de décision permet de dépasser l’unanimité, qui subsiste "
      "toutefois dans des domaines décisifs, notamment fiscaux. La double "
      "condition — nombre d’États et poids démographique — évite qu’une "
      "coalition de petits États impose sa décision, ou l’inverse.",
  why=["La majorité simple ne suffit pas dans ce cadre.",
       "L’unanimité subsiste dans certains domaines, mais ce n’est pas la "
       "majorité qualifiée.",
       "Exact : 55 % des États et 65 % de la population.",
       "La condition de population est au contraire essentielle."])

q('c29-04', 'comprendre', 'qcm',
  "Comment la typologie de Richard Musgrave s’applique-t-elle au partage des compétences européennes ?",
  'Musgrave',
  opts=["Les trois fonctions sont exercées au niveau européen",
        "L’allocation relève largement de l’Union, la stabilisation partiellement, la redistribution reste nationale",
        "La redistribution relève de l’Union, l’allocation des États",
        "La stabilisation est entièrement européenne depuis 1999"],
  ans=1,
  exp="Musgrave distingue en 1959 allocation, redistribution et "
      "stabilisation. L’Union exerce l’allocation par le marché unique, la "
      "concurrence et les normes ; la stabilisation seulement par la "
      "politique monétaire, faute de capacité budgétaire ; la redistribution "
      "reste nationale parce qu’elle touche au consentement à l’impôt.",
  why=["La redistribution demeure très largement nationale.",
       "Exact : c’est l’asymétrie que la typologie fait apparaître.",
       "Les deux fonctions sont inversées dans cette proposition.",
       "La stabilisation budgétaire reste nationale, seule la monnaie est "
       "commune."])

q('c29-04', 'comprendre', 'qcm',
  "Qu’énonce le principe de subsidiarité ?",
  'subsidiarite',
  opts=["L’Union décide dans tous les domaines où les traités le permettent",
        "Les États peuvent s’opposer à toute décision européenne",
        "Hors de ses compétences exclusives, l’Union n’intervient que si les objectifs peuvent être mieux atteints à son niveau",
        "Les régions sont prioritaires sur les États pour la mise en œuvre des politiques"],
  ans=2,
  exp="Le principe organise le partage des compétences et explique pourquoi "
      "la protection sociale, étroitement liée au consentement à l’impôt, "
      "échappe largement à l’Union. Dans les domaines restés nationaux, la "
      "méthode ouverte de coordination prend le relais : objectifs communs, "
      "indicateurs partagés, comparaison des résultats, sans contrainte "
      "juridique.",
  why=["Ce serait l’inverse du principe de subsidiarité.",
       "Le droit de veto subsiste dans certains domaines, mais ce n’est pas "
       "la subsidiarité.",
       "Exact : l’intervention se justifie par l’efficacité du niveau.",
       "Le principe ne hiérarchise pas ainsi les niveaux territoriaux."])

q('c29-04', 'raisonner', 'courte',
  "Pourquoi la méthode ouverte de coordination a-t-elle une efficacité limitée ?",
  'Méthode ouverte de coordination',
  ans={'modele':
       "Elle repose sur des objectifs communs, des indicateurs partagés, des "
       "recommandations et la comparaison des résultats, sans contrainte "
       "juridique directe. Son efficacité dépend donc entièrement de la "
       "volonté des États : rien ne sanctionne le non-respect d’un objectif. "
       "L’exemple le plus net est l’objectif de 3 % du PIB consacré à la "
       "recherche et développement, fixé par la stratégie de Lisbonne et "
       "jamais atteint, l’Union y consacrant environ 2,3 %. La méthode est "
       "employée précisément là où la subsidiarité réserve la compétence aux "
       "États, c’est-à-dire dans le domaine social et fiscal : elle est donc "
       "la conséquence d’un partage de compétences, non un choix de "
       "technique administrative.",
       'cles': [
         {'f': ['objectif', 'indicateur', 'comparaison'],
          'l': "le fonctionnement par objectifs et indicateurs"},
         {'f': ['contrainte', 'juridique', 'sanction'],
          'l': "l’absence de contrainte juridique"},
         {'f': ['lisbonne', '3 %', 'recherche'],
          'l': "l’exemple de l’objectif de R&D"},
         {'f': ['subsidiarite', 'competence', 'social'],
          'l': "le lien avec le partage des compétences"}]},
  exp="La méthode ouverte de coordination est l’instrument caractéristique de "
      "l’Europe sociale : elle explique pourquoi celle-ci reste la « jambe "
      "boiteuse » décrite par Magliulo en 1991.")

# ================================================ c29-05 budget et PAC
q('c29-05', 'connaitre', 'qcm',
  "À quel niveau le budget européen est-il plafonné ?",
  '1,2',
  opts=["Environ 1 à 1,2 % du revenu national brut de l’Union",
        "Environ 5 % du revenu national brut de l’Union",
        "Environ 10 % du PIB européen",
        "Il n’existe aucun plafond, le budget étant voté chaque année"],
  ans=0,
  exp="Plafonné et soumis à une obligation d’équilibre, le budget européen ne "
      "peut pas emprunter pour amortir un choc. Même augmenté de "
      "NextGenerationEU, l’ensemble atteint environ 1,6 % du PIB par an, "
      "contre un ordre de grandeur de 25 % pour le budget fédéral américain.",
  why=["Exact : c’est l’ordre de grandeur du budget européen.",
       "Ce serait cinq fois le plafond réel.",
       "Aucun budget européen n’a jamais atteint ce niveau.",
       "Le cadre financier pluriannuel fixe au contraire des plafonds sur "
       "sept ans."])

q('c29-05', 'comprendre', 'assoc',
  "Associez chaque ressource du budget européen à sa part approximative des recettes.",
  'RNB',
  ans=[["Contribution assise sur le revenu national brut", "environ 70 % des recettes"],
       ["Ressource assise sur la TVA", "environ 13 % des recettes"],
       ["Droits de douane et prélèvements agricoles", "environ 11 % des recettes"],
       ["Contribution sur les emballages plastiques non recyclés", "le solde des recettes"]],
  exp="La dépendance aux contributions nationales installe la logique du "
      "solde net dans toutes les négociations budgétaires : c’est l’héritage "
      "du rabais obtenu par Margaret Thatcher en 1984 sur la formule « I want "
      "my money back ». Or le solde net ne mesure pas les gains de "
      "l’appartenance à l’Union.")

q('c29-05', 'raisonner', 'vf',
  "Le solde net d’un État ne mesure pas les gains que lui procure l’appartenance à l’Union.",
  'Contributeur net',
  ans=True,
  exp="Un contributeur net verse au budget européen davantage qu’il ne "
      "reçoit de financements. Mais le solde net ne comptabilise ni les "
      "débouchés du marché unique, ni les économies d’échelle, ni la "
      "suppression du risque de change intra-zone. La grille comptable fausse "
      "donc le débat budgétaire européen.",
  src="Contributeurs nets et gains de l’appartenance à l’Union.")

q('c29-05', 'connaitre', 'qcm',
  "Quelle part du budget européen la politique agricole commune représente-t-elle ?",
  '30,9',
  opts=["Environ 10 %",
        "Environ 20,5 %",
        "Environ 30,9 %",
        "Environ 50 %"],
  ans=2,
  exp="La politique de cohésion en représente environ 30,4 %, les nouvelles "
      "priorités 31,9 % et l’administration 6,7 %. Plus de 60 % des crédits "
      "vont donc aux deux politiques structurelles historiques, ce qui laisse "
      "une marge étroite pour les biens publics européens.",
  why=["La PAC a longtemps dépassé la moitié du budget, elle reste bien "
       "au-dessus de 10 %.",
       "C’est inférieur à la part réelle.",
       "Exact : la PAC représente environ 30,9 % des dépenses.",
       "La PAC approchait ce niveau dans les années 1980, plus aujourd’hui."])

q('c29-05', 'connaitre', 'qcmm',
  "Sur quels principes la politique agricole commune a-t-elle été construite en 1962 ?",
  'I. La politique agricole commune',
  opts=["L’unicité du marché",
        "La préférence communautaire",
        "La solidarité financière",
        "La libre fixation des prix par les marchés mondiaux",
        "Le principe de subsidiarité"],
  ans=[0, 1, 2],
  exp="Première politique commune européenne, la PAC a d’abord reposé sur des "
      "prix garantis, avant que la réforme de 1992 ne fasse basculer le "
      "soutien vers des aides directes. Elle est organisée en deux piliers "
      "depuis 1999 : soutien des revenus et développement rural.",
  why=["Exact : un marché unique pour les produits agricoles.",
       "Exact : les productions européennes sont favorisées face aux "
       "importations.",
       "Exact : le financement est mis en commun.",
       "Faux : les prix étaient au contraire garantis, et non laissés aux "
       "marchés mondiaux.",
       "Faux : la subsidiarité organise le partage des compétences, elle "
       "n’est pas un principe de la PAC."])

q('c29-05', 'comprendre', 'qcm',
  "Quel seuil rend une région éligible à la politique européenne de cohésion ?",
  '75 %',
  opts=["Un PIB par habitant inférieur à 50 % de la moyenne de l’Union",
        "Un PIB par habitant inférieur à 75 % de la moyenne de l’Union",
        "Un taux de chômage supérieur à 10 %",
        "Une population inférieure à cinq millions d’habitants"],
  ans=1,
  exp="Le critère explique pourquoi le poids des fonds structurels augmente "
      "mécaniquement à chaque élargissement vers des pays moins développés. "
      "La politique s’appuie sur le FEDER, créé en 1975, et sur les "
      "financements de la Banque européenne d’investissement, créée dès 1958.",
  why=["Le seuil retenu est plus élevé.",
       "Exact : 75 % de la moyenne européenne.",
       "Le chômage n’est pas le critère d’éligibilité retenu.",
       "La taille de la région n’intervient pas."])

# ========================================= c29-06 Pologne et priorités
q('c29-06', 'connaitre', 'qcm',
  "Quel rattrapage la Pologne a-t-elle réalisé depuis son adhésion en 2004 ?",
  'zloty',
  opts=["Son PIB par habitant est passé d’environ 52 % à près de 80 % de la moyenne européenne",
        "Son PIB par habitant a dépassé la moyenne européenne dès 2015",
        "Son PIB par habitant est resté stable autour de 50 % de la moyenne",
        "Son PIB par habitant a doublé en valeur absolue sans rattrapage relatif"],
  ans=0,
  exp="La Pologne dirige environ 80 % de ses exportations vers l’Union et "
      "reçoit l’équivalent d’environ 2 % de son PIB en aides européennes. Un "
      "dépassement du PIB par habitant français est même envisagé à l’horizon "
      "2034. Le point décisif est qu’elle l’a fait avec le zloty : la "
      "convergence ne s’explique pas par la monnaie unique.",
  why=["Exact : de 52 % à près de 80 % de la moyenne européenne.",
       "Le rattrapage est réel mais n’a pas atteint ce niveau.",
       "Ce serait nier un rattrapage pourtant documenté.",
       "Le rattrapage est précisément relatif, par rapport à la moyenne "
       "européenne."])

q('c29-06', 'raisonner', 'vf',
  "Le rattrapage polonais démontre l’efficacité de l’adoption de l’euro par les nouveaux États membres.",
  'ne fait pas partie de la zone euro',
  ans=False,
  exp="La Pologne a conservé le zloty : son rattrapage s’explique par "
      "l’accès au marché intérieur et aux fonds structurels, non par la "
      "monnaie unique. L’argument interdit d’attribuer toute convergence à "
      "l’euro, et nuance les promesses qu’Emerson attachait en 1990 à la "
      "monnaie commune.",
  src="Étude de cas polonaise : un rattrapage réussi hors de la zone euro.")

q('c29-06', 'connaitre', 'qcmm',
  "Quelles fragilités le cours relève-t-il dans le modèle polonais ?",
  'fuite des cerveaux',
  opts=["La fuite des cerveaux",
        "Des dépenses de recherche et développement limitées à environ 1,5 % du PIB",
        "Une dépendance élevée au marché intérieur européen",
        "Un endettement public supérieur à 130 % du PIB",
        "Un déficit courant proche de 15 % du PIB"],
  ans=[0, 1, 2],
  exp="Ces fragilités pèsent sur la poursuite de la montée en gamme. La dette "
      "publique polonaise reste au contraire modérée, et les déséquilibres "
      "courants de 15 % du PIB correspondent à la Grèce de 2007, non à la "
      "Pologne.",
  why=["Exact : l’émigration des diplômés pèse sur le capital humain.",
       "Exact : un niveau nettement inférieur à l’objectif européen de 3 %.",
       "Exact : environ 80 % des exportations vont vers l’Union.",
       "Faux : c’est l’ordre de grandeur de la dette italienne.",
       "Faux : c’est le déficit courant grec de 2007."])

q('c29-06', 'comprendre', 'qcm',
  "À quoi sert le mécanisme d’ajustement carbone aux frontières ?",
  'ajustement carbone',
  opts=["À taxer les exportations européennes les plus polluantes",
        "À subventionner les industries vertes européennes",
        "À interdire les importations venues de pays sans marché du carbone",
        "À appliquer aux importations un prix du carbone comparable à celui supporté par les producteurs européens"],
  ans=3,
  exp="Le dispositif vise à limiter la fuite de carbone, c’est-à-dire le "
      "déplacement d’activités émettrices vers des territoires où la "
      "contrainte climatique est plus faible. Dans ce cas, les émissions ne "
      "diminuent pas à l’échelle mondiale : elles sont transférées, et "
      "l’économie qui durcit sa réglementation perd des capacités "
      "productives sans gain climatique.",
  why=["Le mécanisme porte sur les importations, non sur les exportations.",
       "Le soutien aux industries vertes relève du NZIA et des aides d’État.",
       "Il s’agit d’un ajustement de prix, non d’une interdiction.",
       "Exact : aligner le prix du carbone supporté par les importations."])

q('c29-06', 'comprendre', 'qcm',
  "Que désigne le découplage absolu ?",
  'Découplage absolu',
  opts=["Une production qui augmente tandis que les émissions reculent en valeur absolue",
        "Une production et des émissions qui augmentent au même rythme",
        "Des émissions qui progressent moins vite que la production",
        "Une baisse simultanée de la production et des émissions"],
  ans=0,
  exp="Il se distingue du découplage relatif, dans lequel les émissions "
      "progressent encore, mais moins vite que la production. Seul le "
      "découplage absolu permet de concilier croissance et réduction effective "
      "des émissions — à condition de tenir compte des émissions importées.",
  why=["Exact : la production croît pendant que les émissions reculent.",
       "C’est l’absence de découplage.",
       "C’est le découplage relatif.",
       "Une baisse conjointe ne traduit aucun découplage."])

q('c29-06', 'connaitre', 'qcm',
  "Que permettent les projets importants d’intérêt européen commun ?",
  'PIIEC',
  opts=["À la Commission de financer seule les industries stratégiques",
        "À plusieurs États de soutenir conjointement des projets industriels jugés stratégiques",
        "Aux entreprises de fusionner sans contrôle des concentrations",
        "Aux États de déroger définitivement aux règles de concurrence"],
  ans=1,
  exp="Sept PIIEC étaient autorisés en décembre 2023 — microélectronique, "
      "batteries, hydrogène, cloud — associant chacun de 5 à 15 États et de "
      "17 à 56 entreprises, avec un financement public de 1,2 à 8,1 milliards "
      "d’euros par projet. Le rapport Draghi plaide pour les développer.",
  why=["Le financement est partagé entre États et entreprises, non assuré par "
       "la seule Commission.",
       "Exact : une coopération industrielle autorisée par la Commission.",
       "Le contrôle des concentrations demeure entier.",
       "L’autorisation est encadrée et temporaire, non définitive."])

# =================================== c29-07 politique de la concurrence
q('c29-07', 'connaitre', 'qcmm',
  "Quelles conditions définissent la concurrence pure et parfaite ?",
  'Atomicité',
  opts=["L’atomicité des offreurs et des demandeurs",
        "L’homogénéité du produit",
        "La transparence de l’information",
        "La libre entrée et sortie du marché",
        "L’existence d’un acteur dominant capable de fixer le prix"],
  ans=[0, 1, 2, 3],
  exp="La cinquième proposition décrit au contraire un monopole price maker, "
      "qui fixe son prix au lieu de le subir, en arbitrant entre volume vendu "
      "et marge unitaire. Il en résulte un prix supérieur au coût marginal et "
      "une perte de surplus collectif, que la politique de la concurrence "
      "cherche à éviter.",
  why=["Exact : aucun agent n’est assez grand pour peser sur le prix.",
       "Exact : les produits sont substituables entre eux.",
       "Exact : l’information est également accessible à tous.",
       "Exact : aucune barrière ne protège les entreprises installées.",
       "Faux : c’est la définition du monopole, non de la concurrence pure "
       "et parfaite."])

q('c29-07', 'comprendre', 'qcm',
  "Qu’établissent Philippe Aghion et ses coauteurs en 2005 sur la relation entre concurrence et innovation ?",
  'U inverse',
  opts=["L’innovation croît continûment avec l’intensité concurrentielle",
        "L’innovation décroît continûment avec l’intensité concurrentielle",
        "L’innovation est maximale pour un degré intermédiaire de concurrence",
        "Il n’existe aucune relation statistique entre les deux"],
  ans=2,
  exp="Deux effets opposés se combinent. L’effet d’échappement pousse à "
      "innover pour distancer ses concurrents, et il croît avec la "
      "concurrence. L’effet de rente attendue joue en sens inverse : plus la "
      "concurrence est forte, plus les profits espérés de l’innovation sont "
      "faibles. Le premier domine à faible concurrence, le second à forte "
      "concurrence.",
  why=["Ce serait ignorer l’effet de rente attendue.",
       "Ce serait ignorer l’effet d’échappement.",
       "Exact : c’est la relation en U inversé.",
       "La relation est au contraire documentée empiriquement."])

q('c29-07', 'comprendre', 'qcm',
  "Que soutient la théorie des marchés contestables de Baumol, Panzar et Willig ?",
  'contestables',
  opts=["Un marché concentré est nécessairement inefficace",
        "La seule menace d’entrée de nouveaux concurrents peut discipliner une entreprise en place",
        "Les barrières à l’entrée sont toujours souhaitables",
        "Seul un grand nombre d’offreurs garantit un prix concurrentiel"],
  ans=1,
  exp="Le résultat suppose une entrée et une sortie sans coût irrécupérable, "
      "condition rarement remplie dans les industries de réseau et les "
      "plateformes numériques, où les effets de réseau et les acquisitions "
      "prédatrices verrouillent au contraire les positions.",
  why=["La théorie soutient précisément l’inverse, sous conditions.",
       "Exact : la contestabilité peut suffire à discipliner.",
       "Les barrières réduisent au contraire la contestabilité.",
       "C’est l’hypothèse d’atomicité, que cette théorie relativise."])

q('c29-07', 'comprendre', 'qcm',
  "Pourquoi un programme de clémence déstabilise-t-il une entente ?",
  'clemence',
  opts=["Parce qu’il interdit toute communication entre concurrents",
        "Parce qu’il plafonne les prix pratiqués par les membres de l’entente",
        "Parce qu’il introduit une incitation individuelle à dénoncer l’entente et à coopérer",
        "Parce qu’il oblige les entreprises à publier leurs coûts de production"],
  ans=2,
  exp="George Stigler montre en 1964 qu’une entente tient par la surveillance "
      "mutuelle. Le programme de clémence, introduit en 1978 aux États-Unis "
      "et en 1996 dans l’Union, réduit ou supprime la sanction du premier qui "
      "dénonce : la coordination tacite devient alors instable, puisque "
      "chacun gagne à trahir avant les autres.",
  why=["Le dispositif ne porte pas sur la communication elle-même.",
       "Aucun plafonnement de prix n’est prévu.",
       "Exact : la défection devient individuellement rationnelle.",
       "La transparence des coûts faciliterait plutôt l’entente, comme le "
       "montre Stigler."])

q('c29-07', 'raisonner', 'vf',
  "Dans le droit européen, c’est l’exploitation abusive d’une position dominante, et non la position elle-même, qui est sanctionnée.",
  'n’est pas interdite en elle-même',
  ans=True,
  exp="La position dominante n’est pas interdite : c’est son exploitation "
      "abusive qui l’est, au titre de l’article 102 du traité sur le "
      "fonctionnement de l’Union européenne. La confusion entre la position "
      "et l’abus est l’une des erreurs les plus fréquentes dans les copies "
      "portant sur la concurrence européenne.",
  src="Article 102 du TFUE : l’abus, non la position.")

q('c29-07', 'appliquer', 'qcm',
  "Quelle décision de la Commission a relancé en 2019 le débat sur les champions européens ?",
  'Alstom',
  opts=["L’amende infligée à Google pour abus de position dominante",
        "Le refus de la fusion entre les activités ferroviaires d’Alstom et de Siemens",
        "L’autorisation du rachat de Monsanto par Bayer",
        "L’adoption du Digital Markets Act"],
  ans=1,
  exp="Les gouvernements concernés invoquaient la concurrence du chinois "
      "CRRC ; la Commission a retenu le marché européen comme marché "
      "pertinent, c’est-à-dire le marché effectivement desservi. Le cas "
      "illustre que la délimitation du marché détermine la décision.",
  why=["L’amende concerne un abus, non une concentration.",
       "Exact : la décision la plus commentée sur les champions européens.",
       "Cette opération n’est pas celle que le cours retient.",
       "Le DMA est de 2022, et porte sur les plateformes numériques."])

q('c29-07', 'raisonner', 'qcm',
  "Que soutient Thomas Philippon dans The Great Reversal ?",
  'The Great Reversal',
  opts=["Les marchés américains se sont concentrés tandis que les marchés européens se sont ouverts",
        "Les marchés européens sont restés plus concentrés que les marchés américains",
        "La concentration a reculé des deux côtés de l’Atlantique",
        "La politique européenne de la concurrence est trop laxiste"],
  ans=0,
  exp="Philippon y voit un avantage européen, obtenu grâce au marché unique "
      "et à une autorité de concurrence indépendante des pressions politiques "
      "nationales. Avec Sébastien Jean et Anne Perrot, dans la note n° 51 du "
      "CAE de mai 2019, il conteste l’idée d’une politique européenne trop "
      "rigoureuse.",
  why=["Exact : c’est le renversement historique qu’il documente.",
       "C’était vrai historiquement, mais le rapport s’est inversé.",
       "La concentration a au contraire progressé aux États-Unis.",
       "Philippon soutient l’inverse : la rigueur européenne est un "
       "avantage."])

q('c29-07', 'raisonner', 'courte',
  "La Commission européenne s’oppose-t-elle systématiquement à la constitution de grandes entreprises ?",
  '7 103',
  ans={'modele':
       "Non. Entre 2004 et 2024, sur 7 103 opérations de concentration "
       "examinées, 15 seulement ont été interdites, soit environ 0,2 %. "
       "L’affaire Alstom-Siemens est emblématique mais exceptionnelle : elle "
       "frappe les esprits parce qu’elle oppose politique industrielle et "
       "politique de la concurrence, non parce qu’elle serait représentative. "
       "Deux prolongements donnent à ce chiffre sa portée. D’une part, la "
       "délimitation du marché pertinent commande la décision : la Commission "
       "a retenu le marché européen, quand les gouvernements invoquaient la "
       "concurrence du chinois CRRC. D’autre part, Nelson et Winter, puis "
       "Philippon avec le « syndrome du PSG », montrent que la taille et la "
       "protection ne garantissent ni l’innovation ni la compétitivité "
       "internationale : dominer son marché domestique n’est pas la même "
       "chose qu’être compétitif à l’exportation.",
       'cles': [
         {'f': ['7 103', '7103', '15', '0,2'],
          'l': "les chiffres du contrôle des concentrations"},
         {'f': ['alstom', 'siemens', 'exception'],
          'l': "le caractère exceptionnel d’Alstom-Siemens"},
         {'f': ['marche pertinent', 'crrc', 'delimitation'],
          'l': "la délimitation du marché pertinent"},
         {'f': ['psg', 'nelson', 'winter', 'taille'],
          'l': "la taille ne garantit pas la compétitivité"}]},
  exp="Le chiffre est précieux en dissertation : il permet de répondre à "
      "l’argument selon lequel la politique européenne de la concurrence "
      "empêcherait l’émergence de champions, sans nier le cas Alstom-Siemens.")

q('c29-07', 'comprendre', 'qcm',
  "Quelle est la logique du Digital Markets Act ?",
  'DMA',
  opts=["Sanctionner après coup les abus constatés sur les marchés numériques",
        "Interdire les plateformes étrangères sur le marché européen",
        "Imposer des obligations ex ante aux très grandes plateformes qualifiées de contrôleurs d’accès",
        "Plafonner les prix pratiqués par les plateformes numériques"],
  ans=2,
  exp="Adopté en 2022 et applicable à partir de 2024, le règlement répond au "
      "constat que l’amende arrive trop tard pour rétablir la contestabilité "
      "d’un marché verrouillé par les effets de réseau et les acquisitions "
      "prédatrices. C’est une adaptation des instruments, non un renoncement "
      "à la concurrence.",
  why=["C’est précisément la logique ex post que le DMA complète.",
       "Le règlement encadre, il n’exclut pas.",
       "Exact : des obligations imposées avant l’abus.",
       "Aucun plafonnement de prix n’est prévu."])

q('c29-07', 'comprendre', 'qcm',
  "Que montrent Nelson et Winter en 1982 à propos des positions dominantes ?",
  'Nelson et Sidney Winter',
  opts=["Elles se renforcent indéfiniment grâce aux rendements croissants",
        "Elles ne sont pas durables : Kodak et Nokia ont été évincés par des innovations non anticipées",
        "Elles disparaissent uniquement sous l’effet de la régulation publique",
        "Elles ne concernent que les marchés nationaux"],
  ans=1,
  exp="Le résultat affaiblit l’idée qu’il faudrait protéger un champion : la "
      "rente ne garantit ni l’investissement ni la survie. Il s’articule avec "
      "le « syndrome du PSG » de Philippon : dominer son marché domestique "
      "n’est pas être compétitif à l’international.",
  why=["Ce serait nier les renversements historiques documentés.",
       "Exact : la domination est provisoire face à l’innovation.",
       "L’éviction vient ici du marché, non du régulateur.",
       "Kodak et Nokia étaient des acteurs mondiaux."])

q('c29-07', 'raisonner', 'qcm',
  "Quel trilemme Ruchir Agarwal énonce-t-il ?",
  'Agarwal identifie trois objectifs',
  opts=["Stabilité des prix, plein emploi et équilibre extérieur",
        "Croissance, inflation et chômage",
        "Capitaux libres, change fixe et autonomie monétaire",
        "Stabilité financière et budgétaire, croissance économique et promotion de champions nationaux"],
  ans=3,
  exp="Le trilemme éclaire les contradictions stratégiques européennes : "
      "l’Union cherche les trois objectifs à la fois, en y ajoutant la "
      "souveraineté. C’est l’une des contradictions relevées par Bensidoun et "
      "Péron dans leur analyse de la puissance inadaptée.",
  why=["C’est le carré magique de Kaldor, non le trilemme d’Agarwal.",
       "Ces trois grandeurs ne forment pas un trilemme dans le cours.",
       "C’est le triangle d’incompatibilité de Mundell.",
       "Exact : c’est le trilemme énoncé par Agarwal."])
