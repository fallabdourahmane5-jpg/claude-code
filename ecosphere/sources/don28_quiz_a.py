# -*- coding: utf-8 -*-
"""Banque de quiz du chapitre 8 de deuxième année (ch. 28) — première moitié.

Sous-parties c28-01 à c28-06 : circuits de financement et soldes sectoriels,
modes de financement des entreprises, actions et obligations, typologie de
Hicks, financement de l'innovation et de la transition, compartiments du
marché mondial des capitaux.
"""
from q_base import lot, trouver

L = lot(28)
T = lambda m, sp=None, d=0: trouver(28, m, depuis=d, sp=sp)

# ============================================================ c28-01

L.qcm('c28-01', 'connaitre', T('Deux circuits principaux', 'c28-01'),
 "Qu’est-ce qui distingue la finance directe de la finance indirecte ?",
 ["La finance directe passe par une banque, la finance indirecte par le marché",
  "En finance directe l’agent lève des fonds en émettant des titres sur un "
  "marché, en finance indirecte une institution financière s’interpose entre "
  "les agents",
  "La finance directe concerne les entreprises, la finance indirecte les "
  "ménages",
  "La finance directe est de court terme, la finance indirecte de long terme"],
 1,
 "Le système financier est l’ensemble des institutions, marchés et règles qui "
 "organisent le financement des agents. Il comporte deux circuits : la finance "
 "directe, où l’entreprise émet des actions ou des obligations sur un marché, et "
 "la finance indirecte ou intermédiée, où une banque accorde un crédit et porte "
 "la créance sur l’emprunteur. La distinction porte donc sur la présence ou "
 "l’absence d’un intermédiaire qui s’interpose, non sur la durée ni sur la "
 "nature de l’agent financé.",
 ["Les deux circuits sont inversés dans cette proposition.",
  "Les deux circuits sont ouverts aux deux catégories d’agents.",
  "La maturité est une caractéristique indépendante du circuit emprunté."])

L.qcm('c28-01', 'connaitre', T('Integration poussee des marches nationaux', 'c28-01'),
 "Comment le cours définit-il la globalisation financière ?",
 ["L’ensemble des systèmes financiers nationaux et des règles qui organisent "
  "leurs relations",
  "L’intégration poussée des marchés nationaux de capitaux, jusqu’à la "
  "constitution d’un marché mondial de plus en plus interconnecté",
  "La libre circulation des marchandises et des services entre pays",
  "La domination d’une monnaie unique dans les paiements internationaux"],
 1,
 "Le cours distingue soigneusement deux notions voisines. Le système financier "
 "international désigne les systèmes financiers nationaux et les règles qui "
 "organisent leurs relations : c’est une architecture. La globalisation "
 "financière désigne le processus d’intégration de ces marchés nationaux "
 "jusqu’à former un marché mondial de plus en plus interconnecté : c’est une "
 "dynamique. Confondre les deux conduit à manquer l’objet même du chapitre, qui "
 "est le passage de l’un à l’autre.",
 ["C’est la définition du système financier international, non de la globalisation.",
  "C’est la définition de la mondialisation commerciale.",
  "La hiérarchie des monnaies relève du chapitre précédent."])

L.qcm('c28-01', 'comprendre', T('Un menage qui epargne et investit peu', 'c28-01'),
 "Comment se détermine la capacité ou le besoin de financement d’un agent ?",
 ["Par l’écart entre son épargne et son investissement sur une période",
  "Par le montant de dette qu’il lui reste à rembourser",
  "Par la différence entre ses recettes et ses dépenses de consommation",
  "Par le rapport entre son patrimoine et son revenu"],
 0,
 "Le besoin ou la capacité de financement se mesure en comparant l’épargne et "
 "l’investissement, la FBCF mesurant l’investissement en actifs fixes. Un "
 "ménage qui épargne et investit peu dégage une capacité ; celui qui fait "
 "construire ou acquiert un logement neuf peut avoir un besoin l’année de "
 "l’investissement. Le cours insiste sur la distinction entre flux et stock : le "
 "besoin de financement est un flux mesuré sur une période, tandis que le "
 "montant de dette restant à rembourser est un stock.",
 ["C’est un stock de dette, pas un solde de financement.",
  "L’investissement, et non la seule consommation, intervient dans le calcul.",
  "Ce rapport mesure un patrimoine relatif, pas un solde de financement."])

L.assoc('c28-01', 'appliquer', T('SecteurSituation sur le graphique', 'c28-01'),
 "Associez chaque secteur institutionnel français à sa situation de financement "
 "telle que la décrit le cours.",
 [["Ménages", "principale capacité de financement"],
  ["Administrations publiques",
   "besoin de financement persistant, lié au déficit public"],
  ["Sociétés non financières",
   "situation variable, besoin de financement au premier semestre 2026"],
  ["Sociétés financières",
   "situation variable, besoin de financement à partir de 2023"]],
 "Les capacités des uns peuvent couvrir les besoins des autres à l’intérieur du "
 "pays ; en additionnant les soldes des secteurs résidents, on obtient la "
 "position financière de la nation vis-à-vis de l’extérieur. Les tendances "
 "relevées montrent une hausse de la capacité des ménages d’environ 3,4 points "
 "de PIB et une dégradation du solde des administrations publiques d’environ "
 "2,8 points.")

L.qcm('c28-01', 'appliquer', T('14 a 15', 'c28-01'),
 "Comment le taux d’épargne des ménages français a-t-il évolué autour de la "
 "crise sanitaire ?",
 ["De 10 % à 14 %, puis stabilisation à 12 %",
  "De 14-15 % du revenu disponible brut à plus de 20 %, puis retour à environ "
  "17 %",
  "De 20 % à 14 %, puis remontée à 17 %",
  "Il est resté stable autour de 15 %"],
 1,
 "Avant la crise, le taux d’épargne se situait entre 14 et 15 % du revenu "
 "disponible brut ; il dépasse 20 % pendant la crise, notamment du fait des "
 "restrictions de consommation ; il revient ensuite à l’ordre de 17 %, soit un "
 "niveau durablement supérieur à celui d’avant-crise. Ce surcroît d’épargne "
 "explique l’importance prise par la question du « fléchage de l’épargne » : une "
 "épargne élevée n’est utile au financement de l’économie que si elle est "
 "orientée vers les emplois appropriés.",
 ["Ces niveaux ne correspondent pas à la série du cours.",
  "L’ordre chronologique est inversé.",
  "Le taux a au contraire fortement varié."])

L.vf('c28-01', 'raisonner', T('Un deficit courant traduit', 'c28-01'),
 "Dans le cadre simplifié retenu par le cours, un déficit courant traduit un "
 "investissement national supérieur à l’épargne nationale.",
 True,
 "L’identité de la balance des paiements s’écrit : solde courant + solde du "
 "compte de capital − solde du compte financier + erreurs et omissions = 0. En "
 "négligeant les transferts en capital, un déficit courant signifie que "
 "l’investissement national excède l’épargne nationale, le besoin net qui en "
 "résulte étant couvert par le système financier international. C’est le "
 "prolongement, à l’échelle de la nation, du raisonnement sur les soldes "
 "sectoriels : la France en 2019 présente ainsi un déficit courant, un léger "
 "excédent du compte de capital et une augmentation de ses engagements nets "
 "vis-à-vis du reste du monde.",
 "Identité CC = S − I dans le cadre simplifié.")

# ============================================================ c28-02

L.qcm('c28-02', 'connaitre', T('Financement d un investissement par les ressources degagees', 'c28-02'),
 "Quels sont les deux avantages de l’autofinancement relevés par le cours ?",
 ["Un coût du capital nul et une fiscalité plus favorable",
  "L’absence d’intérêts et d’échéances liés à une nouvelle dette, et le "
  "maintien du contrôle des propriétaires en place",
  "Un accès garanti aux marchés financiers et une meilleure notation",
  "Une dilution du capital et un partage du risque"],
 1,
 "L’autofinancement est le financement d’un investissement par les ressources "
 "dégagées et conservées par l’entreprise. Il évite les intérêts et les "
 "échéances d’une nouvelle dette et préserve la répartition du capital. Sa "
 "limite est toutefois décisive : il faut disposer d’une épargne suffisante, et "
 "un projet peut être rentable tout en restant hors de portée si l’entreprise "
 "manque de ressources internes. L’exemple historique de Paul Bairoch montre que "
 "l’épargne personnelle du fondateur pouvait suffire à démarrer une activité, "
 "sous forme d’apport.",
 ["L’autofinancement a un coût d’opportunité : les ressources ne sont pas gratuites.",
  "L’autofinancement n’ouvre aucun accès privilégié aux marchés.",
  "La dilution caractérise au contraire l’émission d’actions."])

L.qcmm('c28-02', 'comprendre', T('tradition classique et neoclassique', 'c28-02'),
 "Quels éléments caractérisent la position classique et néoclassique sur la "
 "relation entre épargne et investissement ?",
 ["L’épargne précède l’investissement",
  "Le taux d’intérêt rapproche les projets d’épargne et d’investissement ex "
  "ante",
  "Si l’épargne est remise en circulation, elle ne constitue pas une fuite "
  "durable du circuit",
  "La monnaie joue surtout le rôle de véhicule des échanges",
  "L’épargne résulte de la hausse du revenu provoquée par l’investissement"],
 [0, 1, 2, 3],
 "Les quatre premières propositions résument la tradition classique : "
 "antériorité de l’épargne, ajustement ex ante par le taux d’intérêt, loi des "
 "débouchés de Jean-Baptiste Say selon laquelle la production distribue les "
 "revenus permettant d’acheter les biens produits, et neutralité de la monnaie. "
 "La cinquième proposition est la thèse keynésienne inverse : l’épargne est "
 "réalisée ex post, après la dépense et ses effets sur le revenu.",
 ["Exact : c’est le sens de causalité retenu.",
  "Exact : l’ajustement se fait avant réalisation, par le taux d’intérêt.",
  "Exact : l’épargne remise en circulation n’est pas une fuite.",
  "Exact : c’est le lien avec la neutralité de la monnaie.",
  "Faux : c’est la position de Keynes, inverse de la précédente."])

L.qcm('c28-02', 'connaitre', T('theoreme de Schmidt', 'c28-02'),
 "Que soutient le « théorème de Schmidt » du début des années 1970 ?",
 ["Que l’investissement engendre l’épargne par l’effet multiplicateur",
  "Que les profits conservés accroissent l’épargne brute des entreprises, ce "
  "qui leur permet de financer davantage de projets et peut soutenir l’emploi",
  "Que la hausse des salaires soutient la demande et donc l’investissement",
  "Que le crédit bancaire crée la monnaie nécessaire au financement de "
  "l’investissement"],
 1,
 "Au début des années 1970, la hausse des coûts comprime les marges des "
 "entreprises. Helmut Schmidt insiste alors sur le rôle des profits dans le "
 "financement de l’investissement : une partie des bénéfices conservés accroît "
 "l’épargne brute des entreprises, ce qui leur permet de financer davantage de "
 "projets et peut soutenir l’emploi. Le raisonnement illustre la logique "
 "classique, qui part de l’épargne disponible, et s’oppose à celle de Keynes, "
 "qui part de la dépense initiale et suit les revenus qu’elle engendre.",
 ["C’est la thèse keynésienne, opposée à ce raisonnement.",
  "La hausse des salaires comprimerait au contraire les marges.",
  "La création monétaire par le crédit relève de l’analyse keynésienne."])

L.vf('c28-02', 'raisonner', T('Lors du remboursement du principal', 'c28-02'),
 "Lors du remboursement du principal d’un crédit, la monnaie scripturale "
 "correspondante est détruite.",
 True,
 "C’est le pendant du mécanisme de création monétaire par le crédit. Chez "
 "Keynes, le crédit peut financer la dépense initiale, et l’investissement "
 "engendre, par l’effet multiplicateur sur le revenu, l’épargne correspondante "
 "ex post. Dans le modèle keynésien simple en économie fermée, l’épargne "
 "supplémentaire finit par correspondre à l’investissement initial, l’égalité "
 "étant réalisée après la dépense et non avant. Le remboursement du principal "
 "détruit symétriquement la monnaie créée, ce qui explique que la création "
 "monétaire par le crédit ne soit pas cumulative par construction.",
 "Création monétaire par le crédit et destruction au remboursement.")

L.qcmm('c28-02', 'comprendre', T('Des taux durablement faibles presentent trois risques', 'c28-02'),
 "Quels risques le cours associe-t-il à des taux d’intérêt durablement faibles ?",
 ["Le maintien d’entreprises zombies",
  "L’inflation, si la masse monétaire augmente durablement plus vite que la "
  "production réelle",
  "Le surendettement des emprunteurs, surtout lorsque les conditions de "
  "financement se retournent",
  "La disparition du financement de marché"],
 [0, 1, 2],
 "Les trois premiers risques sont ceux énumérés par le cours. L’exemple japonais "
 "associe le maintien prolongé de conditions de financement favorables à la "
 "multiplication d’entreprises peu productives dans une économie de faible "
 "croissance et de pressions déflationnistes. Pour l’inflation, le cours "
 "s’appuie sur Milton Friedman : si la vitesse de circulation est stable et que "
 "la masse monétaire croît durablement plus vite que la production réelle, le "
 "niveau général des prix tend à augmenter. La quatrième proposition n’est pas "
 "mentionnée et serait d’ailleurs contraire à l’évolution observée.",
 ["Exact : c’est l’exemple japonais.",
  "Exact : c’est le raisonnement de Friedman repris par le cours.",
  "Exact : le retournement des conditions révèle la fragilité des emprunteurs.",
  "Faux : le financement de marché s’est au contraire développé."])

L.courte('c28-02', 'raisonner', T('effet de levier positif', 'c28-02'),
 "Pourquoi l’abaissement du coût du crédit peut-il être à la fois favorable et "
 "risqué ?",
 "En abaissant le coût du crédit, des taux faibles rendent davantage de projets "
 "finançables : un investissement dont la rentabilité économique dépasse le "
 "coût de l’emprunt devient profitable, ce qui joue positivement sur "
 "l’investissement par effet de levier. Mais lorsque ces conditions durent, "
 "elles peuvent aussi encourager des investissements fragiles et accroître "
 "l’endettement. Trois risques en découlent : le maintien d’entreprises zombies, "
 "comme l’illustre le cas japonais ; l’inflation, si la masse monétaire croît "
 "durablement plus vite que la production réelle ; et le surendettement, dont "
 "les effets se révèlent surtout quand les conditions de financement se "
 "retournent. Le même mécanisme qui élargit l’accès au financement dégrade donc "
 "la sélectivité de ce financement.",
 [(["levier", "finançable", "financable", "cout du credit"], "l’effet favorable"),
  (["zombie", "japon", "peu productive"], "le premier risque"),
  (["inflation", "masse monetaire", "friedman"], "le deuxième risque"),
  (["surendettement", "retournement", "fragile"], "le troisième risque")],
 "L’argument est très réutilisable : il fournit le cœur d’une dissertation sur "
 "l’efficacité du financement de la croissance. L’idée centrale est qu’un "
 "financement abondant et un financement efficace ne sont pas la même chose, et "
 "que la qualité de la sélection des projets compte autant que le volume de "
 "l’épargne disponible.")

# ============================================================ c28-03

L.assoc('c28-03', 'connaitre', T('Titre de propriete representant une fraction', 'c28-03'),
 "Associez chaque titre à sa nature exacte.",
 [["Action",
   "titre de propriété représentant une fraction du capital, pouvant donner "
   "droit à dividendes et droit de vote"],
  ["Obligation",
   "titre de créance émis par une entreprise ou une entité publique pour "
   "emprunter sur le marché"],
  ["Autofinancement", "financement interne par les ressources conservées"],
  ["Crédit bancaire", "financement externe par dette auprès d’un intermédiaire"]],
 "Le cours croise deux distinctions : interne ou externe selon l’origine des "
 "fonds, puis fonds propres ou dette selon leur nature. L’autofinancement est "
 "interne ; l’action est un financement externe en capitaux propres ; "
 "l’obligation et le crédit bancaire sont des financements externes par dette. "
 "Une entreprise qui souhaite préserver la répartition de son capital privilégie "
 "donc la dette, au prix d’une charge d’intérêt et d’une obligation de "
 "remboursement.")

L.qcmm('c28-03', 'comprendre', T('Dilution', 'c28-03'),
 "Quels risques le cours associe-t-il au financement par actions ?",
 ["La dilution des actionnaires existants qui ne souscrivent pas",
  "La pression actionnariale, qui peut conduire les dirigeants à privilégier la "
  "rentabilité financière",
  "La formation de bulles spéculatives lorsque les anticipations de profits "
  "deviennent excessivement optimistes",
  "L’obligation de rembourser le capital à une échéance fixée"],
 [0, 1, 2],
 "Les trois premiers risques sont ceux énumérés par le cours. Le quatrième est "
 "faux et constitue la différence fondamentale entre action et obligation : une "
 "action n’a pas d’échéance et n’engage aucun remboursement du capital, alors "
 "qu’une obligation crée une créance remboursable selon les conditions prévues. "
 "Le cours précise que la rémunération des dirigeants en actions cherche "
 "justement à rapprocher leurs intérêts de ceux des actionnaires.",
 ["Exact : la part des non-souscripteurs diminue.",
  "Exact : c’est la pression actionnariale.",
  "Exact : les anticipations peuvent pousser le cours à des niveaux injustifiables.",
  "Faux : c’est le propre de l’obligation, pas de l’action."])

L.qcm('c28-03', 'appliquer', T('ROE', 'c28-03'),
 "Comment se calcule le TSR (Total Shareholder Return) dans la formule simple "
 "retenue par le cours ?",
 ["Résultat net rapporté aux capitaux propres, en pourcentage",
  "Cours final moins cours initial, augmenté des dividendes perçus, le tout "
  "rapporté au cours initial",
  "Dividende annuel rapporté au cours de l’action",
  "Résultat net rapporté au chiffre d’affaires"],
 1,
 "Le TSR mesure le rendement global obtenu par l’actionnaire sur la période : la "
 "variation du cours augmentée des dividendes perçus, rapportée au cours "
 "initial — dans cette formule simple, sans réinvestissement des dividendes. Il "
 "se distingue du ROE, qui mesure une performance comptable interne à "
 "l’entreprise : le résultat net rapporté aux capitaux propres. Les deux "
 "indicateurs peuvent fortement diverger, puisque l’un dépend des comptes et "
 "l’autre des anticipations du marché.",
 ["C’est la formule du ROE, indicateur comptable de rentabilité des fonds propres.",
  "C’est le rendement du dividende, qui ignore la variation du cours.",
  "C’est une marge nette, sans rapport avec la rémunération de l’actionnaire."])

L.qcm('c28-03', 'comprendre', T('effet d eviction', 'c28-03'),
 "Comment le cours définit-il l’effet d’éviction ?",
 ["La substitution de la dette obligataire au crédit bancaire",
  "La réduction de certains investissements lorsque la hausse des besoins de "
  "financement d’autres agents renchérit l’accès aux capitaux",
  "La sortie des investisseurs étrangers d’un marché national",
  "Le remplacement de l’épargne privée par l’épargne publique"],
 1,
 "Les entreprises et les États sollicitent une partie des mêmes investisseurs : "
 "la concurrence pour ces capitaux peut modifier le coût et le volume des "
 "financements disponibles. L’ampleur de l’effet dépend de la conjoncture et de "
 "la capacité de l’offre de financement à augmenter. Les nouveaux classiques "
 "mettent l’accent sur la concurrence entre emprunt public et investissement "
 "privé ; dans une lecture keynésienne, en situation de sous-emploi, la dépense "
 "publique peut au contraire stimuler la demande et inciter certaines "
 "entreprises à investir.",
 ["Ce serait une recomposition du financement externe, pas un effet d’éviction.",
  "Les sorties de capitaux relèvent d’un autre mécanisme.",
  "L’épargne publique ne se substitue pas à l’épargne privée dans ce modèle."])

L.vf('c28-03', 'raisonner', T('Dans une lecture keynesienne', 'c28-03'),
 "Dans une lecture keynésienne, l’ampleur de l’effet d’éviction dépend de la "
 "situation conjoncturelle.",
 True,
 "C’est précisément l’objet du débat rapporté par le cours. Les nouveaux "
 "classiques raisonnent sur un marché des fonds prêtables où l’offre de "
 "capitaux est donnée : l’emprunt public y évince alors nécessairement "
 "l’investissement privé en élevant le taux d’intérêt. Dans une lecture "
 "keynésienne, en situation de sous-emploi, la dépense publique stimule la "
 "demande et peut inciter certaines entreprises à investir, tandis que l’offre "
 "de financement peut s’ajuster. L’ampleur de l’effet dépend donc de la "
 "conjoncture et de l’élasticité de l’offre de financement.",
 "L’ampleur dépend de la conjoncture et de la capacité de l’offre à augmenter.")

# ============================================================ c28-04

L.assoc('c28-04', 'connaitre', T('overdraft economy', 'c28-04'),
 "Associez chaque caractéristique à la configuration financière de Hicks (1974) "
 "qui lui correspond.",
 [["Financement externe dominé par le crédit bancaire",
   "économie d’endettement"],
  ["Financement externe dominé par l’émission de titres",
   "économie de marchés des capitaux"],
  ["Marchés de capitaux étroits et cloisonnés", "économie d’endettement"],
  ["Rôle important des investisseurs institutionnels, notamment des fonds de "
   "pension", "économie de marchés des capitaux"],
  ["Épargne surtout liquide et de court terme", "économie d’endettement"]],
 "La typologie de John Hicks oppose l’overdraft economy à l’auto-economy selon "
 "quatre critères : le mode de financement externe dominant, le degré "
 "d’intégration des marchés de capitaux, la nature de l’épargne et le rôle "
 "respectif des banques et des investisseurs institutionnels. Le cours précise "
 "qu’une économie réelle combine toujours les deux formes : la typologie indique "
 "seulement laquelle prédomine.")

L.ordre('c28-04', 'connaitre', T('Trois periodes se succedent', 'c28-04'),
 "Remettez dans l’ordre les étapes de l’évolution du financement des économies "
 "avancées.",
 ["Jusqu’aux années 1930 : place privilégiée des marchés financiers, dans le "
  "cadre de la première mondialisation",
  "La crise de 1929 et le repli des années 1930 interrompent cette dynamique",
  "De 1945 aux années 1970 : domination de l’économie d’endettement, avec "
  "contrôle des capitaux et crédit orienté",
  "La lutte contre l’inflation rend les placements financiers plus attractifs "
  "en relevant leur rémunération réelle",
  "Depuis les années 1980 : retour en force des marchés et approfondissement de "
  "leur intégration internationale"],
 "La chronologie est importante : la place centrale des marchés n’est pas une "
 "nouveauté des années 1980, elle était déjà la règle avant 1930. La "
 "globalisation financière rétablit donc une configuration antérieure, tout en "
 "l’approfondissant par une intégration internationale sans précédent. La "
 "période 1945-1970 apparaît ainsi comme une parenthèse, ouverte par la crise "
 "de 1929 et le repli des années 1930, et refermée par la lutte contre "
 "l’inflation.")

L.qcmm('c28-04', 'comprendre', T('Controles sur les mouvements de capitaux', 'c28-04'),
 "Qu’est-ce qui caractérise l’économie d’endettement de 1945 aux années 1970 ?",
 ["Des contrôles sur les mouvements de capitaux",
  "Un refinancement bancaire souple et des taux souvent faibles",
  "Un crédit orienté vers les secteurs jugés prioritaires",
  "Une bancarisation des ménages encore faible"],
 [0, 1, 2],
 "Les trois premiers traits sont ceux de la période 1945-1970. La faible "
 "bancarisation des ménages caractérise au contraire la période antérieure aux "
 "années 1930, où le recours au crédit était limité et où la stabilité "
 "monétaire, le poids des patrimoines et la recherche de transmission aux "
 "héritiers favorisaient l’épargne. Le cours montre que cette configuration "
 "d’après-guerre peut alimenter l’inflation : les placements courts sont "
 "privilégiés, la faiblesse de l’épargne longue renforce le recours aux banques, "
 "et un refinancement souple favorise une expansion du crédit qui entretient "
 "l’inflation.",
 ["Exact : les contrôles de capitaux sont un trait de la période.",
  "Exact : le refinancement souple en est caractéristique.",
  "Exact : le crédit est orienté vers des secteurs prioritaires.",
  "Faux : la faible bancarisation caractérise la période d’avant 1930."])

L.qcm('c28-04', 'appliquer', T('6 a 8', 'c28-04'),
 "Quel ordre de grandeur l’inflation atteint-elle dans plusieurs économies "
 "avancées à la veille des chocs pétroliers ?",
 ["De l’ordre de 2 à 3 %", "De l’ordre de 6 à 8 %", "De l’ordre de 12 à 15 %",
  "De l’ordre de 20 %"],
 1,
 "L’inflation atteint de l’ordre de 6 à 8 % dans plusieurs économies avancées "
 "avant même les chocs pétroliers, qui aggravent ensuite les tensions en "
 "augmentant les coûts de production. La forte demande se heurte par ailleurs "
 "aux capacités de production. À l’international, les déficits extérieurs "
 "américains et l’abondance de dollars soutiennent également l’endettement, ce "
 "qui relie directement ce passage au chapitre sur le système monétaire "
 "international.",
 ["2 à 3 % correspondrait à une inflation maîtrisée.",
  "12 à 15 % sont des niveaux atteints après les chocs pétroliers.",
  "20 % dépasse largement les ordres de grandeur du cours."])

L.courte('c28-04', 'raisonner', T('boucle', 'c28-04'),
 "Expliquez la boucle qui relie inflation et économie d’endettement entre 1945 "
 "et les années 1970.",
 "Le mécanisme est circulaire. L’inflation réduit la rémunération réelle des "
 "placements longs et encourage donc les placements courts et liquides. La "
 "faiblesse de l’épargne longue prive les marchés de capitaux de ressources et "
 "renforce le recours aux banques pour financer l’investissement. Or le "
 "refinancement bancaire est souple et les taux souvent faibles, ce qui favorise "
 "une expansion du crédit. Cette expansion soutient une demande qui se heurte "
 "aux capacités de production, et entretient donc l’inflation, ce qui referme la "
 "boucle. La sortie de cette configuration vient de la lutte contre l’inflation "
 "au tournant des années 1980 : lorsque la rémunération réelle des placements "
 "redevient positive, les marchés financiers retrouvent leur attractivité.",
 [(["placement court", "liquide", "epargne longue"], "l’effet de l’inflation sur l’épargne"),
  (["banque", "credit", "recours", "intermedi"], "le report sur le crédit bancaire"),
  (["refinancement", "souple", "taux faible", "expansion"], "la souplesse du refinancement"),
  (["demande", "capacite", "inflation", "boucle"], "le retour sur l’inflation")],
 "La boucle est l’un des raisonnements les plus rentables du chapitre : elle "
 "explique à la fois pourquoi l’économie d’endettement a dominé après 1945 et "
 "pourquoi elle a cessé de dominer. Elle montre surtout que la structure du "
 "système financier dépend du régime macroéconomique, et non seulement des "
 "choix réglementaires.")

# ============================================================ c28-05

L.qcmm('c28-05', 'comprendre', T('Deux difficultes communes', 'c28-05'),
 "Quelles difficultés le financement de l’innovation et celui de la transition "
 "écologique ont-ils en commun ?",
 ["Des montants élevés, créant un décalage entre les besoins d’investissement "
  "et les ressources mobilisées",
  "Des externalités, une partie des bénéfices revenant à la collectivité sans "
  "être rémunérée par le marché",
  "Une rentabilité privée toujours nulle",
  "Une interdiction réglementaire de financement bancaire"],
 [0, 1],
 "Le cours retient exactement deux difficultés communes : l’ampleur des montants "
 "et la présence d’externalités. Les deux propositions suivantes sont fausses : "
 "la rentabilité privée n’est pas nulle mais souvent insuffisante — Jézabel "
 "Couppey-Soubeyran estime qu’environ deux tiers des investissements verts "
 "étudiés seraient peu ou pas rentables pour un financeur privé — et aucune "
 "interdiction réglementaire n’existe, les banques étant seulement prudentes "
 "face à des projets risqués.",
 ["Exact : le décalage entre besoins et ressources est la première difficulté.",
  "Exact : les externalités empêchent le marché de rémunérer tout le bénéfice.",
  "Faux : la rentabilité privée est souvent faible, pas nulle.",
  "Faux : aucune interdiction de ce type n’existe."])

L.qcm('c28-05', 'comprendre', T('Joseph Schumpeter', 'c28-05'),
 "Quel rôle Joseph Schumpeter attribue-t-il au crédit ?",
 ["Il permet de lisser la consommation des ménages sur le cycle de vie",
  "Il donne à l’entrepreneur les moyens d’introduire de nouvelles combinaisons "
  "productives, la monnaie agissant ainsi sur la production et la croissance",
  "Il garantit la neutralité de la monnaie à long terme",
  "Il transfère l’épargne préalable des ménages vers les entreprises"],
 1,
 "Chez Schumpeter, le crédit n’est pas un simple transfert d’épargne "
 "préexistante : il donne à l’entrepreneur les moyens d’introduire de nouvelles "
 "combinaisons productives, de sorte que la monnaie agit sur la production et la "
 "croissance. Cette position s’oppose directement à la neutralité monétaire du "
 "raisonnement classique. Le cours ajoute que les banques restent prudentes pour "
 "trois raisons : les start-up disposent de peu de revenus établis et de "
 "garanties, les innovations radicales demandent parfois plusieurs années avant "
 "de dégager un rendement, et la banque supporte le risque de défaut tout en "
 "respectant des règles prudentielles.",
 ["C’est la théorie du cycle de vie, d’Ando et Modigliani.",
  "Schumpeter soutient au contraire que la monnaie n’est pas neutre.",
  "C’est la conception classique, que Schumpeter conteste."])

L.qcm('c28-05', 'appliquer', T('374 introductions en Bourse', 'c28-05'),
 "Combien d’introductions en Bourse le cours relève-t-il aux États-Unis en 2025, "
 "contre combien dans l’Union européenne ?",
 ["374 contre 55", "155 contre 55", "374 contre 155", "55 contre 374"],
 0,
 "L’écart transatlantique est considérable : 374 introductions en Bourse aux "
 "États-Unis en 2025 contre 55 dans l’Union européenne. Les montants cumulés "
 "investis en capital-risque sont 13 fois plus élevés aux États-Unis en "
 "2014-2018, puis 11 fois plus élevés en 2019-2023, l’écart concernant aussi "
 "bien l’amorçage que les stades avancés. Le cours relève par ailleurs que 2 % "
 "des entreprises européennes cotées ont transféré leur cotation principale aux "
 "États-Unis au cours de la décennie étudiée.",
 ["155 ne correspond pas au chiffre américain.",
  "155 n’est pas le chiffre européen retenu.",
  "Les deux chiffres sont inversés."])

L.assoc('c28-05', 'appliquer', T('PerimetreOrdre de grandeur', 'c28-05'),
 "Associez chaque périmètre à l’ordre de grandeur des besoins de financement de "
 "la transition écologique.",
 [["Décarbonation et transition énergétique", "2 à 3 % du PIB"],
  ["En y ajoutant la protection de la biodiversité", "3 à 4 % du PIB"],
  ["Monde", "environ 2 500 milliards de dollars supplémentaires par an"],
  ["Union européenne",
   "plus de 600 milliards d’euros supplémentaires par an jusqu’en 2030"],
  ["France",
   "70 à 100 milliards d’euros supplémentaires par an, selon le rapport "
   "Pisani-Ferry et Mahfouz"]],
 "Ces ordres de grandeur sont les chiffres à retenir du chapitre sur la "
 "transition. Le cours les met en regard des bénéfices attendus : des dégâts "
 "évités, donc des pertes de production et de revenus moins importantes, les "
 "estimations de pertes de PIB allant de 4 à 30 % à l’horizon 2050 selon les "
 "scénarios. Si les besoins supplémentaires atteignent 4 % du PIB, un partage à "
 "parts égales représenterait environ 2 points de PIB pour les acteurs privés et "
 "2 points pour les administrations publiques.")

L.qcmm('c28-05', 'raisonner', T('La reorientation concerne trois types de flux', 'c28-05'),
 "Quels types de réorientation des flux le cours identifie-t-il pour financer la "
 "transition ?",
 ["Entre postes de dépenses publiques, la transition, la défense et la "
  "souveraineté numérique sollicitant les mêmes budgets",
  "Entre pays, au nom de l’injustice climatique",
  "Entre activités brunes et activités vertes",
  "Entre épargne financière et épargne immobilière des ménages"],
 [0, 1, 2],
 "Les trois premières réorientations sont celles retenues par le cours. La "
 "quatrième n’en fait pas partie, même si la mobilisation de l’épargne privée "
 "suppose d’orienter une partie de l’épargne liquide des ménages vers des "
 "placements de long terme, en acceptant une liquidité plus faible ou un risque "
 "plus élevé. Le cours rappelle le poids des arbitrages budgétaires en France : "
 "les retraites représentent environ 14 % du PIB et les dépenses de santé "
 "environ 10 %.",
 ["Exact : les mêmes budgets financent transition, défense et numérique.",
  "Exact : les transferts internationaux répondent à l’inégalité des capacités.",
  "Exact : la réallocation entre activités brunes et vertes est le troisième flux.",
  "Faux : cette réallocation n’est pas l’un des trois flux identifiés."])

L.qcm('c28-05', 'appliquer', T('58,5 milliards', 'c28-05'),
 "Comment ont évolué les financements climatiques internationaux fournis et "
 "mobilisés selon l’OCDE ?",
 ["De 115,9 milliards de dollars en 2016 à 58,5 milliards en 2022",
  "De 58,5 milliards de dollars en 2016 à 115,9 milliards en 2022",
  "De 21,9 milliards de dollars en 2016 à 50,6 milliards en 2022",
  "Ils sont restés stables autour de 100 milliards de dollars"],
 1,
 "Les financements passent de 58,5 milliards de dollars en 2016 à 115,9 "
 "milliards en 2022. En 2022, le public bilatéral représente 41 milliards et le "
 "public multilatéral 50,6 milliards, auxquels s’ajoutent 21,9 milliards de "
 "capitaux privés mobilisés et 2,4 milliards de crédits à l’exportation. Le "
 "cours insiste sur une précaution de lecture : pour évaluer le soutien "
 "réellement disponible, il faut distinguer les objectifs annoncés, les "
 "engagements pris et les sommes effectivement versées.",
 ["Les deux années sont inversées.",
  "Ces montants sont des composantes du total de 2022, non la série complète.",
  "Le montant a au contraire doublé sur la période."])

L.qcm('c28-05', 'connaitre', T('green bond', 'c28-05'),
 "Qu’est-ce qu’une obligation verte ?",
 ["Une obligation émise par une banque centrale pour financer la transition",
  "Un titre de dette dont les fonds sont affectés à des projets présentant un "
  "bénéfice environnemental",
  "Une action émise par une entreprise du secteur des énergies renouvelables",
  "Un crédit bonifié accordé à un investissement vert"],
 1,
 "L’obligation verte est un titre de dette dont les fonds sont affectés à des "
 "projets à bénéfice environnemental ; elle relève de la finance verte, "
 "c’est-à-dire des opérations financières et des initiatives de régulation qui "
 "soutiennent des objectifs environnementaux. La Banque de France souligne "
 "l’importance de critères transparents et de la traçabilité des fonds. La "
 "France émet en 2017 une obligation souveraine verte d’environ 7 milliards "
 "d’euros et représente 14 % des montants mondiaux émis au premier semestre "
 "2019, Engie étant alors le premier émetteur privé mondial.",
 ["Les banques centrales n’émettent pas d’obligations vertes de ce type.",
  "Une obligation est un titre de créance, non un titre de propriété.",
  "Le crédit bonifié est un prêt bancaire, pas un titre de marché."])

L.courte('c28-05', 'raisonner', T('rendement social depasse souvent le rendement prive', 'c28-05'),
 "Pourquoi le financement de la transition écologique pose-t-il un problème "
 "d’allocation et non seulement de volume ?",
 "Le problème de volume est réel : il faut mobiliser 2 à 3 % du PIB pour la "
 "décarbonation, 3 à 4 % en y ajoutant la biodiversité, soit plus de 600 "
 "milliards d’euros par an dans l’Union européenne et 70 à 100 milliards en "
 "France. Mais la difficulté principale est ailleurs. Une partie des bénéfices "
 "d’un investissement vert prend la forme de dommages évités, qui ne sont pas "
 "rémunérés par le marché : selon Jézabel Couppey-Soubeyran, environ deux tiers "
 "des investissements verts étudiés seraient peu ou pas rentables pour un "
 "financeur privé. Le rendement social dépasse donc le rendement privé, de sorte "
 "qu’une épargne abondante ne se dirige pas spontanément vers ces projets. Il "
 "faut alors mobiliser des ressources publiques — impôts, déficit, emprunt "
 "commun, chacun avec ses obstacles — et réorienter les flux existants entre "
 "postes budgétaires, entre pays et entre activités brunes et vertes.",
 [(["2 a 3", "3 a 4", "600", "70 a 100", "volume"], "l’ampleur des besoins"),
  (["externalite", "dommages evites", "non remunere"], "le problème des externalités"),
  (["deux tiers", "couppey", "rentab"], "l’insuffisance de la rentabilité privée"),
  (["public", "reorient", "allocation", "flux"], "la réponse publique et la réallocation")],
 "C’est l’argument décisif pour une dissertation sur le financement de la "
 "transition : l’obstacle n’est pas la rareté de l’épargne, qui est au contraire "
 "abondante, mais le fait que les prix de marché ne reflètent pas la valeur "
 "sociale des projets. Il se relie directement à la question du fléchage de "
 "l’épargne et à celle de la finance verte.")

# ============================================================ c28-06

L.assoc('c28-06', 'connaitre', T('CompartimentFonction ou instrument', 'c28-06'),
 "Associez chaque compartiment du marché monétaire à sa fonction ou à ses "
 "instruments.",
 [["Marché interbancaire", "échange de liquidités entre banques"],
  ["Marché des titres de court terme",
   "bons du Trésor, billets de trésorerie, certificats de dépôt"],
  ["Marché des changes", "échange de devises, rattaché à cet ensemble"]],
 "Le marché monétaire couvre principalement le court terme, et certains titres "
 "courts très liquides peuvent être assimilés à de la quasi-monnaie. Les "
 "opérations courtes répondent surtout à un besoin de liquidité, tandis que les "
 "marchés financiers au sens strict accueillent les titres qui financent les "
 "agents sur un horizon plus long : valeurs mobilières d’un côté, produits "
 "dérivés de l’autre.")

L.qcm('c28-06', 'connaitre', T('Produit derive', 'c28-06'),
 "Qu’est-ce qu’un produit dérivé ?",
 ["Un titre représentant une fraction du capital d’une entreprise",
  "Un contrat dont la valeur dépend d’un sous-jacent, par exemple une devise, "
  "un taux d’intérêt ou un titre",
  "Une obligation dont le coupon varie avec l’inflation",
  "Un titre de court terme émis par une banque"],
 1,
 "Le dérivé est un contrat dont la valeur dépend d’un sous-jacent. Les "
 "investisseurs y recourent notamment pour gérer les risques de change et de "
 "taux liés aux titres qu’ils détiennent. Le schéma du cours présente les "
 "marchés de capitaux comme l’ensemble qui englobe le marché monétaire et les "
 "marchés financiers, situe les actions et obligations dans le compartiment des "
 "valeurs mobilières, distingue le marché primaire du secondaire et place les "
 "dérivés dans une branche à part.",
 ["C’est la définition de l’action.",
  "C’est une obligation indexée, qui reste une valeur mobilière.",
  "C’est un certificat de dépôt, instrument du marché monétaire."])

L.assoc('c28-06', 'comprendre', T('Possibilite de transformer rapidement un actif', 'c28-06'),
 "Associez chaque notion à sa définition.",
 [["Liquidité",
   "possibilité de transformer rapidement un actif en monnaie, avec peu de "
   "frais et sans baisse importante de son prix"],
  ["Maturité",
   "durée jusqu’à l’échéance d’un titre de dette, mesurable à l’émission ou "
   "ultérieurement"],
  ["Une obligation à dix ans revendue en quelques minutes",
   "longue maturité et forte liquidité à la fois"]],
 "La distinction est essentielle et souvent confondue : une obligation peut "
 "financer son émetteur pendant dix ans — longue maturité — et être vendue en "
 "quelques minutes par son détenteur — forte liquidité. Maturité et liquidité "
 "mesurent donc deux caractéristiques distinctes, l’une relative à l’émetteur, "
 "l’autre au détenteur du titre.")

L.assoc('c28-06', 'comprendre', T('Marche organiseRegles communes', 'c28-06'),
 "Associez chaque type de marché à son fonctionnement et à son traitement du "
 "risque de contrepartie.",
 [["Marché organisé",
   "règles communes, contrats souvent standardisés, chambre de compensation "
   "pouvant s’interposer et exiger des garanties"],
  ["Marché de gré à gré",
   "contrat négocié entre les parties et souvent adapté à leurs besoins, risque "
   "dépendant des garanties et de la solidité des parties"],
  ["Chambre de compensation",
   "s’interpose entre les parties, demande des garanties et gère un défaut"]],
 "Le cours apporte une nuance importante : certains contrats de gré à gré sont "
 "aussi compensés centralement, de sorte que l’opposition n’est pas absolue. La "
 "possibilité de revendre rapidement un titre relève de la liquidité ; la "
 "capacité des parties à honorer la transaction relève des règles du marché et "
 "du dispositif de compensation.")

L.qcm('c28-06', 'connaitre', T('Decloisonnement', 'c28-06'),
 "Qu’appelle-t-on le décloisonnement des marchés de capitaux ?",
 ["L’ouverture des marchés nationaux aux investisseurs étrangers",
  "L’effacement des barrières entre les compartiments des marchés de capitaux, "
  "qui facilite la circulation entre titres, devises et instruments",
  "La suppression des chambres de compensation",
  "La fusion des autorités nationales de supervision"],
 1,
 "Le décloisonnement est l’effacement des barrières entre compartiments : un "
 "même placement peut combiner une obligation, un achat de devises et un "
 "dérivé. Il facilite à la fois le transfert et la propagation des risques, car "
 "les opérations relient plusieurs marchés. Attention à ne pas le confondre avec "
 "la déréglementation ni avec la désintermédiation : les trois forment les "
 "« 3D », mais le décloisonnement désigne spécifiquement la perméabilité des "
 "compartiments.",
 ["C’est l’ouverture internationale, une autre dimension de la globalisation.",
  "Les chambres de compensation n’ont pas été supprimées, au contraire.",
  "Aucune fusion des superviseurs nationaux n’est intervenue."])

L.qcmm('c28-06', 'raisonner', T('L interconnexion cree trois difficultes', 'c28-06'),
 "Quelles difficultés l’interconnexion des marchés crée-t-elle pour la "
 "supervision ?",
 ["Localiser les risques, un problème sur un segment pouvant se diffuser bien "
  "au-delà des emprunteurs initiaux",
  "Réguler des marchés complexes, aux produits techniques et aux opérations "
  "transfrontalières",
  "Suivre le déplacement de l’activité vers d’autres intermédiaires",
  "Empêcher toute couverture des risques de change et de taux"],
 [0, 1, 2],
 "Les trois premières difficultés sont celles identifiées par le cours, la crise "
 "des subprimes illustrant la première. La régulation se heurte à la technicité "
 "des produits, à la difficulté de reconstituer les expositions et à la "
 "concurrence entre autorités publiques et entreprises financières pour recruter "
 "des spécialistes. La quatrième proposition est fausse : la supervision ne vise "
 "pas à empêcher la couverture, qui est au contraire une fonction utile des "
 "marchés dérivés.",
 ["Exact : la diffusion au-delà des emprunteurs initiaux est le cas des subprimes.",
  "Exact : technicité et transfrontalité compliquent la régulation.",
  "Exact : l’activité peut se déplacer vers des intermédiaires moins surveillés.",
  "Faux : la couverture des risques n’est pas ce que la supervision cherche à empêcher."])

L.vf('c28-06', 'raisonner', T('position de change ouverte', 'c28-06'),
 "La couverture d’un risque par un produit dérivé fait disparaître ce risque du "
 "système financier.",
 False,
 "La couverture réduit l’exposition de celui qui l’achète, mais elle ne supprime "
 "pas le risque : elle le transfère à la contrepartie. L’acteur qui conserve une "
 "exposition non couverte garde une position de change ouverte. Pour apprécier "
 "le risque à l’échelle du système, il faut donc savoir quels intermédiaires le "
 "portent après le transfert — ce qui est précisément la première difficulté de "
 "la supervision. C’est pourquoi le décloisonnement élargit l’accès aux capitaux "
 "et multiplie les possibilités de couverture tout en accroissant "
 "l’interdépendance des bilans.",
 "La couverture transfère le risque, elle ne l’annule pas.")

L.courte('c28-06', 'raisonner', T('transformer un choc localise', 'c28-06'),
 "Pourquoi le décloisonnement peut-il transformer un choc localisé en "
 "instabilité systémique ?",
 "Le décloisonnement rend les compartiments perméables : un même placement "
 "combine une obligation, un achat de devises et un dérivé, et les opérations "
 "relient donc plusieurs marchés. Deux conséquences s’enchaînent. D’une part, le "
 "risque circule : la couverture ne l’annule pas, elle le transfère à une "
 "contrepartie, de sorte qu’un choc sur un segment atteint des acteurs qui n’y "
 "étaient pas exposés directement — c’est ce que montre la crise des subprimes, "
 "où le problème s’est diffusé bien au-delà des emprunteurs initiaux. D’autre "
 "part, les bilans deviennent interdépendants : la défaillance d’un "
 "intermédiaire fragilise ceux qui détiennent des créances sur lui. La "
 "supervision est alors confrontée à trois difficultés : localiser les risques, "
 "réguler des produits techniques et transfrontaliers, et suivre le déplacement "
 "de l’activité vers d’autres intermédiaires.",
 [(["compartiment", "perme", "relient", "combin"], "la perméabilité des compartiments"),
  (["transfert", "contrepartie", "couverture"], "la circulation du risque"),
  (["subprime", "diffus", "bilan", "interdependance"], "l’exemple et l’interdépendance des bilans"),
  (["localiser", "reguler", "deplacement", "supervision"], "les difficultés de supervision")],
 "C’est la charnière du chapitre : elle permet de passer des avantages attendus "
 "de la globalisation financière à ses coûts observés. L’idée à retenir est "
 "qu’un marché plus complet est aussi un marché plus contagieux, et que "
 "l’efficacité allocative et la stabilité financière ne vont pas nécessairement "
 "de pair.")
