# -*- coding: utf-8 -*-
"""Carte mentale et fiche méthode du chapitre 7 de deuxième année (clé 27).

La structure reprend exactement celle de la carte mentale transmise : cinq
branches — introduction et fonctions du SMI, étalon-or et livre sterling,
entre-deux-guerres et désordres, système de Bretton Woods, SMI depuis les
changes flottants — et leurs sous-branches. Les feuilles sont détaillées à
partir du document de cours.
"""

VMAP = {
 'title': "Deuxième année, chapitre 7 — L’évolution du système monétaire international",
 'core': "Évolution du système monétaire international",
 'branches': [

  {'title': "Introduction et fonctions du SMI", 'children': [
    {'title': "Rôle et définition", 'children': [
      "Infrastructure monétaire de la mondialisation",
      "Règles, mécanismes et institutions organisant les relations monétaires",
      "Convertibilité, régimes de change, ajustement, liquidités",
      "Système profondément asymétrique : toutes les monnaies n’ont pas le même rang",
      "Une hausse des taux de la Fed déplace les capitaux et fragilise les émergents"]},
    {'title': "Les trois fonctions (Plihon, 2017)", 'children': [
      "Circulation des monnaies : convertibilité et régime de change",
      "Ajustement des balances des paiements : par le marché ou par les politiques",
      "Alimentation en liquidités internationales : or, devises, réserves, DTS",
      "Tension permanente : assez de liquidités sans compromettre la confiance",
      "Contradiction récurrente : équilibre extérieur contre équilibre intérieur"]},
    {'title': "La monnaie internationale", 'children': [
      "Trois fonctions traditionnelles portées à l’échelle mondiale",
      "Krugman (1992) distingue les usages privés et les usages publics",
      "Intermédiaire des échanges : monnaie véhiculaire et interventions de change",
      "Unité de compte : pétrole coté en dollars, monnaie d’ancrage",
      "Réserve de valeur : dépôts, obligations, titres du Trésor, réserves officielles"]},
    {'title': "Conditions d’émergence (Aglietta et Coudert, 2014)", 'children': [
      "Pleine convertibilité : le yuan en est encore loin",
      "Taille de l’économie émettrice : importations et sorties de capitaux",
      "Marchés financiers profonds et liquides, couverture des risques possible",
      "Confiance économique, institutionnelle et politique",
      "Fragilités du dollar : déficits jumeaux et arsenalisation"]},
    {'title': "Le privilège exorbitant", 'children': [
      "Expression de Valéry Giscard d’Estaing (1964), reprise par Eichengreen (2011)",
      "Financement des déficits extérieurs dans sa propre monnaie",
      "Demande mondiale d’actifs sûrs et coût d’endettement réduit",
      "Moindre exposition au risque de change sur les engagements en dollars",
      "Effets de valorisation favorables sur la position extérieure (Gourinchas et Rey)",
      "Rueff (1963) : « le merveilleux secret du déficit sans pleurs »",
      "Contrepartie : dollar fort, compétitivité américaine affaiblie"]}]},

  {'title': "L’étalon-or et la livre sterling (XIXe – 1914)", 'children': [
    {'title': "Fonctionnement de l’étalon-or", 'children': [
      "Diffusion sans accord international ni institution de supervision",
      "Définition officielle de chaque monnaie en or : la livre vaut 7,32 g",
      "Garantie de la convertibilité par les banques centrales",
      "Liberté de circulation internationale de l’or",
      "Parités croisées : 1 livre ≈ 25,22 francs et ≈ 4,88 dollars",
      "Points d’or : environ 25,27 et 25,17 francs pour 0,2 % de frais",
      "Risque de change très faible entre 1879 et 1914"]},
    {'title': "Débats théoriques", 'children': [
      "Currency School : Ricardo et Peel, émission encadrée par l’or",
      "Peel’s Act de 1844 : 14 millions de livres d’émission fiduciaire, le reste couvert",
      "Limite : la loi ne contrôle pas les dépôts bancaires",
      "Banking School : la monnaie doit suivre les besoins du crédit",
      "Écho contemporain : faut-il couvrir strictement les stablecoins ?"]},
    {'title': "Ajustement automatique (Hume, 1752)", 'children': [
      "Price-specie flow mechanism adossé à la théorie quantitative",
      "Déficit → sortie d’or → masse monétaire ↓ → prix ↓ → compétitivité ↑",
      "Mécanisme symétrique pour le pays excédentaire",
      "Hypothèses fortes : flexibilité des prix et des salaires, pas de neutralisation",
      "Contrainte déflationniste et loi du prix unique",
      "Rueff : la « régulation par la faillite »",
      "Grandes entreprises et syndicats rendent l’ajustement de plus en plus coûteux"]},
    {'title': "Hégémonie de la livre sterling", 'children': [
      "Symétrie officielle, domination de fait de la livre convertible en or",
      "2 % de la production manufacturière mondiale en 1760, 20 % en 1860",
      "Londres : transport maritime, assurances, banques, marchés de matières premières",
      "40 à 50 % de l’épargne britannique placée à l’étranger",
      "Plus de 40 % du stock mondial d’investissements à l’étranger en 1914",
      "Déficit commercial compensé par les services et les revenus du capital",
      "Privilège exorbitant britannique : régler sans exporter d’or",
      "Prémices du dilemme de Triffin : diffuser la livre fragilise sa convertibilité",
      "Déclin : avantage du retard (Gerschenkron) et Première Guerre mondiale",
      "Kindleberger : la crise de l’hégémonie monétaire"]}]},

  {'title': "Entre-deux-guerres et désordres (1914-1944)", 'children': [
    {'title': "Effondrement de l’étalon-or classique", 'children': [
      "Économie de guerre : suspension de la convertibilité et des mouvements d’or",
      "Prix multipliés par 2,2 au Royaume-Uni, 3,5 en France, 6 en Allemagne",
      "Dette publique en hausse d’environ 40 points de PIB",
      "Transfert de puissance : 30 % du stock mondial d’or aux États-Unis en 1920",
      "Puissance économique sans volonté de leadership monétaire"]},
    {'title': "Stratégies nationales divergentes", 'children': [
      "Royaume-Uni 1925 : Churchill et le retour à la parité d’avant-guerre",
      "Déflation, taux élevés, chômage de 10 à 15 % avant même 1929",
      "Keynes, The Economic Consequences of Mr. Churchill (1925)",
      "Allemagne 1923 : réparations, occupation de la Ruhr, monétisation du déficit",
      "Prix doublant toutes les 50 heures en novembre 1923, 99 % du budget monétisé",
      "Rentenmark du 15 novembre 1923, puis Reichsmark en 1924",
      "France 1928 : franc Poincaré, valeur-or divisée par environ cinq",
      "Chômage français d’environ 4 % contre 10 à 15 % au Royaume-Uni"]},
    {'title': "Tentatives de reconstruction et crises", 'children': [
      "Conférence de Gênes (1922) et étalon de change-or",
      "Réserves en or, en livres et en dollars : économiser le métal",
      "Trois fragilités : objectifs intérieurs, asymétrie, absence de leader",
      "Stérilisation : les excédentaires échappent à l’ajustement",
      "États-Unis et France détiennent près de 70 % de l’or mondial en 1932",
      "Keynes (1923) : l’or, « relique barbare » et « menottes dorées »"]},
    {'title': "Crise de 1929 et guerre des monnaies", 'children': [
      "Tarif Hawley-Smoot (1930) et représailles : démondialisation commerciale",
      "Resserrement de la Fed, rapatriement des capitaux, crises bancaires de 1931",
      "Sudden stops et contrôles de change : démondialisation financière",
      "1931 : le Royaume-Uni abandonne l’or, la livre perd environ 30 %",
      "1933-1934 : Roosevelt dévalue, l’once passe de 20,67 à 35 dollars",
      "1936 : la France quitte le bloc-or après la Belgique en 1935",
      "Dévaluations compétitives : politiques d’appauvrissement du voisin",
      "Fragmentation en zones sterling, dollar, or et mark"]}]},

  {'title': "Le système de Bretton Woods (1944-1971)", 'children': [
    {'title': "Accords et architecture", 'children': [
      "Négociations dès 1942, conférence du 1er au 22 juillet 1944, 44 pays",
      "Objectif : concilier équilibre extérieur et équilibre intérieur",
      "Plan Keynes : bancor et International Clearing Union",
      "Ajustement symétrique : pénaliser aussi les positions créditrices excessives",
      "Plan White : or, dollar pivot, changes fixes ajustables, institution de surveillance",
      "Les États-Unis détiennent environ les deux tiers de l’or monétaire mondial",
      "Création du FMI et de la BIRD en 1944 ; le GATT suit en 1947"]},
    {'title': "Mécanismes de fonctionnement", 'children': [
      "Hiérarchie : or → dollar → autres monnaies",
      "Parité officielle de 35 dollars l’once, héritée de 1934",
      "Marges de fluctuation de ± 1 % et interventions des banques centrales",
      "Lettre de Snyder (1947) : « le dollar est aussi bon que l’or »",
      "Parités ajustables en cas de déséquilibre fondamental, sous contrôle du FMI",
      "Quotes-parts : financement, droits de vote, accès aux ressources, DTS",
      "Les États-Unis disposent de plus de 15 % des voix et d’un pouvoir de blocage",
      "Conditionnalité : l’ajustement extérieur peut peser sur l’activité intérieure"]},
    {'title': "Le dollar, « roi soleil » du système", 'children': [
      "Bourguinat (1987) : le dollar, soleil autour duquel gravitent les satellites",
      "Dollar gap : l’Europe manque de dollars pour reconstruire",
      "Plan Marshall (1948-1952) : environ 10 % du PIB des bénéficiaires, 85 % de dons",
      "Diffusion par les IDE, les prêts, les transferts et les dépenses militaires",
      "Quatre privilèges : change, financement, taux, valorisation"]},
    {'title': "Crise et effondrement", 'children': [
      "Dilemme de Triffin (1960) : liquidité contre confiance",
      "Part américaine de l’or mondial : 66 % en 1946, 38 % en 1961, 24 % en 1971",
      "Marché des eurodollars hors du contrôle monétaire américain",
      "Pool de l’or (1961), abandon et double marché (1968), DTS (1969)",
      "Dévaluation de la livre de 14,3 % en 1967 ; la RFA importe l’inflation",
      "Benign neglect de Nixon ; Connally : « notre monnaie, votre problème »",
      "Mai 1971 : flottement du deutschemark",
      "15 août 1971 : suspension de la convertibilité et surtaxe de 10 %",
      "Smithsonian (décembre 1971), flottement généralisé (1973), Jamaïque (1976)"]}]},

  {'title': "Le SMI depuis les changes flottants (1973 à nos jours)", 'children': [
    {'title': "Organisation et accords", 'children': [
      "Accords de la Jamaïque (1976) : liberté des régimes, démonétisation de l’or",
      "Triffin : une « comédie bouffonne » tant les engagements sont imprécis",
      "DTS : actif de réserve créé ex nihilo, panier de cinq devises depuis 2016",
      "Allocation de 2021 : 650 milliards de dollars, 80 % aux pays déjà dotés",
      "Recyclage des DTS : objectif du G20 de 100 milliards atteint",
      "Triangle d’incompatibilité de Mundell : deux objectifs sur trois",
      "Système hybride : flottement, unions monétaires, ancrages, peur du flottement"]},
    {'title': "Les promesses déçues du flottement", 'children': [
      "Friedman : le marché détermine le change d’équilibre",
      "Spéculation supposée stabilisatrice et ajustement automatique des balances",
      "Réalité : fortes fluctuations et spéculation parfois déstabilisatrice",
      "Cercle vicieux de la monnaie faible et déséquilibres structurels persistants",
      "Choc Volcker (1979-1982) : dollar fort et crise de la dette du Mexique en 1982",
      "Aglietta et Coudert : une « orgie d’endettement » rouvre l’ère des crises"]},
    {'title': "Coopération et intégration européenne", 'children': [
      "Accords du Plaza (1985) : faire baisser un dollar jugé trop fort",
      "Accords du Louvre (1987) : freiner la dépréciation qui a suivi",
      "Intervention en faveur de l’euro en 2000",
      "Serpent monétaire européen (1972) : tunnel de ± 2,25 %, serpent de 2,25 %",
      "SME (1979) : ECU, marges de ± 2,25 %, asymétrie en faveur du mark",
      "France 1981-1983 : relance, déficit extérieur et tournant de la rigueur",
      "1992-1993 : attaques spéculatives, sortie de la livre, marges à ± 15 %",
      "La crise du SME renforce la justification de la monnaie unique"]},
    {'title': "Dédollarisation et montée des BRICS", 'children': [
      "Peur du flottement (Calvo et Reinhart) et dollarisation : Équateur, Cambodge",
      "Jim O’Neill (2001) forge l’acronyme BRIC ; l’Afrique du Sud rejoint en 2011",
      "Part des BRICS dans le PIB mondial en PPA : 20 % en 2003, 32,1 % en 2023",
      "Maddison : 54,7 % du PIB mondial en 1820, 19,5 % en 1973",
      "Monnaie unique peu crédible, monnaie commune dominée par le yuan",
      "BAII, Nouvelle banque de développement, swaps, CIPS, BRICS Pay",
      "Limite : convertibilité, confiance et profondeur financière manquent"]},
    {'title': "La guerre des monnaies 2.0", 'children': [
      "De Boissieu et Schwartz (2025) : trois formes de rivalité monétaire",
      "Guerre traditionnelle : dépréciations compétitives, tensions sino-américaines",
      "Guerre par les politiques monétaires : QE après 2008, QT depuis 2022",
      "Mantega (2010) dénonce une « guerre des monnaies » après l’appréciation du réal",
      "Cryptoactifs : le Bitcoin remplit imparfaitement les trois fonctions",
      "Aglietta et Orléan : confiance méthodique, hiérarchique, éthique",
      "Stablecoins : USDT et USDC, environ 90 % d’un marché très concentré",
      "Monnet : le cryptomercantilisme, stablecoins au service du dollar",
      "MiCA en Europe, loi GENIUS aux États-Unis en 2025",
      "MNBC : yuan numérique, mBridge, euro numérique plafonné à 3 000 €"]},
    {'title': "Dysfonctionnements et avenir du SMI", 'children': [
      "Liquidité mondiale dépendante d’une seule économie",
      "Déficit courant américain d’environ 4 % du PIB, excédent chinois proche de 4 %",
      "Paradoxe de Lucas et approche démographique d’Ando et Modigliani",
      "Dollar : 58,5 % des réserves, 88 % des opérations de change, 45,4 % de SWIFT",
      "Grekou : réseau, marchés profonds, absence de concurrent crédible",
      "Nouveau dilemme de Triffin (Gourinchas et Rey, 2011) : dette proche de 120 % du PIB",
      "Dédollarisation des réserves : de 70 % à environ 60 %, l’euro stable vers 20 %",
      "Retour de l’or : la Chine passe d’environ 1 000 à près de 2 300 tonnes",
      "Yuan : convertibilité incomplète, 72 % du financement des entreprises bancaire en 2019",
      "Euro : fragmentation, 37 % du PIB d’actifs sûrs contre 89 % aux États-Unis",
      "Eurobonds et note du CAE : « Our euro, your solution »",
      "Trois scénarios : polycentrisme (Ponsot), pôle euro (Mistral), dollar maintenu (Rogoff)",
      "Rogoff évalue le privilège à 0,5 à 1 % du PIB américain par an",
      "Carney (2019) : une monnaie hégémonique synthétique"]}]},
 ],
}

MAP = {
 'title': "Deuxième année, chapitre 7 — L’évolution du système monétaire international depuis le XIXe siècle",
 'sub': "Fonctions du SMI et conditions d’une monnaie internationale · étalon-or, "
        "points d’or et mécanisme de Hume · hégémonie de la livre sterling et "
        "dilemme de Triffin · désordres de l’entre-deux-guerres et guerre des "
        "monnaies · Bretton Woods, plan Keynes contre plan White, crise et "
        "effondrement · changes flottants, DTS, coopération européenne, "
        "dédollarisation et monnaies numériques.",
 'core': "Évolution du système monétaire international",
 'branches': [],
 'legend': [
  {'k': "Auteurs",
   'v': "Plihon, Krugman, Aglietta et Coudert, Giscard d’Estaing, Eichengreen, "
        "Rueff, Ricardo et Peel, Hume, Gerschenkron, Kindleberger, Triffin, "
        "Keynes, White, Churchill, Friedman, Mundell, Volcker, Connally, "
        "Bourguinat, Gourinchas et Rey, Calvo et Reinhart, O’Neill, Maddison, "
        "Soros, Mantega, Aglietta et Orléan, Monnet, Carney, Grekou, Ponsot, "
        "Mistral, Rogoff, de Boissieu et Schwartz."},
  {'k': "Pièges",
   'v': "L’étalon-or n’est pas un accord international : c’est la convergence "
        "d’engagements nationaux ; l’étalon-or officiel fonctionne en pratique "
        "autour de la livre sterling ; dévaluation (décision officielle) ≠ "
        "dépréciation (marché) ; le dilemme de Triffin porte sur la confiance, "
        "pas sur la seule quantité de dollars ; le plan Keynes ne supprimait pas "
        "les monnaies nationales ; le FMI et la BIRD naissent à Bretton Woods, "
        "pas le GATT ; 1971 suspend la convertibilité, 1973 généralise le "
        "flottement, 1976 l’entérine ; les 88 % du dollar sur le marché des "
        "changes se lisent sur un total de 200 % ; la baisse de la part du dollar "
        "dans les réserves n’est pas son remplacement par une autre devise ; le "
        "DTS n’est pas une monnaie ; une MNBC n’est pas un stablecoin."},
  {'k': "Chiffres",
   'v': "Livre sterling à 7,32 g d’or, franc à 0,29032 g, 1 livre ≈ 25,22 francs "
        "et ≈ 4,88 dollars ; points d’or vers 25,27 et 25,17 francs pour 0,2 % de "
        "frais ; Royaume-Uni 2 % de la production manufacturière mondiale en 1760 "
        "et 20 % en 1860, 40 à 50 % de son épargne placée à l’étranger, plus de "
        "40 % du stock mondial d’IDE en 1914 ; prix multipliés par 2,2, 3,5 et 6 "
        "entre 1914 et 1919 ; dette publique +40 points de PIB ; or américain 30 % "
        "en 1920, deux tiers en 1945, 66 % en 1946, 38 % en 1961, 24 % en 1971 ; "
        "États-Unis et France près de 70 % de l’or mondial en 1932 ; chômage "
        "britannique de 10 à 15 % contre 4 % en France dans les années 1920 ; "
        "hyperinflation allemande doublant les prix toutes les 50 heures en "
        "novembre 1923 et 99 % du budget monétisé en octobre ; once d’or de 20,67 "
        "à 35 dollars en 1934 ; marges de ± 1 % puis ± 2,25 % ; plan Marshall "
        "environ 10 % du PIB des bénéficiaires, 85 % de dons ; livre dévaluée de "
        "14,3 % en 1967 ; DTS 2021 de 650 milliards de dollars dont 20 % aux 136 "
        "pays les plus demandeurs ; dollar 58,5 % des réserves, 88 % des opérations "
        "de change, 65,5 % des dettes internationales, 45,4 % des paiements SWIFT ; "
        "dette publique américaine proche de 120 % du PIB ; privilège estimé à 0,5 "
        "à 1 % du PIB ; BRICS 20 % du PIB mondial en PPA en 2003 et 32,1 % en 2023 ; "
        "or chinois d’environ 1 000 à près de 2 300 tonnes ; actifs sûrs 37 % du "
        "PIB en Europe contre 89 % aux États-Unis."},
 ],
}

METHODE = (
 '<div class="nb"><h2>✏️ Méthode — Deuxième année, chapitre 7</h2>'
 '<h3>Réflexes de copie</h3><ul>'
 '<li><strong>Partir des trois fonctions de Plihon</strong> : circulation des '
 'monnaies, ajustement des balances des paiements, fourniture de liquidités. '
 'Chaque système monétaire se juge à sa manière de les remplir, et chaque crise '
 'se raconte comme la défaillance de l’une d’elles. C’est la grille la plus sûre '
 'pour un sujet d’histoire monétaire.</li>'
 '<li><strong>Ne jamais confondre la règle officielle et le fonctionnement '
 'réel</strong> : l’étalon-or est officiellement symétrique et repose en pratique '
 'sur la livre sterling ; Bretton Woods est officiellement un système or-dollar '
 'et devient de fait un étalon-dollar après 1968. Montrer cet écart, c’est déjà '
 'analyser.</li>'
 '<li><strong>Tenir le vocabulaire du change</strong> : dépréciation et '
 'appréciation décrivent le marché, dévaluation et réévaluation une décision '
 'officielle en régime administré. L’erreur se repère immédiatement.</li>'
 '<li><strong>Distinguer les trois dates de la fin de Bretton Woods</strong> : '
 '15 août 1971 suspend la convertibilité, 1973 généralise le flottement, 1976 '
 'l’entérine juridiquement à Kingston. Les confondre fait perdre la logique de '
 'l’enchaînement.</li>'
 '<li><strong>Opposer liquidité et confiance</strong> : c’est le cœur du dilemme '
 'de Triffin et de sa version contemporaine chez Gourinchas et Rey. Le mécanisme '
 'se réécrit en deux lignes et vaut pour la livre sterling comme pour le dollar.</li>'
 '<li><strong>Lire les chiffres du dollar avec précaution</strong> : les 88 % des '
 'opérations de change se comptent sur un total de 200 %, puisque chaque '
 'transaction engage deux monnaies. Signaler la convention montre une maîtrise '
 'statistique rare.</li>'
 '</ul>'
 '<h3>Trois plans qui fonctionnent</h3><ul>'
 '<li><strong>« Le système monétaire international est-il nécessairement '
 'hégémonique ? »</strong> — I. Un SMI efficace a toujours reposé sur une monnaie '
 'dominante (livre, dollar, externalités de réseau) ; II. Cette hégémonie engendre '
 'des contradictions (dilemme de Triffin, asymétrie, benign neglect) ; III. Les '
 'alternatives coopératives restent fragiles (bancor, DTS, polycentrisme).</li>'
 '<li><strong>« Les changes flottants ont-ils tenu leurs promesses ? »</strong> — '
 'I. Les quatre arguments flexibilistes de Friedman ; II. Le démenti de '
 'l’expérience depuis 1973 (volatilité, spéculation mimétique, déséquilibres '
 'structurels, spillovers) ; III. Les réponses apportées, de la coopération '
 'ponctuelle à l’intégration monétaire régionale.</li>'
 '<li><strong>« Le dollar peut-il être détrôné ? »</strong> — I. Une domination '
 'disproportionnée au regard du poids économique américain ; II. Des contestations '
 'réelles mais partielles (dédollarisation, BRICS, or, yuan, euro) ; III. Trois '
 'scénarios d’évolution et la condition décisive : fournir des actifs sûrs.</li>'
 '</ul>'
 '<h3>Les références à placer</h3><ul>'
 '<li><strong>Hume (1752)</strong> pour l’ajustement automatique, '
 '<strong>Rueff</strong> pour son coût social.</li>'
 '<li><strong>Triffin (1960)</strong> pour la contradiction fondamentale, '
 '<strong>Gourinchas et Rey (2011)</strong> pour sa version actuelle.</li>'
 '<li><strong>Kindleberger</strong> pour le vide hégémonique de l’entre-deux-guerres.</li>'
 '<li><strong>Keynes (1925)</strong> contre Churchill, et <strong>Keynes contre '
 'White</strong> en 1944 : le même refus de sacrifier l’emploi à la parité.</li>'
 '<li><strong>Mundell</strong> pour expliquer pourquoi le flottement s’est imposé, '
 'et <strong>Rey (2015)</strong> pour montrer que le trilemme devient un dilemme.</li>'
 '</ul></div>'
)
