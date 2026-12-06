# -*- coding: utf-8 -*-
"""Banque de quiz du chapitre 7 de deuxième année (ch. 27) — seconde moitié.

Sous-parties c27-10 à c27-25 : Bretton Woods, le FMI, le privilège
exorbitant, le dilemme de Triffin, les changes flottants, la coopération
monétaire, la dédollarisation et les scénarios d'avenir.
"""
from q_base import lot, trouver

L = lot(27)
T = lambda m, sp=None, d=0: trouver(27, m, depuis=d, sp=sp)

# ============================================================ c27-10

L.qcm('c27-10', 'connaitre', T('du 1er au 22 juillet 1944', 'c27-10'),
 "Combien de pays participent à la conférence de Bretton Woods de juillet 1944 ?",
 ["24 pays", "44 pays", "64 pays", "84 pays"],
 1,
 "La conférence se tient aux États-Unis du 1er au 22 juillet 1944 et réunit les "
 "délégations de 44 pays alliés. Ce chiffre est important pour deux raisons : il "
 "montre que la reconstruction monétaire est pensée comme un projet multilatéral, "
 "et il rappelle que les puissances de l’Axe en sont exclues. Les grandes "
 "orientations sont cependant déjà largement arrêtées par les négociations "
 "bilatérales engagées entre Londres et Washington dès 1942.",
 ["24 ne correspond à aucune des conférences monétaires du chapitre.",
  "64 confond le nombre de participants avec le nombre d’États membres ultérieurs du FMI.",
  "84 surestime largement le nombre de pays alliés représentés en 1944."])

L.qcmm('c27-10', 'comprendre', T('Ces phenomenes ont renforce les tensions', 'c27-10'),
 "Quels désordres de l’entre-deux-guerres les Alliés veulent-ils empêcher de "
 "revenir en reconstruisant un SMI coopératif ?",
 ["L’effondrement de l’étalon de change-or",
  "Les dévaluations compétitives",
  "La fragmentation de l’économie mondiale en zones monétaires",
  "La création d’une monnaie supranationale",
  "Le développement du protectionnisme et des contrôles de change"],
 [0, 1, 2, 4],
 "Le cours énumère six désordres : l’effondrement de l’étalon de change-or, les "
 "dévaluations compétitives, le protectionnisme, les crises bancaires et "
 "financières, les contrôles de change et la fragmentation en zones monétaires. "
 "L’objectif fondamental du nouveau système est d’empêcher que les États "
 "cherchent à résoudre leurs difficultés économiques au détriment de leurs "
 "partenaires. La monnaie supranationale n’est pas un désordre à éviter : c’est "
 "au contraire la solution que proposera Keynes et que les Alliés écarteront.",
 ["Exact : son effondrement figure en tête de la liste des désordres.",
  "Exact : elles sont la cible explicite du futur FMI.",
  "Exact : la fragmentation en zones monétaires est citée par le cours.",
  "C’est le projet de Keynes, donc une proposition de remède, pas un désordre.",
  "Exact : protectionnisme et contrôles de change sont deux des six phénomènes cités."])

L.qcm('c27-10', 'comprendre', T('Comment garantir des taux de change stables', 'c27-10'),
 "Quelle est la problématique centrale à laquelle Bretton Woods doit répondre ?",
 ["Comment revenir aux parités d’avant 1914 malgré la divergence des prix ?",
  "Comment supprimer définitivement l’or du système monétaire international ?",
  "Comment garantir des taux de change stables sans imposer aux pays "
  "déficitaires des politiques déflationnistes systématiques ?",
  "Comment interdire toute modification des parités officielles ?"],
 2,
 "L’étalon-or classique privilégiait la stabilité des parités, mais au prix de "
 "politiques déflationnistes coûteuses. Après 1945, les gouvernements veulent "
 "poursuivre simultanément l’équilibre extérieur (stabilité des changes, "
 "paiements internationaux, absence de dévaluations compétitives) et l’équilibre "
 "intérieur (croissance, reconstruction, plein emploi). La réponse tient en deux "
 "éléments : des parités fixes mais ajustables, et une institution "
 "internationale capable de fournir une assistance financière temporaire.",
 ["Le retour aux anciennes parités est précisément l’erreur des années 1920 que le système veut éviter.",
  "L’or reste au contraire central dans le plan retenu, à travers la convertibilité du dollar.",
  "Le caractère ajustable des parités est une innovation revendiquée du système, pas une interdiction."])

L.assoc('c27-10', 'connaitre', T('DomaineInstitution ou accord', 'c27-10'),
 "Associez chaque institution ou accord de l’après-guerre à son objectif.",
 [["ONU (1945)", "favoriser la coopération politique et la paix"],
  ["GATT (1947)", "réduire les obstacles au commerce international"],
  ["FMI (1944)", "organiser la stabilité monétaire et la coopération"],
  ["BIRD (1944)", "financer la reconstruction puis le développement"]],
 "Le FMI et la BIRD sont issus directement des accords de Bretton Woods. Le "
 "GATT est conclu ultérieurement, en 1947 : il ne constitue pas une institution "
 "créée par ces accords, même s’il appartient au même projet d’ordre "
 "international coopératif. Cette distinction est régulièrement sanctionnée dans "
 "les copies.")

L.vf('c27-10', 'connaitre', T('deux tiers du stock mondial', 'c27-10'),
 "À la fin de la Seconde Guerre mondiale, les États-Unis détiennent environ les "
 "deux tiers du stock mondial d’or monétaire.",
 True,
 "Le chiffre est exact et constitue l’argument décisif du rapport de force. Le "
 "Royaume-Uni sort de la guerre financièrement affaibli, ayant perdu une partie "
 "de ses réserves et de sa puissance financière, tandis que les États-Unis "
 "cumulent la première puissance industrielle, des marchés financiers profonds, "
 "des réserves d’or considérables et une monnaie appelée à jouer un rôle "
 "international croissant. Le choix du système traduit donc le passage d’une "
 "domination monétaire britannique à une domination américaine.",
 "Deux tiers du stock mondial d’or monétaire en 1945.")

L.courte('c27-10', 'raisonner', T('passage d une domination monetaire britannique', 'c27-10'),
 "Pourquoi peut-on dire que l’architecture de Bretton Woods n’est pas seulement "
 "un choix technique ?",
 "Les deux projets en présence sont techniquement cohérents : le plan Keynes "
 "repose sur une monnaie supranationale et un ajustement symétrique, le plan "
 "White sur le dollar convertible en or et un ajustement asymétrique. Ce qui "
 "tranche entre eux n’est pas leur qualité économique, mais le rapport de force : "
 "les États-Unis détiennent les deux tiers de l’or monétaire mondial et sont la "
 "première puissance industrielle, le Royaume-Uni sort appauvri de la guerre. Le "
 "système monétaire international retenu consacre donc le nouveau leadership "
 "américain, ce qui explique aussi sa fragilité future : il fait dépendre la "
 "liquidité mondiale des décisions d’un seul État.",
 [(["keynes", "bancor", "supranational"], "le projet britannique écarté"),
  (["white", "dollar"], "le projet américain retenu"),
  (["or", "deux tiers", "66", "reserves"], "l’argument matériel du rapport de force"),
  (["puissance", "rapport de force", "leadership", "hegemon"], "la nature politique du choix")],
 "C’est l’argument à mobiliser pour relier l’histoire monétaire à l’analyse de "
 "l’hégémonie : un SMI est une institution, et une institution reflète la "
 "distribution du pouvoir au moment où elle est écrite. L’idée se réemploie "
 "directement pour analyser l’échec du leadership américain après 1968 et les "
 "tentatives actuelles de dédollarisation.")

# ============================================================ c27-11

L.qcm('c27-11', 'connaitre', T('destinee a servir au reglement', 'c27-11'),
 "Qu’est-ce que le bancor dans le projet de Keynes ?",
 ["Une monnaie nationale convertible en or appelée à devenir internationale",
  "Une unité monétaire internationale créée ex nihilo par une institution "
  "supranationale pour régler et compenser les transactions entre pays",
  "Un panier de devises servant d’unité de compte au FMI",
  "Un certificat d’or émis par la Banque d’Angleterre"],
 1,
 "Le bancor serait une unité de compte internationale émise par une institution "
 "supranationale, et non par un État particulier. Créé ex nihilo selon les "
 "besoins du système, il affranchirait l’alimentation du SMI en liquidités de la "
 "production mondiale d’or, des réserves métalliques d’un pays et de la "
 "politique monétaire d’une puissance nationale. Keynes refuse en effet qu’une "
 "monnaie nationale domine le SMI, parce que cela crée des asymétries au profit "
 "du pays émetteur.",
 ["C’est la logique du plan White, qui conserve au contraire un rôle central à l’or et au dollar.",
  "La description correspond aux DTS créés en 1969, qui ne sont pas le bancor.",
  "Le bancor n’est pas un actif métallique et n’est pas émis par une banque centrale nationale."])

L.qcm('c27-11', 'connaitre', T('International Clearing Union', 'c27-11'),
 "Quel serait le rôle de l’International Clearing Union imaginée par Keynes ?",
 ["Surveiller les parités déclarées par les États membres",
  "Fixer le prix de l’or sur les marchés privés",
  "Financer la reconstruction des économies détruites par la guerre",
  "Émettre le bancor, organiser les règlements, enregistrer les positions "
  "créditrices et débitrices et fournir des liquidités aux pays en difficulté"],
 3,
 "L’ICU fonctionnerait comme une sorte de banque centrale supranationale : elle "
 "émettrait le bancor, organiserait les règlements entre pays, tiendrait les "
 "positions créditrices et débitrices et prêterait aux pays confrontés à des "
 "déséquilibres temporaires. Dans l’exemple du cours, une importation française "
 "de marchandises britanniques se traduit par une position française débitée en "
 "bancors et une position britannique créditée, sans passer par une monnaie "
 "nationale de règlement.",
 ["C’est la mission du futur FMI dans le plan White, pas celle de l’ICU.",
  "Aucun des deux plans ne confie à une institution la fixation du prix privé de l’or.",
  "Le financement de la reconstruction relève de la BIRD, non de la chambre de compensation."])

L.vf('c27-11', 'comprendre', T('ne signifie pas la disparition des monnaies nationales', 'c27-11'),
 "Dans le projet de Keynes, les monnaies nationales disparaîtraient et le marché "
 "des changes serait aboli.",
 False,
 "Le cours corrige explicitement cette simplification fréquente. Les monnaies "
 "nationales continueraient d’exister et leurs parités seraient définies par "
 "rapport au bancor. Le projet visait surtout à remplacer le rôle central des "
 "devises nationales dans les règlements officiels internationaux, et non à "
 "supprimer les monnaies ou les échanges de devises. Dire que le marché des "
 "changes serait « aboli » est donc une erreur à éviter en dissertation.",
 "Les parités nationales seraient définies par rapport au bancor.")

L.qcmm('c27-11', 'raisonner', T('pays excedentaires participent egalement', 'c27-11'),
 "Pourquoi Keynes veut-il un ajustement symétrique des balances des paiements ?",
 ["Parce que sous l’étalon-or les pays déficitaires devaient supporter seuls "
  "l’ajustement par la hausse des taux, la déflation et le chômage",
  "Parce qu’un excédent extérieur correspond à une demande nette provenant de "
  "l’étranger, que tous les pays ne peuvent dégager simultanément",
  "Parce qu’un système qui contraint tous les déficitaires à réduire leurs "
  "dépenses risque de provoquer une contraction générale de l’activité",
  "Parce que les pays excédentaires accumulent des créances sans subir de "
  "contrainte équivalente",
  "Parce que la production mondiale d’or est insuffisante pour financer les "
  "déficits"],
 [0, 1, 2, 3],
 "La préoccupation de Keynes est la stabilité macroéconomique internationale : "
 "si chaque pays déficitaire doit comprimer sa demande, la demande mondiale se "
 "contracte. Il propose donc des mécanismes incitant les pays excédentaires à "
 "contribuer au rééquilibrage, y compris des pénalités sur les positions "
 "créditrices excessives. L’argument de la rareté de l’or est réel mais "
 "justifie le bancor, pas la symétrie de l’ajustement : ce sont deux volets "
 "distincts du projet.",
 ["Exact : c’est le constat de départ de Keynes sur l’étalon-or.",
  "Exact : tous les pays ne peuvent être simultanément excédentaires.",
  "Exact : c’est le risque de spirale déflationniste mondiale.",
  "Exact : l’asymétrie des contraintes est le cœur de la critique.",
  "Cet argument fonde la création du bancor, non la symétrie de l’ajustement."])

L.qcm('c27-11', 'comprendre', T('White souhaite conserver un role important a l or', 'c27-11'),
 "Pourquoi le plan White conserve-t-il un rôle important à l’or ?",
 ["Parce que l’or garantit mécaniquement le plein emploi",
  "Parce que les États-Unis disposent des plus grandes réserves mondiales d’or",
  "Parce que le GATT impose un ancrage métallique aux monnaies",
  "Parce que Keynes avait renoncé à son projet avant la conférence"],
 1,
 "Le plan américain repose sur l’or, le dollar, des taux de change fixes mais "
 "ajustables et une institution chargée de surveiller les parités. Conserver "
 "l’or revient à valoriser l’actif dont les États-Unis détiennent l’essentiel, "
 "et faire du dollar la monnaie centrale revient à placer leur monnaie au cœur "
 "du système. Le projet reprend donc la logique de l’étalon de change-or de "
 "l’entre-deux-guerres, mais en accordant au dollar la place centrale.",
 ["L’or n’a aucun lien mécanique avec le plein emploi ; c’est au contraire l’argument de Keynes contre lui.",
  "Le GATT est postérieur (1947) et ne porte pas sur les régimes de change.",
  "Keynes défend son projet jusqu’à la conférence : c’est le rapport de force qui le fait échouer."])

L.assoc('c27-11', 'comprendre', T('CriterePlan KeynesPlan White', 'c27-11'),
 "Associez chaque élément au plan auquel il appartient.",
 [["Bancor, unité supranationale créée ex nihilo", "plan Keynes"],
  ["International Clearing Union", "plan Keynes"],
  ["Dollar convertible en or comme monnaie internationale", "plan White"],
  ["Ajustement principalement imposé aux pays déficitaires", "plan White"],
  ["Ajustement symétrique entre déficitaires et excédentaires", "plan Keynes"]],
 "Le tableau comparatif du cours montre que les deux plans convergent sur deux "
 "points — changes fixes ajustables et possibilité de contrôler les mouvements "
 "de capitaux — et divergent sur l’essentiel : la nature de la monnaie "
 "internationale, l’institution, le rôle de l’or, la répartition de l’effort "
 "d’ajustement et le mode de fourniture des liquidités.")

L.courte('c27-11', 'raisonner', T('ne depend pas uniquement de considerations techniques', 'c27-11'),
 "Que change l’adoption du plan White plutôt que du plan Keynes pour la suite de "
 "l’histoire monétaire internationale ?",
 "En retenant le plan White, le système fait reposer la liquidité mondiale sur "
 "une monnaie nationale au lieu d’une unité supranationale. Trois conséquences "
 "en découlent. D’abord l’émetteur obtient un privilège exorbitant : il règle "
 "ses déficits dans sa propre monnaie. Ensuite l’effort d’ajustement reste "
 "asymétrique, les pays déficitaires devant défendre leur parité tandis que les "
 "excédentaires accumulent des réserves sans contrainte équivalente. Enfin, et "
 "surtout, la quantité de liquidités internationales dépend du déficit "
 "américain, ce qui engendre le dilemme de Triffin : fournir des dollars au "
 "monde revient à dégrader la crédibilité de leur conversion en or. L’échec de "
 "1971 est donc inscrit dans le choix de 1944.",
 [(["nationale", "dollar"], "le choix d’une monnaie nationale"),
  (["privilege", "deficit sans pleurs", "exorbitant"], "l’avantage de l’émetteur"),
  (["asymetr", "deficitaire"], "la répartition inégale de l’ajustement"),
  (["triffin", "confiance", "liquidite"], "la contradiction structurelle qui en découle")],
 "C’est le fil conducteur du chapitre : on peut relier d’un seul raisonnement "
 "1944, 1960 et 1971. Le candidat qui sait montrer que le dilemme de Triffin est "
 "la conséquence logique du choix institutionnel initial dispose d’une "
 "démonstration complète, bien plus solide qu’un simple récit chronologique.")

# ============================================================ c27-12

L.qcm('c27-12', 'connaitre', T('premier niveau : le dollar est defini par rapport a l or', 'c27-12'),
 "Quelle est la parité officielle du dollar en or sous Bretton Woods ?",
 ["1 once d’or = 20,67 dollars",
  "1 once d’or = 35 dollars",
  "1 once d’or = 38 dollars",
  "1 once d’or = 42,22 dollars"],
 1,
 "La hiérarchie monétaire du système comporte deux niveaux : le dollar est "
 "défini par rapport à l’or au taux de 35 dollars l’once, et les autres monnaies "
 "sont définies par rapport au dollar. Les taux de change croisés se déduisent "
 "alors des parités respectives avec le dollar. La différence avec l’étalon-or "
 "classique est décisive : chaque monnaie n’est plus directement définie par un "
 "poids d’or, le dollar devenant l’intermédiaire central entre l’or et les "
 "autres monnaies.",
 ["20,67 dollars était la parité d’avant 1933, antérieure à Bretton Woods.",
  "38 dollars correspond au réajustement décidé après les accords du Smithsonian.",
  "42,22 dollars est une parité des années 1973, après l’effondrement du système."])

L.qcm('c27-12', 'connaitre', T('marges de fluctuation autorisees', 'c27-12'),
 "Quelles sont les marges de fluctuation autorisées autour de la parité "
 "officielle sous Bretton Woods ?",
 ["± 0,25 %", "± 1 %", "± 2,25 %", "± 15 %"],
 1,
 "Les marges initiales sont de ± 1 % autour de la parité déclarée. Elles sont "
 "nécessaires parce que l’offre et la demande de devises varient quotidiennement "
 "et qu’il serait impossible de maintenir le taux exactement à sa parité "
 "centrale ; elles autorisent de petites fluctuations sans remettre en cause la "
 "stabilité du système. Pour une parité de 1 dollar = 5 unités, la bande va donc "
 "de 4,95 à 5,05 unités.",
 ["± 0,25 % serait une bande plus étroite que celle retenue en 1944.",
  "± 2,25 % est l’élargissement décidé en décembre 1971 par les accords du Smithsonian.",
  "± 15 % correspond aux marges élargies du SME après 1993."])

L.ordre('c27-12', 'appliquer', T('monnaie nationale se deprecie', 'c27-12'),
 "Remettez dans l’ordre la défense d’une monnaie soumise à une pression à la "
 "baisse sous Bretton Woods.",
 ["Les agents vendent la monnaie nationale pour acheter des dollars",
  "Le taux de change atteint la limite inférieure de la bande de fluctuation",
  "La banque centrale vend des dollars prélevés sur ses réserves et achète sa "
  "propre monnaie",
  "La demande de monnaie nationale augmente et le taux de change est soutenu",
  "Les réserves de change de la banque centrale diminuent"],
 "La chaîne est à connaître dans les deux sens : un pays dont la monnaie "
 "s’apprécie doit à l’inverse vendre sa propre monnaie et acheter des dollars. "
 "Dans les deux cas, l’intervention modifie la liquidité intérieure, ce qui "
 "crée une contrainte sur la politique monétaire nationale. La banque centrale "
 "peut tenter de neutraliser cet effet par des opérations de stérilisation, mais "
 "elle ne peut pas défendre indéfiniment sa parité si ses réserves s’épuisent.")

L.assoc('c27-12', 'connaitre', T('baisse de la valeur d une monnaie sur le marche', 'c27-12'),
 "Associez chaque terme à sa définition exacte.",
 [["Dépréciation", "baisse de la valeur d’une monnaie sur le marché, en change flexible"],
  ["Dévaluation", "décision officielle d’abaisser la parité, en change fixe"],
  ["Réévaluation", "décision officielle d’augmenter la parité"]],
 "La distinction est une exigence de vocabulaire constamment vérifiée : "
 "dépréciation et appréciation relèvent du marché en changes flexibles, "
 "dévaluation et réévaluation sont des décisions officielles en changes fixes. "
 "Parler de « dévaluation de l’euro » est donc un contresens, puisque l’euro "
 "flotte.")

L.vf('c27-12', 'raisonner', T('il serait donc excessif de dire que toute devaluation', 'c27-12'),
 "Sous Bretton Woods, toute dévaluation, quelle que soit son ampleur, exigeait "
 "une autorisation préalable identique du FMI.",
 False,
 "Le cours apporte ici une précision juridique importante. Les règles initiales "
 "prévoyaient une consultation du FMI et des modalités différentes selon "
 "l’ampleur cumulée des changements de parité : les modifications importantes, "
 "notamment au-delà de 10 %, étaient soumises à l’intervention du Fonds. Il "
 "serait donc excessif d’affirmer que toute dévaluation, sans exception, "
 "nécessitait la même autorisation préalable. Le principe demeure néanmoins "
 "qu’une modification doit répondre à un déséquilibre fondamental et non à une "
 "stratégie d’appauvrissement du voisin.",
 "Modalités différenciées selon l’ampleur cumulée, seuil de 10 %.")

L.courte('c27-12', 'raisonner', T('possibilite d ajustement', 'c27-12'),
 "En quoi le caractère « fixe mais ajustable » des parités constitue-t-il un "
 "compromis ?",
 "Le système cherche à combiner trois exigences contradictoires. La stabilité "
 "des changes, d’abord, est obtenue par des parités déclarées et des marges "
 "étroites de ± 1 % que les banques centrales doivent défendre. La possibilité "
 "d’ajustement, ensuite, autorise la modification de la parité en cas de "
 "déséquilibre fondamental, ce qui évite les politiques déflationnistes "
 "prolongées qui avaient fragilisé le Royaume-Uni dans les années 1920. La "
 "coopération internationale, enfin, encadre ces modifications par la "
 "surveillance du FMI, afin d’empêcher le retour des dévaluations compétitives "
 "des années 1930. Le compromis consiste donc à rendre la parité révisable sans "
 "la rendre manipulable.",
 [(["1", "marge", "stabilite"], "la contrainte de stabilité"),
  (["ajustab", "desequilibre fondamental", "devalu"], "la soupape d’ajustement"),
  (["1920", "deflation", "chomage"], "l’erreur historique évitée"),
  (["fmi", "surveillance", "cooperation"], "l’encadrement multilatéral")],
 "La formule « stabilité + ajustement + coopération » résume le système en une "
 "ligne et peut servir de transition dans une copie. Elle permet aussi de "
 "mesurer l’échec de 1971 : c’est le troisième terme, la coopération, qui cède "
 "le premier quand les États-Unis privilégient leurs objectifs intérieurs.")

# ============================================================ c27-13

L.qcm('c27-13', 'connaitre', T('Participation attribuee a chaque Etat membre', 'c27-13'),
 "Qu’est-ce qu’une quote-part au FMI ?",
 ["Le montant maximal qu’un pays peut emprunter en une seule opération",
  "La part d’or qu’un pays doit déposer auprès du Fonds",
  "La participation attribuée à chaque État membre, qui détermine sa "
  "contribution financière, son poids institutionnel et son accès aux ressources",
  "Le pourcentage de ses réserves qu’un pays doit détenir en DTS"],
 2,
 "La quote-part peut être comparée à une participation au capital d’une "
 "société : plus elle est élevée, plus le poids du pays dans l’institution est "
 "important. Elle remplit quatre fonctions : financer le FMI, déterminer les "
 "droits de vote, servir de référence à l’accès aux financements et répartir les "
 "allocations générales de DTS. Sa détermination dépend de la taille de "
 "l’économie, de son ouverture internationale, de ses réserves et de divers "
 "indicateurs économiques.",
 ["L’accès aux ressources est calibré par référence à la quote-part, mais celle-ci n’est pas un plafond d’emprunt.",
  "La quote-part n’est pas un dépôt d’or : elle est une participation.",
  "Les allocations de DTS sont réparties selon les quotes-parts, mais aucune obligation de détention n’en découle."])

L.qcmm('c27-13', 'comprendre', T('Les quotes-parts remplissent plusieurs fonctions', 'c27-13'),
 "Quelles fonctions les quotes-parts remplissent-elles au FMI ?",
 ["Financer les ressources de l’institution",
  "Déterminer les droits de vote des États membres",
  "Servir de référence aux mécanismes d’accès aux financements",
  "Répartir les allocations générales de DTS",
  "Fixer le taux de change des monnaies des États membres"],
 [0, 1, 2, 3],
 "Les quatre premières fonctions sont celles énumérées par le cours. La "
 "cinquième est fausse : les parités sont déclarées par les États eux-mêmes, le "
 "FMI n’en est que le surveillant. Le cours ajoute une distinction importante : "
 "les financements accordés par le Fonds, les allocations de DTS et les droits "
 "de vote sont tous liés aux quotes-parts, mais ne sont pas identiques — les DTS "
 "sont des actifs de réserve créés par le Fonds, pas de simples prêts.",
 ["Exact : chaque pays contribue aux ressources du Fonds.",
  "Exact : la répartition du pouvoir de décision en dépend pour l’essentiel.",
  "Exact : le montant de la quote-part sert de référence d’accès.",
  "Exact : les allocations générales sont proportionnelles aux quotes-parts.",
  "Faux : les parités sont déclarées par les États, le FMI les surveille."])

L.qcm('c27-13', 'appliquer', T('majorite qualifiee de 85', 'c27-13'),
 "Pourquoi les États-Unis disposent-ils d’un pouvoir de blocage au FMI ?",
 ["Parce qu’ils président statutairement le conseil d’administration",
  "Parce que certaines décisions majeures exigent 85 % des voix et qu’ils "
  "détiennent plus de 15 % des droits de vote",
  "Parce qu’ils fournissent l’intégralité des ressources du Fonds",
  "Parce que le siège du FMI est situé à Washington"],
 1,
 "Le raisonnement est arithmétique : une majorité qualifiée de 85 % signifie "
 "qu’un membre détenant plus de 15 % des droits de vote peut bloquer seul la "
 "décision. Le cours ajoute une précision à ne pas manquer : la quote-part et la "
 "part des droits de vote ne sont pas strictement identiques, car les droits de "
 "vote comprennent également des voix de base. Le pouvoir de blocage doit donc "
 "être expliqué à partir des droits de vote, et pas seulement du pourcentage de "
 "quote-part.",
 ["La direction du Fonds n’est pas le fondement du pouvoir de blocage.",
  "Les ressources proviennent de l’ensemble des membres, non des seuls États-Unis.",
  "La localisation du siège n’a aucun effet juridique sur les majorités requises."])

L.assoc('c27-13', 'comprendre', T('Difficulte temporaireDesequilibre structurel', 'c27-13'),
 "Associez chaque situation au traitement que prévoit le système.",
 [["Besoin ponctuel de devises après un choc transitoire",
   "financement temporaire du FMI, parité éventuellement maintenue"],
  ["Déséquilibre extérieur persistant, incompatible avec la parité",
   "ajustement économique plus profond, dévaluation éventuellement nécessaire"],
  ["Objectif poursuivi dans le premier cas", "traverser le choc"],
  ["Objectif poursuivi dans le second cas", "restaurer durablement l’équilibre"]],
 "La distinction entre déséquilibre temporaire et déséquilibre structurel est la "
 "clé du fonctionnement du FMI : le Fonds ne supprime pas le déséquilibre, il "
 "donne au pays le temps de procéder à l’ajustement nécessaire. Confondre les "
 "deux cas conduit à l’erreur classique qui consiste à présenter le FMI comme un "
 "mécanisme de résorption automatique des déficits.")

L.vf('c27-13', 'raisonner', T('retablissement de l equilibre exterieur peut entrainer', 'c27-13'),
 "La conditionnalité des financements du FMI peut faire réapparaître la "
 "contradiction entre équilibre extérieur et équilibre intérieur.",
 True,
 "L’assistance n’est pas nécessairement inconditionnelle : le Fonds peut "
 "demander des ajustements budgétaires, des réformes, des mesures monétaires ou "
 "des actions de réduction des déséquilibres extérieurs. Or une politique "
 "restrictive diminue les importations en réduisant la demande intérieure : le "
 "rétablissement de l’équilibre extérieur passe donc par une dégradation "
 "temporaire de la situation intérieure. Cette tension rappelle exactement celle "
 "qui existait sous l’étalon-or, que Bretton Woods prétendait justement "
 "surmonter.",
 "La conditionnalité varie selon les périodes, les instruments et les situations.")

L.courte('c27-13', 'raisonner', T('innovation majeure par rapport a l etalon-or', 'c27-13'),
 "En quoi le FMI constitue-t-il une innovation majeure par rapport à l’étalon-or ?",
 "L’étalon-or du XIXe siècle ne comportait aucune institution monétaire "
 "internationale : il reposait sur les engagements de convertibilité des banques "
 "centrales, les mouvements d’or, les politiques monétaires nationales et la "
 "confiance dans la livre sterling. Aucun organisme ne surveillait "
 "collectivement les politiques de change, et aucun ne pouvait prêter à un pays "
 "à court de réserves. Le FMI apporte les deux : une surveillance multilatérale "
 "des modifications de parité, destinée à empêcher le retour des dévaluations "
 "compétitives, et un financement temporaire des déséquilibres de balance des "
 "paiements, qui donne au pays le temps de s’ajuster sans provoquer "
 "immédiatement une récession. L’innovation est donc institutionnelle : la "
 "coopération cesse d’être spontanée pour devenir organisée.",
 [(["aucune institution", "pas d institution", "n existait pas", "sterling"],
    "l’absence d’institution sous l’étalon-or"),
  (["surveillance", "parite", "devaluation competitive"], "la fonction de surveillance"),
  (["financement", "pret", "reserves", "temporaire"], "la fonction de financement"),
  (["temps", "ajustement", "recession"], "l’intérêt du délai accordé")],
 "Cette comparaison est le passage obligé de toute dissertation sur la "
 "régulation du SMI : elle permet d’opposer une coopération implicite, fondée "
 "sur la confiance, à une coopération institutionnalisée, fondée sur des règles "
 "et des ressources. On peut y ajouter que le FMI ne fait pas disparaître les "
 "conflits entre stabilité monétaire, croissance et emploi : il les déplace.")

# ============================================================ c27-14

L.qcm('c27-14', 'connaitre', T('le soleil autour duquel gravitent', 'c27-14'),
 "À qui doit-on la formule présentant le dollar de 1944 comme « le soleil autour "
 "duquel s’organisent les autres monnaies satellites » ?",
 ["Robert Triffin, Gold and the Dollar Crisis",
  "Jacques Rueff, L’âge de l’inflation",
  "Henri Bourguinat, Les vertiges de la finance internationale",
  "Barry Eichengreen, Exorbitant Privilege"],
 2,
 "La formule est d’Henri Bourguinat, dans Les vertiges de la finance "
 "internationale (1987). Elle illustre la hiérarchie monétaire instaurée par "
 "Bretton Woods et permet d’enchaîner sur les trois fonctions que le dollar "
 "remplit alors : unité de compte, puisque les autres monnaies se définissent "
 "par rapport à lui ; moyen de paiement, puisqu’il sert aux transactions et aux "
 "interventions de change ; réserve de valeur, puisque les banques centrales en "
 "détiennent et qu’il est officiellement convertible en or.",
 ["Triffin formule le dilemme entre liquidité et confiance, pas cette image.",
  "Rueff est l’auteur du « merveilleux secret du déficit sans pleurs ».",
  "Eichengreen analyse le privilège exorbitant en 2011, bien après cette formule."])

L.qcm('c27-14', 'connaitre', T('economies etrangeres ne disposent pas de suffisamment', 'c27-14'),
 "Qu’appelle-t-on le dollar gap ?",
 ["La situation dans laquelle les économies étrangères ne disposent pas de "
  "suffisamment de dollars pour financer leurs paiements internationaux",
  "L’écart entre le prix officiel et le prix privé de l’or",
  "L’excédent de dollars détenus hors des États-Unis par rapport aux réserves "
  "d’or américaines",
  "La différence de taux d’intérêt entre les dépôts en dollars et en livres"],
 0,
 "Au lendemain de la guerre, les États-Unis disposent d’une économie productive "
 "puissante et de larges excédents extérieurs, tandis que les pays européens "
 "dévastés ont besoin d’importer équipements, matières premières, biens "
 "alimentaires et machines. Or ces importations se règlent principalement en "
 "dollars, dont ils manquent. Le paradoxe est que les États-Unis possèdent la "
 "monnaie internationale sans que les autres pays en disposent suffisamment : le "
 "système manque de liquidités internationales, ce qui menace directement la "
 "reconstruction et le commerce mondial.",
 ["C’est l’écart constaté après la mise en place du double marché de l’or en 1968.",
  "C’est le dollar glut, la situation inverse qui nourrira le dilemme de Triffin.",
  "Cet écart de rendement concerne le marché des eurodollars, pas le dollar gap."])

L.ordre('c27-14', 'raisonner', T('plus les engagements potentiels de conversion', 'c27-14'),
 "Remettez dans l’ordre l’enchaînement qui transforme un problème de liquidité "
 "en problème de confiance.",
 ["Les économies étrangères manquent de dollars pour financer leurs paiements",
  "Les États-Unis diffusent des dollars par leurs importations, investissements, "
  "prêts et aides",
  "Les pays étrangers peuvent régler leurs transactions, constituer des réserves "
  "et défendre leurs parités",
  "Les dollars détenus à l’étranger s’accumulent et les engagements potentiels "
  "de conversion en or augmentent",
  "La confiance dans la convertibilité du dollar en or se fragilise"],
 "Cet enchaînement est la matrice du dilemme de Triffin : la solution du "
 "problème initial — fournir des liquidités — produit le problème suivant — "
 "garantir leur valeur. Le savoir présenter en cinq étapes permet de traiter "
 "d’un seul mouvement la période 1945-1971, en montrant que la crise n’est pas "
 "un accident mais l’aboutissement du fonctionnement normal du système.")

L.qcmm('c27-14', 'comprendre', T('Plusieurs canaux peuvent assurer cette diffusion', 'c27-14'),
 "Par quels canaux les États-Unis alimentent-ils le reste du monde en dollars ?",
 ["Les importations américaines",
  "Les investissements américains à l’étranger",
  "Les prêts internationaux et les transferts financiers",
  "Les programmes d’aide extérieure",
  "La vente d’or aux banques centrales étrangères"],
 [0, 1, 2, 3],
 "Le cours énumère quatre canaux de diffusion : importations, investissements à "
 "l’étranger, prêts et transferts financiers, programmes d’aide extérieure. La "
 "vente d’or ne diffuse pas de dollars : elle les retire au contraire de la "
 "circulation internationale en les échangeant contre du métal, et réduit les "
 "réserves américaines. Dans l’immédiat après-guerre, le canal courant joue un "
 "rôle limité puisque les États-Unis sont excédentaires : ce sont donc les "
 "sorties de capitaux qui portent l’essentiel de la diffusion.",
 ["Exact : les importations transfèrent des dollars aux fournisseurs étrangers.",
  "Exact : les IDE américains diffusent des dollars en Europe et en Asie.",
  "Exact : prêts et transferts figurent parmi les canaux cités.",
  "Exact : l’aide extérieure, dont le plan Marshall, est le canal majeur.",
  "Faux : la vente d’or échange du métal contre des dollars déjà en circulation."])

L.vf('c27-14', 'raisonner', T('cette cooperation s organise autour d une monnaie nationale', 'c27-14'),
 "Sous Bretton Woods, les États-Unis sont soumis à la même contrainte extérieure "
 "que les autres pays membres.",
 False,
 "L’asymétrie est fondamentale. Les pays non émetteurs doivent se procurer des "
 "dollars, surveiller leurs réserves de change, peuvent subir une crise de "
 "balance des paiements et être contraints d’ajuster leur politique économique. "
 "Les États-Unis, eux, émettent la principale monnaie internationale, règlent de "
 "nombreux paiements extérieurs dans leur propre monnaie et disposent d’une "
 "capacité particulière à fournir des liquidités au reste du monde. La "
 "coopération organisée à Bretton Woods s’articule donc autour d’une monnaie "
 "nationale dont l’émetteur occupe une position privilégiée.",
 "Asymétrie entre l’émetteur de la monnaie internationale et les autres membres.")

L.qcm('c27-14', 'connaitre', T('Lettre de Snyder', 'c27-14', 1990),
 "Que rappelle la chronologie du système à propos de l’année 1947 ?",
 ["La conférence de Bretton Woods se tient cette année-là",
  "La lettre de Snyder réaffirme la convertibilité officielle du dollar en or",
  "Les DTS sont créés pour compléter les réserves internationales",
  "Le pool de l’or est constitué pour défendre la parité dollar-or"],
 1,
 "La chronologie essentielle du chapitre retient : 1942, début des négociations "
 "entre Keynes et White ; juillet 1944, conférence de Bretton Woods ; 1944, "
 "création du FMI et de la BIRD ; 1945, entrée en vigueur des accords ; 1947, "
 "lettre de Snyder réaffirmant la convertibilité officielle du dollar en or ; "
 "fin des années 1940, problème du dollar gap ; 1960, publication de Gold and "
 "the Dollar Crisis par Robert Triffin. La lettre du secrétaire au Trésor "
 "américain est ce qui fonde la formule « le dollar est aussi bon que l’or ».",
 ["La conférence a lieu en juillet 1944.",
  "Les DTS sont créés en 1969, pour répondre à la crise de confiance.",
  "Le pool de l’or est constitué en 1961 et abandonné en 1968."])

# ============================================================ c27-15

L.qcm('c27-15', 'connaitre', T('privilege exorbitant', 'c27-15'),
 "Qui dénonce en 1964 le « privilège exorbitant » dont bénéficient les "
 "États-Unis ?",
 ["Valéry Giscard d’Estaing",
  "Jacques Rueff",
  "Barry Eichengreen",
  "John Connally"],
 0,
 "L’expression est employée par Valéry Giscard d’Estaing, alors ministre des "
 "Finances, en 1964. Elle est reprise bien plus tard par Barry Eichengreen dans "
 "Exorbitant Privilege (2011). Jacques Rueff, dans L’âge de l’inflation (1963), "
 "dénonce pour sa part « le merveilleux secret du déficit sans pleurs », et John "
 "Connally, secrétaire au Trésor, résume l’asymétrie en 1971 par la formule "
 "« notre monnaie, votre problème ». Attribuer correctement ces trois formules "
 "est une exigence courante.",
 ["Rueff est l’auteur du « déficit sans pleurs », formule voisine mais distincte.",
  "Eichengreen reprend l’expression en 2011, il ne la crée pas.",
  "Connally est l’auteur de « notre monnaie, votre problème », en 1971."])

L.qcmm('c27-15', 'comprendre', T('quatre dimensions du privilege exorbitant', 'c27-15'),
 "Quelles sont les quatre dimensions du privilège exorbitant américain ?",
 ["L’absence de risque de change sur les transactions libellées en dollars",
  "Le financement des déficits extérieurs dans leur propre monnaie",
  "Un coût d’endettement réduit par la demande internationale d’actifs sûrs",
  "Des effets de valorisation favorables sur la position extérieure nette",
  "Un droit de veto sur les décisions de politique monétaire des autres États"],
 [0, 1, 2, 3],
 "Les quatre dimensions sont exactement celles listées par le cours. La "
 "cinquième proposition n’existe pas : les États-Unis n’ont aucun pouvoir "
 "juridique sur la politique monétaire d’autrui, mais leurs décisions "
 "produisent de fait des effets majeurs à l’étranger — ce qui est une asymétrie "
 "de puissance, non un privilège institutionnel. Le privilège ne concerne donc "
 "pas seulement les échanges commerciaux, mais surtout le financement de "
 "l’économie américaine et la structure de son patrimoine extérieur.",
 ["Exact : les entreprises étrangères doivent au contraire acheter des couvertures.",
  "Exact : c’est le « déficit sans pleurs » dénoncé par Rueff.",
  "Exact : l’attractivité des actifs américains accroît l’offre de capitaux.",
  "Exact : la structure de la position extérieure nette engendre ces effets.",
  "Faux : aucun droit de veto monétaire n’existe, seulement une asymétrie d’influence."])

L.qcm('c27-15', 'connaitre', T('environ 10 % du PIB des pays europeens', 'c27-15'),
 "Quelle part du PIB des pays bénéficiaires représente l’aide du plan Marshall "
 "(1948-1952) ?",
 ["Environ 2 %", "Environ 10 %", "Environ 25 %", "Environ 40 %"],
 1,
 "L’aide américaine représente environ 10 % du PIB des pays européens "
 "bénéficiaires, répartie en environ 85 % de dons et 15 % de prêts. Elle finance "
 "la reconstruction des économies européennes ainsi que des investissements et "
 "des politiques industrielles. Le plan poursuit un triple objectif : "
 "géopolitique, en limitant l’influence du communisme en Europe occidentale ; "
 "stratégique, en reconstruisant une puissance industrielle alliée face à "
 "l’URSS ; économique, en restaurant les débouchés des entreprises américaines.",
 ["2 % sous-estime fortement l’ampleur de l’aide.",
  "25 % dépasse largement l’ordre de grandeur retenu par le cours.",
  "40 % confondrait l’aide avec le total de l’investissement de reconstruction."])

L.qcm('c27-15', 'comprendre', T('Gourinchas et Rey', 'c27-15'),
 "Quel mécanisme Gourinchas et Rey mettent-ils en évidence à propos de la "
 "position extérieure nette des États-Unis ?",
 ["Les États-Unis financent leur déficit en vendant de l’or",
  "Le déficit courant américain se traduit mécaniquement par une dégradation "
  "équivalente de la position extérieure nette",
  "La structure du bilan extérieur américain — actifs en IDE et actions, passifs "
  "en titres de dette — produit des effets de valorisation favorables",
  "La position extérieure nette américaine est équilibrée depuis les années 1980"],
 2,
 "Les États-Unis détiennent à l’actif des IDE, actions et participations "
 "étrangères généralement plus rémunérateurs, et au passif des titres de dette, "
 "notamment des obligations du Trésor, généralement moins rémunérateurs. Selon "
 "Gourinchas et Rey, cette différence de rendement peut produire des effets de "
 "valorisation favorables. Les États-Unis peuvent ainsi enregistrer un déficit "
 "courant sans dégradation équivalente de leur position extérieure nette : c’est "
 "la quatrième dimension du privilège exorbitant.",
 ["La vente d’or n’est pas le mécanisme analysé et contredirait la convertibilité officielle.",
  "C’est précisément ce que les effets de valorisation viennent démentir.",
  "La position extérieure nette américaine est durablement négative."])

L.vf('c27-15', 'raisonner', T('attractivite des actifs americains accroit l offre de capitaux', 'c27-15'),
 "La demande internationale de titres américains contribue à abaisser les taux "
 "d’intérêt aux États-Unis.",
 True,
 "Sur le marché des fonds prêtables, le taux d’intérêt résulte de la "
 "confrontation entre l’offre de capitaux, issue des agents en capacité de "
 "financement, et la demande de capitaux, issue des besoins de financement des "
 "entreprises et des administrations. L’attractivité des actifs américains "
 "accroît l’offre de capitaux disponibles aux États-Unis, ce qui exerce une "
 "pression à la baisse sur les taux. Le cours relie ce mécanisme à la "
 "stagnation séculaire, tout en notant que la montée des besoins "
 "d’investissement liés à l’IA pourrait modifier cet équilibre.",
 "Offre de capitaux accrue par l’attractivité des actifs américains.")

L.courte('c27-15', 'raisonner', T('n est pas seulement un cout supporte', 'c27-15'),
 "Pourquoi l’internationalisation du dollar n’est-elle pas seulement un coût "
 "pour les États-Unis ?",
 "La diffusion des dollars répond d’abord à une nécessité : sans elle, le "
 "dollar gap bloquerait la reconstruction et le commerce mondial. Elle a un coût "
 "apparent, puisqu’elle suppose des sorties de capitaux, des aides et des "
 "dépenses extérieures. Mais elle procure quatre avantages majeurs à l’émetteur. "
 "Les transactions libellées dans sa monnaie n’exposent pas ses entreprises au "
 "risque de change, quand les firmes étrangères doivent se couvrir. Ses déficits "
 "extérieurs se financent dans sa propre monnaie, ce que Rueff appelle le "
 "« merveilleux secret du déficit sans pleurs ». La demande mondiale d’actifs "
 "sûrs abaisse ses taux d’intérêt. Enfin la structure de son patrimoine "
 "extérieur lui procure des effets de valorisation favorables. "
 "L’internationalisation est donc une charge assumée en échange d’une rente.",
 [(["dollar gap", "penurie", "necessite", "liquidite"], "la nécessité initiale"),
  (["risque de change", "couverture"], "le premier avantage"),
  (["deficit", "sans pleurs", "propre monnaie", "rueff"], "le deuxième avantage"),
  (["taux", "actifs surs", "demande mondiale"], "le troisième avantage"),
  (["valorisation", "position exterieure", "gourinchas"], "le quatrième avantage")],
 "C’est l’argument central de toute dissertation sur l’hégémonie monétaire : la "
 "monnaie internationale est à la fois un bien public mondial, puisqu’elle "
 "fournit la liquidité dont le système a besoin, et une rente privée pour son "
 "émetteur. Cette dualité explique pourquoi les contestations du dollar sont "
 "autant politiques qu’économiques, de Giscard d’Estaing en 1964 aux BRICS "
 "aujourd’hui.")

# ============================================================ c27-16

L.qcm('c27-16', 'connaitre', T('Gold and the Dollar Crisis', 'c27-16'),
 "En quelle année Robert Triffin formule-t-il le dilemme qui porte son nom ?",
 ["1944", "1952", "1960", "1971"],
 2,
 "Robert Triffin publie Gold and the Dollar Crisis en 1960. Il met en évidence "
 "une contradiction fondamentale du système : pour remplir son rôle "
 "international, le dollar doit être abondant, mais pour rester crédible, sa "
 "création doit être limitée afin de garantir sa convertibilité en or. Les "
 "États-Unis ne peuvent donc simultanément fournir suffisamment de dollars au "
 "monde et garantir durablement leur conversion en or à parité fixe. Le dilemme "
 "est énoncé onze ans avant la suspension de la convertibilité : il annonce la "
 "crise bien avant qu’elle n’éclate.",
 ["1944 est l’année de la conférence, antérieure de seize ans au diagnostic.",
  "1952 marque la fin du plan Marshall, non la publication de Triffin.",
  "1971 est l’année de la réalisation du dilemme, pas de son énoncé."])

L.ordre('c27-16', 'connaitre', T('Chronologie de l effondrement', 'c27-16'),
 "Remettez dans l’ordre chronologique les étapes de l’effondrement de Bretton "
 "Woods.",
 ["1961 : création du pool de l’or",
  "1967 : dévaluation de la livre sterling",
  "1968 : fin du pool de l’or et double marché",
  "1969 : création des DTS",
  "Août 1971 : suspension de la convertibilité du dollar en or",
  "1976 : accords de la Jamaïque"],
 "La chronologie complète comporte deux étapes supplémentaires : le flottement "
 "du deutschemark en mai 1971, qui précède de trois mois la décision de Nixon, "
 "et les accords du Smithsonian Institute de décembre 1971, qui tentent de "
 "sauver le système en réajustant les parités et en élargissant les marges de "
 "± 1 % à ± 2,25 %. La généralisation du flottement intervient en 1973, avant la "
 "reconnaissance officielle de la liberté des régimes de change en 1976.")

L.qcm('c27-16', 'appliquer', T('1946 : 66', 'c27-16'),
 "Selon les chiffres repris dans le cours, quelle est la part américaine dans "
 "les réserves mondiales d’or en 1971 ?",
 ["66 %", "38 %", "24 %", "12 %"],
 2,
 "La part américaine passe de 66 % de l’or mondial en 1946 à 38 % en 1961, puis "
 "24 % en 1971, selon les chiffres de Jean-Marc Daniel repris dans le cours. "
 "Dans le même temps, les engagements américains en dollars envers l’étranger "
 "augmentent fortement. L’effet de ciseaux est l’illustration chiffrée du "
 "dilemme de Triffin : la couverture métallique des engagements extérieurs se "
 "dégrade continûment, jusqu’à rendre la promesse de conversion matériellement "
 "intenable.",
 ["66 % est le chiffre de 1946, au point de départ.",
  "38 % est le chiffre de 1961, à mi-parcours.",
  "12 % n’apparaît pas dans la série donnée par le cours."])

L.qcm('c27-16', 'connaitre', T('depots en dollars detenus dans des banques situees hors', 'c27-16'),
 "Qu’est-ce que le marché des eurodollars ?",
 ["Le marché des dollars convertibles en or par les banques centrales",
  "Le marché des dépôts en dollars détenus dans des banques situées hors des "
  "États-Unis, notamment à Londres",
  "Le marché des obligations européennes libellées en dollars émises par le FMI",
  "Le marché de change entre le dollar et les monnaies de la zone euro"],
 1,
 "Les eurodollars sont des dépôts en dollars détenus dans des banques situées "
 "hors des États-Unis, en particulier à Londres. Le marché se développe pour "
 "trois raisons : les non-résidents détiennent de plus en plus de dollars ; "
 "certains acteurs, notamment soviétiques, préfèrent placer leurs dollars hors "
 "des États-Unis pour éviter un éventuel gel ; les banques étrangères peuvent "
 "effectuer des opérations en dollars hors du contrôle monétaire américain "
 "direct. Ce développement aggrave le dilemme de Triffin en multipliant les "
 "dollars détenus hors du territoire américain.",
 ["La convertibilité officielle ne s’exerce pas sur un marché mais entre autorités monétaires.",
  "Les eurodollars sont des dépôts bancaires, pas des titres émis par le FMI.",
  "Le terme est antérieur à l’euro et n’a aucun rapport avec la zone euro."])

L.ordre('c27-16', 'comprendre', T('pool de l or', 'c27-16'),
 "Remettez dans l’ordre la dégradation de la convertibilité du dollar en or.",
 ["La hausse du prix de l’or sur le marché privé menace la parité officielle de "
  "35 dollars l’once",
  "Les États-Unis et plusieurs banques centrales occidentales créent en 1961 le "
  "pool de l’or pour défendre la parité",
  "Les interventions épuisent progressivement les réserves d’or des banques "
  "centrales participantes",
  "Le pool est abandonné en 1968 face aux pressions spéculatives",
  "Deux marchés coexistent : un marché officiel à 35 dollars entre banques "
  "centrales et un marché privé libre",
  "Le système évolue de fait vers un étalon-dollar, la référence à l’or perdant "
  "sa crédibilité"],
 "Le double marché de 1968 est le véritable tournant : à partir de ce moment, la "
 "convertibilité n’est plus qu’une fiction entre autorités monétaires, le prix "
 "de marché s’étant détaché du prix officiel. La création des DTS en 1969 est "
 "une tentative de réponse qui ne suffit pas à rétablir la confiance, et la "
 "suspension d’août 1971 ne fait qu’acter une situation déjà consommée.")

L.assoc('c27-16', 'comprendre', T('monnaies satellites subissent les desequilibres', 'c27-16'),
 "Associez chaque situation au coût qu’elle impose au pays satellite.",
 [["Pays déficitaire attaqué par la spéculation",
   "épuisement des réserves de change et risque de crise de change"],
  ["Pays excédentaire défendant sa parité",
   "création monétaire et tensions inflationnistes"],
  ["Royaume-Uni en 1967", "dévaluation de la livre d’environ 14,3 %"],
  ["RFA sous Bretton Woods",
   "la Bundesbank achète des dollars et crée des deutschemarks"]],
 "Dans les deux configurations, la défense de la parité devient coûteuse : les "
 "déficitaires dénoncent la pression sur leurs réserves, les excédentaires les "
 "tensions inflationnistes, et les États-Unis privilégient de plus en plus leurs "
 "objectifs internes. C’est cette convergence de mécontentements qui rend le "
 "système politiquement insoutenable avant de le rendre techniquement "
 "impossible.")

L.vf('c27-16', 'comprendre', T('Mai 1971 : la RFA laisse flotter', 'c27-16'),
 "La RFA laisse flotter le deutschemark avant que Nixon ne suspende la "
 "convertibilité du dollar en or.",
 True,
 "Le flottement du deutschemark intervient en mai 1971, la suspension de la "
 "convertibilité le 15 août 1971. L’ordre est important : c’est une rupture "
 "majeure avec la logique des changes fixes, décidée par un pays excédentaire "
 "excédé par les tensions inflationnistes importées. Elle montre que le système "
 "se défait d’abord par ses marges, avant que son centre n’en tire les "
 "conséquences. Les tentatives de sauvetage — accords du Smithsonian en décembre "
 "1971 — échouent, et le flottement se généralise en 1973.",
 "Mai 1971 : flottement du deutschemark ; 15 août 1971 : suspension.")

L.courte('c27-16', 'raisonner', T('benign neglect', 'c27-16'),
 "Comment expliquer que les États-Unis renoncent en 1971 à défendre la parité du "
 "dollar ?",
 "Au début des années 1970, les États-Unis cumulent une dégradation de leur "
 "balance commerciale, une inflation supérieure à celle de certains partenaires "
 "comme la RFA, et des sorties de capitaux accentuées par leurs dépenses "
 "extérieures. Pour retrouver leur compétitivité-prix tout en maintenant la "
 "parité, il leur faudrait mener une politique monétaire restrictive. Nixon "
 "choisit au contraire une politique expansionniste destinée à soutenir "
 "l’activité : les partenaires dénoncent cette « douce négligence » (benign "
 "neglect), que John Connally résume en 1971 par « notre monnaie, votre "
 "problème ». Le renoncement traduit donc une divergence d’intérêts : la "
 "convergence des années 1950, où la diffusion du dollar servait à la fois la "
 "reconstruction européenne et les débouchés américains, a disparu.",
 [(["balance commerciale", "inflation", "sorties de capitaux"], "la dégradation de la situation américaine"),
  (["restrictive", "expansionniste", "nixon", "activite"], "l’arbitrage de politique économique"),
  (["negligence", "benign neglect", "connally", "votre probleme"], "la formule de l’asymétrie assumée"),
  (["divergence", "interets", "interne", "leadership"], "la rupture du leadership monétaire")],
 "L’argument permet de conclure le chapitre sans se contenter du dilemme de "
 "Triffin : la contradiction technique rendait le système fragile, mais c’est "
 "l’arbitrage politique américain en faveur de l’équilibre intérieur qui l’a "
 "achevé. On peut prolonger avec le choc Volcker de 1979, qui montre la "
 "persistance de l’asymétrie : les décisions monétaires américaines produisent "
 "des effets majeurs sur le reste du monde, jusqu’à la crise de la dette "
 "latino-américaine du début des années 1980.")
