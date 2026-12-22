# -*- coding: utf-8 -*-
"""Apports du chapitre 9 de 2ᵉ année aux dossiers des ensembles 20 — Les changes
et les déséquilibres internationaux — et 15 — L'État et les politiques
économiques."""

from pf_base import dossier, ap, mec, arg, crit, aut, fait, diss

# ============================================ n20-triangle-incompatibilite
dossier(
    'n20-triangle-incompatibilite',
    ch=['29'],
    add={
        'mec': [
            mec('L’union monétaire comme réponse au triangle',
                'La zone euro conserve deux angles — stabilité irrévocable des changes '
                'intra-européens et libre circulation des capitaux — et renonce au '
                'troisième : l’autonomie monétaire nationale, transférée aux '
                'institutions de l’Eurosystème. Le triangle n’est pas contourné, il est '
                'tranché.'),
        ],
        'faits': [
            fait('Les attaques spéculatives de 1992-1993 font sortir la livre sterling '
                 'du mécanisme de change européen et contraignent à élargir les marges '
                 'de fluctuation.',
                'Il donne la preuve empirique du triangle : une fois les capitaux '
                'libres, défendre des parités fixes avec des politiques monétaires '
                'nationales devient impossible.'),
        ],
    },
    apports=[
        ap('29', 'L’union monétaire permet de résoudre le triangle d’incompatibilité',
           'Le choix européen dans le triangle de Mundell',
           'Le chapitre présente un tableau du choix européen angle par angle : '
           'stabilité des changes maintenue par la monnaie unique, libre circulation '
           'des capitaux maintenue, autonomie monétaire nationale abandonnée. Il '
           'rattache ce choix à l’échec du SME, dont les crises de 1992-1993 avaient '
           'montré qu’on ne pouvait pas tenir les trois.',
           'C’est la meilleure illustration disponible du triangle : un cas réel où un '
           'ensemble de pays a explicitement sacrifié un angle, et où l’on peut en '
           'mesurer le coût — la perte de l’instrument face aux chocs asymétriques.'),
        ap('29', 'Le triangle d’incompatibilité européen limite les ambitions industrielles',
           'Un second triangle, industriel celui-là',
           'Le cours mobilise le triangle d’incompatibilité du CEPII : ambition de '
           'croissance et d’innovation de la stratégie de Lisbonne, discipline '
           'budgétaire du Pacte de stabilité, concurrence fiscale entre États membres — '
           'trois objectifs que l’Union ne peut pas tenir ensemble.',
           'Prolongement utile : il montre que la logique du triangle d’incompatibilité '
           'dépasse la sphère monétaire, et fournit un cadre pour discuter les '
           'ambitions industrielles européennes.'),
    ],
)

# ============================================= n20-changes-fixes-flottants
dossier(
    'n20-changes-fixes-flottants',
    ch=['29'],
    add={
        'mec': [
            mec('Deux régimes de change selon l’échelle d’analyse',
                'Un État membre est en changes irrévocablement fixes avec ses '
                'partenaires, avec forte mobilité des capitaux : sa politique '
                'budgétaire est efficace, sa politique monétaire n’existe plus. La zone '
                'euro prise comme un bloc est en changes flottants face au reste du '
                'monde : sa politique monétaire commune retrouve toute son efficacité. '
                'Les conclusions de Mundell-Fleming s’inversent d’une échelle à '
                'l’autre.'),
        ],
    },
    apports=[
        ap('29', 'À l’échelle de la zone euro, la politique monétaire retrouve son efficacité',
           'Le double régime de change de la zone euro',
           'Le chapitre tire la conséquence complète de la double échelle : vis-à-vis du '
           'reste du monde l’euro flotte, donc une baisse des taux déprécie la monnaie, '
           'améliore la compétitivité-prix et soutient les exportations nettes ; '
           'vis-à-vis des partenaires le change est irrévocablement fixe, donc seul le '
           'budget national agit.',
           'C’est la clarification qui évite la contradiction apparente la plus '
           'fréquente dans les copies : dire que la politique monétaire est inefficace '
           'dans la zone euro et qu’elle y est l’instrument principal. Les deux sont '
           'vraies, à des échelles différentes.'),
        ap('29', 'Les difficultés du SME ont deux origines',
           'Pourquoi des changes fixes finissent par céder',
           'Le cours identifie deux causes de l’échec : l’hétérogénéité des inflations, '
           'qui dégrade la compétitivité-prix du pays le plus inflationniste et '
           'l’oblige à défendre une parité intenable ; et la libéralisation des '
           'capitaux, qui rend les attaques spéculatives plus coûteuses à repousser.',
           'Mécanisme transposable à toute crise de change : c’est la même logique qui '
           'opère dans les crises de change du chapitre 7, et elle explique pourquoi le '
           'change fixe est un régime instable dès lors que les capitaux circulent.'),
    ],
)

# ======================================================= n20-crise-change
dossier(
    'n20-crise-change',
    ch=['29'],
    add={
        'faits': [
            fait('En septembre 1992, la livre sterling quitte le mécanisme de change '
                 'européen sous l’effet des attaques spéculatives ; en 1993, les marges '
                 'de fluctuation du SME sont élargies.',
                'Il fournit un cas de crise de change dans un pays développé, utile '
                'pour montrer que le phénomène n’est pas réservé aux économies '
                'émergentes.'),
        ],
    },
    apports=[
        ap('29', 'Exemple — Crises du SME, 1992-1993',
           'Les crises du SME de 1992-1993',
           'Le chapitre documente une crise de change européenne : différentiels '
           'd’inflation, parités devenues intenables, attaques spéculatives, sortie de '
           'la livre sterling et élargissement des marges de fluctuation.',
           'Exemple précieux parce qu’il est européen et récent : il permet de traiter '
           'la crise de change sans se limiter aux cas latino-américains ou asiatiques, '
           'et il relie directement le sujet à la genèse de l’euro.'),
        ap('29', 'La sortie de la zone euro présenterait des coûts économiques considérables',
           'La crise de change que provoquerait une sortie de l’euro',
           'Le cours déroule l’enchaînement qu’entraînerait une sortie : anticipation de '
           'dépréciation → ventes de la nouvelle monnaie → sorties de capitaux → '
           'dépréciation effective → prix des importations ↑ → inflation importée ↑ → '
           'pouvoir d’achat ↓, le tout sur une dette restée libellée en euros dont le '
           'poids doublerait pour une dépréciation de 50 %.',
           'C’est l’application la plus parlante du cercle vicieux des monnaies faibles, '
           'et l’argument central contre l’idée qu’une sortie restituerait la '
           'souveraineté économique.'),
    ],
)

# ================================================ n20-desequilibres-mondiaux
dossier(
    'n20-desequilibres-mondiaux',
    ch=['29'],
    add={
        'mec': [
            mec('Les déséquilibres intra-européens et leur financement',
                'Épargne supérieure à l’investissement au Nord → capacités de '
                'financement → flux de capitaux vers le Sud → financement des déficits '
                'courants périphériques. Le flux profite initialement aux deux groupes, '
                'mais sa soutenabilité dépend de l’usage des capitaux : '
                'investissements productifs ou immobilier.'),
        ],
        'faits': [
            fait('En 2007, l’Allemagne présente un excédent courant d’environ 7,4 % du '
                 'PIB, l’Espagne un déficit proche de 10 % et la Grèce un déficit '
                 'proche de 15 %.',
                'Il montre que les grands déséquilibres ne sont pas seulement mondiaux : '
                'ils existent à l’intérieur même d’une union monétaire, où ils ne '
                'peuvent pas être corrigés par le change.'),
        ],
    },
    apports=[
        ap('29', 'Les excédents des pays du Nord financent les déficits des pays périphériques',
           'Les déséquilibres au sein de la zone euro',
           'Le chapitre chiffre les déséquilibres intra-européens de 2007 et en explique '
           'la logique : un déficit courant peut accompagner un rattrapage, et ne '
           'devient problématique que si les capitaux financent des actifs peu '
           'productifs ou si les financements extérieurs s’interrompent.',
           'À mobiliser pour élargir la notion : les déséquilibres mondiaux ont un '
           'équivalent régional, et celui-ci est plus dangereux encore puisque le taux '
           'de change ne peut pas jouer le rôle de soupape.'),
        ap('29', 'La surveillance des déséquilibres courants reste asymétrique',
           'Une surveillance plus sévère pour les déficits que pour les excédents',
           'Le cours relève que les seuils d’alerte européens ne sont pas symétriques — '
           '4 % du PIB pour un déficit courant, 6 % pour un excédent — alors qu’un '
           'excédent peut traduire une insuffisance de la demande intérieure ou de '
           'l’investissement domestique.',
           'Argument fort pour une dissertation sur les déséquilibres : il déplace la '
           'responsabilité de l’ajustement, que l’on attribue trop souvent aux seuls '
           'pays déficitaires.'),
        ap('29', 'Les déséquilibres courants se résorbent par la crise, sans convergence productive',
           'Se résorber n’est pas se corriger',
           'Le chapitre oppose deux voies d’ajustement : par le développement productif '
           '— productivité et compétitivité en hausse — ou par la récession — demande '
           'intérieure, consommation et investissement comprimés. Dans la zone euro, '
           'c’est la seconde qui a opéré après 2012.',
           'Distinction décisive : elle interdit de conclure d’un solde courant '
           'redevenu équilibré que l’économie s’est redressée.'),
    ],
)

# ============================================= n20-devaluation-reevaluation
dossier(
    'n20-devaluation-reevaluation',
    ch=['29'],
    add={
        'mec': [
            mec('La dévaluation interne, substitut coûteux de la dévaluation',
                'Privé de l’instrument de change, un pays de la zone euro ne peut '
                'restaurer sa compétitivité-prix qu’en abaissant ses coûts : salaires '
                'et coûts de production ↓ → prix relatifs ↓ → compétitivité-prix ↑ → '
                'exportations ↑. Mais salaires ↓ → pouvoir d’achat ↓ → consommation ↓ → '
                'demande intérieure ↓ → activité et emploi fragilisés. L’ajustement '
                'peut aussi passer par la disparition des entreprises les moins '
                'compétitives : la régulation par la faillite.'),
        ],
        'faits': [
            fait('En Grèce, les coûts unitaires de production reculent d’environ 23,9 % '
                 'entre 2010 et 2013, tandis que le PIB se contracte d’environ 25 % '
                 'entre 2008 et 2013 et que le chômage passe de 9,5 % en 2009 à 27,6 % '
                 'en 2014.',
                'Il chiffre le coût d’une dévaluation interne : la compétitivité est '
                'restaurée, mais par la contraction de l’activité plutôt que par la '
                'productivité.'),
        ],
    },
    apports=[
        ap('29', 'Les avantages macroéconomiques de la monnaie unique',
           'La fin des dévaluations compétitives intra-européennes',
           'Le chapitre présente l’impossibilité de dévaluer entre membres comme un '
           'avantage : la monnaie unique empêche les stratégies monétaires non '
           'coopératives, dont le SME avait montré le coût. Mais il ajoute aussitôt '
           'qu’elle ne supprime pas les stratégies de compétitivité, qui se déplacent '
           'vers les coûts et la fiscalité.',
           'C’est l’avantage et le revers dans la même page : utile pour montrer qu’une '
           'contrainte peut être protectrice, et que la concurrence entre États, '
           'privée de l’instrument de change, se reporte sur le social et le fiscal.'),
        ap('29', 'La monnaie unique implique un sacrifice de souveraineté économique',
           'Dévaluation interne et régulation par la faillite',
           'Le cours définit la dévaluation interne comme la restauration de la '
           'compétitivité-prix par la baisse relative des coûts, sans modification du '
           'taux de change, et en détaille le coût social : baisse du pouvoir d’achat, '
           'contraction de la demande, disparition des entreprises les moins '
           'compétitives.',
           'À mobiliser pour répondre à la question « que fait un pays qui ne peut plus '
           'dévaluer ? ». La Grèce en fournit le chiffrage, et la comparaison avec une '
           'dévaluation monétaire devient parlante.'),
    ],
)

# ====================================================== n15-policy-mix
dossier(
    'n15-policy-mix',
    ch=['29'],
    add={
        'mec': [
            mec('L’asymétrie du policy mix européen',
                'La politique monétaire est centralisée, les politiques budgétaires '
                'restent nationales, et aucune autorité budgétaire commune ne fait face '
                'à la BCE : il en résulte une domination monétaire, où la politique '
                'budgétaire s’adapte aux exigences de la stabilité des prix, plutôt '
                'qu’une coordination entre deux instruments de même rang.'),
            mec('Domination monétaire et domination budgétaire',
                'Dans la première, la politique budgétaire doit s’adapter aux exigences '
                'de la politique monétaire ; dans la seconde, la politique monétaire '
                'est contrainte de tenir compte des besoins de financement et de la '
                'soutenabilité de la dette publique. La construction européenne donne '
                'initialement la priorité à la première.'),
        ],
        'args': [
            arg('Le policy mix européen n’est pas un policy mix au sens strict',
                'il suppose deux autorités capables de se coordonner ; or la zone euro '
                'oppose une banque centrale unique à vingt États budgétairement '
                'souverains',
                'la crise de 2020 montre qu’une coordination de fait reste possible : '
                'BCE immédiatement accommodante, clause dérogatoire activée, plan de '
                'relance commun'),
        ],
    },
    apports=[
        ap('29', 'D. La particularité du policy mix européen',
           'La répartition européenne des instruments',
           'Le chapitre explique pourquoi la politique monétaire commune répond aux '
           'chocs symétriques et les politiques budgétaires nationales aux chocs '
           'asymétriques : la raison tient au régime de change propre à chaque échelle, '
           'et donc au modèle de Mundell-Fleming, non à une doctrine.',
           'C’est le cadre à poser avant toute discussion : il permet de juger le '
           'policy mix européen sur sa cohérence interne plutôt que sur ses seules '
           'orientations.'),
        ap('29', 'Le policy mix européen est asymétrique',
           'Pourquoi l’asymétrie est structurelle',
           'Le cours nomme l’asymétrie : centralisation monétaire, décentralisation '
           'budgétaire, absence d’interlocuteur budgétaire unique face à la BCE. '
           'L’exemple espagnol d’avant 2008 montre l’effet pervers : des taux faibles '
           'au regard de la situation nationale nourrissent une bulle immobilière que '
           'la politique commune ne corrige pas.',
           'Argument structurant : l’asymétrie n’est pas un défaut de pilotage mais une '
           'conséquence des traités, ce qui déplace le débat vers le fédéralisme '
           'budgétaire.'),
        ap('29', 'I. Un policy mix inadapté a aggravé la crise des dettes souveraines',
           'Un policy mix procyclique entre 2010 et 2012',
           'Le chapitre dresse le constat en deux volets : une BCE moins réactive que '
           'la Fed, qui relève même ses taux en 2011 et n’engage son programme élargi '
           'd’achats d’actifs qu’en 2015, et des politiques budgétaires devenues '
           'restrictives alors que l’activité restait déprimée. Michel Aglietta le '
           'résume en 2014 : « toujours trop peu, trop tard ».',
           'C’est le cas d’école d’un policy mix mal calibré, et le contre-exemple '
           'parfait de 2020. Les deux séquences mises côte à côte font une dissertation '
           'entière.'),
        ap('29', 'J. Une nouvelle orientation du policy mix européen face à la crise de 2020',
           'Le revirement de 2020',
           'Le cours met en regard les deux crises : BCE immédiatement accommodante avec '
           'le PEPP porté à 1 850 milliards d’euros, clause dérogatoire du Pacte activée '
           'pour la première fois, plan de relance commun de 750 milliards dont 390 en '
           'subventions.',
           'À mobiliser comme preuve qu’un policy mix européen contracyclique est '
           'possible : la contrainte n’est pas technique mais politique, puisque les '
           'mêmes traités ont permis les deux orientations.'),
    ],
)

# ============================================= n15-multiplicateur-budgetaire
dossier(
    'n15-multiplicateur-budgetaire',
    ch=['29'],
    add={
        'mec': [
            mec('Pourquoi le multiplicateur est plus élevé en récession',
                'Chômage et pauvreté ↑ → nombre de ménages financièrement contraints ↑ '
                '→ les revenus supplémentaires sont davantage consacrés à la '
                'consommation → propension marginale à consommer ↑ → multiplicateur ↑. '
                'Un ménage sans épargne ne peut pas se prémunir contre une hausse '
                'future des impôts : l’équivalence ricardienne y joue peu.'),
        ],
        'faits': [
            fait('Pour une baisse de dépenses de 10 milliards d’euros, la perte de PIB '
                 'est de 5 milliards avec un multiplicateur de 0,5, de 10 avec un '
                 'multiplicateur de 1 et de 15 avec un multiplicateur de 1,5.',
                'Il montre concrètement ce que change une erreur de calibrage : les '
                'autorités européennes ont retenu des valeurs trop faibles pour fonder '
                'la consolidation de 2010-2012.'),
        ],
    },
    apports=[
        ap('29', 'Trois raisons expliquent le choix des politiques d’austérité',
           'Blanchard et Leigh : des multiplicateurs sous-estimés',
           'Le chapitre expose les trois justifications de l’austérité — rassurer les '
           'marchés, l’austérité expansionniste d’Alberto Alesina, l’équivalence '
           'ricardienne de Robert Barro — puis le démenti d’Olivier Blanchard et Daniel '
           'Leigh : les effets récessifs de la consolidation ont été sous-estimés parce '
           'que les multiplicateurs retenus étaient trop faibles.',
           'C’est l’exemple le plus net d’une erreur de politique économique imputable à '
           'une valeur de paramètre. En dissertation, il permet de dépasser l’opposition '
           'doctrinale relance / rigueur par une question technique vérifiable.'),
        ap('29', 'Trois enseignements doivent être tirés des erreurs du policy mix européen',
           'Le calendrier compte autant que l’ampleur',
           'Le cours tire trois enseignements : ne pas sous-estimer les multiplicateurs '
           'en récession, ne pas imposer une consolidation trop sévère et trop précoce, '
           'rendre la politique monétaire plus réactive. Il ajoute que des '
           'consolidations synchronisées réduisent les débouchés intra-européens de '
           'chacun.',
           'Conclusion toute faite d’une partie sur les multiplicateurs : leur valeur '
           'dépend de la conjoncture, donc la même mesure n’a pas le même effet selon '
           'le moment où elle est prise.'),
    ],
)

# ================================================= n15-soutenabilite-dette
dossier(
    'n15-soutenabilite-dette',
    ch=['29'],
    add={
        'mec': [
            mec('L’effet boule de neige, formellement',
                'Variation du ratio de dette ≈ (i − g) × d − solde primaire, où i est '
                'le taux d’intérêt nominal moyen de la dette, g le taux de croissance '
                'nominal du PIB et d le ratio de dette initial. Lorsque i dépasse g, le '
                'ratio augmente même à solde primaire équilibré.'),
            mec('La boucle autoréalisatrice de la défiance',
                'Défiance des investisseurs → primes de risque ↑ → coût du '
                'refinancement ↑ → charge d’intérêt ↑ → dette ↑ → nouvelles inquiétudes. '
                'C’est pourquoi l’annonce de Mario Draghi du 26 juillet 2012 a suffi à '
                'faire refluer les spreads sans qu’un euro ait été dépensé.'),
        ],
        'faits': [
            fait('Le ratio de dette publique grecque passe d’environ 126 % du PIB en '
                 '2009 à plus de 180 % en 2019, malgré des années de consolidation ; en '
                 'fin 2019, la Grèce emprunte même à taux négatif sur certaines '
                 'échéances courtes.',
                'Il montre d’un même mouvement que l’austérité ne garantit pas la '
                'baisse du ratio, et que la soutenabilité dépend des anticipations '
                'autant que des fondamentaux.'),
        ],
    },
    apports=[
        ap('29', 'L’effet boule de neige et le cercle vicieux banques-États',
           'L’effet boule de neige et le cercle vicieux banques-États',
           'Le chapitre donne la formule de la variation du ratio de dette et y ajoute '
           'le cercle vicieux banques-États : la hausse du risque souverain déprécie les '
           'obligations publiques détenues par les banques, fragilise leur solvabilité, '
           'donc appelle des interventions publiques qui alourdissent les engagements '
           'de l’État et relèvent encore le risque souverain.',
           'C’est le mécanisme le plus rentable du chapitre : il relie finances '
           'publiques, système bancaire et anticipations de marché en un seul '
           'enchaînement, et explique l’efficacité du « whatever it takes ».'),
        ap('29', 'La réforme du Pacte de stabilité et de croissance de 2024',
           'Les nouvelles exigences de trajectoire',
           'Le cours expose le cadre entré en vigueur en 2024 : plans budgétaires et '
           'structurels à moyen terme, diminution annuelle moyenne minimale du ratio de '
           'dette de 0,5 point entre 60 et 90 % du PIB et de 1 point au-delà, et '
           'surveillance recentrée sur la dépense primaire nette, qui isole ce que les '
           'gouvernements contrôlent vraiment.',
           'À mobiliser pour actualiser le dossier : la soutenabilité ne se juge plus '
           'sur un solde annuel mais sur une trajectoire, et l’indicateur de '
           'surveillance a changé.'),
        ap('29', 'Les règles européennes traditionnelles présentent cinq limites majeures',
           'Quand réduire la dette compromet le désendettement',
           'Le chapitre énonce le paradoxe : certaines dépenses soutiennent la '
           'croissance potentielle, donc les recettes futures. En cherchant à réduire '
           'immédiatement la dette, un État peut compromettre les investissements qui '
           'lui permettraient de la réduire durablement.',
           'Argument de nuance indispensable : la soutenabilité dépend du dénominateur '
           'autant que du numérateur, donc de la croissance autant que du solde.'),
    ],
)

# ===================================================== n15-dette-publique
dossier(
    'n15-dette-publique',
    ch=['29'],
    add={
        'mec': [
            mec('L’effet de cliquet de la dette publique',
                'Crise économique → déficit public ↑ → dette publique ↑ → reprise → '
                'diminution insuffisante du ratio → nouvelle crise sur un niveau plus '
                'élevé. Depuis 1974, la France n’a pas connu plus de deux années '
                'successives de baisse de son ratio d’endettement.'),
        ],
        'faits': [
            fait('La dette publique française passe d’environ 98 % du PIB en 2019 à '
                 '116 % en 2025, quand l’Allemagne évolue de 59 à 63 % et que le '
                 'Portugal recule de 116 à 90 %.',
                'Il montre que la trajectoire n’est pas une fatalité : la comparaison '
                'des évolutions compte plus que le niveau atteint.'),
            fait('L’Allemagne a réduit son ratio de dette de 21 points de PIB entre 2013 '
                 'et 2019, la Belgique de 51 points et l’Italie de 26 points sur leurs '
                 'périodes de désendettement.',
                'Il établit qu’une hausse de la dette publique n’est pas irréversible, '
                'et fournit le contre-exemple du cas français.'),
        ],
    },
    apports=[
        ap('29', 'La France apparaît comme un cas atypique en matière d’endettement public',
           'L’effet de cliquet français',
           'Le chapitre nomme le mécanisme et le documente : depuis 1974, la France n’a '
           'pas connu plus de deux années successives de baisse de son ratio '
           'd’endettement, là où l’Allemagne, la Belgique, l’Italie et l’Espagne ont '
           'connu de véritables périodes de désendettement.',
           'Comparaison très utile : elle évite de présenter la hausse de la dette comme '
           'une fatalité commune à toutes les économies développées, et met en évidence '
           'la singularité française.'),
        ap('29', 'Exemple — L’Allemagne',
           'Le frein constitutionnel à l’endettement',
           'Le cours présente le Schuldenbremse inscrit dans la Loi fondamentale '
           'allemande en 2009, et le compare aux dispositifs suisse et espagnol, en '
           'notant que la France dispose de règles de programmation mais pas d’un frein '
           'constitutionnel.',
           'Exemple institutionnel à opposer à l’effet de cliquet : il permet de '
           'discuter des règles contraignantes sans se limiter au cadre européen.'),
        ap('29', 'La réforme du Pacte de stabilité et de croissance de 2024',
           'Ce que mesure vraiment un ratio de dette',
           'Le chapitre fixe les nouvelles exigences de trajectoire — baisse annuelle '
           'moyenne d’au moins 0,5 point de PIB entre 60 et 90 %, d’au moins 1 point '
           'au-delà — et met en garde contre deux confusions : une diminution de 1 point '
           'du ratio n’est pas une diminution de 1 % du montant nominal, et un pays dont '
           'la dette nominale augmente peut voir son ratio baisser si le PIB progresse '
           'plus vite.',
           'Précision de méthode qui fait souvent la différence : elle évite une erreur '
           'de lecture des chiffres de dette, et rappelle que le ratio dépend autant de '
           'la croissance que de l’emprunt.'),
    ],
)

# ================================================== n15-fonctions-musgrave
dossier(
    'n15-fonctions-musgrave',
    ch=['29'],
    add={
        'mec': [
            mec('La répartition européenne des trois fonctions',
                'L’allocation relève largement de l’Union, par le marché unique, la '
                'concurrence et les normes ; la stabilisation n’est commune que par la '
                'politique monétaire, faute de capacité budgétaire ; la redistribution '
                'reste nationale, parce qu’elle touche au consentement à l’impôt et à '
                'la solidarité entre citoyens.'),
        ],
        'args': [
            arg('La typologie de Musgrave rend visible l’asymétrie européenne',
                'une fonction est européenne, une deuxième l’est à moitié, la '
                'troisième ne l’est pas : l’Union a unifié les marchés sans unifier la '
                'solidarité',
                'NextGenerationEU brouille la frontière, puisqu’un plan conjoncturel y '
                'sert explicitement des objectifs structurels d’allocation'),
        ],
    },
    apports=[
        ap('29', 'F. Un partage des compétences économiques entre les États et l’Union européenne',
           'Les trois fonctions appliquées à l’Union',
           'Le chapitre reprend la typologie de Richard Musgrave et la décline : '
           'allocation par le marché unique et la concurrence, stabilisation limitée à '
           'la politique monétaire, redistribution restée nationale. Il explique '
           'pourquoi : la redistribution suppose un consentement à l’impôt et un '
           'sentiment d’appartenance que l’Union ne possède pas.',
           'C’est la grille la plus claire pour poser la question « que fait l’Europe, '
           'et que ne fait-elle pas ? ». Elle organise à elle seule une partie de '
           'dissertation sur le partage des compétences.'),
        ap('29', 'Le plan de relance européen articule politiques conjoncturelles et politiques structurelles',
           'NextGenerationEU dépasse la distinction de Musgrave',
           'Le cours montre que le plan de 2020 sert simultanément la stabilisation — '
           'soutenir l’activité — et l’allocation — transformer les structures '
           'productives par les 37 % consacrés au climat et les 20 % au numérique : la '
           'séparation traditionnelle entre conjoncturel et structurel y perd de sa '
           'netteté.',
           'Nuance contemporaine à apporter à la typologie : elle reste un bon '
           'instrument de classement, mais les politiques récentes la débordent.'),
    ],
)

# ================================================== n15-politique-rigueur
dossier(
    'n15-politique-rigueur',
    ch=['29'],
    add={
        'mec': [
            mec('Pourquoi une rigueur mal datée aggrave la situation',
                'Récession → déficit public ↑ → austérité prématurée → demande globale '
                '↓ → production ↓ → chômage ↑ → recettes fiscales fragilisées → '
                'finances publiques durablement dégradées. Le calendrier de '
                'l’assainissement compte donc autant que son ampleur.'),
            mec('L’austérité peut faire monter le ratio de dette',
                'Dépenses ↓ ou prélèvements ↑ → demande ↓ → PIB ↓. Si le dénominateur '
                'recule plus vite que le numérateur, le ratio de dette augmente malgré '
                'l’effort : c’est le paradoxe de l’austérité autodestructrice, que la '
                'Grèce illustre avec une dette supérieure à 180 % du PIB en 2019.'),
        ],
        'args': [
            arg('L’austérité peut être expansionniste',
                'déficit ↓ → confiance dans la soutenabilité ↑ → taux d’intérêt ↓ → '
                'coût du financement privé ↓ → investissement privé ↑, selon Alberto '
                'Alesina ; et selon l’équivalence ricardienne de Robert Barro, les '
                'ménages anticipant les impôts futurs épargnent la relance',
                'le résultat dépend d’hypothèses fortes sur les anticipations et sur '
                'les contraintes financières des ménages ; Blanchard et Leigh montrent '
                'qu’en récession les multiplicateurs sont au contraire élevés'),
        ],
        'faits': [
            fait('Entre 2008 et 2013, le PIB grec se contracte d’environ 25 %, le '
                 'chômage passe de 9,5 % en 2009 à 27,6 % en 2014 et la production '
                 'industrielle recule d’environ 30,4 % entre 2009 et 2013.',
                'Il chiffre le coût social d’une consolidation imposée par la '
                'conditionnalité de l’aide, et sert de contre-exemple à la thèse de '
                'l’austérité expansionniste.'),
        ],
    },
    apports=[
        ap('29', 'Les politiques budgétaires européennes deviennent procycliques',
           'Rigueur et conjoncture : la question du moment',
           'Le chapitre pose la grille décisive : une politique budgétaire ne se juge '
           'pas à son caractère expansionniste ou restrictif, mais à la situation '
           'conjoncturelle dans laquelle elle intervient. En 2009 la relance est '
           'contracyclique ; à partir de 2010 la rigueur devient procyclique, parce que '
           'l’activité reste déprimée.',
           'C’est la distinction à placer en introduction de toute dissertation sur la '
           'rigueur : elle évite de traiter la question comme un débat de doctrine, et '
           'la ramène à un problème de calendrier.'),
        ap('29', 'La crise grecque révèle le coût économique et social de l’austérité',
           'Le chiffrage du coût grec',
           'Le cours rassemble les indicateurs : PIB en recul d’environ 25 %, chômage à '
           '27,6 % en 2014, taux de pauvreté de 32,3 % en 2012, coûts unitaires de '
           'production en baisse de 23,9 % entre 2010 et 2013. La compétitivité est bien '
           'restaurée, mais par la contraction de l’activité.',
           'Exemple le plus puissant du dossier : il montre qu’une politique peut '
           'atteindre son objectif intermédiaire — les coûts — tout en manquant son '
           'objectif final — la soutenabilité et l’emploi.'),
        ap('29', 'L’austérité constitue la contrepartie de l’aide financière européenne',
           'La conditionnalité comme source de l’austérité',
           'Le chapitre explique que l’austérité n’a pas seulement été choisie, elle a '
           'été exigée : l’assistance du FESF puis du MES est subordonnée au respect de '
           'conditions, et l’enchaînement aide conditionnée → dépenses ↓ et prélèvements '
           '↑ → demande intérieure ↓ → récession aggravée a joué pleinement.',
           'À mobiliser pour expliquer pourquoi la rigueur a été menée même là où elle '
           'était économiquement contestée : la contrainte venait du créancier, pas '
           'seulement du gouvernement.'),
    ],
)
