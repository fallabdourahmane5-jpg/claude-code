# -*- coding: utf-8 -*-
"""Quiz IA — chapitre 9 de deuxième année, troisième lot.

Sous-parties c29-14 à c29-18 : le tournant de 2020, la réforme des règles
budgétaires, l’optimalité et la sortie de l’euro, le constat et les causes du
décrochage, les réponses européennes et la question de la puissance.
"""

from cm_base import trouver
from don29_sp import SP

Q = []
_N = [0]
_DEB = {s['cle']: s['a'] for s in SP['29']}


def q(sp, niv, typ, texte, ancre, depuis=None, **kw):
    _N[0] += 1
    d = {'id': 'ch29-s%03d' % _N[0], 'ch': 29, 'sp': sp, 'niv': niv,
         'type': typ, 'q': texte,
         'b': trouver('29', ancre, _DEB[sp] if depuis is None else depuis)}
    d.update(kw)
    Q.append(d)
    return d


# ================================ c29-14 le tournant de 2020
q('c29-14', 'connaitre', 'qcm',
  "Que surveille la procédure concernant les déséquilibres macroéconomiques, créée en 2011 ?",
  'Procédure concernant les déséquilibres',
  opts=["Les seuls déficits publics et la dette publique",
        "L’inflation et les taux d’intérêt à long terme",
        "Des déséquilibres plus larges : solde courant, position extérieure nette, endettement privé, en plus des indicateurs budgétaires",
        "Le respect de l’État de droit par les États membres"],
  ans=2,
  exp="La crise espagnole avait montré qu’un pays pouvait respecter les "
      "critères budgétaires tout en accumulant des fragilités financières "
      "considérables. L’élargissement du tableau de bord est donc "
      "l’enseignement direct de 2008-2012 : les déséquilibres privés et "
      "extérieurs précèdent souvent les déséquilibres publics.",
  why=["C’est le périmètre ancien, jugé insuffisant.",
       "Ce sont des critères de Maastricht, pas la PDM.",
       "Exact : la surveillance devient macroéconomique et non plus seulement "
       "budgétaire.",
       "La conditionnalité liée à l’État de droit relève des financements de "
       "relance."])

q('c29-14', 'comprendre', 'qcm',
  "Quels sont les seuils d’alerte historiques du tableau de bord pour le solde courant ?",
  'Seuil d’alerte du tableau de bord',
  opts=["−4 % du PIB pour un déficit, +6 % pour un excédent",
        "−3 % du PIB pour un déficit, +3 % pour un excédent",
        "−6 % du PIB pour un déficit, +4 % pour un excédent",
        "−4 % du PIB pour un déficit, sans seuil pour les excédents"],
  ans=0,
  exp="L’asymétrie est révélatrice : il est plus facile d’être excédentaire "
      "sans alerte que déficitaire. Or un excédent peut traduire une "
      "insuffisance de la demande intérieure ou de l’investissement "
      "domestique — épargne élevée + investissement insuffisant → excédent "
      "courant → capacité de financement dirigée vers le reste du monde. Les "
      "deux déséquilibres sont les deux faces d’un même problème.",
  why=["Exact : 4 % et 6 %, des seuils asymétriques.",
       "Ce sont des valeurs budgétaires, non courantes.",
       "Les deux seuils sont inversés.",
       "Un seuil existe bien pour les excédents."])

q('c29-14', 'comprendre', 'assoc',
  "Associez chaque grandeur à ce qu’elle mesure.",
  'Position extérieure nette (PEN)',
  ans=[["Solde courant", "un flux mesuré sur une période, qui indique une capacité ou un besoin de financement"],
       ["Position extérieure nette", "un stock mesuré à une date donnée : actifs financiers extérieurs moins engagements extérieurs"]],
  exp="Des déficits courants répétés dégradent la position extérieure nette, "
      "toutes choses égales par ailleurs ; mais celle-ci dépend aussi des "
      "effets de valorisation — variations des cours et des changes. Le seuil "
      "d’alerte européen est fixé à −35 % du PIB.")

q('c29-14', 'comprendre', 'qcm',
  "Pourquoi la crise sanitaire se distingue-t-elle des grandes crises économiques contemporaines ?",
  'Choc exogène',
  opts=["Parce qu’elle n’a touché que la demande",
        "Parce qu’elle n’a touché que l’offre",
        "Parce qu’elle ne résulte pas de l’accumulation de déséquilibres économiques : c’est un choc exogène, négatif d’offre et de demande à la fois",
        "Parce qu’elle a épargné les finances publiques"],
  ans=2,
  exp="Confinements et restrictions empêchent simultanément de consommer et "
      "de produire. Cette double dimension explique l’ampleur de la "
      "contraction et la forme en V de la reprise : au deuxième trimestre "
      "2020, le PIB chute d’environ 14 % dans la zone euro, 18 % en France et "
      "22 % en Espagne, contre 6 % en Lituanie.",
  why=["La production a été empêchée, pas seulement la consommation.",
       "La consommation a été empêchée, pas seulement la production.",
       "Exact : un choc exogène touchant l’offre et la demande.",
       "Les finances publiques ont été lourdement sollicitées."])

q('c29-14', 'appliquer', 'vf',
  "Une forte hausse du PIB après une contraction brutale signifie que l’économie a retrouvé son niveau initial.",
  'Une augmentation rapide du PIB après une forte contraction',
  ans=False,
  exp="Une chute de 20 % suivie d’un rebond de 20 % ne ramène pas au point de "
      "départ, puisque le rebond s’applique à une base plus faible : 100 × "
      "0,8 × 1,2 = 96. La forme en V dit la vitesse du rebond, pas le retour "
      "au niveau d’avant-crise. L’erreur est fréquente dans les copies.",
  src="Une variation en pourcentage dépend de la base sur laquelle elle "
      "s’applique.")

q('c29-14', 'connaitre', 'qcm',
  "Quelle enveloppe totale le PEPP atteint-il en décembre 2020 ?",
  'PEPP : programme temporaire',
  opts=["750 milliards d’euros",
        "1 350 milliards d’euros",
        "1 850 milliards d’euros",
        "5 000 milliards d’euros"],
  ans=2,
  exp="Annoncé le 18 mars 2020 à 750 milliards, le programme est porté à "
      "1 350 milliards le 4 juin, puis à 1 850 milliards le 10 décembre. La "
      "rapidité contraste avec la mise en œuvre tardive du quantitative "
      "easing après 2008 : la BCE a tiré l’enseignement d’Aglietta — ni trop "
      "peu, ni trop tard.",
  why=["C’est l’enveloppe initiale de mars 2020.",
       "C’est l’enveloppe de juin 2020.",
       "Exact : 1 850 milliards d’euros au total.",
       "C’est l’ordre de grandeur des achats nets cumulés de l’Eurosystème à "
       "fin mai 2023."])

q('c29-14', 'raisonner', 'qcm',
  "En quoi la flexibilité des achats du PEPP est-elle décisive ?",
  'flexibilité des achats de titres',
  opts=["Elle permet à la BCE d’acheter des actions d’entreprises",
        "Elle permet d’adapter la répartition des achats entre pays, afin de contenir les spreads et d’éviter la fragmentation financière",
        "Elle autorise la BCE à financer directement les États",
        "Elle permet de suspendre les achats à tout moment"],
  ans=1,
  exp="L’enchaînement : achats d’obligations italiennes ↑ → demande de titres "
      "↑ → prix ↑ → rendement ↓ → spread avec l’Allemagne ↓. L’enjeu n’est "
      "pas de financer les États mais de préserver la transmission de la "
      "politique monétaire : si les conditions de financement divergent "
      "fortement, un même taux directeur n’a plus le même effet partout.",
  why=["Le programme porte sur des titres de dette.",
       "Exact : la répartition des achats contient la fragmentation.",
       "Les achats ont lieu sur le marché secondaire.",
       "La flexibilité porte sur la répartition, non sur l’arrêt."])

q('c29-14', 'connaitre', 'qcm',
  "Qu’a permis l’activation de la clause dérogatoire générale du Pacte de stabilité le 20 mars 2020 ?",
  'Clause dérogatoire générale',
  opts=["La suspension définitive des règles budgétaires européennes",
        "L’autorisation pour les États de s’écarter temporairement de leurs obligations d’ajustement budgétaire",
        "La mutualisation des dettes publiques nationales",
        "Le financement direct des États par la BCE"],
  ans=1,
  exp="C’est la première activation de cette clause. Elle rend possible "
      "l’intervention budgétaire massive des États : en 2020 et 2021, les "
      "mesures d’urgence et de relance atteignent des ordres de grandeur sans "
      "rapport avec 2008-2009 — 3,4 puis 4,1 % du PIB en Allemagne, 3,1 puis "
      "3,4 % en France.",
  why=["La suspension est temporaire, non définitive.",
       "Exact : une dérogation temporaire aux obligations d’ajustement.",
       "NextGenerationEU emprunte en commun, mais ne mutualise pas les dettes "
       "nationales.",
       "L’interdiction du financement monétaire direct reste en vigueur."])

q('c29-14', 'comprendre', 'qcm',
  "Qu’est-ce qui distingue les politiques de 2020 d’une relance keynésienne classique ?",
  'Politique de relance traditionnelle',
  opts=["Elles visaient d’abord à préserver les capacités productives plutôt qu’à stimuler immédiatement la demande",
        "Elles étaient entièrement financées par l’emprunt européen",
        "Elles ne concernaient que les ménages",
        "Elles reposaient uniquement sur des baisses d’impôts"],
  ans=0,
  exp="Aides directes, reports de charges, prêts garantis par l’État, "
      "activité partielle : l’objectif est de mettre l’économie sous "
      "protection pour faciliter son redémarrage. Stimuler la demande pendant "
      "un confinement aurait été vain, puisque la consommation était "
      "administrativement empêchée. Il faut donc distinguer les mesures "
      "d’urgence des mesures de relance proprement dites.",
  why=["Exact : préserver l’offre avant de stimuler la demande.",
       "L’essentiel des mesures d’urgence reste national.",
       "Les entreprises en sont les premières bénéficiaires.",
       "Les instruments sont bien plus variés."])

q('c29-14', 'connaitre', 'qcm',
  "Comment se répartissent les 750 milliards d’euros de NextGenerationEU ?",
  'Subventions390 milliards',
  opts=["500 milliards de subventions et 250 milliards de prêts",
        "390 milliards de subventions, soit 52 %, et 360 milliards de prêts, soit 48 %",
        "750 milliards de prêts uniquement",
        "750 milliards de subventions uniquement"],
  ans=1,
  exp="La distinction est essentielle : les prêts doivent être remboursés par "
      "les États bénéficiaires, les subventions sont des transferts qui ne "
      "sont pas remboursés individuellement. C’est cette part en subventions "
      "qui fait de 2020 un tournant — jamais l’Union n’avait emprunté en "
      "commun à cette échelle pour transférer des ressources.",
  why=["La répartition est presque équilibrée, pas de 2 pour 1.",
       "Exact : 390 milliards et 360 milliards.",
       "Près de la moitié sont des subventions.",
       "Près de la moitié sont des prêts."])

q('c29-14', 'raisonner', 'courte',
  "Pourquoi le plan de relance de 2020 constitue-t-il un tournant dans la construction budgétaire européenne ?",
  'constitue un tournant pour trois raisons',
  ans={'modele':
       "Pour trois raisons. La clause dérogatoire générale du Pacte de "
       "stabilité est activée pour la première fois, ce qui libère les "
       "budgets nationaux. L’Union emprunte en commun à grande échelle, ce "
       "qu’elle n’avait jamais fait, et une partie des fonds — 390 milliards "
       "sur 750 — prend la forme de subventions, donc de transferts et non de "
       "prêts. Enfin, les financements sont conditionnés à des "
       "transformations structurelles : au moins 37 % des crédits de la "
       "Facilité pour la reprise et la résilience aux objectifs climatiques, "
       "20 % à la transition numérique. Le plan dépasse ainsi la distinction "
       "traditionnelle de Musgrave entre stabilisation et allocation : il "
       "soutient l’activité à court terme tout en transformant les structures "
       "productives à long terme, donc la croissance potentielle. L’octroi "
       "des fonds est également l’occasion de réaffirmer l’État de droit, "
       "comme l’illustrent les cas polonais et hongrois.",
       'cles': [
         {'f': ['clause derogatoire', 'premiere fois', 'psc'],
          'l': "la première activation de la clause dérogatoire"},
         {'f': ['emprunt', 'commun', 'subvention', 'transfert'],
          'l': "l’emprunt commun et la part de subventions"},
         {'f': ['37', '20', 'climat', 'numerique', 'conditionn'],
          'l': "la conditionnalité structurelle"},
         {'f': ['musgrave', 'conjoncturel', 'structurel', 'potentielle'],
          'l': "le dépassement de la distinction conjoncturel / structurel"}]},
  exp="C’est le contraste décisif avec 2010-2012 : à une politique monétaire "
      "tardive et à une austérité synchronisée répond une BCE immédiatement "
      "accommodante et un plan européen de relance.")

q('c29-14', 'appliquer', 'qcm',
  "Quels pays sont les principaux bénéficiaires des subventions de NextGenerationEU ?",
  'Subventions selon les estimations initiales',
  opts=["L’Allemagne et la France, en raison de leur poids économique",
        "L’Italie et l’Espagne, particulièrement touchées par la crise sanitaire",
        "La Pologne et la Hongrie",
        "Les pays frugaux, pour compenser leur contribution"],
  ans=1,
  exp="L’Italie reçoit environ 82 milliards d’euros et l’Espagne 77, devant "
      "la France avec 39, la Pologne 38 et l’Allemagne 29. La répartition "
      "obéit donc à une logique de solidarité, non de poids économique : "
      "c’est ce qui a rendu la négociation de juillet 2020 si difficile — "
      "cinq jours de discussions.",
  why=["La répartition ne suit pas le poids économique.",
       "Exact : les pays les plus touchés sont les plus aidés.",
       "La Pologne reçoit 38 milliards, loin derrière l’Italie.",
       "Les contributeurs nets ne sont pas les principaux bénéficiaires."])

# ============================== c29-15 règles budgétaires
q('c29-15', 'connaitre', 'qcm',
  "Sur quelles valeurs de référence les règles budgétaires européennes reposent-elles historiquement ?",
  'deux valeurs de référence',
  opts=["Un déficit public de 3 % du PIB et une dette publique de 60 % du PIB",
        "Un déficit de 5 % et une dette de 90 %",
        "Un déficit structurel de 0,5 % et une dette de 60 %",
        "Un solde primaire équilibré et une dette de 100 %"],
  ans=0,
  exp="Ces valeurs figurent dès Maastricht. Le constat est aujourd’hui "
      "sévère : en 2019, la plupart des pays respectaient le seuil de 3 % ; "
      "en 2025, plusieurs s’en écartent largement, et la dette française "
      "passe d’environ 98 % du PIB en 2019 à 116 % en 2025. D’où la question "
      "de fond : faut-il maintenir des règles que de nombreux États ne "
      "respectent pas ?",
  why=["Exact : 3 % et 60 %, les valeurs de référence.",
       "Ces valeurs ne figurent dans aucun texte européen.",
       "Le déficit structurel de 0,5 % vient du TSCG, postérieur.",
       "Aucune de ces deux valeurs n’est une référence européenne."])

q('c29-15', 'comprendre', 'assoc',
  "Associez chaque réforme de la gouvernance budgétaire à son objet.",
  'Six-Pack',
  ans=[["Six-Pack (2011)", "renforcer la surveillance budgétaire et macroéconomique"],
       ["TSCG (2012)", "introduire une règle d’équilibre structurel dans les droits nationaux"],
       ["Two-Pack (2013)", "renforcer la coordination et le contrôle des budgets nationaux"]],
  exp="La nouveauté de ces réformes est l’attention portée à la trajectoire "
      "budgétaire et non plus au seul solde d’une année : il ne suffit plus "
      "d’afficher un objectif, il faut démontrer un chemin crédible pour "
      "l’atteindre.")

q('c29-15', 'comprendre', 'qcm',
  "Qu’est-ce qui distingue le déficit structurel du déficit conjoncturel ?",
  'Déficit conjoncturelDéficit structurel',
  opts=["Le déficit structurel résulte de la conjoncture, le conjoncturel des choix politiques",
        "Le déficit conjoncturel résulte de la situation économique, le structurel subsiste indépendamment des fluctuations",
        "Le déficit structurel concerne l’État, le conjoncturel les collectivités",
        "Le déficit conjoncturel est annuel, le structurel pluriannuel"],
  ans=1,
  exp="La décomposition s’écrit : solde effectif = solde structurel + solde "
      "conjoncturel + mesures temporaires. L’intérêt de la distinction est "
      "d’éviter de sanctionner un pays pour un déficit dû à la récession : "
      "celui-ci se résorbe quand l’activité retrouve son potentiel. Le "
      "déficit structurel, lui, demeure.",
  why=["Les deux définitions sont inversées.",
       "Exact : conjoncture d’un côté, composante permanente de l’autre.",
       "La distinction ne porte pas sur le niveau d’administration.",
       "Elle ne porte pas sur l’horizon de programmation."])

q('c29-15', 'appliquer', 'qcm',
  "Qu’est-ce que l’effet de cliquet appliqué à la dette publique française ?",
  'Effet de cliquet',
  opts=["La dette augmente lors des crises sans retrouver ensuite durablement son niveau initial",
        "La dette diminue automatiquement avec la croissance",
        "La dette suit exactement le cycle économique",
        "La dette publique est plafonnée par la Constitution"],
  ans=0,
  exp="Depuis 1974, la France n’a pas connu plus de deux années successives "
      "de baisse de son ratio d’endettement. L’enchaînement : crise → déficit "
      "↑ → dette ↑ → reprise → diminution insuffisante du ratio → nouvelle "
      "crise sur un niveau plus élevé. L’exemple inverse existe pourtant : "
      "l’Allemagne a réduit son ratio de 21 points entre 2013 et 2019, la "
      "Belgique de 51 points sur sa période de désendettement.",
  why=["Exact : la hausse n’est pas suivie d’un retour durable.",
       "Ce serait nier l’effet de cliquet.",
       "Le propre du cliquet est précisément l’asymétrie du cycle.",
       "La France ne dispose pas d’un frein constitutionnel à "
       "l’endettement."])

q('c29-15', 'connaitre', 'qcm',
  "Qu’est-ce que le Schuldenbremse allemand ?",
  'Schuldenbremse',
  opts=["Un plafond de dépenses voté chaque année par le Bundestag",
        "Un mécanisme de frein à l’endettement inscrit dans la Loi fondamentale en 2009",
        "Un fonds de stabilisation des finances des Länder",
        "Une règle européenne imposée à l’Allemagne par la Commission"],
  ans=1,
  exp="C’est un dispositif constitutionnel, et non une règle européenne : "
      "l’Allemagne, la Suisse et l’Espagne disposent de tels freins, la "
      "France seulement de règles de programmation et de surveillance. La "
      "différence éclaire les débats français sur la crédibilité des "
      "trajectoires budgétaires.",
  why=["Il ne s’agit pas d’un vote annuel mais d’une règle constitutionnelle.",
       "Exact : un frein inscrit dans la Loi fondamentale.",
       "Ce n’est pas un fonds de stabilisation.",
       "C’est une décision allemande, non une contrainte européenne."])

q('c29-15', 'raisonner', 'qcmm',
  "Quelles raisons économiques justifient l’encadrement des politiques budgétaires nationales dans une union monétaire ?",
  'Quatre raisons économiques',
  opts=["Une relance peut provoquer des déséquilibres extérieurs qu’un pays sans monnaie propre ne peut corriger par le change",
        "Les difficultés budgétaires d’un pays peuvent se transmettre aux autres par contagion",
        "L’efficacité de la politique budgétaire en changes fixes peut inciter à en user excessivement",
        "L’encadrement limite le risque de domination budgétaire sur la politique monétaire",
        "L’encadrement garantit la convergence des structures productives"],
  ans=[0, 1, 2, 3],
  exp="La cinquième proposition est fausse : les règles budgétaires sont "
      "nominales et ne produisent aucune convergence structurelle — c’est "
      "précisément la critique adressée aux critères de Maastricht. Les "
      "quatre premières raisons reposent toutes sur des externalités : "
      "l’action budgétaire d’un État affecte les autres sans compensation.",
  why=["Exact : sans instrument de change, le déséquilibre extérieur devient "
       "contraignant.",
       "Exact : c’est l’externalité négative de contagion.",
       "Exact : dans Mundell-Fleming, la politique budgétaire est efficace en "
       "changes fixes.",
       "Exact : une dette élevée peut contraindre la banque centrale.",
       "Faux : aucune règle budgétaire ne produit de convergence "
       "structurelle."])

q('c29-15', 'raisonner', 'qcm',
  "En quoi consiste le comportement de passager clandestin reproché à l’Allemagne au début des années 2000 ?",
  'Passager clandestin',
  opts=["Refuser de contribuer au budget européen",
        "Mener une politique restrictive tout en bénéficiant de la demande soutenue par ses partenaires, qui achètent ses produits",
        "Ne pas respecter les critères de Maastricht",
        "Refuser l’harmonisation fiscale européenne"],
  ans=1,
  exp="L’enchaînement : relance chez les partenaires → importations de "
      "produits allemands ↑ → exportations allemandes ↑ → activité allemande "
      "soutenue sans effort budgétaire propre. Mais si tous adoptent la même "
      "stratégie, la demande européenne recule et chacun perd ses débouchés : "
      "une stratégie rationnelle individuellement devient inefficace "
      "collectivement. Un excédent public ne suffit toutefois pas à prouver "
      "un tel comportement — il faut examiner la conjoncture.",
  why=["La contribution allemande au budget est l’une des plus élevées.",
       "Exact : bénéficier de l’effort des autres sans y contribuer.",
       "Le non-respect des critères est un autre reproche.",
       "La question fiscale est distincte."])

q('c29-15', 'raisonner', 'courte',
  "Pourquoi des règles budgétaires uniformes sont-elles inadaptées à l’hétérogénéité européenne ?",
  'trop uniformes au regard de l’hétérogénéité',
  ans={'modele':
       "Les critères de 3 % et 60 % s’appliquent identiquement à des "
       "situations très différentes, alors que le déficit est un flux et la "
       "dette un stock : les croiser fait apparaître quatre configurations. "
       "Une dette élevée et un déficit important — France, Italie — cumulent "
       "un stock lourd et un besoin de financement annuel. Une dette faible "
       "mais un déficit important — Roumanie, environ 6,5 % du PIB en 2023 — "
       "peut correspondre à un rattrapage financé par l’investissement "
       "public, dont l’enchaînement est favorable : infrastructures et "
       "capital humain ↑ → productivité ↑ → croissance potentielle ↑. Une "
       "dette élevée mais un solde favorable — Grèce, Portugal — traduit un "
       "effort d’assainissement engagé. Une dette faible et un solde équilibré "
       "— Danemark, Irlande — laisse des marges de manœuvre. Une même règle "
       "produit donc des exigences économiquement incohérentes, d’où la "
       "différenciation des trajectoires introduite en 2024.",
       'cles': [
         {'f': ['flux', 'stock'],
          'l': "la distinction flux / stock"},
         {'f': ['roumanie', 'rattrapage', 'investissement public'],
          'l': "le cas d’un déficit d’investissement"},
         {'f': ['grece', 'portugal', 'assainissement'],
          'l': "le cas d’une dette élevée en voie de réduction"},
         {'f': ['trajectoire', 'differenci', '2024'],
          'l': "la différenciation des trajectoires"}]},
  exp="L’argument est au cœur du débat sur la réforme : une règle crédible "
      "doit être assez contraignante pour être respectée, assez flexible pour "
      "ne pas aggraver les récessions.")

q('c29-15', 'connaitre', 'qcm',
  "Quelle diminution annuelle minimale du ratio de dette la réforme de 2024 prévoit-elle au-delà de 90 % du PIB ?",
  'Diminution annuelle moyenne minimale',
  opts=["0,25 point de pourcentage",
        "0,5 point de pourcentage",
        "1 point de pourcentage",
        "2 points de pourcentage"],
  ans=2,
  exp="Entre 60 et 90 % du PIB, l’exigence est de 0,5 point ; au-delà de "
      "90 %, de 1 point. Attention au piège : une diminution d’un point du "
      "ratio dette/PIB n’est pas une diminution de 1 % du montant nominal de "
      "la dette. L’exigence s’apprécie en moyenne sur la période "
      "d’ajustement.",
  why=["Aucun seuil ne correspond à cette valeur.",
       "C’est l’exigence entre 60 et 90 % du PIB.",
       "Exact : 1 point au-delà de 90 % du PIB.",
       "Aucune exigence ne va jusque-là."])

q('c29-15', 'comprendre', 'qcm',
  "Pourquoi la dépense primaire nette est-elle devenue le principal indicateur de surveillance ?",
  'dépense primaire nette devient',
  opts=["Parce qu’elle est plus facile à calculer que le déficit",
        "Parce qu’elle mesure la dette brute des administrations",
        "Parce qu’elle isole ce que les gouvernements contrôlent effectivement, en excluant notamment les charges d’intérêts et la composante conjoncturelle",
        "Parce qu’elle inclut les dépenses financées par l’Union européenne"],
  ans=2,
  exp="Le déficit effectif dépend d’éléments que les gouvernements ne "
      "maîtrisent pas à court terme : une récession creuse les dépenses de "
      "chômage et réduit les recettes, une remontée des taux alourdit la "
      "charge d’intérêt. « Primaire » signifie hors charges d’intérêts, "
      "« nette » corrigée notamment des mesures discrétionnaires nouvelles en "
      "recettes. Ce n’est pas un simple agrégat de dépenses non budgétisées.",
  why=["La simplicité n’est pas la justification.",
       "C’est un indicateur de dépenses, non de dette.",
       "Exact : isoler ce qui relève des décisions du gouvernement.",
       "Certaines dépenses financées par l’Union en sont au contraire "
       "exclues."])

q('c29-15', 'raisonner', 'vf',
  "La réforme de 2024 différencie mieux les trajectoires nationales sans garantir pour autant une orientation optimale de la politique budgétaire de la zone.",
  'ne garantit pas une orientation optimale',
  ans=True,
  exp="Elle améliore la différenciation des trajectoires nationales, mais "
      "deux contradictions subsistent. La consolidation peut nourrir des "
      "tensions sociales et politiques, donc de l’incertitude, donc "
      "décourager l’investissement privé qu’elle entendait préserver. Et des "
      "consolidations nationales simultanées réduisent la demande européenne, "
      "donc les exportations intra-européennes de chacun : la somme des "
      "trajectoires nationales ne fait pas une politique budgétaire optimale "
      "pour la zone.",
  src="La réforme différencie les trajectoires sans coordonner leur somme.")

# ======================== c29-16 optimalité, sortie, fédéralisme
q('c29-16', 'connaitre', 'qcm',
  "Comment se compare le poids budgétaire européen à celui du budget fédéral américain ?",
  '1,6 % du PIB par an',
  opts=["Environ 1,6 % du PIB par an avec NextGenerationEU, contre environ 25 % du PIB aux États-Unis",
        "Environ 5 % contre 25 %",
        "Environ 1,6 % contre 10 %",
        "Les deux ensembles ont un poids comparable"],
  ans=0,
  exp="La comparaison porte sur des institutions aux compétences très "
      "différentes, mais elle illustre la faiblesse relative de la capacité "
      "européenne de stabilisation. Aux États-Unis, un État en difficulté "
      "verse automatiquement moins d’impôts fédéraux et reçoit davantage de "
      "prestations : la zone euro ne dispose d’aucun mécanisme fédéral "
      "d’ampleur comparable.",
  why=["Exact : l’écart est d’un facteur supérieur à quinze.",
       "Le budget européen est très inférieur à 5 % du PIB.",
       "Le budget fédéral américain est bien supérieur à 10 % du PIB.",
       "Les ordres de grandeur sont incomparables."])

q('c29-16', 'raisonner', 'vf',
  "Le Brexit permet de mesurer ce que coûterait une sortie de la zone euro.",
  'Conservation de la livre',
  ans=False,
  exp="Artus et Virard distinguent deux sorties. Le Royaume-Uni conservait la "
      "livre sterling et n’avait aucune monnaie à réintroduire : les auteurs "
      "jugent cette sortie gérable. Quitter l’union monétaire supposerait de "
      "réintroduire une monnaie nationale et serait potentiellement "
      "désastreux — ce qui ne signifie pas que le Brexit fut indolore, "
      "puisqu’il a coûté 6 à 8 % du PIB britannique.",
  src="Artus et Virard (2017) : Brexit et Grexit ne sont pas comparables.")

q('c29-16', 'appliquer', 'qcm',
  "Que devient une dette de 100 milliards d’euros si la nouvelle monnaie nationale se déprécie de 50 % ?",
  'Dette initiale100 milliards',
  opts=["Elle reste équivalente à 100 milliards en monnaie nationale",
        "Elle passe à 50 milliards en monnaie nationale",
        "Elle passe à 150 milliards en monnaie nationale",
        "Elle passe à 200 milliards en monnaie nationale, soit un doublement de son poids"],
  ans=3,
  exp="Avec 1 drachme = 1 euro au départ, une dépréciation de 50 % porte le "
      "taux à 2 drachmes pour 1 euro : la dette de 100 milliards d’euros vaut "
      "200 milliards de drachmes. C’est le cercle vicieux des monnaies "
      "faibles, déjà rencontré aux chapitres 7 et 8 : dépréciation → poids de "
      "la dette en devises ↑ → risque d’insolvabilité ↑. Le calcul suppose "
      "que les engagements restent libellés en euros.",
  why=["La dette est libellée en euros, son poids en monnaie nationale "
       "change.",
       "La dépréciation alourdit la dette, elle ne l’allège pas.",
       "Une dépréciation de 50 % double le poids, elle ne l’augmente pas de "
       "moitié.",
       "Exact : 200 milliards de drachmes, soit + 100 %."])

q('c29-16', 'raisonner', 'qcm',
  "Pourquoi la sortie d’un pays rendrait-elle la zone euro durablement fragile ?",
  'Prophétie autoréalisatrice',
  opts=["Parce que la BCE perdrait une banque centrale nationale",
        "Parce que l’irréversibilité de la monnaie unique cesserait d’être crédible, rendant possibles des anticipations autoréalisatrices sur d’autres pays",
        "Parce que le budget européen perdrait un contributeur",
        "Parce que les échanges intra-zone cesseraient"],
  ans=1,
  exp="L’enchaînement : anticipation d’une sortie → ventes de titres "
      "souverains → prix ↓ → rendements ↑ → coût de financement ↑ → "
      "difficultés effectives, qui valident l’anticipation initiale. C’est "
      "un risque systémique : une difficulté localisée se propage à "
      "l’ensemble du système. L’engagement de Draghi en 2012 visait "
      "précisément à rendre cette anticipation impensable.",
  why=["La question n’est pas institutionnelle mais financière.",
       "Exact : la perte d’irréversibilité ouvre la porte aux prophéties "
       "autoréalisatrices.",
       "L’enjeu budgétaire est secondaire ici.",
       "Les échanges se poursuivraient, à coûts plus élevés."])

q('c29-16', 'comprendre', 'qcm',
  "Quelle tension l’Instrument de protection de la transmission (TPI) doit-il arbitrer ?",
  'Instrument de protection de la transmission',
  opts=["Entre stabilité des prix et plein emploi",
        "Entre indépendance de la BCE et contrôle démocratique",
        "Entre préserver l’intégrité de la zone euro et limiter l’aléa moral",
        "Entre politique monétaire conventionnelle et non conventionnelle"],
  ans=2,
  exp="Si l’assistance est automatique, les États peuvent relâcher leur "
      "discipline : anticipation d’un soutien automatique → incitation à la "
      "discipline ↓ → risque d’endettement excessif ↑. D’où les critères "
      "attachés au TPI, annoncé en juillet 2022, notamment sur le respect du "
      "cadre budgétaire européen. La réduction de la dette ne répond donc pas "
      "qu’à un objectif financier : elle préserve la marge d’action de la "
      "BCE.",
  why=["Ce n’est pas l’arbitrage du TPI.",
       "La question démocratique est réelle mais distincte.",
       "Exact : intégrité de la zone contre aléa moral.",
       "Le TPI est un instrument non conventionnel, il n’arbitre pas entre "
       "les deux catégories."])

q('c29-16', 'comprendre', 'qcm',
  "Que proposent les « clubs monétaires » évoqués par Joseph Stiglitz ?",
  'clubs monétaires',
  opts=["Regrouper dans une même union monétaire des économies suffisamment homogènes, afin qu’une politique commune leur convienne",
        "Créer des monnaies parallèles dans chaque pays",
        "Confier la politique monétaire à des comités nationaux",
        "Réserver l’euro aux seuls pays fondateurs"],
  ans=0,
  exp="Stiglitz (2016) juge que la conception de la monnaie unique n’a pas "
      "tenu compte de l’hétérogénéité des économies. L’idée : hétérogénéité "
      "↓ → risque de chocs asymétriques ↓ → politique commune mieux adaptée. "
      "Sa limite est pratique : à quel ensemble la France devrait-elle "
      "appartenir ? Creel et Saraceno préfèrent dire que « l’euro a vingt ans "
      "et il s’agirait de grandir ».",
  why=["Exact : regrouper des économies homogènes.",
       "Les monnaies parallèles ne sont pas l’objet de la proposition.",
       "La politique monétaire resterait commune au sein de chaque club.",
       "Le critère est l’homogénéité, non l’ancienneté."])

q('c29-16', 'raisonner', 'qcm',
  "Comment un mécanisme fédéral modifierait-il la réponse à un choc asymétrique ?",
  'Avec un mécanisme fédéral',
  opts=["Il supprimerait les chocs asymétriques",
        "Il remplacerait la politique monétaire commune",
        "Il permettrait des transferts européens soutenant revenus et activité, au lieu d’un endettement national supplémentaire",
        "Il imposerait une dévaluation interne aux pays touchés"],
  ans=2,
  exp="Sans mécanisme fédéral : choc → activité ↓ → recettes nationales ↓ → "
      "déficit national ↑, financé par un endettement propre. Avec : "
      "transferts européens ↑ → revenus et activité soutenus → consolidation "
      "nationale moins brutale. Le budget fédéral jouerait donc le rôle d’une "
      "assurance collective, et permettrait de financer des biens publics "
      "européens dont les externalités positives dépassent les frontières.",
  why=["Aucun mécanisme budgétaire ne supprime les chocs.",
       "Il la compléterait, il ne la remplacerait pas.",
       "Exact : l’assurance collective remplace l’endettement national.",
       "C’est précisément l’ajustement qu’il permettrait d’éviter."])

q('c29-16', 'comprendre', 'qcm',
  "Pourquoi l’Europe sociale participe-t-elle du fonctionnement économique de la zone euro ?",
  'Harmonisation et coordination sociales',
  opts=["Parce qu’elle réduit les inégalités de revenus entre États membres",
        "Parce qu’elle lève des obstacles à la mobilité du travail, donc améliore l’absorption des chocs asymétriques au sens de Mundell",
        "Parce qu’elle harmonise les taux de cotisation",
        "Parce qu’elle permet de réduire les dépenses publiques"],
  ans=1,
  exp="L’enchaînement : harmonisation et coordination sociales → obstacles à "
      "la mobilité ↓ → mobilité du travail ↑ → ajustement aux chocs "
      "asymétriques facilité. L’exemple de la mobilité étudiante l’illustre : "
      "poursuivre ses études à Lille ou à Marseille est aisé ; à Varsovie ou "
      "à Lisbonne, c’est une autre affaire. L’Europe sociale n’est donc pas "
      "qu’un objectif de justice.",
  why=["La réduction des inégalités est un effet, non le mécanisme visé ici.",
       "Exact : la mobilité est la condition du critère de Mundell.",
       "L’harmonisation des cotisations n’est pas en cause.",
       "L’argument ne porte pas sur le niveau des dépenses."])

q('c29-16', 'raisonner', 'assoc',
  "Associez chaque voie pour l’avenir de la zone euro à sa principale limite.",
  'Sortie de l’euroRécupération',
  ans=[["Sortie de l’euro", "risques de crise de change, de dette et de contagion"],
       ["Maintien de l’organisation actuelle avec des correctifs", "la sous-optimalité persiste"],
       ["Approfondissement de l’intégration", "des obstacles politiques, sociaux et institutionnels"]],
  exp="Aucune voie n’est sans coût : c’est ce qui rend le débat difficile à "
      "trancher. La crise grecque a montré le coût d’une sortie ; les "
      "interventions de la BCE ont montré l’efficacité des correctifs sans "
      "résoudre l’hétérogénéité. Alfred Kammer plaide pour "
      "l’approfondissement : face aux défis extérieurs, l’intégration devient "
      "un impératif.")

# ========================= c29-17 le décrochage : constat et causes
q('c29-17', 'connaitre', 'qcm',
  "Comment le PIB par habitant de la zone euro se situe-t-il par rapport à celui des États-Unis ?",
  '85 % de celui des États-Unis',
  opts=["Il représentait environ 85 % au début des années 2000, contre 78,4 % aujourd’hui",
        "Il représentait environ 70 % au début des années 2000 et a rattrapé son retard",
        "Il a toujours été supérieur à 90 %",
        "Il est resté stable autour de 85 %"],
  ans=0,
  exp="Le décrochage se mesure donc en niveau relatif, et il s’accentue. Son "
      "moteur est un écart de rythme : entre 2000 et 2022, le PIB par "
      "habitant progresse de 0,7 % par an en France contre 1,3 % aux "
      "États-Unis. Par la règle des 70, le niveau de vie double en 54 ans "
      "là-bas, en 100 ans en France : 0,6 point d’écart annuel produit des "
      "effets considérables, par la magie des intérêts composés.",
  why=["Exact : de 85 % à 78,4 %.",
       "Il n’y a pas eu rattrapage mais décrochage.",
       "Le niveau relatif n’a pas atteint 90 % sur la période considérée.",
       "La stabilité est précisément ce que les données démentent."])

q('c29-17', 'comprendre', 'assoc',
  "Associez chaque choc chinois à la concurrence qu’il exerce sur l’industrie européenne.",
  'Premier choc chinoisSecond choc chinois',
  ans=[["Premier choc chinois, après 2001", "une concurrence reposant principalement sur de faibles coûts de production"],
       ["Second choc chinois", "une concurrence reposant davantage sur la technologie et la montée en gamme"]],
  exp="Le second choc est plus menaçant, car la Chine concurrence désormais "
      "les spécialisations historiques européennes : automobile, chimie, "
      "équipements industriels. S’y ajoute un effet de détournement : "
      "protectionnisme américain ↑ → difficultés d’accès au marché américain "
      "pour les producteurs chinois → réorientation des exportations vers "
      "l’Europe. L’excédent commercial chinois vis-à-vis de l’Union atteint "
      "environ 260 milliards d’euros fin 2025.")

q('c29-17', 'comprendre', 'vf',
  "Un pays peut présenter un niveau de productivité élevé tout en connaissant des gains de productivité faibles.",
  'distinguer le niveau de productivité',
  ans=True,
  exp="Niveau et rythme sont deux choses différentes : un pays peut avoir une "
      "productivité horaire élevée et une progression lente. C’est le cas "
      "européen — en base 100 au début de 2002, la productivité du travail "
      "progresse d’environ 45 % aux États-Unis entre 2002 et 2025, bien plus "
      "qu’en Europe. La confusion fausse tout diagnostic sur le décrochage.",
  src="Niveau de productivité et gains de productivité : deux grandeurs "
      "distinctes.")

q('c29-17', 'raisonner', 'qcmm',
  "Quels « faux coupables » du décrochage l’OFCE identifie-t-il ?",
  'faux coupables',
  opts=["La désindustrialisation",
        "La faiblesse du temps de travail européen",
        "La faiblesse des gains de productivité",
        "Le sous-investissement en recherche et développement"],
  ans=[0, 1],
  exp="La désindustrialisation est une difficulté réelle, notamment "
      "française, mais son pouvoir explicatif reste limité. Quant au temps de "
      "travail — environ 1 500 heures par an dans l’Union contre 1 800 aux "
      "États-Unis — il n’explique pas l’écart de rythme de croissance. Les "
      "deux dernières propositions sont au contraire les causes véritables : "
      "selon le rapport Draghi, les différences de productivité expliquent "
      "environ 70 % de l’écart de PIB par habitant.",
  why=["Exact : un faux coupable, selon l’OFCE.",
       "Exact : l’écart d’heures travaillées n’explique pas le décrochage.",
       "Faux : c’est la cause principale identifiée par Draghi.",
       "Faux : c’est l’une des causes véritables."])

q('c29-17', 'connaitre', 'qcm',
  "Quel écart de dépenses privées de R&D sépare l’Union européenne des États-Unis ?",
  'Dépenses privées de R&D',
  opts=["1,5 % du PIB dans l’Union contre 2,8 % aux États-Unis",
        "2,3 % contre 3,6 %",
        "1 % contre 2 %",
        "Les deux ensembles sont au même niveau"],
  ans=0,
  exp="Le point décisif est que les dépenses publiques de R&D représentent "
      "une part comparable du PIB des deux côtés : le retard européen vient "
      "donc essentiellement des entreprises. Les 2,3 % contre 3,6 % "
      "correspondent au total public et privé, à comparer à l’objectif de "
      "3 % fixé par la stratégie de Lisbonne.",
  why=["Exact : c’est l’écart sur la seule R&D privée.",
       "Ce sont les dépenses totales, publiques et privées.",
       "Les ordres de grandeur sont sous-estimés.",
       "L’écart est au contraire du simple au double sur la R&D privée."])

q('c29-17', 'raisonner', 'courte',
  "Pourquoi la compression des marges des entreprises européennes a-t-elle fragilisé leur montée en gamme ?",
  'sacrifié leurs marges',
  ans={'modele':
       "L’OFCE montre qu’entre 2000 et 2019 les entreprises européennes ont "
       "davantage comprimé leurs marges que leurs concurrentes américaines : "
       "les prix de production progressent de 1,22 % par an en Allemagne et "
       "1,26 % en France, contre 2,07 % aux États-Unis. L’enchaînement est "
       "alors défavorable : pression concurrentielle ↑ → compression des "
       "marges → capacités d’autofinancement limitées → investissements et "
       "R&D insuffisants → difficultés à monter en gamme. D’où la formule : "
       "des coûts maîtrisés, mais des gammes entravées. Le paradoxe est que "
       "la préservation de la compétitivité-prix à court terme fragilise la "
       "compétitivité hors-prix à long terme. On retrouve la relation en U "
       "inversé d’Aghion : une concurrence excessive prive l’innovation des "
       "profits qui la financent. L’autre explication tient au mauvais "
       "ciblage des aides, Aghion relevant un effet d’aubaine quand une "
       "entreprise est subventionnée pour ce qu’elle aurait fait de toute "
       "façon.",
       'cles': [
         {'f': ['1,22', '2,07', '1,26', 'prix de production'],
          'l': "les chiffres de l’OFCE"},
         {'f': ['autofinancement', 'marge', 'r&d'],
          'l': "l’effet sur le financement de l’innovation"},
         {'f': ['hors-prix', 'gamme', 'paradoxe'],
          'l': "le paradoxe prix / hors-prix"},
         {'f': ['aghion', 'u inverse', 'aubaine'],
          'l': "le lien avec Aghion"}]},
  exp="L’argument nuance la thèse de Philippon : l’Europe est devenue plus "
      "concurrentielle que les États-Unis, mais cet avantage a un coût sur le "
      "financement de la montée en gamme.")

q('c29-17', 'connaitre', 'qcm',
  "Combien l’Europe compte-t-elle de licornes en 2024, et les États-Unis ?",
  '145 licornes',
  opts=["145 contre plus de 800, soit plus de cinq fois moins",
        "400 contre 800",
        "145 contre 300",
        "800 contre 145"],
  ans=0,
  exp="L’écart traduit moins un déficit d’innovation qu’un déficit de "
      "financement du changement d’échelle : les financements européens "
      "accompagnent correctement la création, puis deviennent insuffisants au "
      "stade du scale-up. Le risque est alors que les entreprises les plus "
      "prometteuses se développent sous contrôle d’investisseurs étrangers.",
  why=["Exact : 145 contre plus de 800.",
       "Le nombre européen est très inférieur.",
       "Le nombre américain est largement supérieur à 300.",
       "Les deux chiffres sont inversés."])

q('c29-17', 'appliquer', 'qcm',
  "À combien le FMI estime-t-il l’équivalent tarifaire des barrières non tarifaires intra-européennes ?",
  'Équivalent tarifaire estimé par le FMI',
  opts=["10 % pour les biens et 25 % pour les services",
        "44 % pour les biens et 110 % pour les services",
        "25 % pour les biens et 44 % pour les services",
        "110 % pour les biens et 44 % pour les services"],
  ans=1,
  exp="Près de quarante ans après l’Acte unique, le marché intérieur reste "
      "donc fragmenté, surtout pour les services. Deux effets s’ensuivent : "
      "différences réglementaires → coûts administratifs et d’adaptation ↑ ; "
      "et fragmentation → débouchés limités → volumes faibles → économies "
      "d’échelle limitées. C’est pourquoi la simplification figure parmi les "
      "propositions majeures du rapport Draghi.",
  why=["Les estimations sont bien supérieures.",
       "Exact : 44 % et 110 %.",
       "Les deux valeurs sont sous-estimées et inversées.",
       "Ce sont les services, et non les biens, qui atteignent 110 %."])

q('c29-17', 'raisonner', 'qcm',
  "Pourquoi le mode de financement des entreprises européennes freine-t-il l’innovation ?",
  'Capital-risque',
  opts=["Parce que le crédit bancaire est plus coûteux que les fonds propres",
        "Parce que les entreprises européennes se financent surtout par endettement bancaire, alors que l’innovation risquée appelle des fonds propres et du capital-risque",
        "Parce que les banques européennes manquent de liquidités",
        "Parce que les marchés financiers européens sont fermés aux étrangers"],
  ans=1,
  exp="Un projet innovant a un profil de risque que le crédit supporte mal : "
      "il peut échouer, et un prêteur n’est pas rémunéré par la réussite. Le "
      "capital-risque, lui, finance en fonds propres des entreprises jeunes à "
      "fort potentiel et à fort risque. D’où l’enchaînement : premiers "
      "financements européens → développement → besoins accrus → "
      "insuffisance des financements européens → recours à des capitaux "
      "étrangers.",
  why=["Ce n’est pas une question de coût relatif mais de nature du risque.",
       "Exact : l’endettement convient mal au financement du risque.",
       "La liquidité bancaire n’est pas en cause.",
       "Les marchés européens sont au contraire ouverts."])

# ================== c29-18 réponses européennes et puissance
q('c29-18', 'comprendre', 'qcm',
  "Qu’est-ce qu’un bien public européen ?",
  'Bien public européen',
  opts=["Un bien produit par une entreprise publique européenne",
        "Un bien dont les bénéfices dépassent les frontières nationales et dont la production nécessite une coordination européenne",
        "Un bien financé exclusivement par le budget européen",
        "Un service public harmonisé dans les vingt-sept États membres"],
  ans=1,
  exp="Transition écologique, innovation, défense, santé : chaque pays "
      "bénéficie des dépenses de ses partenaires, ce qui crée un problème "
      "classique de passager clandestin et conduit à une production "
      "collectivement insuffisante. La production de ces biens répond à un "
      "double objectif de souveraineté et de compétitivité.",
  why=["La propriété publique n’est pas le critère.",
       "Exact : des bénéfices transfrontaliers appelant une coordination.",
       "Le mode de financement n’est pas la définition.",
       "L’harmonisation des services publics est autre chose."])

q('c29-18', 'raisonner', 'qcmm',
  "Quels risques le chapitre associe-t-il à la poursuite du décrochage européen ?",
  'Quatre risques sont associés',
  opts=["Une stagnation comparable à celle du Japon",
        "Une remise en cause des modèles sociaux européens",
        "Un affaiblissement des capacités d’intervention publique",
        "Une dégradation de la soutenabilité des dettes publiques",
        "Une sortie automatique de plusieurs pays de la zone euro"],
  ans=[0, 1, 2, 3],
  exp="Les quatre premiers risques s’enchaînent en cercle vicieux : faibles "
      "gains de productivité → croissance faible → recettes publiques "
      "insuffisantes → dépenses d’éducation, de recherche et "
      "d’infrastructures contraintes → croissance encore plus faible. La "
      "faiblesse de la croissance empêche ainsi de financer les politiques "
      "nécessaires au retour de la croissance.",
  why=["Exact : le scénario japonais, avec risque de pressions "
       "déflationnistes.",
       "Exact : le financement de la protection sociale devient plus "
       "difficile.",
       "Exact : les marges d’intervention publique se réduisent.",
       "Exact : une croissance faible dégrade la soutenabilité.",
       "Faux : aucune sortie automatique n’est envisagée."])

q('c29-18', 'comprendre', 'qcm',
  "Qu’est-ce qui distingue une politique industrielle verticale d’une politique horizontale ?",
  'Politique industrielle verticale',
  opts=["La verticale soutient spécifiquement certaines branches, entreprises ou technologies ; l’horizontale améliore l’environnement économique général",
        "La verticale concerne l’industrie, l’horizontale les services",
        "La verticale est nationale, l’horizontale européenne",
        "La verticale est temporaire, l’horizontale permanente"],
  ans=0,
  exp="L’Union a longtemps privilégié l’horizontale — infrastructures, "
      "formation, concurrence, normes. Le retour du vertical suppose "
      "d’assouplir les règles sur les aides d’État : celles-ci, longtemps "
      "comprises entre 0,6 et 1 % du PIB, bondissent à près de 2,5 % en "
      "2020-2021. La justification est l’existence d’externalités positives : "
      "le rendement social de l’innovation excède son rendement privé, donc "
      "l’investissement privé est spontanément insuffisant.",
  why=["Exact : cibler des secteurs contre améliorer l’environnement "
       "général.",
       "La distinction ne porte pas sur le secteur d’activité.",
       "Elle ne porte pas sur le niveau de décision.",
       "La durée n’est pas le critère."])

q('c29-18', 'connaitre', 'assoc',
  "Associez chaque dispositif de politique industrielle à son montant.",
  'CHIPS and Science Act',
  ans=[["CHIPS and Science Act, États-Unis", "280 milliards de dollars pour les semi-conducteurs"],
       ["Inflation Reduction Act, États-Unis", "environ 400 milliards de dollars sur dix ans pour les industries vertes"],
       ["Net-Zero Industry Act, Union européenne", "16 à 18 milliards d’euros de soutiens communautaires"],
       ["France 2030", "54 milliards d’euros"]],
  exp="La comparaison est l’argument central sur les moyens : le NZIA est "
      "pensé comme la réponse européenne à l’IRA, mais l’écart des enveloppes "
      "est d’un ordre de grandeur. L’Union reconnaît la nécessité d’investir "
      "davantage, sans que les États acceptent d’augmenter fortement les "
      "ressources communes.")

q('c29-18', 'connaitre', 'qcmm',
  "Quelles sont les trois grandes priorités industrielles du rapport Draghi ?",
  'trois grandes priorités industrielles',
  opts=["Préserver les spécialisations industrielles historiques",
        "Développer les technologies propres",
        "Rattraper le retard dans les technologies numériques et l’intelligence artificielle",
        "Relocaliser l’ensemble des productions de biens de consommation",
        "Réduire les dépenses publiques de recherche"],
  ans=[0, 1, 2],
  exp="Le rapport de septembre 2024 présente plus de 170 propositions et "
      "chiffre les besoins entre 750 et 800 milliards d’euros "
      "d’investissements supplémentaires par an. Les deux dernières "
      "propositions sont étrangères à ses recommandations — il plaide au "
      "contraire pour investir davantage.",
  why=["Exact : l’Europe garde des avantages comparatifs à défendre.",
       "Exact : les industries de la décarbonation.",
       "Exact : le domaine où le retard est le plus net.",
       "Faux : le rapport ne propose pas une relocalisation générale.",
       "Faux : il plaide pour davantage d’investissement dans la recherche."])

q('c29-18', 'appliquer', 'qcm',
  "Comment Paul Krugman résume-t-il en 2024 l’attitude européenne en matière de politique économique ?",
  'Krugman, dans un article',
  opts=["L’Europe prend trop de risques financiers",
        "L’Europe a tort de se comparer aux États-Unis",
        "L’Europe pratique une prudence excessive, qui finit par accroître le risque de stagnation",
        "L’Europe devrait renoncer à sa politique industrielle"],
  ans=2,
  exp="Le paradoxe est net : en cherchant à limiter les risques financiers à "
      "court terme, l’Europe accroît le risque de stagnation à long terme. "
      "C’est exactement le trilemme d’Agarwal — politique industrielle "
      "ambitieuse, croissance forte, stabilité financière et budgétaire. La "
      "comparaison appelle toutefois une nuance : les États-Unis bénéficient "
      "du statut international du dollar et de leur capacité à émettre des "
      "actifs sûrs.",
  why=["Krugman reproche l’inverse : trop de prudence.",
       "Il procède précisément par comparaison.",
       "Exact : la prudence excessive nourrit la stagnation.",
       "Il ne demande pas d’y renoncer."])

q('c29-18', 'raisonner', 'courte',
  "En quoi consiste le paradoxe d’une Europe riche en épargne mais pauvre en investissement ?",
  'Le paradoxe d’une Europe riche en épargne',
  ans={'modele':
       "L’épargne des ménages européens atteint environ 1 600 milliards "
       "d’euros en 2025, contre 963 milliards aux États-Unis, et l’épargne de "
       "la zone euro dépasse nettement son investissement depuis le début des "
       "années 2010 : selon CC = S − I, l’excédent se traduit par une "
       "capacité de financement vis-à-vis du reste du monde. Autrement dit, "
       "l’épargne européenne finance des investissements étrangers, notamment "
       "américains, alors que les besoins européens sont considérables. Le "
       "problème n’est donc pas la quantité de ressources mais leur "
       "allocation : marchés de capitaux fragmentés, préférence pour des "
       "placements liquides et peu risqués — le Livret A en est l’illustration "
       "—, capital-risque insuffisant, actifs des fonds de pension autour de "
       "22 % du PIB contre environ 155 % aux États-Unis. D’où les deux "
       "instruments proposés : développer les obligations européennes "
       "communes, qui créeraient un marché d’actifs sûrs en euros, et "
       "développer l’épargne de long terme. C’est le sens de l’union des "
       "marchés des capitaux défendue par Enrico Letta dans Much More Than a "
       "Market (avril 2024).",
       'cles': [
         {'f': ['1 600', '963', 'epargne'],
          'l': "l’abondance de l’épargne européenne"},
         {'f': ['cc = s', 'capacite de financement', 'etats-unis', 'etranger'],
          'l': "le financement des investissements étrangers"},
         {'f': ['allocation', 'fragment', 'capital-risque', 'liquide'],
          'l': "le problème d’allocation"},
         {'f': ['letta', 'union des marches', 'obligation', 'fonds de pension'],
          'l': "les remèdes proposés"}]},
  exp="C’est le point de jonction avec les chapitres 7 et 8 : l’Europe ne "
      "tire pas du statut international de l’euro le privilège financier que "
      "le dollar procure aux États-Unis, faute d’un marché d’actifs sûrs "
      "suffisamment profond.")

q('c29-18', 'connaitre', 'qcm',
  "Que défend Enrico Letta dans Much More Than a Market, en avril 2024 ?",
  'Enrico Letta',
  opts=["La création d’un impôt européen sur les sociétés",
        "L’approfondissement du marché intérieur et la construction d’une véritable union des marchés des capitaux",
        "La sortie de certains pays de la zone euro",
        "La suppression des règles budgétaires européennes"],
  ans=1,
  exp="Publié quelques mois avant le rapport Draghi, le rapport Letta "
      "insiste sur un point précis : le marché unique est resté inachevé là "
      "où il compte le plus, c’est-à-dire dans le financement. Mieux intégrer "
      "les marchés financiers permettrait une meilleure allocation de "
      "l’épargne, donc le développement du capital-risque, donc le "
      "financement du changement d’échelle des entreprises.",
  why=["La fiscalité n’est pas l’objet central du rapport.",
       "Exact : marché intérieur et union des marchés des capitaux.",
       "Le rapport plaide pour l’approfondissement, non pour le recul.",
       "Il ne demande pas la suppression des règles budgétaires."])

q('c29-18', 'connaitre', 'qcmm',
  "Quels atouts Bensidoun et Péron reconnaissent-elles à l’Union européenne ?",
  'Les trois atouts de l’Union européenne',
  opts=["Une puissance régulatrice, capable d’influencer les pratiques des entreprises internationales par ses normes",
        "La taille de son marché intérieur",
        "Une politique industrielle en construction",
        "Une capacité militaire autonome",
        "Une monnaie dominante dans les réserves mondiales"],
  ans=[0, 1, 2],
  exp="Les deux dernières propositions relèvent au contraire des freins ou "
      "des limites : les ambitions de défense ne sont pas financées à hauteur "
      "des engagements, et l’euro reste la deuxième monnaie internationale "
      "derrière le dollar. La taille du marché n’est d’ailleurs un levier "
      "qu’à condition que les marchés européens soient réellement intégrés.",
  why=["Exact : l’effet normatif européen est un atout reconnu.",
       "Exact : un vaste marché de consommateurs.",
       "Exact : PIIEC et ambitions technologiques.",
       "Faux : les capacités de défense relèvent des financements "
       "insuffisants.",
       "Faux : l’euro est la deuxième monnaie internationale, non la "
       "première."])

q('c29-18', 'raisonner', 'qcm',
  "Pourquoi Bensidoun et Péron parlent-elles d’une puissance « inadaptée » plutôt que d’une puissance en déclin ?",
  'puissance en déclin ou une puissance inadaptée',
  opts=["Parce que l’Union a perdu ses atouts économiques",
        "Parce que ses institutions et ses stratégies restent conçues pour un monde de coopération, alors que les rapports de force se sont durcis",
        "Parce que son PIB recule en valeur absolue",
        "Parce qu’elle a renoncé à produire des normes"],
  ans=1,
  exp="L’Union a été construite dans un contexte de coopération "
      "internationale et de respect des règles multilatérales. Elle se trouve "
      "prise dans un étau entre des États-Unis pratiquant ouvertement "
      "l’America First et une Chine conduisant une stratégie industrielle "
      "offensive. Quatre freins l’entravent : financements insuffisants, "
      "contradictions stratégiques, temporalité inadaptée des décisions, "
      "divisions entre États membres. Le diagnostic est donc réversible : il "
      "porte sur les institutions, non sur les ressources.",
  why=["Les atouts subsistent — c’est tout le sens du mot « inadaptée ».",
       "Exact : l’inadaptation porte sur les institutions et les stratégies.",
       "Le PIB ne recule pas en valeur absolue.",
       "La puissance normative reste un atout reconnu."])
