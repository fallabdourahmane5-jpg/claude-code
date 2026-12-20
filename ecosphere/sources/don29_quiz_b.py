# -*- coding: utf-8 -*-
"""Quiz IA — chapitre 9 de deuxième année, deuxième lot.

Sous-parties c29-08 à c29-13 : Europe sociale et régimes d’État-providence,
du serpent monétaire à la BCE, policy mix et coûts de l’union monétaire, zone
monétaire optimale et première décennie de l’euro, crise des dettes
souveraines, austérité et multiplicateurs.
"""

from cm_base import trouver
from don29_sp import SP

Q = []
_N = [0]
_DEB = {s['cle']: s['a'] for s in SP['29']}


def q(sp, niv, typ, texte, ancre, depuis=None, **kw):
    _N[0] += 1
    d = {'id': 'ch29-r%03d' % _N[0], 'ch': 29, 'sp': sp, 'niv': niv,
         'type': typ, 'q': texte,
         'b': trouver('29', ancre, _DEB[sp] if depuis is None else depuis)}
    d.update(kw)
    Q.append(d)
    return d


# ================================================= c29-08 Europe sociale
q('c29-08', 'connaitre', 'qcm',
  "Comment la part du revenu national captée par les 1 % les plus riches a-t-elle évolué de 1980 à 2016 ?",
  'Part du revenu national',
  opts=["Elle a presque doublé aux États-Unis, de 11 à 20 %, contre une hausse de 10 à 12 % en Europe occidentale",
        "Elle a progressé au même rythme des deux côtés de l’Atlantique",
        "Elle a reculé aux États-Unis et progressé en Europe",
        "Elle est restée stable dans les deux ensembles"],
  ans=0,
  exp="La hausse des inégalités est générale mais d’ampleur très différente. "
      "Deux mécanismes l’expliquent : une fiscalité davantage progressive "
      "dans plusieurs pays européens et des mécanismes de protection sociale "
      "plus développés. La part des 50 % les plus modestes tombe de 21 à 13 % "
      "aux États-Unis, contre 24 à 22 % en Europe occidentale.",
  why=["Exact : l’écart d’évolution est considérable.",
       "Les rythmes diffèrent fortement.",
       "La part a progressé aux États-Unis, et plus vite qu’en Europe.",
       "Elle a progressé dans les deux cas, mais inégalement."])

q('c29-08', 'comprendre', 'vf',
  "Prendre en compte les transferts sociaux en nature nuance l’ampleur du décrochage européen en matière de niveau de vie.",
  'Revenu disponible ajusté',
  ans=True,
  exp="Le revenu disponible augmenté des transferts sociaux en nature donne "
      "le revenu disponible ajusté : prendre en compte les services publics — "
      "santé, éducation, garde d’enfants — nuance l’ampleur de l’écart de "
      "niveau de vie, d’environ 30 % au détriment de l’Europe, "
      "puisque les ménages américains financent davantage ces services sur "
      "leur revenu monétaire. Le même raisonnement vaut pour le chômage : un "
      "taux faible ne dit rien du taux d’emploi ni de la qualité des emplois.",
  src="Revenu disponible ajusté = revenu disponible + transferts sociaux en "
      "nature.")

q('c29-08', 'connaitre', 'assoc',
  "Associez chaque régime d’État-providence d’Esping-Andersen à l’instance qui protège principalement les individus.",
  'Esping-Andersen distingue',
  ans=[["Régime libéral", "le marché, avec une assistance ciblée et des assurances privées"],
       ["Régime social-démocrate", "l’État, selon une logique d’universalisme"],
       ["Régime corporatiste", "le système professionnel, selon une logique d’assurance sociale"],
       ["Régime familialiste", "la famille, complétée par des dispositifs publics mixtes"]],
  exp="The Three Worlds of Welfare Capitalism (1990) distingue trois régimes, "
      "complétés ensuite par un quatrième, familialiste ou méditerranéen. Ce "
      "sont des idéaux-types : les systèmes réels combinent des "
      "caractéristiques de plusieurs modèles. La typologie explique pourquoi "
      "l’harmonisation sociale européenne est si difficile : les pays ne "
      "partagent pas la même conception de la protection.")

q('c29-08', 'comprendre', 'qcm',
  "Que mesure la démarchandisation chez Esping-Andersen ?",
  'Démarchandisation',
  opts=["Le poids des entreprises publiques dans l’économie",
        "La part des biens échangés hors du marché",
        "La capacité de la protection sociale à permettre de satisfaire ses besoins sans dépendre entièrement du marché du travail",
        "Le degré de protection des marchés nationaux contre les importations"],
  ans=2,
  exp="Plus la démarchandisation est forte, moins l’individu dépend de la "
      "vente de sa force de travail pour accéder aux biens essentiels. Le "
      "critère permet de classer les régimes selon leur générosité : élevée "
      "dans le modèle social-démocrate, faible dans le modèle libéral.",
  why=["La notion ne porte pas sur la propriété publique.",
       "Ce n’est pas une mesure des échanges non marchands.",
       "Exact : c’est l’indépendance relative à l’égard du marché du travail.",
       "La démarchandisation n’a rien à voir avec le protectionnisme "
       "commercial."])

q('c29-08', 'comprendre', 'qcm',
  "Qu’oppose la logique d’assurance sociale à la logique d’assistance ?",
  'Assurance socialeAssistance',
  opts=["L’assurance repose sur des cotisations préalables, l’assistance répond à un besoin sans exiger de cotisation",
        "L’assurance est publique, l’assistance est privée",
        "L’assurance concerne la santé, l’assistance la vieillesse",
        "L’assurance est européenne, l’assistance est nationale"],
  ans=0,
  exp="On retrouve la distinction entre modèles bismarckien et beveridgien, "
      "même si les systèmes contemporains combinent les deux logiques. Deux "
      "autres critères complètent la typologie : l’instance principale de "
      "protection — État, marché, famille ou système professionnel — et le "
      "degré de générosité.",
  why=["Exact : la contrepartie contributive distingue les deux logiques.",
       "L’assistance est très largement publique elle aussi.",
       "Les deux logiques couvrent l’ensemble des risques sociaux.",
       "La distinction n’est pas une question d’échelle institutionnelle."])

q('c29-08', 'raisonner', 'qcm',
  "Quel enchaînement décrit la concurrence socio-fiscale entre États membres ?",
  'Dumping social',
  opts=["Hausse des prélèvements dans un pays → départ des entreprises → hausse du chômage",
        "Faibles prélèvements sociaux et fiscaux dans un pays → attractivité pour les IDE → risque de délocalisation ailleurs → pression à la baisse sur les prélèvements des autres",
        "Hausse des salaires minimaux → inflation → perte de compétitivité",
        "Harmonisation sociale → hausse des coûts → gains de productivité"],
  ans=1,
  exp="L’enchaînement est celui d’une externalité : chaque État peut "
      "améliorer son attractivité individuelle tout en réduisant "
      "collectivement les capacités de financement. C’est l’une des trois "
      "raisons pour lesquelles l’harmonisation sociale reste bloquée — "
      "l’harmonisation par le haut renchérirait les coûts salariaux, d’où la "
      "réticence des pays qui en tirent un avantage.",
  why=["Ce n’est pas le mécanisme du dumping social.",
       "Exact : la concurrence se propage de proche en proche.",
       "Le cercle vicieux des monnaies faibles est un autre mécanisme.",
       "C’est l’effet recherché par l’harmonisation, non la concurrence "
       "socio-fiscale."])

q('c29-08', 'connaitre', 'qcm',
  "Que prévoit la directive européenne de 2022 sur les salaires minimaux ?",
  'salaires minimaux adéquats',
  opts=["Un salaire minimum identique dans tous les États membres",
        "La création obligatoire d’un salaire minimum légal partout",
        "L’indexation des salaires minimaux sur l’inflation européenne",
        "Des critères d’adéquation des salaires minimaux, sans imposer un montant unique"],
  ans=3,
  exp="Certains pays reposent principalement sur des conventions collectives, "
      "et la directive ne les oblige pas à créer un salaire minimum légal. "
      "L’objectif est de limiter la pauvreté laborieuse et la concurrence par "
      "les bas salaires : l’harmonisation sociale ne suppose pas "
      "l’uniformisation, mais des garanties communes.",
  why=["Les écarts de niveau de vie rendraient un montant unique "
       "inapplicable : de 620 € en Bulgarie à 2 771 € au Luxembourg.",
       "La directive respecte les systèmes conventionnels.",
       "Aucune indexation européenne n’est prévue.",
       "Exact : des critères d’adéquation, pas un montant unique."])

q('c29-08', 'comprendre', 'qcmm',
  "Quelles sont les trois dimensions de la crise de l’État-providence selon Pierre Rosanvallon ?",
  'Rosanvallon',
  opts=["Une crise de financement",
        "Une crise d’efficacité",
        "Une crise de légitimité",
        "Une crise de la représentation syndicale",
        "Une crise démographique spécifique au Sud de l’Europe"],
  ans=[0, 1, 2],
  exp="La crise de financement pose la question de la soutenabilité des "
      "dépenses, l’efficacité celle de leurs résultats, la légitimité celle du "
      "consentement à l’impôt. Le vieillissement aggrave la première, et la "
      "faiblesse de la croissance avec la concurrence socio-fiscale limite la "
      "progression des recettes.",
  why=["Exact : comment financer durablement les dépenses sociales ?",
       "Exact : ces dépenses atteignent-elles leurs objectifs ?",
       "Exact : la solidarité est-elle encore acceptée ?",
       "Faux : la représentation syndicale n’est pas l’une des trois "
       "dimensions.",
       "Faux : le vieillissement nourrit la crise de financement, il n’est "
       "pas une quatrième dimension."])

q('c29-08', 'connaitre', 'assoc',
  "Associez chaque frein à l’Europe sociale identifié par Gilles Le Garrec à son origine.",
  'Le Garrec',
  ans=[["Frein économique", "les écarts de développement et de ressources entre États membres"],
       ["Frein identitaire", "un sentiment d’appartenance européenne inégal"],
       ["Frein institutionnel", "la diversité des régimes d’État-providence"]],
  exp="Le Garrec souligne que ces trois obstacles ne sont pas "
      "insurmontables : le rattrapage des pays d’Europe centrale réduit le "
      "premier, et le renforcement de la citoyenneté européenne peut atténuer "
      "le deuxième. L’enjeu est de passer d’une solidarité entre États à une "
      "solidarité entre citoyens européens.")

q('c29-08', 'raisonner', 'courte',
  "Pourquoi la faiblesse de l’Europe sociale constitue-t-elle un problème économique, et pas seulement un problème de justice ?",
  'La faiblesse de l’Europe sociale constitue un problème',
  ans={'modele':
       "Trois raisons. D’abord, la zone euro rassemble des économies "
       "hétérogènes privées de l’instrument de change : sans mécanismes "
       "communs d’absorption, un choc asymétrique se traduit directement en "
       "chômage et en récession. Ensuite, une protection sociale insuffisante "
       "pèse sur la croissance potentielle : faibles ressources publiques, "
       "donc investissements insuffisants dans la santé, l’éducation et la "
       "formation, donc accumulation de capital humain limitée, donc "
       "productivité fragilisée — un avantage de compétitivité-prix à court "
       "terme devient un obstacle au développement à long terme. Enfin, la "
       "concurrence entre territoires exerce une pression sur les recettes "
       "publiques et rend plus difficile le financement des investissements "
       "collectifs. Magliulo parle pour cette raison, dès 1991, de la "
       "« jambe boiteuse » de l’Europe.",
       'cles': [
         {'f': ['asymetrique', 'choc', 'absorb'],
          'l': "l’absence de mécanismes d’absorption des chocs"},
         {'f': ['capital humain', 'formation', 'education', 'sante'],
          'l': "l’effet sur le capital humain"},
         {'f': ['croissance potentielle', 'productivite'],
          'l': "l’effet sur la croissance potentielle"},
         {'f': ['concurrence', 'recettes', 'socio-fiscale'],
          'l': "la pression sur les recettes publiques"}]},
  exp="L’argument est précieux : il relie la partie sociale du chapitre à la "
      "partie monétaire, puisque l’harmonisation sociale lève aussi des "
      "obstacles à la mobilité du travail, donc au critère de Mundell.")

# ========================================== c29-09 du serpent à la BCE
q('c29-09', 'connaitre', 'ordre',
  "Remettez dans l’ordre chronologique les étapes de l’intégration monétaire européenne.",
  'serpent monétaire européen',
  ans=["1971 : suspension de la convertibilité du dollar en or",
       "1972 : création du serpent monétaire européen",
       "1976 : accords de la Jamaïque, qui officialisent le flottement",
       "1979 : création du Système monétaire européen",
       "1989 : rapport Delors",
       "1992 : traité de Maastricht",
       "1999 : politique monétaire unique et euro scriptural",
       "2002 : mise en circulation des billets et pièces"],
  exp="La chronologie éclaire un paradoxe : alors que le système monétaire "
      "international évolue vers les changes flottants, les Européens "
      "cherchent à maintenir des changes fixes entre eux. Jacques Rueff "
      "l’avait annoncé dès 1949 : « L’Europe se fera par la monnaie ou ne se "
      "fera pas. »")

q('c29-09', 'comprendre', 'qcm',
  "Qu’était l’ECU dans le Système monétaire européen ?",
  'ECU (European Currency Unit)',
  opts=["La monnaie unique mise en circulation en 1979",
        "Une unité de compte constituée d’un panier pondéré de monnaies européennes, servant de référence",
        "Le nom du mécanisme de change européen",
        "Un fonds de soutien aux monnaies attaquées"],
  ans=1,
  exp="L’ECU n’est pas une monnaie en circulation mais une référence autour "
      "de laquelle les parités sont organisées. Le SME échoue néanmoins pour "
      "deux raisons : l’hétérogénéité des économies, avec des différentiels "
      "d’inflation, et la libéralisation des mouvements de capitaux, qui "
      "rend les attaques spéculatives plus coûteuses à repousser.",
  why=["Aucun billet en ECU n’a circulé.",
       "Exact : une unité de compte, un panier de monnaies.",
       "Le mécanisme de change est un dispositif distinct.",
       "L’ECU n’est pas un fonds."])

q('c29-09', 'raisonner', 'qcm',
  "Pourquoi le mark est-il devenu la monnaie forte du Système monétaire européen ?",
  'Le mark devient la monnaie forte',
  opts=["Parce que l’Allemagne disposait du plus grand excédent commercial",
        "Parce que la Bundesbank avait obtenu un droit de veto sur les parités",
        "Parce que les autres pays devaient tenir compte des décisions monétaires allemandes pour maintenir leurs parités",
        "Parce que le mark était la seule monnaie convertible en or"],
  ans=2,
  exp="L’asymétrie est le premier enseignement du SME : dans un système de "
      "changes fixes, c’est la monnaie la plus crédible qui impose son rythme "
      "monétaire aux autres. La monnaie unique y met fin en transférant la "
      "décision aux institutions de l’Eurosystème — c’est l’un des avantages "
      "macroéconomiques de l’euro.",
  why=["L’excédent allemand compte, mais ce n’est pas le mécanisme de "
       "l’asymétrie.",
       "Aucun droit de veto formel n’existait.",
       "Exact : la contrainte vient de la défense des parités.",
       "La convertibilité en or avait été suspendue en 1971."])

q('c29-09', 'raisonner', 'qcm',
  "En quoi l’union monétaire résout-elle le triangle d’incompatibilité de Mundell ?",
  'L’union monétaire permet de résoudre',
  opts=["En renonçant à la libre circulation des capitaux",
        "En renonçant à la stabilité des changes intra-européens",
        "En abandonnant la politique monétaire nationale autonome au profit d’une politique commune",
        "En maintenant les trois objectifs grâce à la coordination"],
  ans=2,
  exp="Mundell montre qu’un pays ne peut poursuivre simultanément la "
      "stabilité du change, la libre circulation des capitaux et une "
      "politique monétaire autonome. Les Européens conservent les deux "
      "premiers et sacrifient le troisième : le choix est cohérent, mais il "
      "laisse les États sans instrument monétaire face aux chocs "
      "asymétriques.",
  why=["La libre circulation des capitaux est au contraire maintenue.",
       "La monnaie unique rend les changes intra-européens irrévocablement "
       "fixes.",
       "Exact : c’est l’angle du triangle auquel les Européens renoncent.",
       "Le triangle interdit précisément de tenir les trois à la fois."])

q('c29-09', 'connaitre', 'qcmm',
  "Quels critères de convergence le traité de Maastricht fixe-t-il ?",
  'Ne pas dépasser de plus de 1,5 point',
  opts=["Une inflation ne dépassant pas de plus de 1,5 point celle des trois meilleurs États",
        "Des taux longs ne dépassant pas de plus de 2 points ceux des États de référence",
        "Une participation au mécanisme de change pendant au moins deux ans",
        "Un déficit public de référence de 3 % du PIB et une dette de 60 %",
        "Un taux de chômage inférieur à 8 % de la population active"],
  ans=[0, 1, 2, 3],
  exp="Ces critères sont tous nominaux : ils ne garantissent pas la "
      "convergence des structures productives ni des niveaux de vie. "
      "L’Espagne respectait les critères budgétaires avant 2008 tout en "
      "accumulant des fragilités financières considérables — la preuve que le "
      "tableau de bord était incomplet.",
  why=["Exact : critère d’inflation.",
       "Exact : critère de taux d’intérêt à long terme.",
       "Exact : critère de stabilité du change.",
       "Exact : les deux valeurs de référence budgétaires.",
       "Faux : aucun critère de chômage ne figure dans le traité."])

q('c29-09', 'comprendre', 'qcm',
  "Qu’est-ce qui distingue le mandat de la BCE de celui de la Réserve fédérale ?",
  'Mandat hiérarchique',
  opts=["La BCE a un mandat hiérarchique donnant la priorité à la stabilité des prix, la Fed un mandat dual",
        "La BCE a un mandat dual, la Fed un mandat hiérarchique",
        "La BCE n’a aucun objectif d’inflation chiffré",
        "Les deux banques centrales ont exactement le même mandat"],
  ans=0,
  exp="La croissance et l’emploi ne sont pas absents des préoccupations de la "
      "BCE, mais ils ne doivent pas remettre en cause l’objectif prioritaire "
      "de stabilité des prix, fixé à 2 % à moyen terme. Cette hiérarchie "
      "explique en partie la moindre réactivité de la BCE après 2008.",
  why=["Exact : hiérarchique d’un côté, dual de l’autre.",
       "Les deux mandats sont inversés dans cette proposition.",
       "La BCE vise 2 % à moyen terme.",
       "Leurs mandats diffèrent précisément sur ce point."])

q('c29-09', 'comprendre', 'vf',
  "La BCE peut acheter des obligations souveraines sur le marché secondaire, mais pas sur le marché primaire.",
  'marché secondaire',
  ans=True,
  exp="L’interdiction porte sur le financement direct des États, c’est-à-dire "
      "sur le marché primaire. La BCE peut acheter des titres déjà émis, sur "
      "le marché secondaire, dans le cadre de ses opérations de politique "
      "monétaire : c’est ce qui a rendu possibles le quantitative easing et "
      "le PEPP. Confondre les deux marchés est une erreur fréquente.",
  src="Marché primaire et marché secondaire : la distinction qui fonde la "
      "légalité du QE.")

q('c29-09', 'appliquer', 'assoc',
  "Associez chaque président de la BCE à l’élément qui caractérise son mandat.",
  'Wim Duisenberg',
  ans=[["Wim Duisenberg (1998-2003)", "la construction de la crédibilité de l’euro"],
       ["Jean-Claude Trichet (2003-2011)", "la présidence pendant la crise financière de 2008"],
       ["Mario Draghi (2011-2019)", "la crise des dettes souveraines et l’engagement à préserver l’euro"],
       ["Christine Lagarde (depuis 2019)", "la crise sanitaire et le retour de l’inflation"]],
  exp="La chronologie des présidences recoupe celle des crises : c’est "
      "précisément ce que résume la formule de Draghi du 26 juillet 2012, "
      "« whatever it takes », dont le chapitre fait l’exemple canonique du "
      "pouvoir des anticipations.")

q('c29-09', 'raisonner', 'qcm',
  "Pourquoi un taux d’intérêt élevé n’est-il pas nécessairement le signe d’une monnaie attractive ?",
  'n’est donc pas nécessairement le signe',
  opts=["Parce qu’il peut traduire une prime de risque exigée en compensation d’une inflation ou d’une dépréciation anticipée",
        "Parce que les taux d’intérêt sont fixés administrativement",
        "Parce qu’un taux élevé attire toujours les capitaux",
        "Parce que le taux d’intérêt ne dépend que de la politique budgétaire"],
  ans=0,
  exp="Le raisonnement renverse une intuition courante : la rémunération "
      "élevée est le prix du risque, non la preuve de la confiance. "
      "L’enchaînement est le suivant : inflation ou dépréciation anticipée "
      "↑ → prime de risque ↑ → taux exigés ↑ → coût du financement ↑ → "
      "investissement pénalisé.",
  why=["Exact : le taux rémunère un risque.",
       "Les taux de marché ne sont pas administrés.",
       "C’est l’intuition que le cours invite précisément à nuancer.",
       "Le taux dépend d’abord de la politique monétaire et du risque "
       "perçu."])

# ============================ c29-10 policy mix, avantages et coûts
q('c29-10', 'comprendre', 'assoc',
  "Associez chaque échelle d’analyse au régime de change et à l’instrument de stabilisation privilégié.",
  'Échelle considérée',
  ans=[["Un État membre vis-à-vis des autres membres", "changes irrévocablement fixes, donc politique budgétaire nationale"],
       ["La zone euro vis-à-vis du reste du monde", "changes flottants, donc politique monétaire commune"]],
  exp="C’est la clé du policy mix européen, directement issue du modèle de "
      "Mundell-Fleming : en changes fixes avec forte mobilité des capitaux, "
      "la politique budgétaire est efficace et la politique monétaire "
      "neutralisée ; en changes flottants, c’est l’inverse. L’organisation "
      "européenne n’est donc pas arbitraire : elle découle du régime de "
      "change propre à chaque échelle.")

q('c29-10', 'comprendre', 'qcm',
  "Pourquoi la politique budgétaire nationale est-elle l’instrument privilégié face à un choc asymétrique dans la zone euro ?",
  'Choc symétrique : choc économique',
  opts=["Parce qu’elle est moins coûteuse que la politique monétaire",
        "Parce que la BCE ne peut pas différencier son taux directeur selon les pays",
        "Parce que les traités l’imposent explicitement",
        "Parce qu’elle produit des effets plus rapides"],
  ans=1,
  exp="Un choc asymétrique frappe un pays ou un secteur particulier. La "
      "politique monétaire commune, calibrée sur la moyenne de la zone, ne "
      "peut pas y répondre : seul l’instrument resté national le peut. "
      "Inversement, un choc symétrique — 2008, 2020 — appelle une réponse "
      "monétaire commune, éventuellement complétée par des politiques "
      "budgétaires coordonnées.",
  why=["Le coût n’est pas le critère de répartition.",
       "Exact : la monnaie est commune, les situations nationales ne le sont "
       "pas.",
       "Les traités encadrent les budgets nationaux, ils n’imposent pas cette "
       "répartition.",
       "La rapidité n’est pas l’argument retenu."])

q('c29-10', 'comprendre', 'qcm',
  "Que signifie la domination monétaire (monetary dominance) ?",
  'Domination monétaire — monetary dominance',
  opts=["La politique budgétaire doit s’adapter aux exigences de la politique monétaire et de la stabilité des prix",
        "La politique monétaire doit tenir compte des besoins de financement des États",
        "La banque centrale finance directement les déficits publics",
        "La politique monétaire est décidée par les gouvernements nationaux"],
  ans=0,
  exp="La configuration inverse est la domination budgétaire : les "
      "contraintes de financement public limitent alors la politique "
      "monétaire. La construction européenne donne initialement la priorité à "
      "la domination monétaire — indépendance de la BCE, mandat "
      "hiérarchique, interdiction du financement monétaire direct.",
  why=["Exact : la politique budgétaire s’adapte.",
       "C’est la définition de la domination budgétaire.",
       "C’est précisément ce que les traités interdisent.",
       "La BCE est indépendante des gouvernements."])

q('c29-10', 'appliquer', 'qcm',
  "Comment la politique monétaire unique a-t-elle alimenté la bulle immobilière espagnole avant 2008 ?",
  'Exemple — L’Espagne avant 2008',
  opts=["Par des taux directeurs trop élevés qui ont attiré les capitaux étrangers",
        "Par des taux faibles au regard de la situation espagnole, que la BCE n’a pas relevés car l’inflation de la zone restait modérée",
        "Par un refinancement direct des banques espagnoles par la BCE",
        "Par une dépréciation volontaire de l’euro"],
  ans=1,
  exp="C’est l’illustration canonique de l’asymétrie du policy mix : "
      "l’enchaînement va des taux faibles au crédit immobilier, puis à "
      "l’investissement immobilier, à la hausse des prix des logements et au "
      "risque de bulle. La politique commune, calibrée sur la moyenne, "
      "amplifie la divergence au lieu de la corriger.",
  why=["Les taux étaient au contraire trop bas pour l’Espagne.",
       "Exact : une politique adaptée à la moyenne est inadaptée aux "
       "extrêmes.",
       "Le refinancement ordinaire n’est pas le mécanisme en cause.",
       "Aucune dépréciation volontaire n’est en jeu."])

q('c29-10', 'connaitre', 'qcmm',
  "Quels avantages microéconomiques le rapport Emerson attribue-t-il à la monnaie unique ?",
  'One Market, One Money',
  opts=["La suppression du risque de change intra-zone et des coûts de couverture",
        "Des économies d’échelle liées à l’élargissement du marché",
        "Une baisse possible des taux d’intérêt par disparition des primes de risque de change",
        "Un renforcement de la transparence des prix",
        "La suppression de toute prime de risque sur les dettes souveraines"],
  ans=[0, 1, 2, 3],
  exp="La cinquième proposition est fausse et c’est une nuance importante : "
      "les investisseurs peuvent toujours exiger une rémunération "
      "supplémentaire en raison du risque de défaut d’un État. La crise des "
      "dettes souveraines l’a montré brutalement, lorsque les spreads, "
      "quasi nuls avant 2008, se sont écartés.",
  why=["Exact : plus de couverture à payer sur les échanges intra-zone.",
       "Exact : les coûts fixes se répartissent sur davantage d’unités.",
       "Exact : la prime liée au change disparaît.",
       "Exact : la comparaison des offres est facilitée.",
       "Faux : le risque de défaut souverain subsiste."])

q('c29-10', 'appliquer', 'courte',
  "Pourquoi une dévaluation n’améliore-t-elle pas toujours le solde commercial ?",
  'Marshall-Lerner',
  ans={'modele':
       "La condition de Marshall-Lerner exige que la somme des élasticités-"
       "prix des exportations et des importations soit suffisamment élevée : "
       "les exportations doivent être assez sensibles aux prix pour que leur "
       "volume progresse, et les importations assez substituables pour que "
       "leur volume recule. Un pays spécialisé dans le haut de gamme a une "
       "faible élasticité-prix à l’exportation, puisque sa compétitivité est "
       "hors-prix. S’y ajoute la courbe en J : à court terme, le prix des "
       "importations en monnaie nationale augmente alors que les quantités "
       "n’ont pas encore réagi, donc le solde se dégrade d’abord ; il ne "
       "s’améliore qu’à moyen terme. Enfin, le cercle vicieux des monnaies "
       "faibles peut annuler le gain : dépréciation → inflation importée → "
       "coûts de production ↑ → compétitivité-prix de nouveau dégradée.",
       'cles': [
         {'f': ['elasticite', 'marshall', 'lerner', 'sensib'],
          'l': "la condition sur les élasticités"},
         {'f': ['courbe en j', 'court terme', 'degrad'],
          'l': "la courbe en J"},
         {'f': ['hors-prix', 'haut de gamme', 'gamme'],
          'l': "le cas des spécialisations haut de gamme"},
         {'f': ['inflation importee', 'cercle vicieux', 'monnaie faible'],
          'l': "le cercle vicieux des monnaies faibles"}]},
  exp="Le rappel est essentiel pour juger le coût réel de la perte de "
      "l’instrument de change : si la dévaluation est peu efficace, son "
      "abandon est moins coûteux — c’est précisément l’argument de McKinnon.")

q('c29-10', 'comprendre', 'qcm',
  "Qu’est-ce qu’une dévaluation interne ?",
  'Dévaluation interne',
  opts=["Une dévaluation décidée par la banque centrale nationale",
        "Une restauration de la compétitivité-prix par une baisse relative des coûts et des prix, sans modification du taux de change",
        "Une dépréciation de la monnaie provoquée par les marchés",
        "Une baisse du taux de change réel obtenue par l’inflation"],
  ans=1,
  exp="C’est l’ajustement de substitution dans une union monétaire : faute de "
      "pouvoir dévaluer, on comprime les salaires et les coûts. La stratégie "
      "est longue et socialement coûteuse, puisque la baisse des salaires "
      "réduit le pouvoir d’achat, donc la consommation, donc l’activité. "
      "L’ajustement peut aussi passer par la disparition des entreprises les "
      "moins compétitives : la régulation par la faillite.",
  why=["La banque centrale nationale n’a plus d’instrument de change.",
       "Exact : l’ajustement passe par les coûts internes.",
       "Une dépréciation suppose un change flottant.",
       "L’inflation dégraderait la compétitivité, non l’inverse."])

q('c29-10', 'raisonner', 'vf',
  "Dans la zone euro, un pays frappé par un choc asymétrique peut encore dévaluer sa monnaie pour restaurer sa compétitivité.",
  'sacrifice de souveraineté',
  ans=False,
  exp="L’adoption de l’euro supprime à la fois le taux directeur national et "
      "l’instrument de change. Le pays ne peut plus que recourir à la "
      "dévaluation interne, ou subir un sudden stop si les capitaux qui le "
      "finançaient se retirent. C’est le cœur du coût de l’union monétaire, "
      "et ce qui rend décisive la question des mécanismes d’ajustement de "
      "substitution.",
  src="La perte de souveraineté monétaire et de l’instrument de change.")

# ================================= c29-11 ZMO et première décennie
q('c29-11', 'connaitre', 'assoc',
  "Associez chaque auteur à son critère d’optimalité d’une zone monétaire.",
  'Robert Mundell1961',
  ans=[["Robert Mundell (1961)", "la mobilité des facteurs de production"],
       ["Ronald McKinnon (1963)", "l’ouverture et l’interdépendance commerciales"],
       ["Peter Kenen (1969)", "la diversification productive"]],
  exp="La zone euro ne respecte bien que le critère de McKinnon : le critère "
      "de Mundell est faiblement rempli, celui de Kenen partiellement. C’est "
      "la raison pour laquelle le chapitre parle d’une zone monétaire non "
      "optimale — un seul critère sur trois.")

q('c29-11', 'comprendre', 'qcm',
  "Comment la mobilité du travail absorbe-t-elle un choc asymétrique chez Mundell ?",
  'migration des travailleurs',
  opts=["En transférant des capitaux du pays en expansion vers le pays en récession",
        "En déplaçant des travailleurs du pays en récession vers le pays en expansion, ce qui réduit le chômage ici et les tensions inflationnistes là",
        "En harmonisant les salaires entre les deux pays",
        "En dévaluant la monnaie du pays en récession"],
  ans=1,
  exp="Mundell raisonne dans un cadre keynésien à prix fixes : l’ajustement "
      "passe par les quantités, donc par la mobilité, et non par les prix. "
      "Dans la zone euro, le critère est faiblement respecté : différences "
      "linguistiques et culturelles, diversité des systèmes de formation et "
      "de reconnaissance des diplômes, faible portabilité des droits sociaux.",
  why=["Mundell raisonne sur la mobilité du travail, pas sur les transferts "
       "financiers.",
       "Exact : la migration rééquilibre les deux marchés du travail.",
       "L’harmonisation salariale n’est pas le mécanisme décrit.",
       "La dévaluation est précisément l’instrument dont on est privé."])

q('c29-11', 'appliquer', 'qcm',
  "Que montre la situation grecque de 2013 sur le mécanisme de Mundell ?",
  'La crise grecque illustre les limites',
  opts=["Que la mobilité du travail a permis d’absorber le choc",
        "Qu’un chômage grec proche de 28 % a coexisté avec une Allemagne proche du plein emploi, sans mobilité suffisante pour rééquilibrer",
        "Que les travailleurs grecs ont massivement émigré vers l’Allemagne",
        "Que la Grèce a bénéficié de transferts budgétaires européens automatiques"],
  ans=1,
  exp="Le contraste est l’argument empirique le plus net contre l’optimalité "
      "de la zone : la configuration théorique de Mundell était réunie — un "
      "pays en récession, un autre proche du plein emploi — mais "
      "l’ajustement ne s’est pas produit. Ni la mobilité, ni les transferts "
      "budgétaires n’ont joué le rôle d’amortisseur.",
  why=["C’est précisément ce qui n’a pas eu lieu.",
       "Exact : la coexistence sans rééquilibrage est le constat décisif.",
       "L’émigration a existé mais est restée très insuffisante.",
       "Il n’existe pas de mécanisme fédéral automatique dans la zone euro."])

q('c29-11', 'comprendre', 'qcm',
  "Pourquoi, pour McKinnon, l’abandon du change est-il moins coûteux dans une économie très ouverte ?",
  'McKinnon considère',
  opts=["Parce qu’une économie très ouverte n’a pas de déficit commercial",
        "Parce que les capitaux y circulent plus librement",
        "Parce que la dévaluation y est peu efficace : l’inflation importée annule rapidement les gains de compétitivité",
        "Parce que ces économies sont toujours diversifiées"],
  ans=2,
  exp="Dans une économie très ouverte, la dépréciation renchérit fortement "
      "les importations, donc les coûts de production et les prix domestiques : "
      "les gains initiaux sont rapidement érodés. Si l’instrument est peu "
      "efficace, y renoncer coûte peu. C’est pourquoi les petites économies "
      "ouvertes — Estonie, Lettonie, Lituanie, Slovaquie, Croatie — ont "
      "rejoint la zone euro après 2008.",
  why=["L’ouverture ne garantit aucun équilibre commercial.",
       "La mobilité des capitaux n’est pas l’argument de McKinnon.",
       "Exact : l’inefficacité de la dévaluation réduit le coût de son "
       "abandon.",
       "Ouverture et diversification sont deux critères distincts."])

q('c29-11', 'comprendre', 'qcm',
  "Pourquoi, selon Kenen, une économie diversifiée est-elle moins vulnérable aux chocs asymétriques ?",
  'Kenen considère',
  opts=["Parce qu’un choc frappant une activité ne touche qu’une part limitée de sa production",
        "Parce qu’elle exporte davantage",
        "Parce qu’elle attire plus d’investissements directs étrangers",
        "Parce que sa productivité est plus élevée"],
  ans=0,
  exp="La crise sanitaire de 2020 l’illustre : les économies très dépendantes "
      "du tourisme ont vu leurs recettes extérieures chuter, là où des "
      "économies diversifiées ont amorti le choc. Le critère n’est que "
      "partiellement respecté dans la zone euro : les grandes économies sont "
      "diversifiées, plusieurs petites restent très spécialisées.",
  why=["Exact : la diversification dilue le choc sectoriel.",
       "Le volume d’exportations n’est pas le critère.",
       "Les IDE ne sont pas l’argument de Kenen.",
       "La diversification ne se confond pas avec le niveau de productivité."])

q('c29-11', 'raisonner', 'assoc',
  "Associez chaque thèse à la conclusion qu’elle tire de l’intégration monétaire.",
  'Frankel et Rose, 1998',
  ans=[["Frankel et Rose (1998)", "l’intégration favorise l’interdépendance, les cycles se rapprochent et l’optimalité peut devenir endogène"],
       ["Krugman (1993)", "l’intégration favorise la spécialisation territoriale, les structures divergent et la sous-optimalité se renforce"]],
  exp="L’opposition est au cœur du débat : faut-il remplir les critères avant "
      "d’entrer dans l’union, ou l’union crée-t-elle elle-même ses "
      "conditions ? Krugman mobilise la nouvelle économie géographique et les "
      "effets d’agglomération — l’exemple de la Silicon Valley — pour "
      "soutenir que l’intégration peut au contraire creuser les écarts "
      "productifs.")

q('c29-11', 'comprendre', 'qcm',
  "Que désigne l’endogénéité de l’optimalité ?",
  'Endogénéité de l’optimalité',
  opts=["Le fait qu’une zone doive remplir les critères avant d’adopter une monnaie commune",
        "Le fait que l’intégration monétaire contribue elle-même à créer les conditions de son bon fonctionnement",
        "Le fait que les critères d’optimalité varient selon les auteurs",
        "Le fait que l’optimalité dépende de la taille de la zone"],
  ans=1,
  exp="Si l’optimalité est endogène, l’argument « la zone euro n’était pas "
      "optimale en 1999 » perd de sa force : la monnaie unique accroît les "
      "échanges, donc l’interdépendance, donc la synchronisation des cycles. "
      "Krugman objecte que le même mouvement peut renforcer la "
      "spécialisation territoriale, donc l’hétérogénéité.",
  why=["C’est la thèse classique, que Frankel et Rose relativisent.",
       "Exact : l’union crée ses propres conditions.",
       "La diversité des critères est un autre sujet.",
       "La taille joue, mais ce n’est pas la définition de l’endogénéité."])

q('c29-11', 'appliquer', 'qcm',
  "Comment une inflation nationale plus forte agit-elle sur le taux d’intérêt réel dans une union monétaire ?",
  'Taux d’intérêt réel ≈',
  opts=["Elle l’augmente, ce qui freine le crédit",
        "Elle le laisse inchangé, puisque le taux nominal est commun",
        "Elle l’abaisse, ce qui stimule le crédit et nourrit de nouvelles tensions inflationnistes",
        "Elle n’a aucun effet sur le crédit"],
  ans=2,
  exp="Pour un taux nominal commun de 4 %, un pays à 1 % d’inflation a un "
      "taux réel de 3 % et un pays à 4 % un taux réel de 0 %. La politique "
      "monétaire unique est donc la plus accommodante là où l’économie est "
      "déjà la plus en tension : elle amplifie les divergences "
      "conjoncturelles au lieu de les réduire.",
  why=["Le taux réel baisse quand l’inflation monte, à taux nominal donné.",
       "Le taux nominal est commun, mais le taux réel ne l’est pas.",
       "Exact : c’est le mécanisme amplificateur de la première décennie.",
       "L’effet sur le crédit est au cœur du mécanisme."])

q('c29-11', 'raisonner', 'courte',
  "Pourquoi la première décennie de l’euro illustre-t-elle une « croissance déséquilibrée » ?",
  'G. La première décennie de l’euro',
  ans={'modele':
       "Entre 1999 et 2007, l’Irlande, l’Espagne et la Grèce connaissent un "
       "rattrapage rapide des niveaux de vie, mais il est financé de "
       "l’extérieur : l’investissement dépasse l’épargne nationale, d’où un "
       "déficit courant, selon CC = S − I. L’intégration financière rapproche "
       "les conditions d’emprunt et alimente des bulles immobilières par "
       "l’accélérateur financier — taux faibles, crédit, prix des logements, "
       "valeur des garanties, nouveaux crédits. La politique monétaire unique "
       "amplifie le mouvement, puisque l’inflation plus forte au Sud y abaisse "
       "le taux réel. Les salaires progressent plus vite que la productivité, "
       "donc les coûts salariaux unitaires augmentent et la compétitivité-prix "
       "se dégrade, pendant que l’Allemagne et les Pays-Bas accumulent des "
       "excédents par la modération salariale, dont les réformes Hartz sont "
       "l’illustration. Le paradoxe : convergence des niveaux de vie, "
       "divergence des structures productives. L’intégration financière "
       "finance les déséquilibres sans les résorber.",
       'cles': [
         {'f': ['cc = s', 'deficit courant', 'epargne', 'exterieur'],
          'l': "un rattrapage financé de l’extérieur"},
         {'f': ['accelerateur', 'bulle', 'immobili'],
          'l': "les bulles immobilières"},
         {'f': ['cout salarial unitaire', 'productivite', 'salaire'],
          'l': "la dégradation des coûts salariaux unitaires"},
         {'f': ['hartz', 'moderation', 'excedent', 'nord'],
          'l': "la modération salariale au Nord"},
         {'f': ['divergence', 'structure', 'paradoxe'],
          'l': "la divergence des structures productives"}]},
  exp="Ce raisonnement est la charnière du chapitre : il explique pourquoi la "
      "crise de 2008, choc symétrique, s’est transformée en crise asymétrique "
      "de la zone euro.")

# ====================== c29-12 crise des dettes souveraines
q('c29-12', 'comprendre', 'ordre',
  "Remettez dans l’ordre l’enchaînement qui transforme la crise des subprimes en crise des dettes souveraines.",
  'La crise des subprimes constitue initialement',
  ans=["Des crédits immobiliers risqués alimentent une hausse des prix des logements",
       "La remontée des taux provoque des défauts de remboursement et un retournement immobilier",
       "La baisse des prix réduit la valeur des garanties et provoque des pertes bancaires",
       "La crise bancaire contracte le crédit et se transmet à l’économie réelle",
       "La récession joue en effet de ciseaux sur les finances publiques",
       "Les sauvetages bancaires transfèrent une partie des pertes privées vers les États",
       "La dette publique augmente et le ratio d’endettement progresse encore plus vite"],
  exp="L’enchaînement est décisif en dissertation : la crise des dettes "
      "souveraines ne résulte pas seulement d’une indiscipline budgétaire, "
      "mais de la transformation d’une crise de l’endettement privé en crise "
      "de l’endettement public. L’Espagne en est la preuve : sa dette "
      "publique passe de 60 % du PIB en 2000 à 36 % en 2007.")

q('c29-12', 'comprendre', 'qcm',
  "Qu’est-ce que l’effet de ciseaux budgétaire ?",
  'Effet de ciseaux budgétaire',
  opts=["Une hausse des dépenses publiques décidée en période de croissance",
        "La dégradation du solde public résultant simultanément d’une hausse des dépenses et d’une baisse des recettes",
        "L’écart entre le déficit prévu et le déficit constaté",
        "La différence entre dette brute et dette nette"],
  ans=1,
  exp="En récession, les allocations chômage et les prestations sociales "
      "augmentent pendant que les recettes de TVA et l’impôt sur les "
      "bénéfices diminuent : le solde se dégrade des deux côtés à la fois. "
      "Ces stabilisateurs automatiques amortissent le choc sans nouvelle "
      "décision, mais au prix d’un déficit.",
  why=["Une relance discrétionnaire n’est pas un effet de ciseaux.",
       "Exact : les deux lames se referment sur le solde public.",
       "C’est un écart de prévision, non un effet de ciseaux.",
       "La distinction brut/net est un autre sujet."])

q('c29-12', 'appliquer', 'qcm',
  "Que montre le cas espagnol sur la pertinence des critères de Maastricht ?",
  'Dette publique en 2007',
  opts=["Que l’Espagne a violé les critères budgétaires dès 2000",
        "Qu’un pays peut respecter les critères budgétaires tout en accumulant des fragilités financières : dette publique à 36 % du PIB en 2007, mais dette privée en forte hausse et déficit courant proche de 10 %",
        "Que les critères budgétaires étaient trop stricts",
        "Que la dette privée espagnole était négligeable"],
  ans=1,
  exp="C’est l’argument qui justifie l’élargissement de la surveillance "
      "européenne à partir de 2011, avec la procédure concernant les "
      "déséquilibres macroéconomiques : endettement privé, solde courant et "
      "position extérieure nette entrent dans le tableau de bord, car les "
      "seuls critères budgétaires ne voyaient pas venir la crise espagnole.",
  why=["L’Espagne respectait au contraire les critères budgétaires.",
       "Exact : les critères budgétaires ne captaient pas le risque réel.",
       "La question n’est pas la sévérité mais l’incomplétude des critères.",
       "La dette privée a au contraire fortement augmenté."])

q('c29-12', 'connaitre', 'qcm',
  "Quels déséquilibres courants la zone euro présente-t-elle en 2007 ?",
  '7,4',
  opts=["Un excédent allemand d’environ 7,4 % du PIB, un déficit espagnol proche de 10 % et un déficit grec proche de 15 %",
        "Un déficit allemand et des excédents au Sud",
        "Des soldes courants équilibrés dans toute la zone",
        "Un excédent allemand de 2 % et un déficit espagnol de 3 %"],
  ans=0,
  exp="Les excédents du Nord financent les déficits du Sud : l’épargne "
      "supérieure à l’investissement au Nord dégage des capacités de "
      "financement dirigées vers le Sud. Le flux bénéficie initialement aux "
      "deux groupes, mais sa soutenabilité dépend de l’usage des capitaux — "
      "investissements productifs ou immobilier.",
  why=["Exact : ce sont les ordres de grandeur de 2007.",
       "C’est l’inverse de la réalité observée.",
       "Les déséquilibres étaient au contraire considérables.",
       "Les ordres de grandeur sont très sous-estimés."])

q('c29-12', 'comprendre', 'qcm',
  "Qu’est-ce qu’un sudden stop ?",
  'Le sudden stop transforme',
  opts=["Un arrêt brutal de la production industrielle",
        "Une interruption brutale des entrées de capitaux étrangers qui finançaient l’économie",
        "Un gel des salaires décidé par les pouvoirs publics",
        "L’arrêt des achats de titres par la banque centrale"],
  ans=1,
  exp="Le mécanisme est redoutable par sa simultanéité : les pays "
      "périphériques font face à des besoins de financement accrus — la "
      "dégradation du solde public creuse le besoin, selon CC = (S privée − I) "
      "+ (T − G) — au moment même où les capitaux étrangers se retirent. "
      "Avant 2008, les investisseurs jugeaient les dettes souveraines de la "
      "zone presque équivalentes ; la crise fait réapparaître la hiérarchie "
      "des risques.",
  why=["Le terme désigne un phénomène financier, non industriel.",
       "Exact : l’arrêt des entrées de capitaux.",
       "Aucun rapport avec les salaires.",
       "L’arrêt des achats de titres est le tapering, autre chose."])

q('c29-12', 'appliquer', 'courte',
  "Expliquez l’effet boule de neige de la dette et le cercle vicieux banques-États.",
  'L’effet boule de neige et le cercle vicieux',
  ans={'modele':
       "L’effet boule de neige se lit dans la relation : variation du ratio de "
       "dette ≈ (i − g) × d − solde primaire. Lorsque le taux d’intérêt "
       "nominal moyen i dépasse le taux de croissance nominal g, le ratio "
       "augmente mécaniquement, même à solde primaire équilibré. "
       "L’enchaînement s’auto-entretient : défiance des investisseurs → primes "
       "de risque ↑ → coût du refinancement ↑ → charge d’intérêt ↑ → dette ↑ "
       "→ nouvelles inquiétudes. Le ratio grec passe ainsi d’environ 126 % du "
       "PIB en 2009 à plus de 180 % en 2019. Le cercle vicieux banques-États "
       "s’y greffe : la hausse du risque souverain fait baisser le prix des "
       "obligations publiques détenues par les banques, ce qui fragilise leur "
       "solvabilité ; or des difficultés bancaires appellent de nouvelles "
       "interventions publiques, donc alourdissent les engagements de l’État, "
       "donc relèvent le risque souverain. Les deux dynamiques expliquent "
       "pourquoi l’annonce de Draghi du 26 juillet 2012 a suffi à faire "
       "refluer les spreads : les anticipations étaient autoréalisatrices.",
       'cles': [
         {'f': ['i − g', 'i-g', 'taux superieur', 'croissance'],
          'l': "la condition i > g"},
         {'f': ['prime de risque', 'refinancement', 'charge'],
          'l': "l’auto-entretien par la charge d’intérêt"},
         {'f': ['banque', 'obligation', 'solvabilite'],
          'l': "le cercle vicieux banques-États"},
         {'f': ['draghi', 'anticipation', 'autoreal'],
          'l': "le rôle des anticipations"}]},
  exp="C’est le mécanisme le plus rentable du chapitre en dissertation : il "
      "relie finances publiques, système bancaire et anticipations de marché "
      "en un seul enchaînement.")

q('c29-12', 'raisonner', 'vf',
  "La résorption des déficits courants des pays périphériques après 2012 prouve que leur appareil productif s’est redressé.",
  'Ajustement par le développement productif',
  ans=False,
  exp="L’ajustement est venu de la récession, non du développement "
      "productif : la contraction de la demande intérieure a fait chuter les "
      "importations. Il faut distinguer un ajustement par la productivité et "
      "la compétitivité d’un ajustement par la consommation et "
      "l’investissement comprimés. La zone euro dégage désormais un excédent "
      "courant, dont une partie finance les économies extérieures — "
      "notamment américaine — alors que ses propres besoins d’investissement "
      "sont considérables.",
  src="Ajustement par le développement productif ou par la récession : deux "
      "voies très différentes.")

q('c29-12', 'connaitre', 'qcm',
  "Quelle a été l’ampleur de la crise grecque entre 2008 et 2013 ?",
  'le PIB grec diminue',
  opts=["Une contraction du PIB d’environ 10 %",
        "Une contraction du PIB d’environ 25 %, la production restant ensuite environ 20 % inférieure à son niveau de 2008",
        "Une stagnation du PIB sans contraction",
        "Une contraction de 25 % suivie d’un retour complet au niveau de 2008"],
  ans=1,
  exp="L’ordre de grandeur est comparable à celui d’une grande dépression. Il "
      "donne la mesure du coût de l’ajustement sans dévaluation possible : "
      "chômage de 9,5 % en 2009 à 27,6 % en 2014, taux de pauvreté de 32,3 % "
      "en 2012, production industrielle en baisse d’environ 30,4 % entre 2009 "
      "et 2013.",
  why=["L’ampleur réelle est bien supérieure.",
       "Exact : une contraction d’un quart, sans retour au niveau initial.",
       "Il y a eu contraction massive, non stagnation.",
       "La production n’est pas revenue à son niveau de 2008."])

# ====================== c29-13 austérité et multiplicateurs
q('c29-13', 'comprendre', 'qcm',
  "Que signifie qu’une politique budgétaire est procyclique ?",
  'Politique contracyclique',
  opts=["Qu’elle amplifie le cycle : relance en expansion ou rigueur en récession",
        "Qu’elle atténue le cycle en agissant en sens opposé",
        "Qu’elle est décidée chaque année",
        "Qu’elle suit les recommandations de la Commission européenne"],
  ans=0,
  exp="Une politique budgétaire ne se juge donc pas seulement à son caractère "
      "expansionniste ou restrictif, mais à la situation conjoncturelle dans "
      "laquelle elle intervient. En 2009, les politiques européennes sont "
      "expansionnistes en situation déprimée — contracycliques ; à partir de "
      "2010, elles deviennent restrictives alors que l’activité reste "
      "déprimée — procycliques.",
  why=["Exact : la politique va dans le sens du cycle.",
       "C’est la définition d’une politique contracyclique.",
       "L’annualité budgétaire n’a rien à voir.",
       "L’origine de la décision n’est pas le critère."])

q('c29-13', 'connaitre', 'qcm',
  "Comment Michel Aglietta résume-t-il en 2014 la politique monétaire européenne de la crise ?",
  'Aglietta',
  opts=["« Whatever it takes »",
        "« Ce n’est pas que rien n’a été fait, mais toujours trop peu, trop tard »",
        "« L’Europe se fera par la monnaie ou ne se fera pas »",
        "« Gagnant en extension, l’Europe perd en intensité »"],
  ans=1,
  exp="La formule nomme précisément le problème : non pas l’inaction, mais "
      "son calendrier et son ampleur. La BCE baisse ses taux plus tard et "
      "moins fortement que la Fed, les relève même en 2011, et n’engage un "
      "programme élargi d’achats d’actifs qu’en 2015, contre fin 2008 pour la "
      "Fed.",
  why=["C’est la formule de Draghi en juillet 2012.",
       "Exact : c’est le diagnostic d’Aglietta.",
       "C’est Jacques Rueff, en 1949.",
       "C’est François Perroux, en 1974."])

q('c29-13', 'appliquer', 'qcm',
  "Pourquoi l’appréciation de l’euro a-t-elle aggravé les difficultés des pays périphériques ?",
  '1,60 dollar',
  opts=["Parce qu’elle a renchéri les importations d’énergie",
        "Parce qu’elle a provoqué une inflation importée",
        "Parce qu’elle a renchéri les exportations européennes en devises, pénalisant surtout les pays dont la compétitivité reposait sur les prix",
        "Parce qu’elle a réduit la valeur des réserves de change"],
  ans=2,
  exp="En juillet 2008, l’euro atteint près de 1,60 dollar. L’enchaînement "
      "vient de l’écart de politique monétaire : taux américains abaissés "
      "plus vite que les taux européens → placements en euros relativement "
      "plus attractifs → demande d’euros ↑ → appréciation. Les pays dont la "
      "compétitivité est hors-prix y résistent mieux que ceux dont la "
      "compétitivité est prix.",
  why=["Une appréciation abaisse au contraire le prix des importations.",
       "Une appréciation réduit l’inflation importée.",
       "Exact : l’euro fort pénalise la compétitivité-prix.",
       "Ce n’est pas le canal retenu par le cours."])

q('c29-13', 'comprendre', 'qcm',
  "Que soutient la théorie de l’austérité expansionniste d’Alberto Alesina ?",
  'austérité expansionniste',
  opts=["Qu’une réduction des déficits peut soutenir l’activité par la confiance, la baisse des taux et la levée de l’effet d’éviction",
        "Qu’une relance budgétaire est toujours efficace en récession",
        "Que l’austérité réduit mécaniquement le ratio de dette",
        "Que les multiplicateurs budgétaires sont supérieurs à l’unité"],
  ans=0,
  exp="L’enchaînement supposé : déficit ↓ → confiance dans la soutenabilité "
      "↑ → taux d’intérêt ↓ → coût du financement privé ↓ → investissement "
      "privé ↑. L’équivalence ricardienne de Barro (1974) renforce "
      "l’argument : si les ménages anticipent les impôts futurs, ils "
      "épargnent la relance, et le multiplicateur est faible. Ces résultats "
      "reposent sur des hypothèses fortes quant aux anticipations et aux "
      "contraintes financières des ménages.",
  why=["Exact : c’est le mécanisme de l’austérité expansionniste.",
       "C’est la position keynésienne, qu’Alesina conteste.",
       "C’est précisément ce que Blanchard et Leigh réfutent.",
       "Alesina suppose au contraire des multiplicateurs faibles."])

q('c29-13', 'raisonner', 'qcm',
  "Qu’établissent Olivier Blanchard et Daniel Leigh en 2013 ?",
  'Blanchard et Leigh',
  opts=["Que l’austérité a été trop timide en Europe",
        "Que les multiplicateurs budgétaires utilisés pour calibrer l’austérité avaient été sous-estimés, d’où des effets récessifs plus forts que prévu",
        "Que l’équivalence ricardienne est vérifiée empiriquement",
        "Que les multiplicateurs sont toujours inférieurs à 0,5"],
  ans=1,
  exp="Le multiplicateur dépend de la conjoncture : en récession, le nombre "
      "de ménages financièrement contraints augmente, donc la propension "
      "marginale à consommer un revenu supplémentaire s’élève, donc le "
      "multiplicateur k = 1 / (1 − c + m) est plus grand. Avec un "
      "multiplicateur de 1,5, une coupe de 10 milliards coûte 15 milliards de "
      "PIB, contre 5 avec un multiplicateur de 0,5.",
  why=["Leur conclusion est l’inverse.",
       "Exact : des multiplicateurs sous-estimés, donc une austérité "
       "sous-calibrée.",
       "Leurs travaux affaiblissent au contraire cette hypothèse.",
       "Ils montrent que le multiplicateur varie avec la conjoncture."])

q('c29-13', 'appliquer', 'qcm',
  "Quelle est la part de la dette grecque détenue par le FESF en juillet 2015 ?",
  'Créanciers de la Grèce',
  opts=["Environ 10 %",
        "Environ 25 %",
        "Environ 44 %",
        "Environ 70 %"],
  ans=2,
  exp="Sur 321,7 milliards d’euros, le FESF en détient 141,8. La crise a donc "
      "transformé la structure des créanciers : les créanciers privés ne "
      "pèsent plus que 30 milliards. Le mécanisme est celui d’un financement "
      "collectif à taux plus bas que celui qu’obtiendrait le pays seul, assorti "
      "d’une conditionnalité.",
  why=["La part est nettement supérieure.",
       "C’est inférieur à la part réelle.",
       "Exact : environ 44 % de la dette grecque.",
       "C’est surestimé : il faut y ajouter les prêts bilatéraux, le FMI et "
       "la BCE."])

q('c29-13', 'comprendre', 'assoc',
  "Associez chaque dispositif européen d’assistance financière à sa caractéristique.",
  'Fonds européen de stabilité financière',
  ans=[["FESF (2010)", "dispositif temporaire, capacité de prêt de 440 milliards d’euros"],
       ["MES (2012)", "dispositif permanent, capacité maximale de prêt de 500 milliards d’euros"]],
  exp="Le MES est un filet de sécurité financière régional, l’un des niveaux "
      "du filet mondial aux côtés des réserves de change, des lignes de swap "
      "et du FMI. Son apport est réel ; sa limite est la conditionnalité, qui "
      "a imposé aux pays aidés une austérité aggravant leur récession.")

q('c29-13', 'raisonner', 'courte',
  "Quels enseignements le chapitre tire-t-il des erreurs du policy mix européen ?",
  'Trois enseignements doivent être tirés',
  ans={'modele':
       "Trois. D’abord, ne pas sous-estimer les multiplicateurs budgétaires en "
       "récession : un multiplicateur élevé signifie qu’une coupe coûte cher "
       "en activité, et Blanchard et Leigh ont montré que la calibration "
       "européenne était erronée. Ensuite, ne pas imposer une consolidation "
       "trop sévère et trop précoce : le calendrier compte autant que "
       "l’ampleur, car récession → déficit ↑ → austérité prématurée → demande "
       "↓ → récession prolongée → finances publiques durablement fragilisées. "
       "Il faut de surcroît éviter la synchronisation, puisque des "
       "consolidations simultanées réduisent les débouchés intra-européens de "
       "chacun. Enfin, mettre en place des politiques monétaires plus "
       "réactives : une intervention tardive laisse la crise de confiance "
       "s’installer. L’OFCE montre qu’entre 1999 et 2023, les États-Unis ont "
       "mené un policy mix plus expansionniste et plus contracyclique, au prix "
       "d’une dette plus élevée et d’une inflation moyenne plus forte.",
       'cles': [
         {'f': ['multiplicateur', 'sous-estim'],
          'l': "les multiplicateurs sous-estimés"},
         {'f': ['calendrier', 'precoce', 'graduel', 'lisse'],
          'l': "le calendrier de la consolidation"},
         {'f': ['synchronis', 'simultan', 'debouche'],
          'l': "le risque de consolidations synchronisées"},
         {'f': ['reactiv', 'monetaire', 'tardive'],
          'l': "la réactivité monétaire"}]},
  exp="Ces enseignements expliquent directement le revirement de 2020 : "
      "intervention monétaire immédiate, clause dérogatoire, plan de relance "
      "commun.")

q('c29-13', 'raisonner', 'vf',
  "Une politique d’austérité réduit nécessairement le ratio de dette publique.",
  'Si le PIB diminue fortement',
  ans=False,
  exp="Le ratio est un quotient : si l’austérité fait chuter le dénominateur "
      "plus vite que le numérateur, il augmente. C’est le paradoxe de "
      "l’austérité autodestructrice, que la Grèce illustre — dette à plus de "
      "180 % du PIB en 2019 malgré des années de consolidation. "
      "L’enchaînement : dépenses ↓ ou prélèvements ↑ → demande ↓ → production "
      "↓ → chômage ↑ → recettes fiscales fragilisées.",
  src="Le ratio de dette peut augmenter malgré l’assainissement budgétaire.")
