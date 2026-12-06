# -*- coding: utf-8 -*-
"""Carte mentale et fiche méthode du chapitre 8 de deuxième année (clé 28).

La structure reprend exactement celle de la carte mentale transmise : six
branches — système financier et circuits de financement, modes de financement
des entreprises, de l'économie d'endettement à la globalisation, innovation et
transition écologique, marché mondial des capitaux et instabilité, régulation
et stabilité financière — et leurs sous-branches. Les feuilles sont détaillées
à partir du document de cours.
"""

VMAP = {
 'title': "Deuxième année, chapitre 8 — Constitution et fonctionnement du marché mondial des capitaux",
 'core': "Constitution et fonctionnement du marché mondial des capitaux",
 'branches': [

  {'title': "Système financier et circuits de financement", 'children': [
    {'title': "Rôle et circuits de financement", 'children': [
      "Système financier : institutions, marchés et règles du financement",
      "Finance directe : l’agent émet des titres sur un marché",
      "Finance indirecte : une banque s’interpose et porte la créance",
      "Un intermédiaire peut participer à une émission : le circuit reste direct",
      "Globalisation financière : marchés nationaux intégrés en marché mondial"]},
    {'title': "Soldes financiers et secteurs", 'children': [
      "Capacité de financement : épargne supérieure à l’investissement",
      "Besoin de financement : investissement supérieur à l’épargne",
      "FBCF : investissement en actifs fixes, bâtiments et équipements",
      "Flux et stock : le besoin se mesure sur une période, la dette est un encours",
      "Ménages français : taux d’épargne de 14-15 %, plus de 20 % en crise, 17 % après",
      "Fléchage de l’épargne : orienter des fonds liquides vers le long terme",
      "CC = S − I : le solde courant traduit l’écart épargne-investissement",
      "Haut de la balance : courant et capital ; bas : compte financier"]},
    {'title': "Débats théoriques sur l’épargne", 'children': [
      "Classiques et néoclassiques : l’épargne préalable finance l’investissement",
      "Loi des débouchés de Say et neutralité de la monnaie",
      "Théorème de Schmidt : les profits d’aujourd’hui, les emplois d’après-demain",
      "Keynes : le crédit finance la dépense, l’investissement engendre l’épargne",
      "Effet multiplicateur : l’égalité se réalise ex post",
      "Le remboursement du principal détruit la monnaie scripturale"]}]},

  {'title': "Modes de financement des entreprises", 'children': [
    {'title': "Financement interne", 'children': [
      "Autofinancement : ressources dégagées et conservées par l’entreprise",
      "Taux d’autofinancement = (épargne brute / FBCF) × 100",
      "Avantages : pas d’intérêts, contrôle préservé",
      "Limite : un projet rentable peut rester hors de portée",
      "Bairoch : cinq mois de salaire ouvrier suffisaient à la première industrialisation",
      "Deuxième révolution industrielle : essor des grandes banques commerciales"]},
    {'title': "Financement externe par crédit", 'children': [
      "Crédit d’investissement à moyen et long terme pour les équipements",
      "Crédit de trésorerie pour un décalage entre recettes et dépenses",
      "Le crédit crée le dépôt : création monétaire par la banque commerciale",
      "Taux directeurs, refinancement et risque du client déterminent le taux",
      "Prêt bonifié : taux préférentiel pour une catégorie ou une activité",
      "Effet de levier : rendement du capital supérieur au coût de la dette",
      "Trois risques des taux durablement faibles : zombies, inflation, surendettement",
      "Crédits commerciaux, crédits intragroupes et crowdfunding complètent le crédit"]},
    {'title': "Financement de marché", 'children': [
      "Action : titre de propriété, fonds propres sans échéance de remboursement",
      "Risques : dilution, pression actionnariale, bulle spéculative",
      "ROE et TSR mesurent la rentabilité et le rendement de l’actionnaire",
      "Obligation : titre de créance, taux souverain, taux corporate, prime de risque",
      "Marché des fonds prêtables : offre, demande et taux d’équilibre",
      "Effet d’éviction : par le prix et par les quantités",
      "Lecture keynésienne : en sous-emploi, la dépense publique peut entraîner l’investissement",
      "Illustration contemporaine : la demande de capitaux pour l’IA"]}]},

  {'title': "De l’économie d’endettement à la globalisation", 'children': [
    {'title': "Les configurations de Hicks (1974)", 'children': [
      "Économie d’endettement : crédit bancaire dominant, marchés étroits",
      "Épargne surtout liquide et de court terme, rôle central des banques",
      "Économie de marchés de capitaux : émission de titres dominante",
      "Marchés intégrés, épargne financière développée, investisseurs institutionnels",
      "Une économie réelle combine les deux : la typologie dit laquelle prédomine"]},
    {'title': "Trois périodes historiques", 'children': [
      "Jusqu’aux années 1930 : place privilégiée des marchés, première mondialisation",
      "1945-1970 : bancarisation, crédit orienté, contrôles des capitaux",
      "France : près de 90 % du financement bancaire autour de 1980",
      "De Gaulle : « la politique de la France ne se fait pas à la corbeille »",
      "Boucle inflationniste : placements courts, crédits longs, refinancement souple",
      "Spécialisation : Glass-Steagall Act (1933), doctrine Germain, loi de 1945",
      "Depuis 1980 : désinflation, taux réels élevés, déréglementation, retour des marchés"]},
    {'title': "La globalisation financière : les 3D de Bourguinat (1987)", 'children': [
      "Désintermédiation : recul relatif du crédit au profit des titres",
      "Déréglementation : fin de l’encadrement du crédit en France en 1987",
      "FMI : 80 % des pays industrialisés restreignent les flux dans les années 1970, 20 % dans les années 1990",
      "Décloisonnement interne : titres, taux, changes et dérivés reliés",
      "Banque universelle : loi bancaire française de 1984, levée des barrières en 1999",
      "Décloisonnement externe : accès des non-résidents, places interconnectées",
      "Unité de lieu, de temps et de produit ; arbitrage et convergence des prix",
      "Forex : environ 9 600 milliards de dollars par jour contre 120 000 de PIB mondial annuel"]},
    {'title': "Les avantages attendus", 'children': [
      "Investir au-delà de son épargne propre : loi française de 1867 sur les sociétés",
      "Efficience informationnelle de Fama : les prix intègrent l’information",
      "Diversification : actifs imparfaitement corrélés, risque réparti",
      "Élargissement de la base des créanciers des États : 55 % de la dette française",
      "Disciplines budgétaire et monétaire attendues des marchés",
      "Allocation internationale du capital : rendements marginaux décroissants",
      "Corée du Sud des années 1960 : emprunts extérieurs d’environ 10 % du PIB",
      "Paradoxe de Lucas (1990) : liquidité, risque corrigé, capital humain"]}]},

  {'title': "Innovation et transition écologique", 'children': [
    {'title': "Financer l’innovation", 'children': [
      "Schumpeter : le crédit donne à l’entrepreneur les moyens de nouvelles combinaisons",
      "Prudence bancaire : peu de garanties, rendement lointain, règles prudentielles",
      "Capital-risque : les réussites compensent les échecs",
      "Financement public : horizon long et prise en compte des retombées collectives",
      "Capitalisation américaine d’environ 200 % du PIB contre 60 à 70 % en Europe",
      "374 introductions en Bourse aux États-Unis en 2025 contre 55 dans l’Union",
      "Capital-risque 13 fois plus élevé en 2014-2018, 11 fois en 2019-2023",
      "Ratio cours/bénéfice plus élevé pour le S&P 500 que pour l’Euro Stoxx 50"]},
    {'title': "Financer la transition écologique", 'children': [
      "Besoins : 2 à 3 % du PIB, 3 à 4 % avec la biodiversité",
      "Environ 2 500 milliards de dollars par an dans le monde",
      "France : 70 à 100 milliards d’euros par an (Pisani-Ferry et Mahfouz)",
      "Procrastination écologique : coûts immédiats, bénéfices futurs et diffus",
      "Pertes de PIB estimées de 4 à 30 % à l’horizon 2050",
      "Mobiliser l’épargne privée : moins de liquidité ou plus de risque",
      "Mobiliser les ressources publiques : impôt, emprunt, dette commune",
      "Réorienter entre postes, entre pays et entre activités brunes et vertes",
      "Injustice climatique, Fonds vert, pertes et préjudices (COP27), 300 milliards (COP29)",
      "Couppey-Soubeyran : deux tiers des investissements verts peu rentables",
      "Obligation verte : France 2017, environ 7 milliards d’euros",
      "Risque d’écoblanchiment faute de classification commune"]}]},

  {'title': "Marché mondial des capitaux et instabilité", 'children': [
    {'title': "Les compartiments du marché", 'children': [
      "Marché monétaire : interbancaire, titres courts, marché des changes",
      "Marché des valeurs mobilières : primaire et secondaire",
      "La liquidité du secondaire facilite l’accès au financement primaire",
      "Produits dérivés : swaps de taux, swaps de devises, couverture ou exposition",
      "Liquidité et maturité : deux caractéristiques distinctes",
      "Marchés organisés avec chambre de compensation, marchés de gré à gré",
      "Hedge funds, fonds souverains, fonds de pension, ETF indiciels, BlackRock"]},
    {'title': "Acteurs internationaux et capitalisme actionnarial", 'children': [
      "Plihon (2025) : plus de 50 % des actions détenues par les institutionnels",
      "Un tiers du CAC 40 majoritairement détenu par des investisseurs étrangers",
      "Du capitalisme fordiste au capitalisme financier",
      "Trois principes : transparence, pression des OPA, rémunération indexée",
      "Stratégies productives et financières, dividendes et rachats d’actions",
      "Court-termisme : Enron, WorldCom, Vivendi Universal, France Télécom",
      "Mise en concurrence internationale et partage de la valeur ajoutée",
      "Too big to fail et aléa moral : crise mexicaine de 1982",
      "IFNB : environ 51 % des actifs financiers mondiaux en 2024",
      "Transformation de maturité, de liquidité et effet de levier",
      "Bourguinat : endettement, marchés financiers, puis spéculation",
      "Giraud : le commerce des promesses, la valeur dépend des revenus attendus"]},
    {'title': "Déséquilibres extérieurs persistants", 'children': [
      "CC = (S − I) + (T − G) : origine privée ou publique du solde",
      "Un déficit peut traduire une fragilité ou un effort d’investissement",
      "Un excédent peut traduire la compétitivité ou une demande insuffisante",
      "Norme de solde courant du FMI et écart corrigé des effets conjoncturels",
      "Position extérieure nette : un stock, sensible aux effets de valorisation",
      "France : PEN d’environ −27 % du PIB en 2024, seuil d’alerte à −35 %",
      "États-Unis : privilège exorbitant estimé à 0,5-1 % du PIB (Rogoff), PEN vers −90 %",
      "Rey et al. (2026) : excédents +25 % et déficits +35 % depuis 2018",
      "Trois régimes déséquilibrés : États-Unis, Union européenne, Chine",
      "Involution chinoise : surcapacités, baisse des prix, débouchés extérieurs",
      "Rapport Draghi (2024) : jusqu’à 800 milliards d’euros par an"]},
    {'title': "Crises de change et de dette souveraine", 'children': [
      "Reinhart et Rogoff (2009) : « cette fois, c’est différent »",
      "Krach, crise bancaire, inflationniste, de change, souveraine, crises jumelles",
      "Sudden stop : ajustement récessif, dévaluation interne, effet de bilan",
      "Consensus de Washington (Williamson, 1989) et programmes d’ajustement",
      "Première génération (Krugman, 1979) : Mexique 1994-1995, PIB −6,2 % en 1995",
      "Argentine 2001-2002 : currency board, défaut, pauvreté de moitié de la population",
      "Deuxième génération (Obstfeld, 1994) : SME et livre sterling, septembre 1992",
      "Troisième génération (Krugman, 1998) : Thaïlande et crise asiatique 1997-1998",
      "Contagion commerciale, par la confiance et financière",
      "Accélérateur financier et procyclicité de la finance",
      "Défaut souverain : environ 250 épisodes au XXe siècle, perte moyenne de 40 %",
      "Décennie perdue : production par habitant inférieure d’environ 17 % dix ans après",
      "Mian (2024) : briser le supercycle de la dette",
      "Sri Lanka 2022 : les intérêts absorbent plus de 70 % des recettes publiques",
      "Ghana fin 2022 ; environ neuf défauts entre 2020 et 2023"]}]},

  {'title': "Régulation et stabilité financière", 'children': [
    {'title': "La stabilité hégémonique", 'children': [
      "Kindleberger (1973) : la stabilité est un bien public mondial",
      "Cinq fonctions de l’hégémon, dont le prêt en dernier ressort",
      "Vide hégémonique de l’entre-deux-guerres",
      "Assureur en dernier ressort : fuite vers la qualité et actifs sûrs",
      "Prêteur en dernier ressort : swaps de la Fed, 583 milliards en 2008, 449 en 2020",
      "Risques : dévalorisation des Treasuries, accès sélectif aux swaps"]},
    {'title': "Le filet de sécurité mondial", 'children': [
      "National : réserves de change, niveau optimal estimé par le CEPII",
      "Bilatéral : prêts entre États et swaps entre banques centrales",
      "Régional : Chiang Mai, Fonds monétaire arabe, Mécanisme européen de stabilité",
      "Multilatéral : prêts du FMI et allocations de DTS",
      "Chine créancier majeur : plus de 170 milliards de swaps d’urgence (2000-2021)",
      "Créances chinoises supérieures à celles du Club de Paris depuis le milieu des années 2010",
      "Environ 181 milliards de dollars d’engagements envers l’Afrique (2000-2024)",
      "FMI : prêts, réformes et revues ; Sri Lanka et Ghana en 2023",
      "Recyclage des DTS : le G7 reçoit 282 milliards, l’Afrique environ 33"]},
    {'title': "Prévention et contrôle", 'children': [
      "Peur du flottement : appréciation pénalisante, dépréciation alourdissante",
      "Rey (2015) : du trilemme au dilemme, le cycle financier mondial",
      "Réserve obligatoire non rémunérée : Chili, Colombie",
      "Taxation des flux entrants : Brésil à partir de 2009",
      "Outils macroprudentiels : plafonds sur les dettes en devises",
      "Gopinath (2019) : des contrôles ciblés comme instrument prudentiel",
      "Agir en amont sur les entrées volatiles plutôt qu’en urgence sur les sorties",
      "Emprunt en monnaie nationale : risque de change supprimé",
      "Limites : cercle vicieux de Nurkse, taux élevés, concentration bancaire"]}]},
 ],
}

MAP = {
 'title': "Deuxième année, chapitre 8 — Constitution et fonctionnement du marché mondial des capitaux",
 'sub': "Circuits de financement et soldes sectoriels · autofinancement, crédit "
        "et marché · économie d’endettement et 3D de Bourguinat · financement de "
        "l’innovation et de la transition · compartiments, acteurs et "
        "intermédiation non bancaire · déséquilibres extérieurs, générations de "
        "crises de change et filet de sécurité mondial.",
 'core': "Marché mondial des capitaux",
 'branches': [],
 'legend': [
  {'k': "Auteurs",
   'v': "Hicks, Bourguinat, Say, Keynes, Schmidt, Friedman, Bairoch, Schumpeter, "
        "Fama, Lucas, Ando et Modigliani, Plihon, Giraud, Kindleberger, Reinhart "
        "et Rogoff, Krugman, Obstfeld, Williamson, Gopinath, Rey, Mian, Nurkse, "
        "Couppey-Soubeyran, Pisani-Ferry et Mahfouz, Draghi, Volcker, Soros."},
  {'k': "Pièges",
   'v': "Finance directe ≠ absence d’intermédiaire : la banque peut participer à "
        "l’émission ; capacité de financement (flux) ≠ patrimoine ou encours de "
        "dette (stock) ; l’épargne ex ante des classiques ≠ l’épargne ex post de "
        "Keynes ; marché primaire ≠ marché secondaire, seul le premier finance "
        "l’émetteur ; liquidité ≠ maturité ; résidence du créancier ≠ devise de la "
        "dette, un non-résident peut prêter en euros ; un déficit courant n’est "
        "pas en soi un symptôme de faiblesse ; la position extérieure nette est un "
        "stock que la valorisation modifie sans flux nouveau ; un ratio dette/PIB "
        "modéré peut masquer une contrainte sévère si les recettes publiques sont "
        "étroites ; l’IFNB n’est pas hors de tout contrôle, elle relève de cadres "
        "différents."},
  {'k': "Chiffres",
   'v': "Taux d’épargne des ménages français de 14-15 % avant la crise sanitaire, "
        "plus de 20 % pendant, environ 17 % après ; environ 90 % du financement "
        "bancaire en France autour de 1980 ; restrictions aux flux dans 80 % des "
        "pays industrialisés dans les années 1970 contre 20 % dans les années "
        "1990 ; Forex d’environ 9 600 milliards de dollars par jour pour un PIB "
        "mondial d’environ 120 000 milliards par an ; capitalisation américaine "
        "d’environ 200 % du PIB contre 60 à 70 % en Europe ; 374 introductions en "
        "Bourse aux États-Unis en 2025 contre 55 dans l’Union ; besoins de la "
        "transition de 2 à 4 % du PIB, 2 500 milliards de dollars par an dans le "
        "monde, 70 à 100 milliards d’euros en France ; financements climatiques "
        "internationaux de 58,5 milliards de dollars en 2016 à 115,9 en 2022 ; "
        "IFNB de 256 800 milliards de dollars sur 503 700, soit environ 51 % ; "
        "environ 30 000 hedge funds fin 2022 et plus de 5 000 milliards d’actifs ; "
        "fonds souverains : environ 179 fonds et plus de 16 000 milliards ; dette "
        "française détenue à 55 % par des non-résidents ; PEN française d’environ "
        "−27 % du PIB en 2024 et seuil d’alerte à −35 % ; privilège américain de "
        "0,5 à 1 % du PIB ; Mexique 1995 : PIB −6,2 % et FBCF −30,9 % ; environ "
        "250 défauts souverains au XXe siècle pour une perte moyenne de 40 % ; "
        "Sri Lanka 2022 : plus de 70 % des recettes publiques absorbées par les "
        "intérêts ; swaps de la Fed à 583 milliards en 2008 et 449 en 2020 ; DTS "
        "2021 : 282 milliards pour le G7 contre 33 pour l’Afrique."},
 ],
}

METHODE = (
 '<div class="nb"><h2>✏️ Méthode — Deuxième année, chapitre 8</h2>'
 '<h3>Réflexes de copie</h3><ul>'
 '<li><strong>Poser l’identité avant d’argumenter</strong> : CC = S − I, puis '
 'CC = (S − I) + (T − G). Un sujet sur les déséquilibres extérieurs se construit '
 'à partir de là, parce que l’identité oblige à dire d’où vient le solde avant de '
 'le juger.</li>'
 '<li><strong>Toujours distinguer le flux et le stock</strong> : la balance des '
 'paiements enregistre des flux, la position extérieure nette mesure un stock que '
 'la valorisation modifie sans qu’aucun flux nouveau n’intervienne. C’est ce qui '
 'permet aux États-Unis d’accumuler des déficits sans dégradation équivalente de '
 'leur PEN.</li>'
 '<li><strong>Séparer la résidence du créancier et la devise de la dette</strong> : '
 'un État peut emprunter à un non-résident dans sa propre monnaie. La dette '
 'grecque détenue à l’étranger était libellée en euros. C’est la devise, non la '
 'résidence, qui crée l’effet de bilan.</li>'
 '<li><strong>Ne jamais juger un solde courant à son signe</strong> : un déficit '
 'peut financer un investissement productif, un excédent peut révéler un '
 'sous-investissement. Trois questions suffisent : d’où vient le solde, que '
 'financent les capitaux, la situation est-elle soutenable ?</li>'
 '<li><strong>Nommer la génération de crise</strong> : fondamentaux dégradés '
 '(Krugman 1979), anticipations autoréalisatrices (Obstfeld 1994), fragilité des '
 'bilans (Krugman 1998). Rattacher l’exemple au bon modèle vaut mieux que de '
 'raconter la crise.</li>'
 '<li><strong>Chiffrer avec les bons périmètres</strong> : 45 % du PIB pour '
 'l’épargne nationale chinoise, 17 % du revenu disponible pour l’épargne des '
 'ménages français. Comparer ces deux taux serait une faute de lecture.</li>'
 '</ul>'
 '<h3>Trois plans qui fonctionnent</h3><ul>'
 '<li><strong>« Existe-t-il un bon mode de financement de la croissance '
 'économique ? »</strong> — I. Chaque mode a sa logique (autofinancement, crédit, '
 'marché) et son coût ; II. L’histoire montre des configurations dominantes '
 'successives (Hicks, les trois périodes) ; III. Le bon mode dépend du projet : '
 'innovation et transition écologique exigent du capital risqué et patient.</li>'
 '<li><strong>« La globalisation financière a-t-elle amélioré l’allocation du '
 'capital ? »</strong> — I. Les avantages attendus (élargissement de l’épargne, '
 'information, diversification, financement du développement) ; II. Le démenti du '
 'paradoxe de Lucas et des déséquilibres persistants ; III. L’instabilité comme '
 'contrepartie : levier, interconnexion, sudden stops.</li>'
 '<li><strong>« Faut-il contrôler les mouvements de capitaux ? »</strong> — '
 'I. L’ouverture a été recherchée pour de bonnes raisons ; II. Elle expose à des '
 'crises dont le coût est durable (décennie perdue) ; III. Des contrôles ciblés en '
 'amont plutôt qu’une fermeture : Gopinath, outils macroprudentiels, emprunt en '
 'monnaie nationale.</li>'
 '</ul>'
 '<h3>Les références à placer</h3><ul>'
 '<li><strong>Hicks (1974)</strong> pour qualifier une configuration financière, '
 '<strong>Bourguinat (1987)</strong> pour les 3D et les trois stades.</li>'
 '<li><strong>Lucas (1990)</strong> dès qu’un sujet oppose la théorie de '
 'l’allocation du capital aux flux observés.</li>'
 '<li><strong>Plihon</strong> pour le capitalisme actionnarial et le poids des '
 'investisseurs institutionnels.</li>'
 '<li><strong>Kindleberger</strong> pour la stabilité comme bien public mondial, '
 'et le lien direct avec le chapitre 7.</li>'
 '<li><strong>Reinhart et Rogoff</strong> pour la récurrence des crises, '
 '<strong>Rey (2015)</strong> pour montrer que le flottement ne suffit pas à '
 'protéger l’autonomie monétaire.</li>'
 '</ul></div>'
)
