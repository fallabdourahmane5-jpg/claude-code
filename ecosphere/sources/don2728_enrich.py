# -*- coding: utf-8 -*-
"""Chapitres 7 et 8 de 2e annee dans les sujets deja presents.

ENRICH : complement a la rubrique « Chapitres a mobiliser ». Une seule entree
         par sujet : lorsque les deux chapitres sont pertinents, les deux
         apports sont reunis dans la meme mention.
ARGS   : arguments ajoutes au corrige, uniquement la ou les nouveaux chapitres
         apportent un raisonnement que le sujet ne contenait pas.
"""

ENRICH = {
 # ---- 1re annee, chapitre 1 : agents, revenus, dette publique ----------
 'ch1-3':  "2ᵉ année ch. 8 (effet boule de neige, créanciers résidents et non-résidents, devise de la dette, notation financière et seuil BBB−, défaut souverain)",
 'ch1-4':  "2ᵉ année ch. 8 (deux justifications de l’emprunt public : choc exceptionnel et dépense dont les bénéfices s’étendent aux générations futures ; coexistence du financement intermédié et du financement de marché)",
 'ch1-11': "2ᵉ année ch. 8 (identité CC = S − I, épargne extérieure et cas coréen : épargne domestique inférieure à 10 % du PIB dans les années 1960, le crédit finance la dépense avant toute épargne constituée)",
 'ch1-13': "2ᵉ année ch. 8 (effet boule de neige, environ 250 défauts souverains au XXe siècle pour une perte moyenne de l’ordre de 40 % des créanciers, production par habitant inférieure d’environ 17 % dix ans après un défaut)",
 'ch1-17': "2ᵉ année ch. 8 (financement public à horizon long, prêt bonifié et capital-risque comme corrections ciblées d’une défaillance de financement)",
 # ---- 1re annee, chapitre 2 : monnaie, financement, politique monetaire -
 'ch2-3':  "2ᵉ année ch. 7 (dilemme de Rey 2015 : la mobilité des capitaux réduit le trilemme à un dilemme) · 2ᵉ année ch. 8 (l’intermédiation financière non bancaire porte environ 51 % des actifs financiers mondiaux en 2024, hors du périmètre des règles de Bâle)",
 'ch2-4':  "2ᵉ année ch. 7 (conditions d’une monnaie internationale : trois fonctions, externalités de réseau, profondeur des marchés, confiance ; monnaies numériques de banque centrale et stablecoins)",
 'ch2-6':  "2ᵉ année ch. 8 (accélérateur financier et procyclicité du crédit, bulle spéculative et spéculation à crédit, bulle japonaise d’après le Plaza et bulle Internet)",
 'ch2-7':  "2ᵉ année ch. 7 (l’indépendance de la banque centrale comme condition de la confiance dans l’actif de réserve, nouveau dilemme de Triffin)",
 'ch2-9':  "2ᵉ année ch. 8 (financement direct sur les marchés primaire et secondaire, financement intermédié et transformation de maturité, décloisonnement et combinaison des deux circuits)",
 'ch2-10': "2ᵉ année ch. 8 (ETF indiciels au-delà de 15 000 milliards de dollars en 2025, environ 30 000 hedge funds fin 2022, valeur actionnariale, trois stades de Bourguinat)",
 'ch2-11': "2ᵉ année ch. 7 (ce qu’exige une monnaie internationale : facturation, réserve, véhicule des échanges ; le dollar dans environ 88 % des transactions du marché des changes)",
 'ch2-12': "2ᵉ année ch. 7 (canal du dollar et dilemme de Rey 2015, effets externes de la politique monétaire américaine sur les économies émergentes)",
 'ch2-16': "2ᵉ année ch. 8 (intermédiation financière non bancaire à environ 51 % des actifs financiers mondiaux, transformation de maturité et de liquidité, effet de levier, trois générations de crises de change)",
 'ch2-17': "2ᵉ année ch. 8 (aléa moral attaché aux établissements too big to fail, privilège de rendement américain évalué par Rogoff entre 0,5 et 1 % du PIB)",
 'ch2-18': "2ᵉ année ch. 8 (cinq fonctions des marchés financiers, liquidité et diversification, mais paradoxe de Lucas 1990 sur l’allocation internationale du capital)",
 'ch2-19': "2ᵉ année ch. 8 (efficience informationnelle au sens de Fama, paradoxe de Lucas, difficultés propres au financement de l’innovation)",
 # ---- 1re annee, chapitre 3 : histoire de la pensee ---------------------
 'ch3-1':  "2ᵉ année ch. 8 (efficience informationnelle de Fama, bulle spéculative et anticipations excessivement optimistes, valeur des actifs selon Giraud)",
 'ch3-11': "2ᵉ année ch. 8 (Consensus de Washington formulé par Williamson en 1989, puis réhabilitation des contrôles de capitaux par Rey 2015 et Gopinath 2019)",
 'ch3-19': "2ᵉ année ch. 8 (externalités positives de l’innovation : le rendement privé est inférieur au rendement social, d’où le financement public à horizon long, le prêt bonifié et le capital-risque)",
 # ---- 1re annee, chapitre 4 : marche et imperfections -------------------
 'ch4-5':  "2ᵉ année ch. 8 (aléa moral et établissements too big to fail, notation financière et catégorie investment grade, start-up sans revenus établis ni garanties)",
 'ch4-13': "2ᵉ année ch. 8 (efficience informationnelle de Fama, mais paradoxe de Lucas 1990 : le capital ne va pas là où il est rare)",
 'ch4-20': "2ᵉ année ch. 8 (bulle spéculative, spéculation à crédit et procyclicité du crédit : le cours peut atteindre des niveaux difficiles à justifier)",
 # ---- 1re annee, chapitre 5 : defaillances ------------------------------
 'ch5-7':  "2ᵉ année ch. 8 (défaillance de financement de l’innovation : montants élevés, délais longs, absence de revenus établis et de garanties, externalités)",
 'ch5-9':  "2ᵉ année ch. 8 (trois difficultés de la régulation financière : localiser les risques, réguler des produits transfrontaliers, suivre le déplacement de l’activité)",
 'ch5-20': "2ᵉ année ch. 8 (financement de la transition : finance verte, obligation verte, risque d’écoblanchiment ; question de l’allocation plutôt que du volume)",
 # ---- 1re annee, chapitre 6 : croissance --------------------------------
 'ch6-10': "2ᵉ année ch. 8 (financement public à horizon long et capital-risque, fonds souverains — environ 179 véhicules et plus de 16 000 milliards de dollars d’actifs — part des entreprises à participation publique dominante d’environ 10 % à 20 %)",
 'ch6-18': "2ᵉ année ch. 8 (pourquoi l’innovation est difficile à financer : incertitude, délais, immatérialité des actifs, externalités positives)",
 'ch6-19': "2ᵉ année ch. 8 (financement public à horizon long, prêt bonifié, capital-risque et obligation verte comme instruments d’orientation de l’épargne)",
 'ch6-9':  "2ᵉ année ch. 8 (financement de la transition écologique : coûts immédiats contre bénéfices différés, obligation verte et risque d’écoblanchiment)",
 # ---- 1re annee, chapitre 7 : developpement -----------------------------
 'ch7-8':  "2ᵉ année ch. 8 (cercle vicieux de la pauvreté de Nurkse, épargne extérieure et cas coréen, service de la dette à environ 20 % des dépenses publiques dans près de la moitié des pays d’Afrique subsaharienne)",
 'ch7-10': "2ᵉ année ch. 8 (volume contre allocation, obligation verte et traçabilité des fonds, financement public à horizon long, prêt bonifié)",
 'ch7-13': "2ᵉ année ch. 8 (coût durable des crises de dette : croissance inférieure de 3,6 points la première année, production par habitant inférieure d’environ 17 % dix ans après le défaut)",
 'ch7-15': "2ᵉ année ch. 8 (financement du décollage coréen par l’épargne extérieure, paradoxe de Lucas 1990, risque institutionnel et capital humain)",
 'ch7-12': "2ᵉ année ch. 8 (le financement de la transition comme contrainte d’allocation : montants élevés, externalités, finance verte et obligation verte)",
 # ---- 1re annee, chapitre 8 : innovation, entreprise, capitalisme ------
 'ch8-1':  "2ᵉ année ch. 8 (crédit et innovation chez Schumpeter, incertitude du résultat et immatérialité des actifs, capital-risque)",
 'ch8-5':  "2ᵉ année ch. 8 (valeur actionnariale, horizon des investisseurs, poids des intermédiaires financiers non bancaires dans les flux de portefeuille)",
 'ch8-9':  "2ᵉ année ch. 8 (trois stades de Bourguinat : endettement international, marchés financiers, spéculation ; analyse de Plihon 2025)",
 'ch8-14': "2ᵉ année ch. 8 (valeur actionnariale mesurée par le cours et les dividendes, ETF indiciels au-delà de 15 000 milliards de dollars, hedge funds à plus de 5 000 milliards fin 2024)",
 'ch8-17': "2ᵉ année ch. 8 (financement de l’innovation : rendement privé inférieur au rendement social, rôle du capital-risque et des dispositifs publics)",
 # ---- 2e annee, chapitre 1 : mondialisation -----------------------------
 'ch21-3':  "2ᵉ année ch. 8 (CC = S − I, quatre origines possibles d’un déficit, norme de solde courant estimée par le FMI, position extérieure nette)",
 'ch21-6':  "2ᵉ année ch. 8 (fragmentation des créanciers publics : créances chinoises d’environ 350 milliards de dollars sur les émergents vers 2017, au-delà du Club de Paris)",
 'ch21-10': "2ᵉ année ch. 8 (position extérieure nette comme stock modifié par la valorisation, France à environ − 30 % du PIB en 2025, États-Unis à environ − 90 %)",
 'ch21-11': "2ᵉ année ch. 7 (privilège exorbitant et offre mondiale d’actifs sûrs) · 2ᵉ année ch. 8 (norme de solde courant du FMI, sudden stop, soldes sectoriels)",
 'ch21-12': "2ᵉ année ch. 7 (étalon-or de 1879 à 1914 et discipline automatique) · 2ᵉ année ch. 8 (Reinhart et Rogoff : la fréquence des crises bancaires suit la mobilité des capitaux)",
 'ch21-15': "2ᵉ année ch. 8 (sudden stop, trois générations de crises de change, réserve obligatoire non rémunérée au Chili, taxation des flux entrants au Brésil, outils macroprudentiels)",
 'ch21-20': "2ᵉ année ch. 8 (dépendance monétaire et dépendance envers les créanciers, conditionnalité des programmes, dette intérieure comme levier de souveraineté)",
 # ---- 2e annee, chapitre 2 : firmes multinationales, competitivite ------
 'ch22-2':  "2ᵉ année ch. 8 (valeur actionnariale : gestion orientée vers le cours et les dividendes, horizon des investisseurs et stabilité du financement)",
 'ch22-15': "2ᵉ année ch. 8 (financement public à horizon long, fonds souverains patrimoniaux et stratégiques, part des entreprises à participation publique dominante d’environ 10 % à 20 % parmi les 2 000 plus grandes)",
 # ---- 2e annee, chapitre 4 : gouvernance mondiale -----------------------
 'ch24-1':  "2ᵉ année ch. 7 (coopération monétaire, droits de tirage spéciaux, quotes-parts du FMI) · 2ᵉ année ch. 8 (filet de sécurité à quatre niveaux, trois problèmes et trois réponses)",
 'ch24-5':  "2ᵉ année ch. 7 (dépendance au dollar : environ 60 % des prêts internationaux, infrastructures de paiement) · 2ᵉ année ch. 8 (devise et maturité de la dette comme sources d’exposition)",
 'ch24-8':  "2ᵉ année ch. 8 (dépendance monétaire et dépendance envers les créanciers, Consensus de Washington de Williamson 1989, calibrage de l’ajustement)",
 'ch24-9':  "2ᵉ année ch. 7 (système multipolaire et externalités de réseau) · 2ᵉ année ch. 8 (créanciers chinois au-delà des membres du Club de Paris à partir du milieu des années 2010)",
 'ch24-10': "2ᵉ année ch. 7 (hégémon monétaire, dilemme de Triffin, swaps de la Réserve fédérale comme prêteur en dernier ressort de fait) · 2ᵉ année ch. 8 (filet de sécurité international et aléa moral)",
 'ch24-12': "2ᵉ année ch. 7 (liquidité internationale et DTS comme bien collectif) · 2ᵉ année ch. 8 (stabilité financière : non-rivalité, non-excluabilité, passager clandestin)",
 'ch24-13': "2ᵉ année ch. 8 (fonds souverains : environ 179 véhicules et plus de 16 000 milliards de dollars d’actifs ; retour de l’État par la propriété)",
 # ---- 2e annee, chapitre 5 : politiques conjoncturelles -----------------
 'ch25-3':  "2ᵉ année ch. 7 (trilemme de Mundell dans l’histoire du SMI, dilemme de Rey 2015)",
 'ch25-5':  "2ᵉ année ch. 7 (arbitrages du trilemme selon les régimes : étalon-or, Bretton Woods, flottement) · 2ᵉ année ch. 8 (norme de solde courant du FMI, soutenabilité du financement)",
 'ch25-7':  "2ᵉ année ch. 8 (CC = S − I en économie ouverte, cas coréen : épargne domestique inférieure à 10 % du PIB dans les années 1960, paradoxe de Lucas 1990)",
 'ch25-10': "2ᵉ année ch. 7 (dilemme de Rey : même en changes flottants, l’autonomie monétaire est entamée par la mobilité des capitaux)",
 'ch25-11': "2ᵉ année ch. 7 (coopération monétaire : conférences de Gênes 1922 et de Londres 1933, accords du Plaza et du Louvre, swaps de la Fed et G20 de 2009)",
 'ch25-13': "2ᵉ année ch. 7 (SME de 1979, crises de 1992-1993, union monétaire comme réponse au trilemme)",
 # ---- 2e annee, chapitre 6 : change -------------------------------------
 'ch26-1':  "2ᵉ année ch. 7 (flottement généralisé depuis 1973, accords de la Jamaïque de janvier 1976, bilan contrasté du flottement)",
 'ch26-2':  "2ᵉ année ch. 7 (anticipations autoréalisatrices dans l’histoire monétaire) · 2ᵉ année ch. 8 (bulle spéculative, spéculation à crédit, accélérateur financier)",
 'ch26-3':  "2ᵉ année ch. 7 (dévaluations encadrées de Bretton Woods, dépréciations compétitives de l’entre-deux-guerres)",
 'ch26-5':  "2ᵉ année ch. 7 (régimes de change dans l’histoire du SMI et arbitrages du trilemme) · 2ᵉ année ch. 8 (devise de la dette et exposition au sudden stop)",
 'ch26-6':  "2ᵉ année ch. 7 (étalon-or 1879-1914, entre-deux-guerres, Bretton Woods 1944-1973, flottement depuis 1973, projets de monnaie supranationale)",
 'ch26-8':  "2ᵉ année ch. 7 (cercle vicieux de la monnaie faible et cercle vertueux de la monnaie forte, privilège exorbitant)",
 'ch26-11': "2ᵉ année ch. 8 (trois générations de crises de change : Krugman 1979, Obstfeld 1994, Krugman 1998 ; sudden stop et crise jumelle)",
 'ch26-12': "2ᵉ année ch. 7 (Gênes 1922, Londres 1933, Bretton Woods, Plaza 1985, Louvre 1987, swaps de la Fed en 2008-2009)",
 'ch26-13': "2ᵉ année ch. 8 (réserve obligatoire non rémunérée au Chili et en Colombie, taxation des flux entrants au Brésil, outils macroprudentiels, Gopinath 2019)",
 'ch26-14': "2ᵉ année ch. 7 (le dollar dans environ 88 % des transactions du marché des changes, nouveau dilemme de Triffin, externalités de réseau, conditions d’un système multipolaire)",
}

ARGS = [
 {'id': 'ch21-3', 'part': 1, 'args': [
  "Le cours de deuxième année distingue quatre origines possibles d’un déficit courant, de gravité très inégale : une faible compétitivité, une dépendance aux importations difficilement substituables, des revenus du capital versés à l’étranger supérieurs à ceux reçus, ou un investissement productif supérieur à l’épargne disponible.",
  "Le FMI formalise ce diagnostic en estimant une norme de solde courant à partir des fondamentaux — démographie, niveau de développement, caractéristiques de l’épargne et de l’investissement — avant de la comparer au solde observé corrigé des effets conjoncturels.",
 ]},
 {'id': 'ch21-10', 'part': 2, 'args': [
  "La position extérieure nette complète la balance des paiements en mesurant un stock : les avoirs des résidents à l’étranger moins les engagements envers les non-résidents à une date donnée.",
  "Elle ne se réduit pas au cumul des soldes courants, car la valorisation la modifie : la France passe d’environ − 27 % du PIB en 2024 à − 30 % en 2025, tandis que les États-Unis atteignent environ − 90 % tout en conservant un privilège de rendement évalué par Rogoff entre 0,5 et 1 % du PIB.",
 ]},
 {'id': 'ch21-15', 'part': 2, 'args': [
  "La vulnérabilité se laisse qualifier précisément : un sudden stop est une chute brutale des entrées de capitaux, qui peut s’accompagner d’une fuite des fonds déjà placés, et il impose de vendre des réserves puis de dévaluer en changes fixes, ou de subir un effet de bilan en changes flottants.",
  "Les trois générations de crises de change l’établissent : incompatibilité de la parité avec la politique économique chez Krugman en 1979, anticipation d’un arbitrage en faveur de l’activité chez Obstfeld en 1994, dettes courtes en devises finançant des actifs incertains chez Krugman en 1998.",
 ]},
 {'id': 'ch2-16', 'part': 2, 'args': [
  "Le périmètre du risque s’est déplacé : l’intermédiation financière non bancaire porte 256 800 milliards de dollars sur 503 700 milliards d’actifs financiers en 2024, soit environ 51 % du total, hors du champ visé par les règles de Bâle.",
  "Trois mécanismes y amplifient les risques — transformation de maturité, transformation de liquidité, effet de levier — et une perte locale devient systémique par les banques qui prêtent à ces fonds, détiennent leurs titres ou leur vendent des dérivés.",
 ]},
 {'id': 'ch26-14', 'part': 3, 'args': [
  "Le nouveau dilemme de Triffin déplace la question de la quantité vers la qualité : fournir au monde les actifs sûrs qu’il demande suppose un endettement américain croissant, dont l’accumulation finit par peser sur la confiance accordée à ces mêmes actifs.",
  "Les conditions d’un remplacement sont pourtant exigeantes : un concurrent devrait réunir simultanément les quatre conditions d’Aglietta et Coudert — la pleine convertibilité, la taille et la puissance de l’économie émettrice, la profondeur et la liquidité de ses marchés financiers, et la confiance économique, institutionnelle et politique — ce qu’aucune monnaie ne réalise aujourd’hui.",
 ]},
 {'id': 'ch26-11', 'part': 1, 'args': [
  "Les crises de change se classent en trois générations dont les points de départ diffèrent : une parité devenue incompatible avec la politique économique, l’anticipation par les marchés d’un arbitrage en faveur de l’activité, ou l’accumulation de dettes courtes en devises par les banques et les entreprises.",
  "Le repère statistique est explicite — une dépréciation annuelle supérieure à 15 % sert à qualifier une crise de change — et la crise jumelle associe crise bancaire et crise de change, chacune aggravant l’autre comme en Thaïlande en 1997-1998.",
 ]},
 {'id': 'ch26-13', 'part': 3, 'args': [
  "Trois instruments encadrent les flux les plus volatils : la réserve obligatoire non rémunérée immobilise une fraction des capitaux entrants au Chili et en Colombie, la taxation des entrées renchérit les placements de portefeuille au Brésil à partir de 2009, et les outils macroprudentiels plafonnent les dettes en devises.",
  "Leur efficacité est d’abord temporelle : encadrer les entrées limite l’accumulation de dettes courtes et en devises, tandis que freiner les sorties pendant la crise ne fait que gagner du temps sur une dette déjà contractée — argument qui vaut à Gopinath de reconnaître en 2019 un usage prudentiel aux contrôles ciblés.",
 ]},
 {'id': 'ch24-10', 'part': 2, 'args': [
  "La fourniture de liquidité internationale illustre cette fonction stabilisatrice : lors de la crise de 2008-2009, les lignes de swap de la Réserve fédérale ont fourni des dollars à d’autres banques centrales, assurant un rôle mondial sans mandat mondial.",
  "Mais ce rôle reste discrétionnaire et sélectif, et il engendre un aléa moral : un agent protégé modifie son comportement lorsqu’il ne supporte qu’une partie des conséquences de ses décisions.",
 ]},
 {'id': 'ch24-12', 'part': 2, 'args': [
  "La stabilité financière internationale présente les deux caractéristiques d’un bien public mondial : l’interconnexion rend l’exclusion impossible, puisqu’une perte née sur un segment du crédit atteint les créanciers et les contreparties, et la protection d’un pays n’en prive aucun autre.",
  "Le paradoxe est que les instruments les plus efficaces restent nationaux — réserves de change, réserve obligatoire non rémunérée, plafonds sur les engagements en devises — alors que le bien à produire est collectif, d’où la tentation du passager clandestin.",
 ]},
 {'id': 'ch25-7', 'part': 3, 'args': [
  "En économie ouverte, la causalité se rouvre : dans le cadre simplifié, CC = S − I, de sorte qu’un pays qui investit plus qu’il n’épargne doit emprunter au reste du monde, l’épargne extérieure se substituant à l’épargne nationale.",
  "La Corée du Sud des années 1960 en fournit la démonstration : avec une épargne domestique inférieure à 10 % du PIB, elle emprunte chaque année l’équivalent d’environ 10 % de son PIB et voit son ratio d’endettement diminuer sous l’effet de la croissance.",
 ]},
 {'id': 'ch6-18', 'part': 2, 'args': [
  "L’innovation est difficile à financer pour quatre raisons que le cours énumère : des montants élevés, des délais longs, le peu de revenus établis et de garanties dont disposent les start-up, et des externalités qui rendent le rendement privé inférieur au rendement social.",
  "Le cours désigne deux financements complémentaires : le financement public, dont l’horizon est long et qui prend en compte les retombées collectives, et le capital-risque, qui prend des participations dans de jeunes entreprises, les gains sur les projets qui réussissent compensant les pertes sur ceux qui échouent ; le prêt bonifié, accordé à un taux préférentiel, complète le dispositif.",
 ]},
 {'id': 'ch8-14', 'part': 2, 'args': [
  "La valeur actionnariale désigne une gestion orientée vers la valeur créée pour les actionnaires, mesurée par le cours de l’action et les dividendes : elle change les critères selon lesquels une entreprise décide d’investir, de distribuer ou de racheter ses titres.",
  "Le déplacement est aussi celui de l’horizon : la stabilité d’un financement dépend du profil de l’investisseur, et le poids des flux de portefeuille s’est accru au détriment des apporteurs de long terme, jusqu’à représenter environ 80 % des entrées dans les économies émergentes.",
 ]},
]
