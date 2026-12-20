# -*- coding: utf-8 -*-
"""Deuxième année — chapitre 9 (ch. 29), première partie.

Projet européen et étapes de Balassa, système politique hybride, budget,
PAC et cohésion, étude de cas polonaise, nouvelles priorités, politique de
la concurrence et Europe sociale.
"""
from cm_base import trouver
from fc_base import lot, c

L = lot(29)


def B(motif, depuis=0):
    return trouver('29', motif, depuis)


# =============================================== introduction et projet
c('Quel poids économique l’Union européenne représente-t-elle en 2025 ?',
  'Environ 450 millions d’habitants, 21 000 milliards de dollars de PIB, 17 % du PIB mondial et 15 % du commerce international.',
  x='Ces ordres de grandeur servent à rappeler, avant toute discussion du décrochage, que l’Union reste l’un des trois grands pôles de l’économie mondiale.',
  t='fait', b=B('450 millions'))

c('Quelle distinction faut-il poser d’emblée entre Union européenne et zone euro ?',
  'Vingt-sept États appartiennent à l’Union, vingt seulement partagent la monnaie unique.',
  x='La Pologne, étude de cas du chapitre, est un cas de rattrapage réussi avec sa monnaie nationale : un sujet sur l’intégration ne se réduit donc pas à un sujet sur l’euro.',
  t='dist', b=B('La Pologne appartient'))

c('Pour quelle raison la construction européenne a-t-elle reçu le prix Nobel de la paix ?',
  'Pour avoir transformé en coopération durable un continent qui s’était déchiré par deux guerres mondiales.',
  x='Le prix lui est décerné en 2012, au moment même de la crise des dettes souveraines : il rappelle que le premier acquis européen est politique, non économique.',
  t='fait', b=B('Prix Nobel de la paix 2012'))

c('Que propose la déclaration Schuman du 9 mai 1950 ?',
  'De placer la production franco-allemande de charbon et d’acier sous une haute autorité commune.',
  x='L’objectif affiché est de rendre la guerre « non seulement impensable, mais matériellement impossible » : l’économie est le moyen, la paix est la fin.',
  t='fait', b=B('solidarite de fait'))

c('En quelle année la CECA est-elle créée, et avec quel objet ?',
  'En 1951, pour mettre en commun le charbon et l’acier, ressources essentielles à l’industrie lourde et à l’armement.',
  x='Le choix de ces deux produits n’est pas technique : il retire aux États la maîtrise exclusive de ce qui rend la guerre possible.',
  t='fait', b=B('CECA'))

c('Quelles sont les cinq étapes de l’intégration économique selon Béla Balassa ?',
  'Zone de libre-échange, union douanière, marché commun, union économique, intégration économique totale.',
  x='Chaque degré ajoute un élément au précédent : tarif extérieur commun, libre circulation des facteurs, harmonisation des politiques, puis autorité supranationale.',
  t='def', b=B('Balassa distingue'))

c('Qu’est-ce qui caractérise une union douanière par rapport à une zone de libre-échange ?',
  'L’adoption d’un tarif extérieur commun vis-à-vis des pays tiers.',
  x='Dans une simple zone de libre-échange, chaque membre garde sa politique commerciale, ce qui oblige à contrôler l’origine des marchandises.',
  t='dist', b=B('Union douanière : zone de libre'))

c('En quelle année l’union douanière européenne est-elle achevée ?',
  'En 1968, onze ans après la signature du traité de Rome.',
  x='Le marché commun, qui étend la libre circulation aux capitaux et aux travailleurs, ne sera véritablement relancé qu’avec l’Acte unique européen de 1986.',
  t='fait', b=B('1968'))

c('À quel degré de l’échelle de Balassa l’Union européenne se situe-t-elle ?',
  'Entre l’union économique et l’intégration totale : son intégration budgétaire, fiscale, sociale et politique reste incomplète.',
  x='C’est l’asymétrie centrale du chapitre : la monnaie est unique, les budgets restent nationaux et seulement encadrés.',
  t='dist', b=B('Intégration totale'))

c('Que distingue l’élargissement de l’approfondissement ?',
  'Le premier étend l’Union à de nouveaux membres, le second renforce l’intégration entre les membres existants.',
  x='Les cinq étapes de Balassa mesurent l’approfondissement : une Union plus vaste n’est pas pour autant une Union plus intégrée.',
  t='dist', b=B('Approfondissement : renforcement'))

c('Quelle formule François Perroux emploie-t-il en 1974 au sujet de l’Europe ?',
  '« Gagnant en extension, l’Europe perd en intensité. »',
  x='Chaque adhésion accroît l’hétérogénéité des situations, multiplie les intérêts à concilier et augmente les besoins de convergence financés par un budget plafonné.',
  t='aut', b=B('Gagnant en extension'))

c('Que recouvre la notion de convergence réelle ?',
  'Le rapprochement des niveaux de vie et de la productivité entre pays ou régions.',
  x='Elle se distingue de la convergence nominale, qui porte sur l’inflation, les taux d’intérêt et les finances publiques — objet des critères de Maastricht.',
  t='dist', b=B('Convergence économique'))

c('Quel était l’enjeu du rabais obtenu par Margaret Thatcher en 1984 ?',
  'Réduire la contribution britannique au budget communautaire, jugée excessive au regard des sommes reçues.',
  x='La formule « I want my money back » installe une logique de juste retour qui pèse depuis sur chaque négociation du cadre financier pluriannuel.',
  t='fait', b=B('Thatcher et le rabais'))

c('Qu’indique l’analyse du vote du Brexit par Thomas Piketty ?',
  'Environ 70 % des électeurs les plus diplômés ont voté pour le maintien, contre environ 25 % des moins diplômés.',
  x='Le clivage ne recoupe pas les partis mais le diplôme et la position dans la division du travail : le référendum se lit comme une réaction des perdants de l’ouverture.',
  t='aut', b=B('Piketty'))

c('Quelle perte le Brexit représente-t-il selon Bloom et ses coauteurs en 2025 ?',
  'Un recul estimé entre 6 et 8 % du PIB britannique.',
  x='Le chiffre permet de passer de l’analyse politique du vote à son évaluation économique, et de discuter le coût d’une sortie de l’Union.',
  t='fait', b=B('6 à 8'))

c('Que dit le triangle d’incompatibilité politique de Dani Rodrik ?',
  'Hyperglobalisation, souveraineté nationale et démocratie ne peuvent être poursuivies simultanément.',
  x='Appliqué au Brexit, il éclaire le choix de la souveraineté contre l’intégration, et plus largement les contestations politiques de l’ouverture.',
  t='aut', b=B('Rodrik'))

c('Pourquoi le Brexit ne renseigne-t-il pas sur le coût d’une sortie de l’euro ?',
  'Parce que le Royaume-Uni disposait déjà de sa propre monnaie et n’avait aucune devise à réintroduire.',
  x='Artus et Virard distinguent pour cette raison une sortie de l’Union, jugée gérable, et une sortie de l’union monétaire, jugée potentiellement désastreuse.',
  t='dist', b=B('Conservation de la livre'))

# =============================================== système politique
c('Quelles institutions européennes relèvent de la logique supranationale ?',
  'La Commission, le Parlement européen et la Banque centrale européenne.',
  x='Elles disposent d’un pouvoir propre, à la différence du Conseil européen et du Conseil de l’Union, où les États défendent leurs intérêts nationaux.',
  t='def', b=B('La logique fédérale ou supranationale'))

c('Combien de députés siègent au Parlement européen ?',
  '720 députés, élus au suffrage universel direct par les citoyens des États membres.',
  x='Le Parlement partage le pouvoir législatif avec le Conseil, mais l’initiative des textes appartient à la Commission.',
  t='fait', b=B('720'))

c('Quelles conditions définissent la majorité qualifiée au Conseil ?',
  'L’accord de 55 % des États membres représentant au moins 65 % de la population de l’Union.',
  x='Ce mode de décision permet de dépasser l’unanimité, qui subsiste toutefois dans des domaines décisifs, notamment fiscaux.',
  t='fait', b=B('55 %'))

c('Quelles sont les trois fonctions de l’intervention publique chez Richard Musgrave ?',
  'L’allocation des ressources, la redistribution des revenus et la stabilisation de l’activité.',
  x='Dans l’Union, la première relève largement du niveau européen, la troisième partiellement par la politique monétaire, la seconde reste nationale.',
  t='aut', b=B('Musgrave'))

c('Qu’énonce le principe de subsidiarité ?',
  'Hors de ses compétences exclusives, l’Union n’intervient que si les objectifs peuvent être mieux atteints à son niveau qu’à celui des États ou des régions.',
  x='Le principe organise le partage des compétences, et explique pourquoi la protection sociale, liée au consentement à l’impôt, échappe largement à l’Union.',
  t='def', b=B('subsidiarite'))

c('En quoi consiste la méthode ouverte de coordination ?',
  'À fixer des objectifs communs, des indicateurs partagés et des recommandations, puis à comparer les résultats, sans contrainte juridique.',
  x='Elle s’applique aux domaines restés nationaux, notamment sociaux, ce qui explique que les objectifs de la stratégie de Lisbonne n’aient pas été atteints.',
  t='def', b=B('Méthode ouverte de coordination'))

# =============================================== budget
c('À quel niveau le budget européen est-il plafonné ?',
  'Autour de 1 à 1,2 % du revenu national brut de l’Union.',
  x='Soumis de surcroît à une obligation d’équilibre, il ne peut pas emprunter pour amortir un choc : c’est sa limite la plus structurante.',
  t='fait', b=B('1,2'))

c('Quel montant représente le cadre financier pluriannuel 2021-2027 ?',
  '1 074,3 milliards d’euros sur sept ans.',
  x='Il est complété à titre exceptionnel par NextGenerationEU, soit environ 800 milliards d’euros supplémentaires aux prix courants.',
  t='fait', b=B('1 074,3'))

c('D’où proviennent les recettes du budget européen ?',
  'Pour environ 70 % d’une contribution assise sur le revenu national brut, 13 % de la TVA, 11 % des droits de douane et prélèvements agricoles, le solde d’une ressource sur les plastiques non recyclés.',
  x='Cette dépendance aux contributions nationales installe la logique du solde net dans toutes les négociations budgétaires.',
  t='fait', b=B('RNB'))

c('Qu’appelle-t-on un contributeur net au budget européen ?',
  'Un État qui verse davantage qu’il ne reçoit de financements européens.',
  x='Le solde net ne mesure pourtant pas les gains de l’appartenance : débouchés du marché unique, économies d’échelle et suppression du risque de change n’y figurent pas.',
  t='def', b=B('Contributeur net'))

c('Quelle part du budget européen la politique agricole commune représente-t-elle ?',
  'Environ 30,9 % des dépenses.',
  x='La politique de cohésion en représente environ 30,4 %, les nouvelles priorités 31,9 % et l’administration 6,7 % : plus de 60 % des crédits vont aux deux politiques historiques.',
  t='fait', b=B('30,9'))

c('Sur quels principes la PAC a-t-elle été construite en 1962 ?',
  'L’unicité du marché, la préférence communautaire et la solidarité financière.',
  x='Première politique commune européenne, elle a d’abord reposé sur des prix garantis, avant que la réforme de 1992 ne fasse basculer le soutien vers des aides directes.',
  t='def', b=B('I. La politique agricole commune'))

c('Que signifie la préférence communautaire ?',
  'Le fait de favoriser les productions agricoles européennes par rapport aux importations venues des pays tiers.',
  x='Elle passe notamment par des prélèvements à l’importation, et entre en tension avec les engagements commerciaux multilatéraux de l’Union.',
  t='def', b=B('preference communautaire'))

c('Quels sont les deux piliers de la PAC depuis 1999 ?',
  'Le soutien des revenus agricoles d’une part, le développement rural d’autre part.',
  x='Cette architecture accompagne le passage des prix garantis aux aides directes engagé par la réforme de 1992.',
  t='def', b=B('deux piliers'))

c('Quel fonds structurel est créé en 1975 et dans quel but ?',
  'Le FEDER, afin de réduire les écarts de développement entre les régions européennes.',
  x='Il est complété par les financements de la Banque européenne d’investissement, créée dès 1958 pour financer des projets répondant aux objectifs européens.',
  t='fait', b=B('FEDER', 345))

c('Quel seuil rend une région éligible à la politique de cohésion ?',
  'Un PIB par habitant inférieur à 75 % de la moyenne de l’Union.',
  x='Le critère explique pourquoi le poids des fonds structurels augmente mécaniquement à chaque élargissement vers des pays moins développés.',
  t='fait', b=B('75 %'))

c('Quel rattrapage la Pologne a-t-elle réalisé depuis son adhésion ?',
  'Son PIB par habitant est passé d’environ 52 % à près de 80 % de la moyenne européenne.',
  x='Entrée en 2004, elle dirige environ 80 % de ses exportations vers l’Union et reçoit l’équivalent d’environ 2 % de son PIB en aides européennes.',
  t='fait', b=B('zloty'))

c('Quelles fragilités subsistent dans le modèle polonais ?',
  'La fuite des cerveaux et des dépenses de recherche et développement limitées à environ 1,5 % du PIB.',
  x='Elles pèsent sur la poursuite de la montée en gamme, alors même qu’un dépassement du PIB par habitant français est envisagé à l’horizon 2034.',
  t='fait', b=B('fuite des cerveaux'))

c('Quel enseignement tirer du fait que la Pologne a rattrapé sans adopter l’euro ?',
  'La convergence ne s’explique pas par la monnaie unique mais par l’accès au marché intérieur et aux fonds structurels.',
  x='L’argument interdit d’attribuer tout rattrapage à l’euro, et nuance les promesses qu’Emerson attachait en 1990 à la monnaie commune.',
  t='dist', b=B('ne fait pas partie de la zone euro'))

c('À quoi sert le mécanisme d’ajustement carbone aux frontières ?',
  'À appliquer aux importations de certains produits un prix du carbone comparable à celui supporté par les producteurs européens.',
  x='Il vise à limiter la fuite de carbone et à préserver la compétitivité des industries soumises au marché européen des quotas d’émission.',
  t='def', b=B('ajustement carbone'))

c('Qu’appelle-t-on fuite de carbone ?',
  'Le déplacement d’activités émettrices vers des territoires où la contrainte climatique est plus faible.',
  x='Les émissions ne diminuent pas à l’échelle mondiale : elles sont transférées, et l’économie qui durcit sa réglementation perd des capacités productives sans gain climatique.',
  t='def', b=B('Fuite de carbone'))

c('Que désigne le découplage absolu ?',
  'Une situation où la production augmente tandis que les émissions de gaz à effet de serre reculent en valeur absolue.',
  x='Il se distingue du découplage relatif, dans lequel les émissions progressent encore, mais moins vite que la production.',
  t='dist', b=B('Découplage absolu'))

c('Que permettent les projets importants d’intérêt européen commun ?',
  'À plusieurs États de soutenir conjointement des projets industriels jugés stratégiques pour l’ensemble de l’Union.',
  x='Sept étaient autorisés en décembre 2023 — microélectronique, batteries, hydrogène, cloud — associant chacun de 5 à 15 États et de 17 à 56 entreprises.',
  t='def', b=B('PIIEC'))

c('Quel objectif de dépenses militaires est fixé à l’horizon 2035 ?',
  '3,5 % du PIB pour les dépenses principales, et 5 % en intégrant certaines dépenses plus larges de sécurité.',
  x='L’objectif historique de l’OTAN était de 2 % : le relèvement pèse lourdement sur des finances publiques déjà contraintes.',
  t='fait', b=B('3,5'))

c('Quel montant la facilité pour l’Ukraine représente-t-elle ?',
  '50 milliards d’euros, à côté de 300 milliards de dollars d’avoirs russes immobilisés.',
  x='À cela s’ajouterait le coût d’une adhésion, estimé à 600 milliards d’euros, qui bouleverserait la PAC et la politique de cohésion.',
  t='fait', b=B('50 milliards'))

# =============================================== concurrence
c('Quelles conditions définissent la concurrence pure et parfaite ?',
  'Atomicité, homogénéité du produit, transparence de l’information, libre entrée et sortie, parfaite mobilité des facteurs.',
  x='Le modèle sert de référence normative : la politique de la concurrence ne cherche pas à l’atteindre, mais à préserver la contestabilité des marchés.',
  t='def', b=B('Atomicité'))

c('Pourquoi dit-on qu’un monopole est price maker ?',
  'Parce qu’il fixe son prix au lieu de le subir, en arbitrant entre le volume vendu et la marge unitaire.',
  x='Il en résulte un prix supérieur au coût marginal et une perte de surplus collectif, que la politique de la concurrence cherche à éviter.',
  t='def', b=B('price maker'))

c('Quelle relation Philippe Aghion et ses coauteurs établissent-ils en 2005 ?',
  'Une courbe en U inversé entre intensité concurrentielle et innovation : celle-ci est maximale pour un degré intermédiaire.',
  x='Une concurrence trop faible prive de l’incitation à innover, une concurrence trop forte prive des profits qui financeraient la recherche.',
  t='aut', b=B('U inverse'))

c('Que soutient la théorie des marchés contestables de Baumol, Panzar et Willig ?',
  'La seule menace d’entrée de nouveaux concurrents peut discipliner une entreprise en place, même peu concurrencée.',
  x='Le résultat suppose une entrée et une sortie sans coût irrécupérable, condition rarement remplie dans les industries de réseau et les plateformes numériques.',
  t='aut', b=B('contestables'))

c('Qu’est-ce qu’une entente au sens de la politique de la concurrence ?',
  'Un accord entre concurrents visant à limiter la concurrence, par la fixation des prix, la répartition des marchés ou la limitation de la production.',
  x='George Stigler montre en 1964 qu’une telle coordination est d’autant plus stable que les entreprises peuvent surveiller mutuellement leurs comportements.',
  t='def', b=B('Entente :'))

c('Quel est le principe d’un programme de clémence ?',
  'Réduire ou supprimer la sanction de l’entreprise qui dénonce une entente et coopère avec l’autorité.',
  x='En introduisant une incitation individuelle à trahir, il déstabilise précisément ce que Stigler identifiait comme le ressort des ententes : la surveillance mutuelle.',
  t='def', b=B('clemence'))

c('Pourquoi une position dominante n’est-elle pas interdite en elle-même ?',
  'Parce que c’est son exploitation abusive qui l’est, au titre de l’article 102 du traité sur le fonctionnement de l’Union.',
  x='La confusion entre la position et l’abus est l’une des erreurs les plus fréquentes dans les copies portant sur la concurrence européenne.',
  t='dist', b=B('n’est pas interdite en elle-même'))

c('Quel article du traité encadre les aides d’État ?',
  'L’article 107 du traité sur le fonctionnement de l’Union européenne.',
  x='Longtemps comprises entre 0,6 et 1 % du PIB, ces aides atteignent près de 2,5 % en 2020-2021, puis 228 milliards d’euros, soit 1,5 % du PIB, en 2022.',
  t='fait', b=B('107'))

c('Qu’est-ce qu’un effet de réseau ?',
  'Le fait que l’utilité d’un bien ou d’un service augmente avec le nombre de ses utilisateurs.',
  x='Il favorise la concentration des marchés numériques et peut produire un effet superstar, où quelques acteurs captent l’essentiel de la valeur.',
  t='def', b=B('Effet de réseau'))

c('Que désigne une acquisition prédatrice ?',
  'Le rachat d’une jeune entreprise innovante non pour développer son activité mais pour supprimer un concurrent potentiel.',
  x='Ces opérations échappent souvent au contrôle des concentrations, fondé sur des seuils de chiffre d’affaires que la cible n’atteint pas encore.',
  t='def', b=B('killer acquisition'))

c('Quelle est la logique du Digital Markets Act ?',
  'Imposer des obligations ex ante aux très grandes plateformes qualifiées de contrôleurs d’accès, au lieu de sanctionner après coup.',
  x='Adopté en 2022 et applicable à partir de 2024, il répond au constat que l’amende arrive trop tard pour rétablir la contestabilité d’un marché verrouillé.',
  t='def', b=B('DMA'))

c('Qu’appelle-t-on un contrôleur d’accès dans le vocabulaire du DMA ?',
  'Une très grande plateforme numérique devenue un point de passage obligé entre les entreprises et leurs clients.',
  x='Sa position lui permet de fixer les conditions d’accès au marché, ce que le règlement européen cherche précisément à encadrer.',
  t='def', b=B('gatekeeper'))

c('Quelle décision de la Commission a relancé en 2019 le débat sur les champions ?',
  'Le refus par la Commission de la fusion entre les activités ferroviaires d’Alstom et de Siemens.',
  x='Les gouvernements concernés invoquaient la concurrence du chinois CRRC ; la Commission a retenu le marché européen comme marché pertinent.',
  t='fait', b=B('Alstom'))

c('Que soutient Thomas Philippon dans The Great Reversal ?',
  'Les marchés américains se sont concentrés tandis que les marchés européens se sont ouverts : l’Europe est devenue la plus concurrentielle des deux.',
  x='Il y voit un avantage, obtenu grâce au marché unique et à une autorité indépendante des pressions politiques nationales.',
  t='aut', b=B('The Great Reversal'))

c('Qu’illustre le « syndrome du PSG » selon Thomas Philippon ?',
  'Dominer son marché domestique ne garantit pas la compétitivité internationale, car la domination réduit la pression à l’efficacité.',
  x='L’argument s’oppose directement à la demande de champions européens constitués par assouplissement du contrôle des concentrations.',
  t='aut', b=B('syndrome du PSG'))

c('Que montrent Nelson et Winter en 1982 à propos des positions dominantes ?',
  'Elles ne sont pas durables : Kodak et Nokia ont été évincés par des innovations qu’ils n’avaient pas anticipées.',
  x='Le résultat affaiblit l’idée qu’il faudrait protéger un champion : la rente ne garantit ni l’investissement ni la survie.',
  t='aut', b=B('Nelson et Sidney Winter'))

c('Quel trilemme Ruchir Agarwal énonce-t-il ?',
  'Une stratégie de croissance ne peut poursuivre simultanément la stabilité financière et budgétaire, la croissance et la promotion de champions nationaux.',
  x='Le trilemme éclaire les contradictions stratégiques européennes, l’Union cherchant les trois objectifs à la fois en y ajoutant la souveraineté.',
  t='aut', b=B('Agarwal identifie trois objectifs'))

# =============================================== Europe sociale
c('Quelle formule B. Magliulo emploie-t-il en 1991 au sujet de l’Europe sociale ?',
  'Il en fait la « jambe boiteuse » de la construction européenne.',
  x='Le marché unique et la monnaie relèvent de règles communes ; les systèmes fiscaux et sociaux restent nationaux et ne font l’objet que d’une coordination souple.',
  t='aut', b=B('jambe boiteuse'))

c('Quels textes jalonnent les engagements sociaux européens ?',
  'La Charte communautaire des droits sociaux fondamentaux de 1989, la stratégie de Lisbonne, la stratégie Europe 2020 et le socle européen des droits sociaux pour 2021-2030.',
  x='Tous fixent des objectifs sans contrainte juridique directe, ce qui explique leur faible portée contraignante.',
  t='fait', b=B('Charte'))

c('Sur quels critères Esping-Andersen classe-t-il les États-providence ?',
  'Le degré de démarchandisation, les effets sur la stratification sociale et la générosité des prestations.',
  x='Il en déduit en 1990 trois régimes — libéral, conservateur-corporatiste, social-démocrate — auxquels il ajoute en 1999 un régime familialiste méditerranéen.',
  t='aut', b=B('Esping-Andersen'))

c('Que mesure la démarchandisation ?',
  'La capacité d’un individu à maintenir son niveau de vie indépendamment de sa participation au marché du travail.',
  x='Deux pays également généreux peuvent démarchandiser très différemment, selon qu’ils conditionnent ou non l’aide à l’emploi antérieur.',
  t='def', b=B('Démarchandisation'))

c('Que recouvre l’opposition entre insiders et outsiders ?',
  'Les premiers occupent un emploi stable protégé par les règles de licenciement, les seconds en sont écartés : chômeurs, précaires, jeunes entrants.',
  x='La segmentation du marché du travail peut faire porter l’ajustement conjoncturel sur les seconds, sans modifier la situation des premiers.',
  t='dist', b=B('Insiders'))

c('Que désigne l’indicateur NEET ?',
  'Les jeunes qui ne sont ni en emploi, ni en études, ni en formation.',
  x='Il mesure une forme de décrochage qui échappe au seul taux de chômage, puisqu’un jeune sans emploi mais sans recherche active n’y figure pas.',
  t='def', b=B('NEET'))

c('Qu’est-ce que la pauvreté laborieuse ?',
  'La situation d’un individu qui occupe un emploi tout en vivant sous le seuil de pauvreté.',
  x='Elle montre que l’accès à l’emploi ne garantit pas la sortie de la pauvreté, notamment en cas de temps partiel subi ou de charges familiales.',
  t='def', b=B('Pauvreté laborieuse'))

c('À quoi renvoie le dumping social au sein de l’Union ?',
  'À la recherche d’un avantage compétitif par l’abaissement du coût du travail ou du niveau de protection sociale.',
  x='Il nourrit la crainte d’une concurrence par le bas entre modèles sociaux, accentuée par les élargissements successifs.',
  t='def', b=B('Dumping social'))

c('Que montrent Cartapanis, Koulinsky et Richez-Battesti en 2006 ?',
  'Les pays d’Europe centrale et orientale ne convergent pas tous vers le modèle continental : les pays baltes se rapprochent du modèle libéral.',
  x='Leur travail établit que l’élargissement a accru l’hétérogénéité des modèles sociaux, et non seulement les écarts de niveau de vie.',
  t='aut', b=B('Cartapanis'))

c('Quelle triple crise de l’État-providence Pierre Rosanvallon décrit-il en 1981 ?',
  'Une crise de financement, une crise d’efficacité et une crise de légitimité.',
  x='Des systèmes nationaux eux-mêmes contestés rendent les opinions publiques peu disposées à accepter des transferts supplémentaires à l’échelle européenne.',
  t='aut', b=B('Rosanvallon'))

c('Quelle directive européenne de 2022 marque une avancée sociale contraignante ?',
  'La directive sur les salaires minimaux adéquats.',
  x='Elle encadre sans uniformiser, et constitue l’une des rares interventions sociales européennes dépassant la simple coordination par objectifs.',
  t='fait', b=B('salaires minimaux'))

c('Quels freins Gilles Le Garrec identifie-t-il à l’Europe sociale ?',
  'L’hétérogénéité des modèles nationaux, la concurrence fiscale et sociale entre États, et la faiblesse du sentiment d’appartenance européen.',
  x='Il souligne cependant que ces obstacles, bien que persistants, ont perdu en intensité au cours du temps.',
  t='aut', b=B('Le Garrec identifie'))

c('Que recouvre la portabilité des droits sociaux ?',
  'La possibilité de conserver ou de faire reconnaître ses droits lorsqu’on change de pays.',
  x='Son insuffisance freine la mobilité effective des travailleurs européens, donc la capacité de la zone euro à absorber les chocs asymétriques.',
  t='def', b=B('Portabilité des droits sociaux'))

c('Pourquoi l’Europe sociale n’est-elle pas seulement un enjeu de justice ?',
  'Parce que la mobilité du travail, qu’elle conditionne, est le mécanisme par lequel une zone monétaire absorbe un choc asymétrique.',
  x='C’est le lien que la théorie de Mundell établit : faute de pouvoir dévaluer, un pays frappé par un choc doit compter sur le départ de ses travailleurs.',
  t='mec', b=B('L’intégration européenne présente une asymétrie'))
