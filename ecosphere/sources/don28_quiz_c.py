# -*- coding: utf-8 -*-
"""Banque de quiz du chapitre 8 de deuxième année (ch. 28) — complément.

Renforce les sous-parties les moins couvertes et diversifie les types de
questions (mises en ordre et questions à réponse courte).
"""
from q_base import lot, trouver

L = lot(28)
T = lambda m, sp=None, d=0: trouver(28, m, depuis=d, sp=sp)

# ============================================================ c28-01

L.ordre('c28-01', 'appliquer', T('Identite de la balance des paiements', 'c28-01'),
 "Remettez dans l’ordre le raisonnement qui conduit du solde d’un agent à la "
 "position financière de la nation.",
 ["Pour chaque agent, comparer l’épargne et l’investissement sur la période",
  "En déduire une capacité de financement si l’épargne excède l’investissement, "
  "un besoin dans le cas contraire",
  "Additionner les soldes des secteurs résidents : ménages, administrations "
  "publiques, sociétés non financières et financières",
  "Obtenir la position financière de la nation vis-à-vis de l’extérieur",
  "Retrouver cette position dans la balance des paiements, dont le solde "
  "courant traduit l’écart entre épargne et investissement nationaux"],
 "Cette chaîne est la colonne vertébrale du chapitre : elle relie la "
 "comptabilité d’un ménage à l’analyse des déséquilibres mondiaux. Elle explique "
 "aussi pourquoi un déficit public peut coexister avec un excédent courant : "
 "tout dépend du solde des autres secteurs résidents.")

L.courte('c28-01', 'raisonner', T('flechage de l epargne', 'c28-01'),
 "Pourquoi une épargne abondante ne garantit-elle pas le financement de "
 "l’investissement ?",
 "Le taux d’épargne des ménages français est passé de 14-15 % du revenu "
 "disponible brut avant la crise sanitaire à plus de 20 % pendant la crise, puis "
 "s’est stabilisé autour de 17 %, soit un niveau durablement élevé. Mais le "
 "volume de l’épargne ne dit rien de son orientation : une épargne largement "
 "liquide et de court terme ne finance pas des investissements longs et risqués. "
 "C’est le problème du fléchage de l’épargne. Il apparaît dans trois domaines au "
 "moins : le financement de l’innovation, qui exige du capital risqué et "
 "patient ; celui de la transition écologique, dont une partie des bénéfices "
 "revient à la collectivité sans être rémunérée par le marché ; et le "
 "financement des entreprises non cotées, mal servies par les marchés profonds. "
 "La question du financement est donc une question d’allocation autant que de "
 "volume.",
 [(["14", "17", "20", "taux d epargne"], "le niveau de l’épargne"),
  (["liquide", "court terme", "horizon", "long"], "l’inadéquation des horizons"),
  (["flechage", "orient", "allocation"], "le problème du fléchage"),
  (["innovation", "transition", "risque", "patient"], "les emplois mal financés")],
 "L’argument est très rentable car il se réemploie dans trois chapitres "
 "différents : financement de la croissance, transition écologique et "
 "globalisation financière. Il permet d’éviter le raisonnement paresseux qui "
 "déduit d’une épargne élevée une capacité de financement suffisante.")

# ============================================================ c28-03

L.qcm('c28-03', 'comprendre', T('Dilution : Les actionnaires existants', 'c28-03'),
 "Qu’est-ce que la dilution lors d’une augmentation de capital ?",
 ["La baisse du cours de l’action provoquée par l’émission de titres nouveaux",
  "La diminution de la part du capital détenue par les actionnaires existants "
  "qui ne souscrivent pas",
  "La réduction du dividende par action décidée par l’assemblée générale",
  "La répartition du risque entre un plus grand nombre de créanciers"],
 1,
 "La dilution concerne la part du capital, non le cours : les actionnaires qui "
 "ne souscrivent pas à l’augmentation voient leur fraction du capital diminuer, "
 "donc leur poids dans les décisions et leur droit sur les bénéfices futurs. "
 "C’est l’un des trois risques du financement par actions, avec la pression "
 "actionnariale — qui peut conduire les dirigeants à privilégier la rentabilité "
 "financière — et la bulle spéculative, lorsque les anticipations de profits "
 "futurs deviennent excessivement optimistes.",
 ["L’effet sur le cours est une conséquence possible, non la définition.",
  "Une baisse de dividende est une décision de distribution, pas une dilution.",
  "La dilution concerne les actionnaires, non les créanciers."])

L.courte('c28-03', 'raisonner', T('marche des fonds pretables', 'c28-03'),
 "Comment le marché des fonds prêtables permet-il d’expliquer l’effet "
 "d’éviction, et quelles limites ce raisonnement rencontre-t-il ?",
 "Sur le marché des fonds prêtables, le taux d’intérêt équilibre l’offre de "
 "capitaux, issue des agents en capacité de financement, et la demande, issue "
 "des besoins de financement des entreprises et des administrations. Comme les "
 "entreprises et les États sollicitent une partie des mêmes investisseurs, une "
 "hausse des besoins publics déplace la demande, élève le taux et peut réduire "
 "l’investissement privé : c’est l’effet d’éviction, mis en avant par les "
 "nouveaux classiques. Deux limites le relativisent. D’une part, en situation de "
 "sous-emploi, la dépense publique peut, dans une lecture keynésienne, stimuler "
 "la demande et inciter certaines entreprises à investir. D’autre part, l’offre "
 "de financement n’est pas fixe : si elle peut augmenter, notamment par l’appel "
 "à l’épargne internationale, l’effet est atténué. Son ampleur dépend donc de la "
 "conjoncture.",
 [(["offre", "demande", "taux d interet", "fonds pretables"], "le mécanisme du marché"),
  (["public", "prive", "eviction", "renchér", "renchez", "renchérit"], "la concurrence pour les capitaux"),
  (["keynes", "sous-emploi", "demande", "stimul"], "la limite keynésienne"),
  (["offre", "augmenter", "conjoncture", "epargne"], "l’élasticité de l’offre de financement")],
 "Le raisonnement est un passage obligé des sujets sur la dette publique. La "
 "formulation à retenir est que l’effet d’éviction n’est pas une loi mais un "
 "cas : il dépend du régime conjoncturel et de l’ouverture financière du pays. "
 "L’illustration contemporaine est le financement de l’IA, qui mobilise des "
 "montants considérables sur les mêmes marchés que la dette souveraine.")

# ============================================================ c28-04

L.qcm('c28-04', 'comprendre', T('Une economie reelle combine ces deux formes', 'c28-04'),
 "Quelle précaution le cours attache-t-il à la typologie de Hicks ?",
 ["Elle ne s’applique qu’aux économies avancées",
  "Une économie réelle combine toujours les deux formes : la typologie indique "
  "seulement laquelle prédomine",
  "Elle est devenue sans objet depuis les années 1980",
  "Elle vaut pour le financement interne, non pour le financement externe"],
 1,
 "La typologie oppose l’économie d’endettement, où le financement externe est "
 "dominé par le crédit bancaire, à l’économie de marchés des capitaux, où il est "
 "dominé par l’émission de titres. Mais aucune économie n’est purement l’une ou "
 "l’autre : la typologie désigne une prédominance, pas une exclusivité. Elle "
 "porte précisément sur le financement externe, et reste pertinente aujourd’hui "
 "puisqu’elle permet de caractériser le retour en force des marchés depuis les "
 "années 1980.",
 ["Elle sert au contraire à comparer des configurations très différentes.",
  "Elle sert justement à caractériser le retour des marchés après 1980.",
  "Elle porte sur le financement externe, pas interne."])

L.courte('c28-04', 'raisonner', T('Jusqu aux annees 1930', 'c28-04'),
 "En quoi la globalisation financière des années 1980 constitue-t-elle un retour "
 "et non une nouveauté ?",
 "Jusqu’aux années 1930, les marchés financiers occupaient déjà une place "
 "privilégiée : la première mondialisation commerciale et financière s’accompagne "
 "de placements et d’emprunts internationaux développés, tandis que la "
 "bancarisation des ménages reste faible et le recours au crédit limité. La "
 "stabilité monétaire, le poids des patrimoines et la recherche de transmission "
 "aux héritiers favorisent alors l’épargne financière. La crise de 1929 et le "
 "repli des années 1930 interrompent cette dynamique, et la reconstruction "
 "d’après-guerre s’appuie sur le crédit bancaire, dans le cadre d’une économie "
 "d’endettement encadrée. La période 1945-1970 est donc la parenthèse, et la "
 "globalisation financière des années 1980 rétablit la configuration antérieure "
 "— en l’approfondissant toutefois par une intégration internationale sans "
 "précédent.",
 [(["1930", "premiere mondialisation", "marche", "avant"], "la place antérieure des marchés"),
  (["1929", "repli", "interrompt", "guerre"], "la rupture des années 1930"),
  (["1945", "credit", "endettement", "parenthese"], "la parenthèse de l’économie d’endettement"),
  (["1980", "integration", "approfondi", "retour"], "le retour approfondi des marchés")],
 "La mise en perspective longue est l’un des arguments les plus appréciés dans "
 "les copies, car elle évite de présenter la globalisation comme un phénomène "
 "inédit. Elle permet aussi de poser la bonne question : ce qui est nouveau n’est "
 "pas la place des marchés, mais le degré d’intégration internationale et la "
 "vitesse de circulation des capitaux.")

# ============================================================ c28-06

L.qcm('c28-06', 'appliquer', T('Une obligation peut financer son emetteur', 'c28-06'),
 "Une obligation à dix ans revendue en quelques minutes illustre quelle "
 "distinction ?",
 ["Entre marché primaire et marché secondaire uniquement",
  "Entre maturité, qui concerne l’échéance du titre, et liquidité, qui concerne "
  "la facilité de revente",
  "Entre fonds propres et dette",
  "Entre marché organisé et marché de gré à gré"],
 1,
 "Maturité et liquidité mesurent deux caractéristiques distinctes : la maturité "
 "est la durée jusqu’à l’échéance du titre de dette, du point de vue de "
 "l’émetteur qui dispose des fonds pendant dix ans ; la liquidité est la "
 "possibilité de transformer rapidement l’actif en monnaie, avec peu de frais et "
 "sans baisse importante de son prix, du point de vue du détenteur. La "
 "distinction primaire-secondaire est liée mais différente : c’est le marché "
 "secondaire qui rend la liquidité possible.",
 ["La distinction primaire-secondaire est liée, mais ce n’est pas celle illustrée.",
  "La nature du financement n’est pas en cause dans cet exemple.",
  "Le mode d’organisation du marché est une autre caractéristique."])

L.courte('c28-06', 'raisonner', T('Les distinctions a maitriser', 'c28-06'),
 "Quelles questions permettent de qualifier précisément un mode de financement ?",
 "Le cours propose une grille de sept questions. L’épargne couvre-t-elle "
 "l’investissement ? La réponse distingue capacité et besoin de financement. "
 "D’où viennent les ressources ? Elle distingue financement interne et externe. "
 "L’apporteur de fonds devient-il propriétaire ou créancier ? Elle distingue "
 "fonds propres et dette. L’épargne rend-elle l’investissement possible ou "
 "résulte-t-elle de la hausse du revenu qu’il déclenche ? Elle distingue épargne "
 "ex ante et ex post, c’est-à-dire la tradition classique et Keynes. Quel "
 "circuit domine le financement externe ? Elle distingue économie d’endettement "
 "et économie de marchés. Le titre est-il émis ou revendu ? Elle distingue "
 "marché primaire et secondaire. Enfin, à quelle vitesse peut-on revendre le "
 "titre et quand arrive-t-il à échéance ? Elle distingue liquidité et maturité.",
 [(["capacite", "besoin", "epargne", "investissement"], "capacité ou besoin de financement"),
  (["interne", "externe", "propre", "dette"], "origine et nature des ressources"),
  (["ex ante", "ex post", "keynes", "classique"], "le sens de causalité épargne-investissement"),
  (["primaire", "secondaire", "liquidite", "maturite"], "les caractéristiques du titre")],
 "Cette grille est l’outil le plus efficace pour éviter les confusions de "
 "vocabulaire qui coûtent cher en copie. Elle permet notamment de ne pas "
 "assimiler désintermédiation et disparition des banques, ni financement externe "
 "et endettement.")

# ============================================================ c28-10

L.qcm('c28-10', 'raisonner', T('L effet du change depend de la reaction des volumes', 'c28-10'),
 "Pourquoi l’ajustement par le taux de change peut-il être lent ou insuffisant ?",
 ["Parce que les banques centrales interviennent systématiquement pour "
  "l’empêcher",
  "Parce que son effet dépend de la réaction des volumes exportés et importés, "
  "qui met du temps à se manifester",
  "Parce que les taux de change sont fixés par le FMI",
  "Parce que la dépréciation n’a aucun effet sur les prix relatifs"],
 1,
 "L’approche libérale attend de deux prix qu’ils facilitent l’ajustement : le "
 "taux de change, dont la dépréciation peut améliorer la compétitivité-prix et "
 "contribuer au redressement du compte courant, et le taux d’intérêt, dont les "
 "variations modifient l’attractivité des placements et le coût de l’emprunt. "
 "Mais l’effet du change dépend de la réaction des volumes, et celui du taux "
 "d’intérêt dépend de la confiance des investisseurs et de la capacité du "
 "débiteur à supporter une charge plus élevée. Ces ajustements pouvant être "
 "lents ou insuffisants, des déficits et des excédents courants persistent.",
 ["Les interventions existent mais ne sont pas systématiques en changes flottants.",
  "Depuis 1976, chaque État choisit librement son régime de change.",
  "La dépréciation modifie bien les prix relatifs : c’est l’ampleur de la réponse qui est en jeu."])

L.courte('c28-10', 'raisonner', T('limiter la dependance au credit bancaire', 'c28-10'),
 "Quelle était la double promesse de la globalisation financière, et pourquoi "
 "n’a-t-elle pas suffi ?",
 "La globalisation financière devait d’abord élargir l’accès au financement de "
 "marché, permettant aux pays en capacité de financement de placer leur épargne "
 "à l’étranger et aux pays en besoin d’accéder à des ressources au-delà de leur "
 "épargne domestique. Elle devait ensuite limiter la dépendance au crédit "
 "bancaire et les pressions inflationnistes associées à l’économie "
 "d’endettement. Les deux promesses sont partiellement tenues : le financement "
 "de marché s’est bien développé et l’inflation a reculé. Mais l’autorégulation "
 "attendue des prix n’a pas fonctionné, car l’effet du change dépend de la "
 "réaction des volumes et celui du taux d’intérêt de la confiance des "
 "investisseurs. Les capitaux étrangers peuvent donc financer un déficit "
 "pendant plusieurs années, puis se retirer brutalement — avec un risque "
 "maximal lorsque les dettes sont libellées en devises.",
 [(["acces", "marche", "epargne", "exterieur"], "l’élargissement du financement"),
  (["credit bancaire", "inflation", "dependance"], "la réduction de la dépendance au crédit"),
  (["change", "taux d interet", "autoregulation", "volumes"], "l’échec de l’autorégulation par les prix"),
  (["brutal", "retire", "devises", "sudden"], "le risque de retrait brutal")],
 "C’est la problématique de la partie, formulée en une réponse : la libre "
 "circulation des capitaux, censée faciliter l’ajustement des économies, permet "
 "à certains déséquilibres de durer et expose à des crises de change et de dette "
 "souveraine. Le paradoxe tient à ce que le financement extérieur retarde "
 "l’ajustement au lieu de l’accélérer.")

# ============================================================ c28-11

L.ordre('c28-11', 'raisonner', T('Changes flottantsDepreciation', 'c28-11'),
 "Remettez dans l’ordre l’enchaînement d’un sudden stop dans une économie "
 "endettée en devises et en changes flottants.",
 ["Les entrées de capitaux étrangers chutent brutalement et les fonds déjà "
  "placés commencent à se retirer",
  "La monnaie nationale se déprécie faute de demande",
  "Le coût en monnaie nationale des dettes libellées en devises augmente",
  "Les bilans des banques et des entreprises se dégradent",
  "La confiance s’affaiblit, ce qui peut provoquer de nouvelles sorties de "
  "capitaux",
  "L’activité se contracte, la crise de change devenant bancaire puis "
  "souveraine"],
 "L’enchaînement est auto-entretenu : la dépréciation, censée restaurer la "
 "compétitivité, détériore d’abord les bilans, ce qui alimente les sorties. "
 "C’est le mécanisme des crises de troisième génération. En changes fixes, le "
 "point de départ diffère — vente de réserves pour défendre la parité, puis "
 "dévaluation ou abandon de l’ancrage — mais l’effet récessif est le même. Si le "
 "change est maintenu, la restauration de la compétitivité passe par une baisse "
 "des prix et des coûts intérieurs : la dévaluation interne.")

L.courte('c28-11', 'appliquer', T('Trois questions pour analyser un solde courant', 'c28-11'),
 "Quelles trois questions faut-il se poser pour analyser un solde courant ?",
 "D’abord, d’où vient le solde ? Il peut provenir des échanges de biens et "
 "services, des revenus du capital versés ou reçus, ou plus fondamentalement de "
 "l’écart entre épargne et investissement. Ensuite, que financent les capitaux ? "
 "Un investissement productif, de la consommation, un déficit public ou un "
 "simple placement financier : l’usage détermine la capacité de remboursement "
 "future. Enfin, la situation est-elle soutenable ? Cela dépend de la devise et "
 "de la maturité de la dette, de la stabilité des créanciers et des revenus "
 "futurs attendus. Un déficit peut ainsi soutenir le développement s’il finance "
 "des investissements productifs, tandis qu’un excédent peut révéler une "
 "insuffisance de la demande et de l’investissement domestiques.",
 [(["origine", "bien", "service", "revenu", "epargne"], "l’origine du solde"),
  (["usage", "productif", "consommation", "placement"], "l’usage des capitaux"),
  (["soutenab", "devise", "maturite", "creancier"], "les conditions de soutenabilité"),
  (["deficit", "excedent", "diagnostic"], "la relativité du diagnostic")],
 "Cette grille de trois questions est l’outil de diagnostic du chapitre : elle "
 "permet de ne jamais conclure du seul signe du solde courant. Elle se réemploie "
 "telle quelle en introduction d’une dissertation sur les déséquilibres "
 "extérieurs.")

# ============================================================ c28-12

L.ordre('c28-12', 'comprendre', T('De la crise de change a la crise de dette', 'c28-12'),
 "Remettez dans l’ordre le passage d’une crise de change à une crise de dette "
 "souveraine.",
 ["Le retour des capitaux après la stabilisation accroît l’endettement en "
  "devises",
  "Un choc, une dégradation des fondamentaux ou un doute des investisseurs "
  "déclenche une pression sur la monnaie",
  "La monnaie se déprécie et le coût en monnaie nationale de la dette en devises "
  "augmente",
  "Le taux d’intérêt effectif sur la dette dépasse la croissance du PIB et le "
  "ratio d’endettement s’emballe",
  "Le refinancement devient impossible, conduisant au défaut ou à une "
  "restructuration"],
 "L’effet boule de neige est le pivot de l’enchaînement : à solde primaire nul, "
 "si le taux d’intérêt effectif dépasse durablement la croissance du PIB, le "
 "ratio dette/PIB augmente mécaniquement. La dépréciation agit sur les deux "
 "termes à la fois, en renchérissant la dette et en freinant l’activité, ce qui "
 "explique pourquoi crise de change et crise de dette se renforcent "
 "mutuellement.")

L.courte('c28-12', 'raisonner', T('Trois enseignements', 'c28-12'),
 "Quels enseignements tirer de la crise asiatique de 1997-1998 ?",
 "Le premier porte sur le diagnostic : l’urgence venait des banques et du manque "
 "de liquidités, non d’un excès de dépense publique. Paul Krugman, dans Pourquoi "
 "les crises reviennent, et Joseph Stiglitz critiquent pour cette raison des "
 "ajustements trop centrés sur l’austérité. Le deuxième porte sur la "
 "contagion : elle emprunte trois canaux — commercial, par la compétitivité-prix "
 "des concurrents ; de la confiance, les investisseurs réévaluant le risque de "
 "toute la région jusqu’en Corée du Sud ; et financier, par les bilans des "
 "groupes exposés. Le troisième porte sur l’ouverture : la Chine et l’Inde, dont "
 "les marchés étaient moins ouverts à certains flux financiers, sont moins "
 "directement exposées à la contagion. On peut y ajouter un effet patrimonial : "
 "la baisse du prix des terrains et de l’immobilier permet à des firmes "
 "transnationales de racheter des actifs à moindre coût.",
 [(["krugman", "stiglitz", "austerite", "liquidite"], "la critique de l’ajustement"),
  (["canal", "commercial", "confiance", "financier", "contagion"], "les canaux de contagion"),
  (["chine", "inde", "ouvert", "controle"], "le rôle du degré d’ouverture"),
  (["rachat", "immobilier", "transnationale", "actif"], "l’effet patrimonial")],
 "La crise asiatique est l’exemple le plus complet du chapitre, car elle "
 "illustre à la fois la troisième génération de crises, la contagion régionale "
 "et le débat sur la conditionnalité du FMI. Le troisième enseignement est le "
 "plus discutable et donc le plus intéressant : il suggère qu’une ouverture "
 "financière partielle peut protéger, ce qui prépare l’argument en faveur des "
 "contrôles de capitaux ciblés.")

# ============================================================ c28-13

L.qcm('c28-13', 'comprendre', T('Charles Kindleberger', 'c28-13'),
 "Pourquoi, chez Kindleberger, une puissance hégémonique accepte-t-elle de "
 "supporter le coût de la stabilité internationale ?",
 ["Parce que les traités internationaux l’y obligent",
  "Parce qu’elle bénéficie elle-même d’un système international stable",
  "Parce que les autres États lui versent une compensation financière",
  "Parce que cela lui permet d’imposer sa monnaie par la contrainte"],
 1,
 "La stabilité commerciale, monétaire et financière est présentée comme un bien "
 "public mondial : elle profite à l’ensemble des économies et sa fourniture a un "
 "coût. L’hégémon accepte ce coût parce qu’il tire lui-même un bénéfice d’un "
 "système stable, ce qui rend la fourniture du bien public soutenable sans "
 "coercition ni compensation. C’est aussi la limite de l’analyse : dès que les "
 "intérêts de l’hégémon divergent de ceux du système, la fourniture du bien "
 "public devient incertaine — ce qui explique l’échec du leadership américain à "
 "la fin des années 1960.",
 ["Aucune obligation juridique n’impose ces fonctions.",
  "Aucune compensation n’est versée : c’est ce qui rend le bien public fragile.",
  "La domination monétaire est un effet, non la motivation avancée par Kindleberger."])

L.vf('c28-13', 'raisonner', T('Pour les autres pays, les reserves en titres liquides', 'c28-13'),
 "La détention de titres du Trésor américain par les banques centrales "
 "étrangères ne sert qu’à placer leurs excédents.",
 False,
 "Ces titres remplissent une fonction d’assurance. En période de tension, la "
 "fuite vers la qualité en fait un actif refuge dont la demande augmente ; pour "
 "les banques centrales étrangères, détenir des titres liquides et sûrs permet "
 "de mobiliser des ressources lorsque leurs banques manquent de financement. "
 "C’est la première ligne de protection, complétée par les lignes de swap de la "
 "Fed quand la pénurie de dollars devient aiguë. Pour les États-Unis, cette "
 "demande facilite l’emprunt, même si l’appréciation du dollar qui "
 "l’accompagne peut pénaliser leurs exportateurs.",
 "Fonction d’assurance : réserves liquides mobilisables en cas de tension.")

L.courte('c28-13', 'raisonner', T('capacite et de la volonte de la puissance dominante', 'c28-13'),
 "En quoi la stabilité hégémonique est-elle une protection fragile ?",
 "Elle repose sur deux conditions que rien ne garantit : la capacité et la "
 "volonté de la puissance dominante de fournir des actifs sûrs et des liquidités "
 "quand les marchés privés se replient. La capacité peut s’éroder : une "
 "dévalorisation des titres du Trésor réduirait la valeur des réserves "
 "constituées avec eux, et l’entre-deux-guerres montre comment la faiblesse des "
 "réserves d’or britanniques a empêché Londres de fournir des liquidités tout en "
 "défendant la livre. La volonté peut faire défaut : si l’accès aux lignes de "
 "swap dépend davantage des alliances politiques, certains pays manqueraient de "
 "dollars au moment même où le financement privé se retire. C’est pourquoi les "
 "États complètent cette protection par leurs propres réserves, par des accords "
 "régionaux et par des financements multilatéraux.",
 [(["capacite", "volonte", "actifs surs", "liquidite"], "les deux conditions"),
  (["devalorisation", "tresor", "reserve", "or britannique"], "l’érosion possible de la capacité"),
  (["swap", "selectif", "alliance", "politique"], "la sélectivité possible de l’accès"),
  (["regional", "multilateral", "reserves", "complet"], "les protections complémentaires")],
 "L’argument fait le lien avec le chapitre sur le SMI : le vide hégémonique de "
 "l’entre-deux-guerres et le risque contemporain sont deux formes du même "
 "problème. La conclusion utile est que la stabilité financière mondiale n’est "
 "jamais un acquis institutionnel : elle dépend d’un intérêt convergent qui peut "
 "disparaître.")

# ============================================================ c28-14

L.qcm('c28-14', 'comprendre', T('Reserves optimales', 'c28-14'),
 "De quoi dépendent les besoins de réserves de change d’un pays, selon "
 "l’estimation du CEPII (2016) ?",
 ["Du volume de ses exportations annuelles uniquement",
  "De son exposition à un retrait brutal des capitaux, les engagements en "
  "devises élevés et proches de leur échéance augmentant les besoins",
  "Du niveau de son déficit public",
  "De la taille de son système bancaire"],
 1,
 "Les besoins de réserves dépendent de l’exposition à un retrait brutal des "
 "capitaux : plus les engagements en devises sont élevés et proches de leur "
 "échéance, plus la protection nécessaire est importante. En 2014, les réserves "
 "optimales estimées dépassent les réserves observées dans la plupart des pays "
 "représentés, l’écart étant particulièrement marqué en Ukraine, tandis que "
 "l’Algérie présente des réserves supérieures au niveau estimé optimal. Lorsque "
 "les réserves nationales ne suffisent plus, le pays doit trouver un accès "
 "extérieur aux devises.",
 ["Les exportations comptent, mais l’indicateur retenu est l’exposition aux engagements en devises.",
  "Le déficit public n’est pas le critère d’évaluation des réserves optimales.",
  "La taille du système bancaire n’est pas le critère retenu par l’estimation."])

L.vf('c28-14', 'raisonner', T('Si la dette est deja insoutenable', 'c28-14'),
 "Un nouveau prêt de sauvetage suffit à restaurer la solvabilité d’un État "
 "surendetté.",
 False,
 "Les prêts de sauvetage permettent de faire face à une échéance immédiate, mais "
 "la restauration de la solvabilité dépend du coût du nouveau financement et du "
 "traitement de la dette existante. Si la dette est déjà insoutenable, le "
 "nouveau prêt risque de reporter le problème. Le cours note que certains pays "
 "recherchent les financements chinois parce que leurs conditions "
 "macroéconomiques peuvent être moins explicites que celles d’un programme du "
 "FMI, mais que ces prêts comportent leurs propres clauses et peuvent être "
 "coûteux. C’est pourquoi le FMI associe le financement d’urgence à un programme "
 "de stabilisation et, lorsque c’est nécessaire, à un traitement de la dette.",
 "Liquidité et solvabilité sont deux problèmes distincts.")
