# -*- coding: utf-8 -*-
"""Quiz du chapitre 7 de deuxième année (clé 27) — première moitié :
de l'introduction à la fin de l'entre-deux-guerres."""

from q_base import lot, trouver

L = lot(27)
T = lambda m, sp=None, d=0: trouver(27, m, depuis=d, sp=sp)

# ============================================================ c27-01
L.qcm('c27-01', 'connaitre', T('regles, mecanismes et institutions', 'c27-01'),
 "Quelles fonctions Dominique Plihon assigne-t-il au système monétaire international ?",
 ["Fixer les taux d’intérêt, contrôler l’inflation et financer les États",
  "Assurer la circulation des monnaies, l’ajustement des balances des paiements "
  "et la fourniture de liquidités internationales",
  "Garantir la convertibilité en or, interdire les dévaluations et répartir les "
  "réserves",
  "Surveiller les banques, assurer les dépôts et organiser les paiements"],
 1,
 "Dans Les taux de change (2017), Plihon retient trois fonctions : permettre "
 "aux monnaies de s’échanger — ce qui suppose de régler la convertibilité et le "
 "régime de change —, organiser la correction des déséquilibres extérieurs, et "
 "fournir assez de moyens de paiement internationaux. Chaque crise monétaire de "
 "l’histoire se lit comme la défaillance de l’une de ces trois fonctions.",
 ["Ces objectifs relèvent de la politique monétaire nationale, pas de "
  "l’organisation des relations entre monnaies.",
  "Ce sont les règles particulières de l’étalon-or et de Bretton Woods, non les "
  "fonctions générales d’un SMI.",
  "Il s’agit des missions de la supervision bancaire, qui ne portent pas sur "
  "les relations monétaires internationales."])

L.vf('c27-01', 'comprendre', T('convertibilite partielle', 'c27-01'),
 "Une monnaie partiellement convertible peut être librement échangée pour les "
 "opérations courantes, mais pas nécessairement pour tous les mouvements de capitaux.",
 True,
 "C’est précisément la définition de la convertibilité partielle : certaines "
 "opérations de conversion sont soumises à des restrictions, le plus souvent "
 "les mouvements de capitaux. Le cas chinois l’illustre : la taille de "
 "l’économie n’empêche pas les contrôles de capitaux de limiter "
 "l’internationalisation du yuan.",
 src="Les trois grandes fonctions du système monétaire international")

L.qcm('c27-01', 'connaitre', T('krugman', 'c27-01'),
 "Que distingue Paul Krugman (1992) à propos des fonctions de la monnaie internationale ?",
 ["Les fonctions marchandes et les fonctions non marchandes",
  "Les fonctions de court terme et celles de long terme",
  "Les usages privés et les usages publics de chacune des trois fonctions",
  "Les fonctions nationales et les fonctions régionales"],
 2,
 "Krugman croise les trois fonctions traditionnelles — intermédiaire des "
 "échanges, unité de compte, réserve de valeur — avec deux types d’usage. Le "
 "dollar sert à facturer du pétrole (usage privé d’unité de compte) et à "
 "constituer les réserves officielles d’une banque centrale (usage public de "
 "réserve de valeur). Plus une monnaie remplit ces cases, plus sa position "
 "internationale est solide.",
 ["La distinction marchand / non marchand relève de la comptabilité nationale, "
  "pas de l’analyse monétaire internationale.",
  "L’horizon temporel ne structure pas la typologie de Krugman.",
  "L’échelle géographique ne fait pas partie du critère retenu."])

L.qcmm('c27-01', 'comprendre', T('aglietta', 'c27-01'),
 "Quelles conditions Aglietta et Coudert jugent-ils nécessaires à une monnaie "
 "internationale ? (plusieurs réponses)",
 ["Une monnaie pleinement convertible",
  "Une économie émettrice de taille suffisante pour diffuser sa monnaie",
  "Des marchés financiers profonds et liquides",
  "Un excédent courant durable du pays émetteur",
  "Une parité fixe avec l’or"],
 [0, 1, 2],
 "Le Dollar et le système monétaire international (2014) retient quatre "
 "conditions : convertibilité, taille, profondeur financière et confiance "
 "économique, institutionnelle et politique. L’excédent courant est au "
 "contraire un obstacle, puisque la diffusion de la monnaie passe par les "
 "importations et les sorties de capitaux : c’est tout le problème du dollar "
 "gap de l’après-guerre.",
 ["Exacte : sans convertibilité, les non-résidents ne peuvent ni détenir ni "
  "transférer librement la monnaie.",
  "Exacte : les importations et les sorties de capitaux sont les deux canaux de "
  "diffusion.",
  "Exacte : les investisseurs doivent pouvoir placer et mobiliser rapidement "
  "des volumes considérables.",
  "Inexacte : un excédent durable freine la diffusion nette de la monnaie — "
  "c’est le mécanisme du dollar gap.",
  "Inexacte : le dollar reste la monnaie internationale depuis 1971 sans aucune "
  "convertibilité en or."])

L.qcm('c27-01', 'raisonner', T('privilege exorbitant', 'c27-01'),
 "Quelle est la contrepartie du « privilège exorbitant » pour le pays émetteur ?",
 ["Une demande mondiale qui soutient une monnaie forte et pénalise la "
  "compétitivité-prix de ses exportateurs",
  "Une obligation juridique de maintenir un excédent courant",
  "Une perte d’autonomie de sa politique monétaire",
  "Une contribution obligatoire au financement du FMI"],
 0,
 "La demande internationale de dollars contribue à maintenir une monnaie forte. "
 "Les produits américains deviennent plus chers pour les acheteurs étrangers, "
 "ce qui affaiblit la compétitivité-prix des exportateurs. S’y ajoute une "
 "difficulté plus profonde : fournir assez de dollars au monde tout en "
 "préservant la confiance dans leur valeur, c’est-à-dire le dilemme de Triffin.",
 ["Aucune règle n’impose un excédent : les États-Unis sont durablement "
  "déficitaires.",
  "C’est l’inverse : l’émetteur conserve son autonomie et ce sont ses "
  "partenaires qui subissent ses décisions.",
  "Les contributions au FMI dépendent des quotes-parts, sans lien avec le "
  "statut international de la monnaie."])

L.courte('c27-01', 'raisonner', T('connally', 'c27-01'),
 "Expliquez en quoi la formule de John Connally en 1971 résume l’asymétrie du "
 "système monétaire international.",
 "« Le dollar est notre monnaie, mais c’est votre problème » énonce la "
 "contradiction du leader hégémonique monétaire. Les États-Unis fournissent deux "
 "biens publics internationaux, la stabilité monétaire et la stabilité "
 "financière, mais leurs autorités restent responsables de la situation "
 "intérieure américaine et privilégient leurs objectifs nationaux. Leurs "
 "décisions de politique monétaire produisent pourtant des effets considérables "
 "sur le reste du monde : une hausse des taux de la Fed attire les capitaux, "
 "apprécie le dollar, fait fuir les capitaux des émergents et alourdit leurs "
 "dettes libellées en dollars.",
 [(["asymetr", "hegemon"], "l’asymétrie entre l’émetteur et les autres pays"),
  (["interieur", "national", "interne"], "la priorité donnée aux objectifs intérieurs américains"),
  (["taux", "capitaux", "dette"], "la transmission internationale des décisions américaines"),
  (["bien public", "stabilite"], "la fourniture de biens publics internationaux")],
 "La formule est à utiliser pour démontrer, non pour illustrer : elle date le "
 "moment où la convergence d’intérêts qui faisait tenir Bretton Woods se rompt.")

L.vf('c27-01', 'comprendre', T('arsenalisation', 'c27-01'),
 "Selon le cours, l’arsenalisation du dollar suffit à elle seule à remettre en "
 "cause sa domination internationale.",
 False,
 "Le cours est explicite : les sanctions financières, les restrictions d’accès "
 "aux circuits de paiement et les gels d’avoirs peuvent inciter certains pays à "
 "chercher à réduire leur dépendance, mais elles ne suffisent pas à remettre en "
 "cause la domination du dollar, parce qu’aucune autre monnaie ne réunit "
 "aujourd’hui aussi complètement les conditions nécessaires.",
 src="Les fragilités contemporaines de la confiance dans le dollar")

# ============================================================ c27-02
L.qcm('c27-02', 'connaitre', T('ne resulte pas d un accord', 'c27-02'),
 "Qu’est-ce qui distingue l’étalon-or du système de Bretton Woods dans son mode d’apparition ?",
 ["Il a été négocié lors d’une conférence internationale en 1867",
  "Il repose sur des engagements nationaux convergents, sans accord ni "
  "institution internationale",
  "Il a été imposé par la Banque d’Angleterre à ses partenaires commerciaux",
  "Il résulte d’un traité signé par les principales puissances européennes"],
 1,
 "L’étalon-or se diffuse progressivement au XIXe siècle sans accord monétaire "
 "international et sans institution chargée de son organisation. Les pays "
 "adoptent des règles communes — définition des monnaies en or, convertibilité, "
 "liberté de circulation du métal — par des décisions nationales convergentes. "
 "C’est une différence majeure avec Bretton Woods, créé en 1944 par une "
 "conférence et doté du FMI.",
 ["Aucune conférence n’a fondé l’étalon-or : sa diffusion est progressive et "
  "décentralisée.",
  "Le Royaume-Uni est le pays pionnier, mais il n’impose pas le système : les "
  "autres l’adoptent dans leur propre intérêt.",
  "Il n’existe pas de traité fondateur de l’étalon-or."])

L.assoc('c27-02', 'connaitre', T('currency school', 'c27-02'),
 "Associez chaque école monétaire britannique à sa position.",
 [["Currency School", "Limiter l’émission de billets en fonction des réserves métalliques"],
  ["Banking School", "Laisser la création monétaire suivre les besoins du crédit"],
  ["Peel’s Act de 1844", "Couvrir par de l’or toute émission au-delà du plafond fiduciaire"],
  ["Limite du Peel’s Act", "Il ne contrôle pas les dépôts bancaires"]],
 "Le débat porte sur la nature de la contrainte : extérieure et métallique pour "
 "la Currency School de Ricardo et Peel, interne et liée à l’activité pour la "
 "Banking School, influente en France et en Allemagne. La loi de 1844 tranche "
 "en faveur de la première, mais ne couvre que les billets alors que les dépôts "
 "constituent déjà une part croissante de la monnaie.")

L.qcm('c27-02', 'appliquer', T('7,32', 'c27-02'),
 "La livre sterling vaut 7,32 g d’or et le franc 0,29032 g. Quelle est la parité croisée ?",
 ["1 livre ≈ 4,88 francs", "1 livre ≈ 25,22 francs",
  "1 livre ≈ 2,52 francs", "1 livre ≈ 73,2 francs"],
 1,
 "La parité croisée s’obtient en divisant les définitions métalliques : "
 "7,32 ÷ 0,29032 ≈ 25,21, soit environ 25,22 francs pour une livre. Le même "
 "calcul avec le dollar, défini par environ 1,50 g d’or, donne "
 "7,32 ÷ 1,50 ≈ 4,88 dollars par livre. C’est ce mécanisme de calcul qui rend "
 "les taux de change prévisibles sous l’étalon-or.",
 ["4,88 est la parité croisée avec le dollar, pas avec le franc.",
  "2,52 correspond à une erreur de facteur dix dans la division.",
  "73,2 reviendrait à diviser par 0,1 : la définition du franc est dix fois "
  "plus faible."])

L.ordre('c27-02', 'raisonner', T('point de sortie', 'c27-02'),
 "Remettez dans l’ordre le raisonnement qui définit le point de sortie d’or.",
 ["Le franc se déprécie fortement sur le marché des changes",
  "Acheter des livres sterling pour régler la facture devient plus coûteux",
  "L’importateur compare ce coût à celui d’un règlement en or, transport et "
  "assurance compris",
  "Le règlement en or devient avantageux et l’or sort de France",
  "Le taux de change cesse de se déprécier au-delà de ce point"],
 "Le mécanisme repose entièrement sur l’arbitrage des agents : dès que l’achat "
 "de devises coûte plus cher qu’un règlement en métal, les paiements se font en "
 "or. Avec une parité de 25,22 francs pour une livre et des frais de 0,2 %, les "
 "points d’or se situent vers 25,27 et 25,17 francs. La stabilité des changes "
 "ne vient donc pas d’une règle, mais d’un calcul de coût.")

L.vf('c27-02', 'comprendre', T('stablecoins', 'c27-02'),
 "Le débat entre Currency School et Banking School peut être rapproché de la "
 "question contemporaine de la couverture des stablecoins.",
 True,
 "Le cours le signale explicitement : la question de 1844 — faut-il imposer une "
 "couverture stricte des unités monétaires émises par des actifs de réserve ? — "
 "se repose aujourd’hui à propos des stablecoins. La loi GENIUS adoptée aux "
 "États-Unis en 2025 établit des exigences de réserves qui relèvent exactement "
 "de la logique du Currency Principle.",
 src="Les fondements théoriques de l’étalon-or")

L.qcm('c27-02', 'comprendre', T('1879', 'c27-02'),
 "Quelle conséquence majeure l’étalon-or a-t-il eue pour les échanges "
 "internationaux entre 1879 et 1914 ?",
 ["Une baisse générale des droits de douane",
  "Une forte réduction du risque de change",
  "Une convergence des taux d’intérêt mondiaux",
  "Une suppression des déficits commerciaux"],
 1,
 "Les grandes monnaies conservent globalement leurs parités-or entre 1879 et "
 "1914. Cette stabilité facilite les échanges commerciaux, les investissements "
 "internationaux, les contrats financiers et les placements de capitaux à "
 "l’étranger. L’étalon-or remplit ainsi la première fonction d’un SMI : assurer "
 "la circulation des monnaies dans un cadre de stabilité des changes.",
 ["La politique commerciale est indépendante du régime monétaire : la fin du "
  "XIXe siècle voit d’ailleurs un retour protectionniste.",
  "Les taux d’intérêt restent différenciés et servent d’instrument de défense "
  "des réserves.",
  "Les déséquilibres extérieurs persistent : c’est précisément ce que le "
  "mécanisme de Hume est censé corriger."])

# ============================================================ c27-03
L.qcm('c27-03', 'connaitre', T('price-specie', 'c27-03'),
 "Sur quelle théorie monétaire repose le mécanisme d’ajustement décrit par David Hume ?",
 ["La théorie de la préférence pour la liquidité",
  "La théorie quantitative de la monnaie",
  "La théorie des anticipations rationnelles",
  "La théorie du revenu permanent"],
 1,
 "Le price-specie flow mechanism suppose que les variations de la quantité de "
 "monnaie se répercutent sur le niveau des prix : c’est la théorie quantitative. "
 "Une sortie d’or réduit les réserves, donc la capacité de création monétaire, "
 "donc la masse monétaire, donc les prix intérieurs. Le cours souligne que, dans "
 "la réalité, ces variations affectent aussi la production, l’investissement et "
 "l’emploi.",
 ["La préférence pour la liquidité est keynésienne et postérieure de près de "
  "deux siècles.",
  "Les anticipations rationnelles relèvent de la nouvelle économie classique du "
  "XXe siècle.",
  "Le revenu permanent concerne la consommation des ménages chez Friedman."])

L.ordre('c27-03', 'comprendre', T('sortie d or', 'c27-03'),
 "Remettez dans l’ordre les étapes de l’ajustement d’un pays déficitaire chez Hume.",
 ["Le pays enregistre un déficit de sa balance courante",
  "L’or sort du pays et les réserves métalliques diminuent",
  "La masse monétaire se contracte",
  "Les prix intérieurs baissent et la compétitivité-prix s’améliore",
  "Les exportations progressent et le déficit se réduit"],
 "Cinq étapes s’enchaînent mécaniquement, chacune étant la cause de la "
 "suivante. Le mécanisme joue symétriquement pour le pays excédentaire : entrée "
 "d’or, expansion monétaire, hausse des prix, perte de compétitivité, réduction "
 "de l’excédent. Le système corrige donc théoriquement les déséquilibres sans "
 "modifier les parités officielles.")

L.qcmm('c27-03', 'raisonner', T('hypotheses restrictives', 'c27-03'),
 "Quelles hypothèses le mécanisme de Hume suppose-t-il vérifiées ? (plusieurs réponses)",
 ["Une relation stable entre la quantité de monnaie et le niveau des prix",
  "Une flexibilité suffisante des prix et des salaires à la baisse",
  "L’absence de neutralisation des mouvements d’or par les banques centrales",
  "Une mobilité parfaite du travail entre les pays",
  "Un taux de change flottant"],
 [0, 1, 2],
 "Les trois premières hypothèses sont nécessaires et seront toutes démenties. "
 "Les variations monétaires affectent aussi la production et l’emploi ; les "
 "grandes entreprises et le syndicalisme rigidifient prix et salaires ; les "
 "banques centrales modifient leur taux d’escompte et stérilisent les "
 "mouvements d’or. La mobilité du travail n’intervient pas, et le mécanisme "
 "suppose au contraire des parités fixes.",
 ["Exacte : c’est la théorie quantitative qui relie monnaie et prix.",
  "Exacte : sans baisse des prix, pas de gain de compétitivité.",
  "Exacte : si l’or entrant est stérilisé, l’ajustement du pays excédentaire ne "
  "se produit pas.",
  "Inexacte : le modèle raisonne sur les flux d’or et de marchandises, pas sur "
  "les migrations.",
  "Inexacte : l’étalon-or est un système de parités fixes, c’est même sa raison "
  "d’être."])

L.qcm('c27-03', 'comprendre', T('rueff', 'c27-03'),
 "Que désigne l’expression « régulation par la faillite » de Jacques Rueff ?",
 ["Le droit des États à faire défaut sur leur dette extérieure",
  "La faillite des banques centrales incapables de défendre leur parité",
  "La correction des déséquilibres par la déflation, les faillites et le chômage",
  "La liquidation des entreprises publiques pour rétablir l’équilibre budgétaire"],
 2,
 "Sous l’étalon-or, un déficit extérieur provoque une contraction monétaire "
 "donc une déflation. Celle-ci ne se limite pas à une baisse des prix : le "
 "crédit se contraint, la demande recule, la production baisse, le chômage "
 "augmente et des entreprises font faillite. C’est par ces faillites et ces "
 "réductions de coûts que la compétitivité se restaure : la discipline "
 "fonctionne, mais par la destruction.",
 ["Il ne s’agit pas de défaut souverain : le mécanisme porte sur les entreprises "
  "et les prix.",
  "Les banques centrales ne font pas faillite : elles épuisent leurs réserves.",
  "La privatisation n’a aucun rapport avec le mécanisme décrit par Rueff."])

L.vf('c27-03', 'raisonner', T('syndicalisme', 'c27-03'),
 "Le développement des grandes entreprises et du syndicalisme a rendu "
 "l’ajustement sous étalon-or moins coûteux socialement.",
 False,
 "C’est l’inverse. Les grandes entreprises acquièrent un pouvoir de marché qui "
 "rend les prix moins réactifs aux variations monétaires, et les organisations "
 "syndicales rendent la baisse des salaires plus difficile à imposer. Or "
 "l’ajustement déflationniste repose sur la possibilité de réduire les coûts de "
 "production : plus les rigidités augmentent, plus la baisse de l’activité et le "
 "chômage nécessaires sont importants.",
 src="Les transformations économiques et sociales rendent l’étalon-or de moins "
     "en moins soutenable")

L.courte('c27-03', 'raisonner', T('prix unique', 'c27-03'),
 "Expliquez pourquoi la loi du prix unique renforce la contrainte pesant sur les "
 "producteurs en changes fixes.",
 "Pour les biens échangés et comparables, la concurrence internationale tend à "
 "rapprocher les prix exprimés dans une même monnaie, sous réserve des coûts de "
 "transport et des obstacles commerciaux. En changes fixes, un producteur "
 "national trop cher ne peut pas compter sur une dépréciation de sa monnaie pour "
 "retrouver de la compétitivité : il doit réduire ses coûts internes. La "
 "pression porte donc directement sur les prix et les salaires, ce qui est "
 "particulièrement lourd dans les économies où ils sont peu flexibles.",
 [(["prix unique", "concurrence", "international"], "la concurrence rapproche les prix"),
  (["depreciation", "devaluation", "change"], "l’impossibilité d’ajuster par le change"),
  (["cout", "salaire"], "l’ajustement se reporte sur les coûts internes"),
  (["flexibil", "rigid"], "le rôle décisif de la flexibilité des prix et des salaires")],
 "La loi du prix unique explique pourquoi les changes fixes transfèrent "
 "l’ajustement du taux de change vers le marché du travail.")

# ============================================================ c27-04
L.qcm('c27-04', 'comprendre', T('symetrie theorique', 'c27-04'),
 "Pourquoi dit-on que l’étalon-or est officiellement symétrique mais fonctionne "
 "autour de la livre sterling ?",
 ["Parce que la Banque d’Angleterre fixait les parités des autres monnaies",
  "Parce que les transactions internationales sont très souvent réglées par des "
  "créances et des lettres de change libellées en sterling",
  "Parce que la livre était la seule monnaie convertible en or",
  "Parce que les autres pays avaient délégué leur politique monétaire à Londres"],
 1,
 "Toutes les monnaies sont définies par rapport à l’or et toutes les banques "
 "centrales doivent garantir la convertibilité : le système est formellement "
 "symétrique. Mais dans les faits l’or circule relativement peu, les règlements "
 "s’effectuant par des instruments libellés en livres. L’étalon officiel est "
 "l’or ; la principale monnaie internationale de fait est la livre sterling "
 "convertible en or.",
 ["Chaque pays définit lui-même sa parité : il n’y a pas d’autorité centrale.",
  "Toutes les monnaies du système sont convertibles : c’est l’une des trois "
  "règles.",
  "Les politiques monétaires restent nationales, même si elles subissent la "
  "contrainte extérieure."])

L.qcm('c27-04', 'connaitre', T('40 a 50', 'c27-04'),
 "Quelle part de son épargne le Royaume-Uni plaçait-il à l’étranger pendant la "
 "première mondialisation ?",
 ["10 à 15 %", "20 à 25 %", "40 à 50 %", "70 à 80 %"],
 2,
 "Entre 40 et 50 % de l’épargne britannique est placée à l’étranger, et en 1914 "
 "le Royaume-Uni détient plus de 40 % du stock mondial d’investissements à "
 "l’étranger. Ces deux indicateurs ne mesurent pas la même chose : le premier "
 "concerne la destination de l’épargne britannique, le second la part "
 "britannique dans les investissements internationaux accumulés.",
 ["Une part aussi faible n’aurait pas permis de financer le développement des "
  "États-Unis et de l’Argentine.",
  "Ce niveau sous-estime nettement l’exportation de capitaux britannique.",
  "Aucune économie ne place une telle proportion de son épargne à l’étranger."])

L.ordre('c27-04', 'raisonner', T('cercle vertueux', 'c27-04'),
 "Remettez dans l’ordre le cercle vertueux entre excédents courants et "
 "exportations de capitaux britanniques.",
 ["Le Royaume-Uni dégage un excédent courant malgré son déficit commercial",
  "Cet excédent libère une épargne disponible pour des placements internationaux",
  "Les investissements à l’étranger se multiplient",
  "Ils rapportent des intérêts, des dividendes et des profits",
  "Ces revenus extérieurs entretiennent l’excédent courant et financent de "
  "nouveaux placements"],
 "Le mécanisme est cumulatif : l’excédent permet d’investir, l’investissement "
 "produit des revenus, les revenus alimentent l’excédent. Il explique comment le "
 "Royaume-Uni peut simultanément dégager un excédent courant, exporter "
 "massivement des capitaux et diffuser sa monnaie. Sur 1866-1870, un déficit "
 "commercial de 65 millions de dollars laisse un excédent courant de 41 millions "
 "grâce au transport maritime, aux assurances et aux revenus du capital.")

L.vf('c27-04', 'comprendre', T('triffin', 'c27-04'),
 "Le raisonnement de Triffin, formulé à propos du dollar, peut être appliqué par "
 "analogie à la livre sterling d’avant 1914.",
 True,
 "Le cours le fait explicitement. Pour être internationale, la livre doit "
 "circuler largement à l’étranger ; mais plus les non-résidents en détiennent, "
 "plus les engagements de conversion en or augmentent par rapport aux réserves "
 "de la Banque d’Angleterre, et plus la confiance peut se fragiliser. La "
 "condition de la domination devient une source de fragilité.",
 src="Robert Triffin met en évidence une contradiction fondamentale")

L.qcm('c27-04', 'raisonner', T('gerschenkron', 'c27-04'),
 "Comment la thèse de Gerschenkron éclaire-t-elle le déclin relatif britannique ?",
 ["Les pays industrialisés tardivement adoptent directement les technologies "
  "récentes, tandis que le pionnier reste spécialisé dans les secteurs anciens",
  "Les pays en retard protègent mieux leurs industries naissantes",
  "Le Royaume-Uni a manqué de main-d’œuvre qualifiée au XIXe siècle",
  "Les pays suiveurs bénéficient de coûts salariaux plus faibles"],
 0,
 "L’avantage du retard est précisément de pouvoir sauter des étapes : les "
 "États-Unis et l’Allemagne développent fortement les secteurs de la deuxième "
 "révolution industrielle pendant que le Royaume-Uni conserve son avance dans "
 "ceux de la première. Le rattrapage industriel érode la base de la domination "
 "monétaire britannique, avant que la Première Guerre mondiale n’accélère "
 "brutalement le mouvement.",
 ["Le protectionnisme éducateur est l’argument de List, distinct de celui de "
  "Gerschenkron.",
  "La thèse ne porte pas sur la qualification de la main-d’œuvre.",
  "Le coût salarial n’est pas le mécanisme retenu : c’est la structure "
  "sectorielle qui compte."])

L.courte('c27-04', 'raisonner', T('kindleberger', 'c27-04'),
 "Qu’appelle-t-on, à la suite de Kindleberger, une crise d’hégémonie monétaire ?",
 "Une crise d’hégémonie désigne la situation dans laquelle l’ancienne puissance "
 "dominante n’a plus les moyens d’assurer son rôle de leader monétaire, tandis "
 "que la puissance montante ne souhaite pas encore en assumer les "
 "responsabilités. Après 1918, le Royaume-Uni est financièrement affaibli par la "
 "guerre et les États-Unis, devenus la première puissance, privilégient leurs "
 "problèmes intérieurs. Il en résulte un vide hégémonique : aucune puissance ne "
 "garantit la stabilité monétaire et financière internationale, ce qui contribue "
 "aux désordres de l’entre-deux-guerres.",
 [(["royaume-uni", "britannique"], "l’affaiblissement de l’ancien leader"),
  (["etats-unis", "americain"], "le retrait de la puissance montante"),
  (["vide", "absence", "aucune"], "l’absence de garant de la stabilité"),
  (["entre-deux-guerres", "1930", "desordre", "instabilit"], "les désordres qui en résultent")],
 "La thèse déplace l’explication des crises monétaires du terrain technique vers "
 "le terrain politique : ce n’est pas la mécanique de l’étalon-or qui échoue "
 "dans l’entre-deux-guerres, c’est la fonction de leader qui n’est plus "
 "exercée. Elle fournit donc un argument directement réutilisable pour "
 "expliquer pourquoi Bretton Woods institutionnalise ensuite cette fonction.")

# ============================================================ c27-05
L.qcm('c27-05', 'connaitre', T('ils suspendent donc la convertibilite', 'c27-05'),
 "Pourquoi les États suspendent-ils la convertibilité-or de leur monnaie "
 "pendant la Première Guerre mondiale ?",
 ["Pour empêcher la spéculation sur les marchés des changes",
  "Parce que la contrainte métallique limitait leur capacité à financer des "
  "dépenses militaires considérables",
  "Parce que les stocks d’or avaient été détruits par les combats",
  "Pour préparer la création d’une monnaie commune entre Alliés"],
 1,
 "Le financement de la guerre exige une création monétaire et un endettement "
 "massifs, incompatibles avec la contrainte métallique de l’étalon-or. Les États "
 "suspendent donc la convertibilité et restreignent les mouvements d’or. Le "
 "système perd ainsi deux de ses trois fondements : la convertibilité effective "
 "et la liberté de circulation du métal.",
 ["La spéculation n’est pas la cause : c’est le besoin de financement public qui "
  "commande.",
  "Les stocks d’or ne disparaissent pas, ils cessent simplement d’être "
  "convertibles et mobiles.",
  "Aucun projet de monnaie commune n’est alors à l’ordre du jour."])

L.qcm('c27-05', 'appliquer', T('multiplies par 6', 'c27-05'),
 "Entre 1914 et 1919, par combien les prix à la consommation sont-ils multipliés "
 "en Allemagne ?",
 ["Par 2,2", "Par 3,5", "Par 6", "Par 31"],
 2,
 "Les prix sont multipliés par 2,2 au Royaume-Uni, 3,5 en France et 6 en "
 "Allemagne. Le chiffre 31 correspond à l’endettement total public et privé "
 "allemand entre 1913 et 1919, qu’il ne faut pas confondre avec l’inflation. Ces "
 "écarts expliquent l’impossibilité de revenir aux anciennes parités sans "
 "ajustement : les niveaux de prix ont divergé.",
 ["2,2 est le chiffre britannique.",
  "3,5 est le chiffre français : l’inflation y est forte mais sans comparaison "
  "avec le cas allemand.",
  "31 est le facteur multiplicateur de l’endettement allemand, pas des prix."])

L.vf('c27-05', 'raisonner', T('deflationniste peut egalement accroitre', 'c27-05'),
 "Une politique déflationniste allège le poids réel des dettes nominales.",
 False,
 "C’est l’inverse, et c’est l’un des obstacles majeurs au retour aux anciennes "
 "parités. Une baisse des prix augmente la valeur réelle des dettes libellées en "
 "termes nominaux : les débiteurs voient leurs difficultés s’accroître, ce qui "
 "augmente le risque de faillites et de crise financière. Après une guerre qui a "
 "fait monter la dette publique d’environ 40 points de PIB, le coût d’une telle "
 "politique devient considérable.",
 src="L’endettement public augmente massivement")

L.qcm('c27-05', 'comprendre', T('30 %', 'c27-05'),
 "Quelle part du stock mondial d’or monétaire les États-Unis détiennent-ils en 1920 ?",
 ["Environ 15 %", "Environ 30 %", "Environ 50 %", "Environ 66 %"],
 1,
 "En 1920, les États-Unis détiennent environ 30 % du stock mondial d’or "
 "monétaire — l’or détenu à des fins monétaires, notamment dans les réserves "
 "officielles, et non l’or de bijouterie. Cette concentration renforce leur "
 "puissance financière, mais le cours insiste : être la première puissance "
 "économique ne signifie pas devenir immédiatement le leader du SMI.",
 ["15 % sous-estime nettement la concentration d’après-guerre.",
  "50 % correspond à une étape ultérieure de la concentration.",
  "Les deux tiers correspondent à la situation de 1945, pas de 1920."])

# ============================================================ c27-06
L.qcm('c27-06', 'connaitre', T('churchill', 'c27-06'),
 "Quelle décision Winston Churchill prend-il en 1925 ?",
 ["Il dévalue la livre sterling de 30 %",
  "Il rétablit la convertibilité-or de la livre à sa parité d’avant-guerre",
  "Il instaure un contrôle des changes",
  "Il crée la zone sterling"],
 1,
 "Chancelier de l’Échiquier, Churchill rétablit la convertibilité-or à "
 "l’ancienne définition de 7,32 grammes d’or, pour restaurer la confiance et "
 "préserver la position financière de Londres. Mais les prix britanniques ont "
 "fortement augmenté pendant la guerre : la livre devient trop forte au regard "
 "de la compétitivité réelle, ce qui impose une politique déflationniste.",
 ["La dévaluation de 30 % correspond à l’abandon de l’or en 1931, six ans plus "
  "tard.",
  "Les contrôles de change se développent dans les années 1930.",
  "La zone sterling se structure après la fragmentation des années 1930."])

L.courte('c27-06', 'raisonner', T('economic consequences of mr', 'c27-06'),
 "Résumez la critique adressée par Keynes à la politique de Churchill en 1925.",
 "Keynes considère dans The Economic Consequences of Mr. Churchill que le retour "
 "à l’ancienne parité est économiquement injustifié : il oblige l’économie "
 "britannique à s’adapter à une valeur de la monnaie trop élevée, donc à réduire "
 "ses prix et ses salaires pour retrouver sa compétitivité. Cette adaptation "
 "provoque une contraction de la demande, une dégradation de l’activité, du "
 "chômage et des tensions sociales. Au-delà du cas britannique, Keynes conteste "
 "la hiérarchie même des objectifs : il refuse que la défense d’une parité prime "
 "sur l’activité et l’emploi.",
 [(["parite", "or", "1925"], "le retour à l’ancienne parité"),
  (["deflation", "salaire", "prix"], "l’ajustement par la baisse des prix et des salaires"),
  (["chomage", "activite", "emploi"], "le coût en activité et en emploi"),
  (["interieur", "exterieur", "hierarchie", "priorite"], "le refus de sacrifier l’équilibre intérieur")],
 "La même opposition se retrouvera en 1944 entre Keynes et White : refuser que "
 "l’ajustement repose sur les seuls pays déficitaires.")

L.qcm('c27-06', 'connaitre', T('50 heures', 'c27-06'),
 "À quel rythme les prix doublent-ils en Allemagne en novembre 1923 ?",
 ["Toutes les 50 heures", "Toutes les 50 minutes",
  "Tous les 50 jours", "Toutes les 5 heures"],
 0,
 "En novembre 1923, les prix doublent approximativement toutes les cinquante "
 "heures : un bien acheté 100 marks peut coûter 200 marks après environ 50 "
 "heures, 400 après 100 heures, 800 après 150 heures. Le même mois, environ 99 % "
 "du financement des dépenses publiques repose sur la création monétaire, les "
 "recettes fiscales ne représentant plus qu’une part infime.",
 ["Un doublement toutes les 50 minutes serait sans précédent historique.",
  "Un doublement tous les 50 jours relèverait d’une inflation élevée, non d’une "
  "hyperinflation.",
  "Le rythme indiqué par le cours est de 50 heures, pas de 5."])

L.ordre('c27-06', 'raisonner', T('spirale', 'c27-06'),
 "Remettez dans l’ordre la spirale hyperinflationniste allemande de 1923.",
 ["Le déficit public devient considérable sous l’effet des réparations et de "
  "l’occupation de la Ruhr",
  "L’État finance ses dépenses par création monétaire",
  "Les prix augmentent et le pouvoir d’achat du mark s’effondre",
  "La confiance disparaît et les agents fuient devant la monnaie",
  "La vitesse de circulation s’accélère et accentue encore la hausse des prix"],
 "Le mécanisme devient cumulatif parce que les agents anticipent de nouvelles "
 "hausses et cherchent à se débarrasser de leur monnaie au plus vite. L’État "
 "doit alors émettre toujours plus pour financer des dépenses dont le montant "
 "nominal augmente continuellement. Le cours nuance l’explication purement "
 "monétaire de Friedman : les déséquilibres réels, budgétaires et les "
 "anticipations jouent également.")

L.qcm('c27-06', 'comprendre', T('rentenmark', 'c27-06'),
 "Quelle monnaie met fin à l’hyperinflation allemande le 15 novembre 1923 ?",
 ["Le Reichsmark", "Le Rentenmark", "Le mark-or", "Le Deutschemark"],
 1,
 "La monnaie introduite le 15 novembre 1923 est le Rentenmark, sur la base d’une "
 "conversion de mille milliards d’anciens marks pour une nouvelle unité. Le "
 "Reichsmark lui succède en 1924. La réforme s’accompagne d’un encadrement de la "
 "création monétaire et d’une stabilisation budgétaire, qui restaurent "
 "progressivement la confiance.",
 ["Le Reichsmark arrive en 1924, après le Rentenmark.",
  "Le mark-or n’est pas la monnaie de la réforme de novembre 1923.",
  "Le Deutschemark date de 1948, après la Seconde Guerre mondiale."])

L.qcm('c27-06', 'raisonner', T('poincare', 'c27-06'),
 "En quoi la stratégie monétaire française de 1928 diffère-t-elle de la "
 "stratégie britannique de 1925 ?",
 ["La France rétablit sa parité d’avant-guerre avec deux ans de retard",
  "La France stabilise le franc à une valeur-or environ cinq fois plus faible, "
  "ce qui lui évite une déflation comparable",
  "La France instaure un contrôle des changes au lieu d’une parité fixe",
  "La France laisse flotter sa monnaie jusqu’en 1936"],
 1,
 "Le franc Poincaré est stabilisé à une valeur-or divisée par environ cinq par "
 "rapport à sa définition antérieure. En acceptant une dépréciation durable, la "
 "France n’a pas besoin d’imposer une déflation aussi lourde que le Royaume-Uni "
 "pour défendre une parité surévaluée : son chômage avoisine 4 % à la veille de "
 "1929, contre 10 à 15 % outre-Manche. Le cours rappelle toutefois que cet écart "
 "ne s’explique pas uniquement par le choix monétaire.",
 ["La France refuse précisément de rétablir l’ancienne parité.",
  "La France revient bien à une parité-or, mais à un niveau plus faible.",
  "Le franc est stabilisé en 1928, il ne flotte pas jusqu’en 1936."])

# ============================================================ c27-07
L.qcm('c27-07', 'connaitre', T('genes', 'c27-07'),
 "Quel système la conférence de Gênes de 1922 cherche-t-elle à mettre en place ?",
 ["Un retour pur et simple à l’étalon-or classique",
  "Un système de changes flottants encadré",
  "Un étalon de change-or, où les réserves peuvent comprendre des devises "
  "internationales",
  "Une union monétaire européenne"],
 2,
 "Le Gold Exchange Standard conserve à l’or son rôle d’actif de référence, mais "
 "autorise les banques centrales à détenir également des devises "
 "internationales — livre sterling et dollar — comme réserves. Le système repose "
 "ainsi sur trois références et permet d’accompagner le développement des "
 "échanges sans exiger une augmentation équivalente des réserves mondiales d’or.",
 ["Le retour au système classique est jugé trop difficile : les prix ont divergé "
  "et l’or est mal réparti.",
  "Le flottement n’est pas envisagé : l’objectif reste la stabilité des "
  "parités.",
  "Aucun projet d’union monétaire n’est alors discuté."])

L.qcm('c27-07', 'comprendre', T('sterilisation', 'c27-07'),
 "Qu’est-ce que la stérilisation, et pourquoi rend-elle l’ajustement asymétrique ?",
 ["L’interdiction faite aux banques d’émettre des billets non couverts",
  "La neutralisation par la banque centrale des effets d’une variation de ses "
  "réserves extérieures sur la liquidité intérieure",
  "Le retrait de la circulation des pièces métalliques usées",
  "Le blocage des transferts de capitaux vers l’étranger"],
 1,
 "Un pays excédentaire peut ainsi accumuler de l’or sans accepter l’expansion "
 "monétaire et l’inflation qui devraient, chez Hume, réduire son excédent. Le "
 "pays déficitaire, lui, subit la contrainte déflationniste. Le mécanisme "
 "autorégulateur ne fonctionne donc que d’un côté : en 1932, les États-Unis et "
 "la France détiennent près de 70 % des réserves mondiales d’or sans en subir "
 "les effets inflationnistes.",
 ["Il s’agirait d’une règle de couverture, pas d’une opération de banque "
  "centrale.",
  "La stérilisation n’a rien à voir avec la gestion matérielle de la monnaie "
  "divisionnaire.",
  "Le blocage des transferts est un contrôle des changes, distinct de la "
  "stérilisation."])

L.qcmm('c27-07', 'raisonner', T('trois grandes fragilites', 'c27-07'),
 "Quelles fragilités le cours identifie-t-il dans l’étalon de change-or ? "
 "(plusieurs réponses)",
 ["Une incompatibilité croissante entre stabilité extérieure et objectifs "
  "intérieurs",
  "Une asymétrie des contraintes d’ajustement entre pays déficitaires et "
  "excédentaires",
  "L’absence d’un leader hégémonique capable de stabiliser le système",
  "Une production mondiale d’or devenue trop abondante",
  "L’interdiction faite aux banques centrales de détenir des devises"],
 [0, 1, 2],
 "Les trois fragilités se cumulent et deviennent insurmontables avec la crise de "
 "1929. Les gouvernements accordent une importance croissante à la croissance et "
 "à l’emploi ; les pays excédentaires stérilisent leurs entrées d’or ; le "
 "Royaume-Uni est affaibli et les États-Unis ne veulent pas encore assumer les "
 "responsabilités du leadership.",
 ["Exacte : défendre la parité peut exiger des taux élevés et une contraction de "
  "la demande.",
  "Exacte : seuls les déficitaires subissent réellement l’ajustement.",
  "Exacte : c’est la thèse de Kindleberger sur le vide hégémonique.",
  "Inexacte : c’est la rareté de l’or, non son abondance, qui motive le "
  "système.",
  "Inexacte : le système autorise au contraire les devises de réserve, c’est "
  "même son principe."])

L.vf('c27-07', 'connaitre', T('relique barbare', 'c27-07'),
 "Keynes qualifie l’or de « relique barbare » dans A Tract on Monetary Reform (1923).",
 True,
 "Keynes y critique un système qui impose aux gouvernements des contraintes "
 "monétaires susceptibles d’aggraver les difficultés économiques intérieures. "
 "L’idée centrale est que la stabilité de la monnaie ne doit pas devenir un "
 "objectif poursuivi indépendamment de ses conséquences sur l’activité et "
 "l’emploi. Le cours évoque également l’image des « menottes dorées ».",
 src="Keynes critique la dépendance à l’or")

# ============================================================ c27-08
L.qcm('c27-08', 'connaitre', T('hawley', 'c27-08'),
 "Quelle mesure protectionniste américaine de 1930 le cours cite-t-il ?",
 ["Le Smoot Act de 1929", "Le tarif Hawley-Smoot",
  "Le Trade Expansion Act", "Le Glass-Steagall Act"],
 1,
 "Le tarif Hawley-Smoot de 1930 augmente les droits de douane sur de nombreux "
 "produits importés. Les autres pays réagissent par des restrictions "
 "commerciales : quotas, contingentements, restrictions quantitatives, accords "
 "préférentiels. Les représailles pénalisent à leur tour les exportations "
 "américaines et le commerce mondial s’effondre.",
 ["Le nom exact est Hawley-Smoot, et la date est 1930.",
  "Le Trade Expansion Act est une loi de libéralisation des années 1960.",
  "Le Glass-Steagall Act de 1933 porte sur la séparation des activités "
  "bancaires."])

L.ordre('c27-08', 'raisonner', T('sudden stop', 'c27-08'),
 "Remettez dans l’ordre l’enchaînement de la démondialisation financière après 1929.",
 ["La Fed relève ses taux pour limiter la spéculation à la fin des années 1920",
  "Les placements aux États-Unis deviennent plus attractifs",
  "Les capitaux américains placés en Europe sont rapatriés",
  "Les banques allemandes et autrichiennes perdent leurs financements",
  "Les crises bancaires de 1931 éclatent en Europe centrale"],
 "Le mécanisme est celui d’un sudden stop : l’arrêt brutal des entrées de "
 "capitaux, parfois accompagné de sorties massives, raréfie les financements, "
 "pèse sur la monnaie, fragilise les banques et provoque la récession. Pour "
 "limiter ces mouvements, plusieurs pays instaurent des contrôles de change : la "
 "première mondialisation financière est remise en cause.")

L.vf('c27-08', 'comprendre', T('controles de change', 'c27-08'),
 "Les contrôles de change mis en place dans les années 1930 visaient à "
 "encourager les mouvements internationaux de capitaux.",
 False,
 "Ils visent exactement l’inverse : limiter les sorties de capitaux, préserver "
 "les réserves de change, protéger la monnaie nationale et contrôler les "
 "paiements internationaux. Ils réduisent donc la liberté de circulation des "
 "capitaux et contribuent, avec les zones monétaires, à la fragmentation du "
 "système monétaire international.",
 src="Les contrôles de change se développent")

L.qcm('c27-08', 'comprendre', T('sudden stop', 'c27-08'),
 "Que désigne un sudden stop ?",
 ["Un arrêt brutal des entrées de capitaux internationaux, pouvant s’accompagner "
  "de sorties massives",
  "La suspension de la cotation d’une monnaie sur le marché des changes",
  "La fermeture temporaire des banques décidée par l’État",
  "L’arrêt des paiements d’un État sur sa dette extérieure"],
 0,
 "Les conséquences possibles sont la raréfaction des financements, la "
 "dépréciation de la monnaie, les difficultés bancaires, la contraction de "
 "l’investissement et la récession. Les crises d’Europe centrale de 1931 en "
 "offrent un exemple historique, que l’on retrouvera dans les crises de change "
 "contemporaines des pays émergents.",
 ["La suspension de cotation est une décision de marché, pas un mouvement de "
  "capitaux.",
  "La fermeture des banques est une conséquence possible, non la définition.",
  "L’arrêt des paiements souverains est un défaut, qui peut suivre un sudden "
  "stop sans se confondre avec lui."])

# ============================================================ c27-09
L.qcm('c27-09', 'connaitre', T('septembre 1931', 'c27-09'),
 "Que se passe-t-il en septembre 1931 pour la livre sterling ?",
 ["Elle est dévaluée de 14,3 %",
  "Le Royaume-Uni abandonne sa convertibilité en or et la livre perd environ 30 %",
  "Elle rejoint le bloc-or",
  "Elle devient la monnaie de référence du FMI"],
 1,
 "Face aux demandes de conversion et aux sorties de capitaux qui épuisent ses "
 "réserves, la Banque d’Angleterre suspend la convertibilité-or. La livre peut "
 "désormais se déprécier et perd environ 30 % de sa valeur en quelques mois. "
 "L’abandon par le pilier historique du système constitue un événement majeur et "
 "déclenche un effet d’entraînement.",
 ["La dévaluation de 14,3 % est celle de 1967, sous Bretton Woods.",
  "Le bloc-or regroupe au contraire les pays qui maintiennent leur parité.",
  "Le FMI n’existe pas encore en 1931 : il sera créé en 1944."])

L.qcm('c27-09', 'appliquer', T('20,67', 'c27-09'),
 "Le prix officiel de l’once d’or passe de 20,67 à 35 dollars en 1934. Quelle "
 "est la dévaluation de la valeur-or du dollar ?",
 ["Environ 69,3 %", "Environ 59,1 %", "Environ 40,9 %", "Environ 14,3 %"],
 2,
 "Il faut distinguer deux calculs. Le prix de l’or en dollars augmente de "
 "35/20,67 − 1 ≈ 69,3 %. Mais la valeur-or du dollar, elle, est divisée : "
 "20,67/35 ≈ 0,5906, soit 59,1 % de son ancienne valeur, donc une dévaluation "
 "d’environ 40,9 %. Confondre la hausse du prix de l’or et la baisse de la "
 "valeur-or de la monnaie est l’erreur la plus fréquente sur ce point.",
 ["69,3 % est la hausse du prix de l’or en dollars, pas la dévaluation du "
  "dollar.",
  "59,1 % est la part de valeur conservée, pas la dévaluation.",
  "14,3 % est la dévaluation de la livre sterling en 1967."])

L.courte('c27-09', 'raisonner', T('beggar', 'c27-09'),
 "Pourquoi les dévaluations compétitives des années 1930 sont-elles qualifiées "
 "de politiques d’appauvrissement du voisin ?",
 "Une dévaluation améliore la compétitivité-prix des producteurs nationaux et "
 "soutient l’activité en période de récession, mais cette amélioration est "
 "relative : elle se fait au détriment des producteurs étrangers, qui perdent "
 "des parts de marché. Les partenaires sont donc incités à dévaluer à leur tour, "
 "ce qui annule l’avantage initial. Si tous les pays dévaluent les uns par "
 "rapport aux autres, aucun ne peut améliorer durablement sa compétitivité "
 "relative : l’escalade désorganise le commerce international sans bénéfice "
 "collectif.",
 [(["competitivite", "exportation"], "le gain de compétitivité recherché"),
  (["detriment", "partenaire", "etranger", "voisin"], "le caractère relatif du gain"),
  (["represailles", "a son tour", "escalade", "devaluent"], "l’enchaînement des ripostes"),
  (["commerce", "desorgan", "collectif"], "l’absence d’amélioration collective")],
 "Le mécanisme sera précisément ce que le FMI est chargé d’empêcher après 1944 : "
 "l’interdiction des dévaluations compétitives unilatérales et l’obligation de "
 "faire approuver tout changement de parité supérieur à 10 % répondent "
 "directement à l’expérience des années 1930. C’est l’exemple canonique du "
 "passage d’un désordre monétaire à une règle institutionnelle.")

L.qcm('c27-09', 'comprendre', T('bloc-or', 'c27-09'),
 "Quels pays composent principalement le bloc-or après 1931 ?",
 ["Le Royaume-Uni, les États-Unis et le Canada",
  "L’Allemagne, l’Italie et le Japon",
  "La France, la Belgique, les Pays-Bas, la Suisse et la Pologne",
  "La Russie, la Turquie et la Grèce"],
 2,
 "Ces pays cherchent à maintenir leur monnaie liée à l’or après les "
 "dévaluations britannique puis américaine. Mais celles-ci dégradent leur "
 "compétitivité relative : la Belgique dévalue en 1935, la France en 1936 sous le "
 "Front populaire. L’abandon progressif des anciennes parités confirme l’échec de "
 "la reconstruction monétaire de l’entre-deux-guerres.",
 ["Le Royaume-Uni et les États-Unis sont précisément ceux qui quittent l’or les "
  "premiers.",
  "L’Allemagne développe une zone mark fondée sur des accords bilatéraux et des "
  "contrôles de change.",
  "Ces pays ne font pas partie du groupe cité par le cours."])

L.assoc('c27-09', 'connaitre', T('zone sterling', 'c27-09'),
 "Associez chaque zone monétaire des années 1930 à sa caractéristique.",
 [["Zone sterling", "Pays liés au Royaume-Uni par leurs relations monétaires et commerciales"],
  ["Zone dollar", "Économies utilisant davantage le dollar comme référence"],
  ["Bloc-or", "Pays maintenant temporairement leurs anciennes parités-or"],
  ["Zone mark", "Relations encadrées par des accords bilatéraux et des contrôles de change"]],
 "La fragmentation en zones est l’aboutissement de la crise : protectionnisme "
 "commercial, retrait des capitaux internationaux, dévaluations compétitives et "
 "contrôles de change produisent ensemble un système qui ne fonctionne plus "
 "comme un ensemble cohérent de règles communes. Les États privilégient leurs "
 "intérêts nationaux et leurs zones d’influence.")

L.vf('c27-09', 'raisonner', T('asymetrie des mecanismes', 'c27-09'),
 "La concentration de près de 70 % des réserves mondiales d’or aux États-Unis et "
 "en France en 1932 illustre l’asymétrie des mécanismes d’ajustement.",
 True,
 "Les pays excédentaires accumulent les réserves tandis que les pays "
 "déficitaires en manquent. Comme les premiers stérilisent leurs entrées d’or, "
 "ils échappent à l’inflation qui devrait réduire leur excédent. L’or n’est donc "
 "pas réparti de manière à garantir un ajustement équilibré : la contrainte pèse "
 "entièrement sur les déficitaires, qui subissent des pressions "
 "déflationnistes.",
 src="L’asymétrie des mécanismes d’ajustement")
