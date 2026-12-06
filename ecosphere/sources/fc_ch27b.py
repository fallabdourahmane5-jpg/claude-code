# -*- coding: utf-8 -*-
"""Deuxième année — chapitre 7 (ch. 27), deuxième partie.

Bretton Woods : conférence de 1944, plans Keynes et White, changes fixes
mais ajustables, FMI, dollar « roi soleil », privilège exorbitant, dilemme
de Triffin, effondrement de 1971 et DTS.
"""
from fc_base import lot, c

L = lot(27)

# ------------------------------------------------- conférence de 1944

c('Quel est l’objectif fondamental que les Alliés fixent au nouveau SMI en 1944 ?',
  'Empêcher que les États cherchent à résoudre leurs difficultés économiques au détriment de leurs partenaires.',
  x='Les six désordres visés sont l’effondrement de l’étalon de change-or, les dévaluations compétitives, le protectionnisme, les crises bancaires, les contrôles de change et la fragmentation en zones monétaires.',
  t='mec', b=1595)

c('Quels deux objectifs le système de 1944 doit-il concilier ?',
  'L’équilibre extérieur — stabilité des changes, paiements internationaux, absence de dévaluations compétitives — et l’équilibre intérieur — croissance, reconstruction, plein emploi.',
  x='L’étalon-or privilégiait la seule stabilité des parités, au prix de politiques déflationnistes coûteuses.',
  t='mec', b=1599)

c('Quelle est la problématique centrale à laquelle Bretton Woods répond ?',
  'Comment garantir des taux de change stables sans contraindre systématiquement les pays déficitaires à des politiques déflationnistes ?',
  x='La réponse comporte deux éléments : des parités fixes mais ajustables, et une institution capable de fournir une assistance financière temporaire.',
  t='mec', b=1615)

c('Lesquelles des institutions de l’après-guerre sont issues des accords de Bretton Woods ?',
  'Le FMI et la BIRD, créés en 1944 ; le GATT, conclu en 1947, n’en résulte pas.',
  x='L’ONU, créée en 1945, appartient au même projet de coopération internationale mais relève du domaine politique.',
  t='dist', b=1626)

c('Quand et où se tient la conférence de Bretton Woods, et combien de pays y participent ?',
  'Aux États-Unis, du 1er au 22 juillet 1944, avec les délégations de 44 pays alliés.',
  x='Les négociations préalables ont commencé dès 1942 : les grandes orientations sont déjà largement définies à l’ouverture.',
  t='fait', b=1641)

c('Qui représente respectivement le Royaume-Uni et les États-Unis dans les négociations monétaires ouvertes en 1942 ?',
  'John Maynard Keynes pour Londres, Harry Dexter White, haut fonctionnaire du Trésor, pour Washington.',
  x='Les deux pays cherchent à définir les règles de l’ordre monétaire d’après-guerre, mais leurs projets sont profondément différents.',
  t='aut', b=1637)

c('Quels atouts donnent aux États-Unis l’avantage décisif dans la négociation de 1944 ?',
  'La première puissance économique et industrielle, des marchés financiers importants, une monnaie appelée à s’internationaliser et des réserves métalliques considérables.',
  x='Ils détiennent alors environ les deux tiers du stock mondial d’or monétaire, tandis que le Royaume-Uni sort appauvri de la guerre.',
  t='fait', b=1656)

# --------------------------------------------------- Keynes contre White

c('Pourquoi Keynes refuse-t-il qu’une monnaie nationale domine le système ?',
  'Parce que son usage international crée des asymétries : l’émetteur en tire des avantages particuliers et les autres pays dépendent de ses décisions monétaires.',
  x='Il propose donc une unité émise par une institution supranationale plutôt que par un État.',
  t='aut', b=1669)

c('Qu’est-ce que le bancor ?',
  'Une unité monétaire internationale destinée au règlement et à la compensation des transactions entre pays, créée ex nihilo par une institution internationale.',
  x='Son émission affranchirait le système de la production mondiale de métal, des réserves d’un pays et de la politique monétaire d’une puissance nationale.',
  t='def', b=1675)

c('Quelles missions Keynes confie-t-il à l’International Clearing Union ?',
  'Émettre le bancor, organiser les règlements entre pays, enregistrer les positions créditrices et débitrices, et fournir des liquidités aux pays en difficulté.',
  x='Elle fonctionnerait comme une sorte de banque centrale supranationale, proche d’un prêteur international en dernier ressort.',
  t='mec', b=1692)

c('Le projet de Keynes supprimerait-il les monnaies nationales ?',
  'Non : elles continueraient d’exister et leurs parités seraient définies par rapport à l’unité supranationale.',
  x='Dire que le marché des changes serait « aboli » est une simplification : il s’agissait de remplacer les devises nationales dans les règlements officiels internationaux.',
  t='dist', b=1706)

c('Pourquoi Keynes veut-il que les pays excédentaires contribuent à l’ajustement ?',
  'Parce qu’un excédent extérieur correspond à une demande nette venue de l’étranger, et que tous les pays ne peuvent pas en dégager simultanément.',
  x='Dans son projet, des positions créditrices excessives pourraient entraîner des pénalités ou des obligations d’ajustement.',
  t='mec', b=1729)

c('Quels trois principes résument le projet monétaire de Keynes ?',
  'Une monnaie supranationale, une institution internationale de compensation et de financement, et une répartition plus symétrique des efforts d’ajustement.',
  x='Sa préoccupation de fond est la stabilité macroéconomique internationale : contraindre tous les déficitaires à réduire leurs dépenses contracterait l’activité mondiale.',
  t='mec', b=1744)

c('Sur quels quatre éléments repose le plan de Harry Dexter White ?',
  'L’or, le dollar, des taux de change fixes mais ajustables, et une institution internationale chargée de surveiller les parités.',
  x='Conserver un rôle important au métal valorise l’actif dont les États-Unis détiennent l’essentiel des stocks.',
  t='mec', b=1754)

c('En quoi le plan White reprend-il la logique de l’étalon de change-or ?',
  'Les banques centrales peuvent détenir du métal et des devises de réserve, mais le dollar y occupe désormais la place centrale.',
  x='Le système repose ainsi sur une monnaie nationale devenue internationale, et non sur une unité supranationale.',
  t='dist', b=1762)

c('Comment l’effort d’ajustement se répartit-il dans le plan White ?',
  'Le pays déficitaire doit défendre sa monnaie, peut obtenir un financement temporaire, modifier ses politiques ou dévaluer ; l’excédentaire accumule des réserves sans contrainte équivalente.',
  x='Cette asymétrie constitue la différence majeure avec le projet britannique.',
  t='dist', b=1770)

c('Pourquoi le plan White l’emporte-t-il sur celui de Keynes ?',
  'Parce que les États-Unis disposent d’une puissance économique, financière et monétaire supérieure à celle du Royaume-Uni.',
  x='L’architecture d’un SMI ne relève donc pas seulement de considérations techniques : elle reflète les rapports de puissance entre États.',
  t='mec', b=1784)

# ------------------------------------------- changes fixes mais ajustables

c('Comment s’organise la hiérarchie monétaire de Bretton Woods ?',
  'Le dollar est défini par rapport à l’or, à 35 dollars l’once, et les autres monnaies sont définies par rapport au dollar, dont se déduisent les taux croisés.',
  x='Sous l’étalon-or classique, chaque monnaie était au contraire définie directement par un poids de métal.',
  t='mec', b=1794)

c('Quel engagement américain fonde la confiance dans le système de Bretton Woods ?',
  'La promesse de convertir en métal, au prix officiel, les dollars détenus par les autorités monétaires étrangères.',
  x='La lettre de Snyder, du secrétaire au Trésor, réaffirme cet engagement en 1947 : « le dollar est aussi bon que l’or ».',
  t='mec', b=1811)

c('Quelle limite fondamentale pèse d’emblée sur la crédibilité du dollar convertible ?',
  'Elle dépend de la capacité américaine à honorer la conversion : si les avoirs extérieurs croissent beaucoup plus vite que les réserves métalliques, la confiance se fragilise.',
  x='Cette contradiction sera au cœur de la crise ultérieure du système.',
  t='mec', b=1823)

c('Quelles sont les marges de fluctuation autorisées sous Bretton Woods ?',
  'Plus ou moins 1 % autour de la parité officielle déclarée.',
  x='Pour une parité de 1 dollar = 5 unités, la bande va de 4,95 à 5,05 : elle absorbe les variations quotidiennes de l’offre et de la demande de devises.',
  t='fait', b=1831)

c('Que fait une banque centrale dont la monnaie atteint la limite basse de sa bande de fluctuation ?',
  'Elle vend des dollars prélevés sur ses réserves et achète sa propre monnaie, dont la demande augmente.',
  x='Ses réserves de change diminuent d’autant ; dans le cas inverse, elle vend sa monnaie et achète des devises.',
  t='mec', b=1853)

c('Pourquoi la défense d’une parité contraint-elle la politique monétaire intérieure ?',
  'Parce que les interventions de change modifient la liquidité intérieure et peuvent peser sur le crédit et l’activité.',
  x='La stérilisation permet d’en neutraliser partiellement l’effet, mais aucune parité ne se défend indéfiniment avec des réserves qui s’épuisent.',
  t='mec', b=1878)

c('Quelle est la différence entre dépréciation, dévaluation et réévaluation ?',
  'La première est une baisse de valeur sur le marché en change flexible ; les deux autres sont des décisions officielles, à la baisse ou à la hausse, en change fixe.',
  x='Parler de « dévaluation de l’euro » est donc un contresens, puisque l’euro flotte.',
  t='dist', b=1888)

c('À quelle condition une modification de parité est-elle admise sous Bretton Woods ?',
  'Elle doit répondre à un déséquilibre économique fondamental, et non à une stratégie d’appauvrissement du voisin.',
  x='La surveillance du FMI vise précisément à éviter le retour des guerres monétaires des années 1930.',
  t='mec', b=1895)

c('Toute dévaluation exigeait-elle la même autorisation préalable du FMI ?',
  'Non : les règles initiales prévoyaient une consultation et des modalités différentes selon l’ampleur cumulée des changements de parité.',
  x='Les modifications importantes, notamment au-delà de 10 %, étaient soumises à l’intervention du Fonds.',
  t='dist', b=1897)

# --------------------------------------------------------------- le FMI

c('Sur quoi reposait la régulation monétaire internationale avant le FMI ?',
  'Sur les engagements de convertibilité des banques centrales, les mouvements de métal, les politiques monétaires nationales et la confiance dans la livre sterling.',
  x='Aucune institution ne surveillait collectivement les politiques de change : Bretton Woods introduit cette nouveauté.',
  t='dist', b=1914)

c('Quels objectifs les statuts du FMI lui assignent-ils ?',
  'Promouvoir la coopération monétaire, favoriser la stabilité des changes, maintenir des régimes ordonnés, éviter les dépréciations concurrentielles, faciliter le commerce et aider face aux déséquilibres temporaires.',
  x='Il s’agit d’empêcher que les difficultés monétaires nationales se transforment en crises internationales.',
  t='mec', b=1922)

c('Le FMI supprime-t-il les déséquilibres extérieurs des pays qu’il finance ?',
  'Non : il met des ressources à leur disposition et leur donne ainsi du temps pour procéder à l’ajustement nécessaire.',
  x='Le présenter comme un mécanisme de résorption automatique des déficits est l’erreur la plus courante.',
  t='dist', b=1946)

c('Comment distinguer un déséquilibre extérieur temporaire d’un déséquilibre structurel ?',
  'Le premier résulte d’un choc transitoire et peut se traverser par un financement, parité maintenue ; le second est durablement incompatible avec la parité existante.',
  x='Dans le second cas, une modification de parité ou un changement de politique économique devient nécessaire.',
  t='dist', b=1953)

c('Qu’est-ce qu’une quote-part au FMI ?',
  'La participation attribuée à chaque État membre, qui détermine sa contribution financière, son poids institutionnel et son accès aux ressources du Fonds.',
  x='Le mécanisme est comparable à une participation au capital d’une société : plus elle est élevée, plus le poids du pays est important.',
  t='def', b=1959)

c('Quelles quatre fonctions les quotes-parts remplissent-elles ?',
  'Financer le Fonds, déterminer les droits de vote, servir de référence à l’accès aux financements et répartir les allocations générales de DTS.',
  x='Financements accordés, allocations de DTS et droits de vote sont liés aux quotes-parts sans être identiques.',
  t='mec', b=1969)

c('Pourquoi les États-Unis disposent-ils d’un pouvoir de blocage au FMI ?',
  'Parce que certaines décisions majeures exigent une majorité qualifiée de 85 % des voix et qu’ils détiennent plus de 15 % des droits de vote.',
  x='Quote-part et droits de vote ne coïncident pas exactement : les droits de vote comprennent aussi des voix de base.',
  t='mec', b=1993)

c('Quelles mesures la conditionnalité du FMI peut-elle comporter ?',
  'Des ajustements budgétaires, des réformes économiques, des mesures monétaires et des actions destinées à réduire les déséquilibres extérieurs.',
  x='Elle varie selon les périodes, les instruments et les situations nationales.',
  t='fait', b=2008)

c('Pourquoi la conditionnalité ravive-t-elle une contradiction déjà présente sous l’étalon-or ?',
  'Parce qu’une politique restrictive réduit le déficit extérieur en comprimant la demande intérieure, donc au prix d’une dégradation temporaire de la situation interne.',
  x='Le FMI facilite les ajustements mais ne fait pas disparaître les conflits entre stabilité monétaire, croissance et emploi.',
  t='mec', b=2026)

# ------------------------------------------- dollar roi soleil et privilège

c('Comment Henri Bourguinat décrit-il la place du dollar de 1944 ?',
  'Comme « le soleil autour duquel s’organisent les autres monnaies satellites », dans Les vertiges de la finance internationale (1987).',
  x='L’image illustre la hiérarchie monétaire instaurée par les accords, où une seule monnaie sert de référence commune.',
  t='aut', b=2167)

c('Quelles trois fonctions monétaires le dollar remplit-il sous Bretton Woods ?',
  'Unité de compte, puisque les autres monnaies se définissent par rapport à lui ; moyen de paiement des transactions et interventions ; réserve de valeur des banques centrales.',
  x='Cette dernière fonction repose sur l’engagement officiel de convertibilité en métal.',
  t='mec', b=2036)

c('En quoi la situation des États-Unis diffère-t-elle de celle des autres membres de Bretton Woods ?',
  'Les autres pays doivent se procurer des devises, surveiller leurs réserves et peuvent subir une crise de balance des paiements ; l’émetteur règle ses paiements dans sa propre monnaie.',
  x='La coopération organisée en 1944 s’articule donc autour d’une monnaie nationale dont l’émetteur occupe une position privilégiée.',
  t='dist', b=2056)

c('Qu’appelle-t-on le dollar gap ?',
  'La situation dans laquelle les économies étrangères ne disposent pas d’assez de dollars pour financer leurs besoins de paiements internationaux.',
  x='Les pays européens dévastés doivent importer équipements, matières premières, biens alimentaires et machines, mais manquent du moyen de paiement correspondant.',
  t='def', b=2080)

c('Quel paradoxe le dollar gap révèle-t-il dans l’immédiat après-guerre ?',
  'Les États-Unis possèdent la monnaie internationale, mais les autres pays n’en disposent pas suffisamment : le système manque de liquidités.',
  x='Leurs larges excédents extérieurs limitent précisément la diffusion nette de leur monnaie.',
  t='mec', b=2096)

c('Que montre le dollar gap sur les conditions d’une monnaie internationale ?',
  'Qu’elle doit non seulement être crédible, mais également disponible en quantité suffisante hors de son pays d’émission.',
  x='C’est la troisième fonction du SMI : assurer une alimentation suffisante en liquidités internationales.',
  t='mec', b=2110)

c('Par quels canaux les États-Unis alimentent-ils le monde en dollars après 1945 ?',
  'Par leurs importations, leurs investissements à l’étranger, leurs prêts et transferts financiers, et leurs programmes d’aide extérieure.',
  x='Le canal courant joue un rôle limité tant qu’ils sont excédentaires : les sorties de capitaux portent donc l’essentiel de la diffusion.',
  t='mec', b=2114)

c('Comment le problème de liquidité du dollar devient-il un problème de confiance ?',
  'Plus les avoirs extérieurs augmentent, plus les engagements potentiels de conversion en métal s’accroissent relativement aux réserves américaines.',
  x='Ce raisonnement annonce exactement le dilemme de Triffin.',
  t='mec', b=2131)

c('Que désigne l’internationalisation d’une monnaie ?',
  'Le processus par lequel elle est utilisée et détenue par des non-résidents pour régler des transactions, constituer des réserves et libeller des actifs.',
  x='Après 1945, les États-Unis l’organisent volontairement pour répondre à la pénurie de dollars.',
  t='def', b=2186)

c('Quelle part du PIB des bénéficiaires le plan Marshall représente-t-il, et sous quelle forme ?',
  'Environ 10 % du PIB des pays européens aidés, répartis en 85 % de dons et 15 % de prêts.',
  x='Le programme poursuit un triple objectif : limiter l’influence du communisme, reconstruire une puissance industrielle alliée et restaurer les débouchés des entreprises américaines.',
  t='fait', b=2204)

c('Quelle formule Jacques Rueff emploie-t-il en 1963 pour dénoncer le financement du déficit américain ?',
  '« Le merveilleux secret du déficit sans pleurs », dans L’âge de l’inflation.',
  x='L’émetteur de la monnaie internationale finance en effet son déséquilibre extérieur sans contrainte immédiate.',
  t='aut', b=2224)

c('Quelles sont les quatre dimensions du privilège exorbitant américain ?',
  'L’absence de risque de change sur les transactions en dollars, le financement des déficits en monnaie nationale, un coût d’endettement réduit, et des effets de valorisation favorables.',
  x='Le privilège concerne donc surtout le financement de l’économie américaine et la structure de son patrimoine extérieur, non les seuls échanges commerciaux.',
  t='mec', b=2247)

c('Par quel mécanisme la demande mondiale d’actifs américains abaisse-t-elle les taux d’intérêt ?',
  'L’attractivité de ces titres accroît l’offre de capitaux disponibles sur le marché des fonds prêtables, ce qui pèse sur le prix du financement.',
  x='Le cours relie ce mécanisme à la stagnation séculaire, en notant que les besoins d’investissement liés à l’IA pourraient modifier l’équilibre.',
  t='mec', b=2232)

c('Comment la structure du bilan extérieur américain engendre-t-elle des effets de valorisation favorables ?',
  'Les avoirs sont surtout des IDE et des actions, plus rémunérateurs, quand les engagements sont surtout des titres de dette, moins rémunérateurs.',
  x='Selon Gourinchas et Rey, le pays peut ainsi enregistrer un déficit courant sans dégradation équivalente de sa position extérieure nette.',
  t='mec', b=2243)

# ------------------------------------------------ Triffin et effondrement

c('Quelles trois dates faut-il distinguer dans l’histoire de Bretton Woods ?',
  '1944, signature des accords ; 1958, retour à la convertibilité externe des principales monnaies européennes, qui rend le système effectif ; 1971, suspension de la convertibilité-or.',
  x='Sa période de fonctionnement réellement effectif est donc beaucoup plus courte que sa durée nominale.',
  t='fait', b=2257)

c('Quelle contradiction Robert Triffin met-il en évidence en 1960 ?',
  'Pour jouer son rôle international, le dollar doit être abondant ; pour rester crédible, son émission doit être limitée afin de garantir sa conversion en métal.',
  x='Gold and the Dollar Crisis paraît onze ans avant la suspension d’août 1971 : le diagnostic précède largement la crise.',
  t='aut', b=2267)

c('Comment la part américaine dans les réserves mondiales d’or évolue-t-elle entre 1946 et 1971 ?',
  'Elle passe de 66 % en 1946 à 38 % en 1961, puis 24 % en 1971, selon les chiffres de Jean-Marc Daniel repris dans le cours.',
  x='Dans le même temps, les engagements américains envers l’étranger augmentent fortement : c’est l’effet de ciseaux qui rend la promesse intenable.',
  t='fait', b=2277)

c('Que sont les eurodollars, et pourquoi leur marché se développe-t-il ?',
  'Des dépôts en dollars détenus dans des banques situées hors des États-Unis, notamment à Londres.',
  x='Les non-résidents en détiennent de plus en plus, certains acteurs soviétiques les placent hors de portée d’un gel, et les banques étrangères échappent au contrôle monétaire américain direct.',
  t='def', b=2283)

c('Qu’est-ce que le pool de l’or créé en 1961 ?',
  'Une coordination des interventions des États-Unis et de plusieurs banques centrales occidentales pour défendre la parité officielle du métal.',
  x='Ces interventions épuisent progressivement les réserves des participants, et le dispositif est abandonné en 1968.',
  t='def', b=2295)

c('Que change l’instauration du double marché de l’or en 1968 ?',
  'Les banques centrales continuent d’échanger à 35 dollars l’once, tandis que le prix privé varie librement : le système glisse de fait vers un étalon-dollar.',
  x='La référence métallique devient dès lors de moins en moins crédible.',
  t='mec', b=2304)

c('Quel coût la défense de la parité impose-t-elle à un pays satellite déficitaire, puis excédentaire ?',
  'Le déficitaire épuise ses réserves de change et risque une crise de change ; l’excédentaire doit créer de la monnaie et importe des tensions inflationnistes.',
  x='La livre sterling est dévaluée d’environ 14,3 % en 1967 ; la Bundesbank, elle, achète des dollars et émet des deutschemarks.',
  t='dist', b=2325)

c('Quelle situation économique américaine conduit à la rupture de 1971 ?',
  'Une dégradation de la balance commerciale, une inflation supérieure à celle de partenaires comme la RFA, et des sorties de capitaux accentuées par les dépenses extérieures.',
  x='Retrouver la compétitivité tout en gardant la parité supposerait une politique restrictive, que Nixon refuse au profit d’une relance.',
  t='mec', b=2334)

c('Qu’appellent les partenaires des États-Unis la « douce négligence » ?',
  'Le choix américain d’une politique expansionniste soutenant l’activité intérieure, sans considération pour la parité du dollar.',
  x='John Connally en donne la formule en 1971 : « Notre monnaie, votre problème. »',
  t='def', b=2341)

c('Quel pays rompt le premier avec les changes fixes en 1971, et comment ?',
  'La RFA, en laissant flotter le deutschemark dès le mois de mai, trois mois avant la décision américaine.',
  x='Le système se défait donc d’abord par ses marges, avant que son centre n’en tire les conséquences le 15 août.',
  t='fait', b=2344)

c('Que prévoient les accords du Smithsonian Institute de décembre 1971 ?',
  'Un réajustement des parités, dont une dévaluation du dollar, et l’élargissement des marges de fluctuation de ± 1 % à ± 2,25 %.',
  x='Les tensions persistent malgré tout, et le flottement se généralise en 1973 après une nouvelle dévaluation.',
  t='fait', b=2352)

c('Que reconnaissent les accords de la Jamaïque de 1976 ?',
  'La liberté de choix des régimes de change et la démonétisation de l’or dans le cadre du FMI.',
  x='Ils entérinent juridiquement une situation déjà acquise depuis la généralisation du flottement en 1973.',
  t='fait', b=2356)

c('Pourquoi les intérêts américains et ceux du reste du monde divergent-ils à la fin des années 1960 ?',
  'Washington privilégie désormais la croissance et l’emploi internes plutôt que la stabilité externe de sa monnaie, dont les partenaires supportent les conséquences.',
  x='Dans l’immédiat après-guerre, la diffusion des dollars servait au contraire à la fois la reconstruction européenne et les débouchés américains.',
  t='mec', b=2375)

c('Que montre le choc Volcker à partir de 1979 sur l’asymétrie monétaire ?',
  'Que les décisions monétaires américaines produisent des effets majeurs sur le reste du monde, jusqu’à la crise de la dette latino-américaine du début des années 1980.',
  x='L’asymétrie survit donc à la fin du système de changes fixes qui l’avait instituée.',
  t='mec', b=2380)

# ------------------------------------------------------------------ DTS

c('Pourquoi le FMI crée-t-il les droits de tirage spéciaux en 1969 ?',
  'Pour compléter les réserves internationales et limiter la dépendance au dollar, au moment où les difficultés du système deviennent manifestes.',
  x='L’innovation rappelle le projet de bancor, qui envisageait une unité monétaire indépendante des monnaies nationales.',
  t='fait', b=2392)

c('Sur quels quatre principes le fonctionnement des DTS repose-t-il ?',
  'Une allocation globale décidée par le Fonds et créée ex nihilo, une répartition proportionnelle aux quotes-parts, une conversion contre devises auprès d’autres membres, et une rémunération des avoirs.',
  x='Un pays sous pression peut ainsi convertir ses droits en devises pour intervenir sur le marché des changes.',
  t='mec', b=2396)

c('Comment la valeur du DTS est-elle définie au fil du temps ?',
  'D’abord liée à l’or et équivalente à un dollar en 1969, puis fondée sur un panier de monnaies à partir de 1974, réduit à cinq devises en 1981.',
  x='L’euro remplace franc et deutschemark en 1999, et le renminbi entre dans le panier en 2016 : il compte aujourd’hui cinq devises.',
  t='fait', b=2408)

c('Comment se répartit l’allocation exceptionnelle de DTS d’août 2021 ?',
  '67 % aux 32 pays émetteurs de monnaies de réserve, 13 % aux 22 pays déjà bien pourvus, et 20 % seulement aux 136 pays qui en avaient le plus besoin.',
  x='L’allocation étant proportionnelle aux quotes-parts, elle ne suit pas les besoins effectifs de liquidité internationale.',
  t='fait', b=2424)

c('Qu’est-ce que le recyclage des DTS ?',
  'Le mécanisme par lequel les pays disposant de réserves suffisantes réorientent volontairement une partie de leurs droits vers ceux qui en ont davantage besoin.',
  x='Le G20 s’était fixé un objectif de 100 milliards de dollars, atteint ; la France s’est engagée sur 40 % de ses droits reçus, environ 10,6 milliards.',
  t='def', b=2432)

c('Comment Robert Triffin juge-t-il les accords de la Jamaïque ?',
  'Il les qualifie de « comédie bouffonne », tant leurs engagements lui paraissent imprécis.',
  x='Aucune date ni marge de fluctuation n’est fixée, et un retour aux parités stables exigerait 85 % des droits de vote du Fonds.',
  t='aut', b=2456)

c('Que montre le triangle d’incompatibilité de Mundell sur les choix monétaires contemporains ?',
  'Un pays ne peut réunir à la fois change fixe, libre circulation des capitaux et politique monétaire autonome : il doit renoncer à l’un des trois.',
  x='Les grandes économies conservant la mobilité des capitaux et l’autonomie monétaire, elles abandonnent la fixité du change.',
  t='mec', b=2460)

c('Quels régimes coexistent dans le système hybride issu des accords de la Jamaïque ?',
  'Des changes flottants entre grandes monnaies, des unions monétaires régionales comme la zone euro, et des régimes fixes ou administrés choisis par des pays émergents.',
  x='Ces accords n’instaurent donc pas un ordre comparable à Bretton Woods : ils institutionnalisent la diversité des régimes de change.',
  t='fait', b=2474)
