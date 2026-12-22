# -*- coding: utf-8 -*-
"""Apports du chapitre 9 de 2ᵉ année aux visualisations stratégiques existantes.

Le chapitre développe ce que les cours ne faisaient qu'effleurer : les trois
critères de zone monétaire optimale, le policy mix européen et son asymétrie,
la crise des dettes souveraines et le cercle vicieux banques-États, la réforme
budgétaire de 2024, le déficit européen d'actifs sûrs. Six visualisations s'en
trouvent complétées — nœuds nouveaux, liens expliqués, clés de lecture mises à
jour. Les autres restent inchangées.

Chaque entrée déclare : les nœuds à ajouter, les liens à ajouter, les clés de
lecture à remplacer ou à ajouter, et le sous-titre à mettre à jour lorsque le
chapitre entre dans les sources du thème.
"""

from vz_base import nd, ln

AJOUTS = {}


def enrichir(cle, noeuds=None, liens=None, lecture_remplace=None,
             lecture_ajout=None, kicker=None, resume=None, bandes=None):
    AJOUTS[cle] = {'noeuds': noeuds or [], 'liens': liens or [],
                   'lecture_remplace': lecture_remplace or {},
                   'lecture_ajout': lecture_ajout or [],
                   'kicker': kicker, 'resume': resume, 'bandes': bandes}


# =========================================================== vz-monnaie-partagee
enrichir(
    'vz-monnaie-partagee',
    kicker='2ᵉ année, chapitres 5, 6, 7 et 9 · un échange, pas un gain net',
    noeuds=[
        nd('criteres', 'Les trois critères d’optimalité', 'pilier',
           'Mundell, McKinnon, Kenen : trois réponses à la question de la zone '
           'monétaire optimale — à quelles conditions une monnaie commune coûte-t-elle '
           'moins qu’elle ne rapporte ? La zone euro n’en remplit vraiment qu’une.',
           grp=3,
           defi='Une zone monétaire optimale est un espace dans lequel l’adoption d’une '
                'monnaie commune est économiquement justifiée. Deux conditions peuvent '
                'la rendre optimale : une faible probabilité de chocs asymétriques, et '
                'l’existence de mécanismes capables de les absorber. Trois critères '
                'précisent la seconde. Pour Robert Mundell, en 1961, la mobilité des '
                'facteurs suffit. Pour Ronald McKinnon, en 1963, l’ouverture '
                'commerciale rend la dévaluation si peu efficace que son abandon coûte '
                'peu. Pour Peter Kenen, en 1969, la diversification productive protège '
                'du choc sectoriel. Le chapitre 9 de 2ᵉ année conclut : critère de '
                'Mundell faiblement respecté, critère de McKinnon relativement bien '
                'respecté, critère de Kenen partiellement respecté.',
           mec=[('Mundell : l’ajustement par les hommes',
                 'Pays A en récession, pays B en tension de recrutement : la migration '
                 'des travailleurs de A vers B réduit le chômage ici et les tensions '
                 'inflationnistes là. Mundell raisonne à prix fixes, l’ajustement passe '
                 'par les quantités.'),
                ('McKinnon : l’inefficacité de la dévaluation',
                 'Économie très ouverte → dévaluation → prix des importations ↑ → coûts '
                 'de production et prix domestiques ↑ → gains de compétitivité-prix '
                 'érodés. Un instrument peu efficace est un instrument peu coûteux à '
                 'abandonner.'),
                ('Kenen : la dilution du choc',
                 'Une économie répartie entre plusieurs activités encaisse un choc '
                 'sectoriel sans être renversée ; une économie spécialisée le subit de '
                 'plein fouet, comme les économies touristiques en 2020.')],
           args=[{'a': 'Les critères peuvent être remplis après coup : Jeffrey Frankel '
                       'et Andrew Rose soutiennent en 1998 que la monnaie unique '
                       'accroît les échanges, donc l’interdépendance, donc la '
                       'synchronisation des cycles.',
                  'lim': 'Paul Krugman objecte dès 1993 que l’intégration favorise la '
                         'spécialisation territoriale par les effets d’agglomération : '
                         'l’endogénéité joue dans les deux sens.'}],
           faits=[{'f': 'En 2013, le chômage grec atteint près de 28 % tandis que '
                        'l’Allemagne retrouve une situation favorable et connaît des '
                        'tensions de recrutement.',
                   'p': 'La configuration théorique de Mundell était réunie et '
                        'l’ajustement n’a pas eu lieu : le critère de mobilité n’est pas '
                        'rempli dans les faits.'},
                  {'f': 'Les pays entrés dans la zone euro depuis 2008 sont de petites '
                        'économies très ouvertes : Estonie, Lettonie, Lituanie, '
                        'Slovaquie, Croatie.',
                   'p': 'Leur adhésion illustre le critère de McKinnon : plus une '
                        'économie est ouverte, moins l’abandon de sa monnaie lui coûte.'}],
           aut=[{'n': 'Robert Mundell',
                 'i': 'La mobilité des facteurs rend une zone monétaire optimale, car '
                      'elle absorbe les chocs asymétriques sans recourir au change.'},
                {'n': 'Ronald McKinnon',
                 'i': 'Plus une économie est ouverte, moins la dévaluation lui est '
                      'utile : renoncer à sa monnaie coûte d’autant moins.'},
                {'n': 'Peter Kenen',
                 'i': 'Une économie diversifiée est moins vulnérable aux chocs '
                      'sectoriels : la diversification est un critère d’optimalité.'}],
           termes=['zone monétaire optimale', 'mobilité des facteurs',
                   'diversification productive', 'mundell', 'mckinnon', 'kenen'],
           dos=['n21-zone-monetaire-optimale', 'n21-chocs-asymetriques']),
        nd('amortisseur', 'L’amortisseur qui manque', 'limite',
           'Une zone hétérogène tient si les travailleurs circulent et si un budget '
           'commun transfère. Les régions françaises en vivent ; la zone euro ne '
           'dispose ni de l’un ni de l’autre à l’échelle requise.',
           grp=3,
           defi='Le chapitre 9 de 2ᵉ année déplace la question : ce qui rend une zone '
                'monétaire viable n’est pas l’homogénéité de ses membres mais '
                'l’existence de mécanismes d’absorption. Lorsqu’une région française '
                'connaît des difficultés, personne n’envisage de l’exclure de l’espace '
                'monétaire national, parce que les travailleurs y circulent librement '
                'et que le budget national opère des transferts automatiques. La zone '
                'euro ne possède ni la mobilité — barrières linguistiques, diversité '
                'des systèmes de formation, faible portabilité des droits sociaux — ni '
                'les transferts, son budget étant plafonné autour de 1 % du revenu '
                'national brut.',
           mec=[('Ce que fait un budget fédéral',
                 'Activité locale ↓ → impôts fédéraux prélevés sur ce territoire ↓ et '
                 'prestations fédérales versées ↑ → soutien automatique du revenu, sans '
                 'décision politique nouvelle.'),
                ('Ce que fait son absence',
                 'Choc asymétrique → activité ↓ → recettes nationales ↓ → déficit '
                 'national ↑, financé par un endettement propre → consolidation '
                 'ultérieure → demande de nouveau comprimée.'),
                ('Le détour par l’Europe sociale',
                 'Harmonisation et coordination sociales → obstacles à la mobilité ↓ → '
                 'mobilité du travail ↑ → absorption des chocs asymétriques facilitée. '
                 'L’Europe sociale sert donc aussi le fonctionnement monétaire.')],
           faits=[{'f': 'Le budget européen, NextGenerationEU compris, représente '
                        'environ 1,6 % du PIB par an, contre environ 25 % du PIB pour le '
                        'budget fédéral américain.',
                   'p': 'La comparaison porte sur des institutions aux compétences très '
                        'différentes, mais elle chiffre l’absence de capacité de '
                        'stabilisation commune.'}],
           args=[{'a': 'Un mécanisme fédéral jouerait le rôle d’assurance collective '
                       'contre les chocs asymétriques et permettrait de financer des '
                       'biens publics européens dont les bénéfices dépassent les '
                       'frontières.',
                  'lim': 'Il suppose un transfert de souveraineté budgétaire que les '
                         'États refusent, faute d’un sentiment d’appartenance '
                         'suffisant pour accepter des transferts entre populations.'}],
           termes=['mobilité du travail', 'fédéralisme budgétaire',
                   'budget européen', 'transferts budgétaires'],
           dos=['n21-zone-monetaire-optimale', 'n15-fonctions-musgrave']),
    ],
    liens=[
        ln('ajustement', 'criteres', 'pose la question de', 'Si le change ne peut plus '
           'absorber le choc, il faut savoir ce qui le remplace : les trois critères '
           'd’optimalité répondent chacun par un mécanisme de substitution — la '
           'mobilité, l’ouverture, la diversification.', 'conditionne'),
        ln('criteres', 'amortisseur', 'ne sont pas remplis', 'La zone euro ne satisfait '
           'vraiment que le critère de McKinnon : ni la mobilité du travail ni la '
           'diversification de toutes ses économies ne sont au rendez-vous, ce qui '
           'reporte toute la charge sur des amortisseurs qu’elle n’a pas.', 'limite'),
        ln('amortisseur', 'solidarite', 'désigne ce qu’il faudrait', 'L’absence de '
           'mobilité et de transferts nomme précisément le programme : union budgétaire, '
           'portabilité des droits sociaux, harmonisation sociale — ce que la colonne '
           '« ce qu’il faudrait construire » énumère.', 'renforce'),
        ln('amortisseur', 'verdict', 'fixe la condition', 'L’union tient tant que les '
           'chocs restent symétriques ou que la BCE contient la fragmentation ; elle '
           'devient coûteuse dès qu’un choc frappe un seul membre privé d’amortisseur.',
           'conditionne'),
    ],
    lecture_remplace={
        'Ce que le cours dit et ne dit pas':
            ('Les trois critères, et le seul qui soit rempli',
             'Le chapitre 9 de 2ᵉ année développe les critères de zone monétaire '
             'optimale : mobilité des facteurs chez Mundell, ouverture commerciale chez '
             'McKinnon, diversification productive chez Kenen. La zone euro ne remplit '
             'vraiment que le deuxième, ce qui invite à la juger sur ses mécanismes '
             'd’absorption plutôt que sur une doctrine.')},
    lecture_ajout=[
        ('L’homogénéité n’est pas la condition',
         'Les régions françaises sont très hétérogènes et forment pourtant une zone '
         'monétaire viable, parce que les travailleurs y circulent et que le budget '
         'national transfère. Ce qui manque à la zone euro n’est donc pas la '
         'ressemblance de ses membres, ce sont les amortisseurs.')],
)

# ============================================================== vz-autonomie
enrichir(
    'vz-autonomie',
    kicker='2ᵉ année, chapitres 5, 6, 7 et 9 · scénarios comparés',
    noeuds=[
        nd('deux_echelles', 'La zone euro, deux régimes à la fois', 'pilier',
           'Un État membre vit en changes irrévocablement fixes ; la zone prise comme un '
           'bloc flotte face au dollar. Les conclusions de Mundell-Fleming s’inversent '
           'd’une échelle à l’autre.',
           grp=3,
           defi='Le chapitre 9 de 2ᵉ année impose de distinguer deux échelles, faute de '
                'quoi l’analyse se contredit. Vis-à-vis de ses partenaires, un État '
                'membre se trouve en changes irrévocablement fixes avec forte mobilité '
                'des capitaux : sa politique budgétaire est efficace, sa politique '
                'monétaire n’existe plus. Vis-à-vis du reste du monde, la zone euro est '
                'en changes flottants : sa politique monétaire commune retrouve toute '
                'son efficacité, par le canal du change. La même économie relève donc de '
                'deux configurations du modèle de Mundell-Fleming selon le point de vue '
                'adopté.',
           mec=[('À l’échelle de l’État membre',
                 'Dépenses publiques ↑ → demande globale ↑ → pression à la hausse du '
                 'taux d’intérêt → entrées de capitaux → pression à l’appréciation, '
                 'neutralisée par la parité irrévocable : la relance budgétaire conserve '
                 'tout son effet.'),
                ('À l’échelle de la zone',
                 'Taux directeur ↓ → placements en euros moins attractifs → dépréciation '
                 'de l’euro → compétitivité-prix ↑ → exportations nettes ↑ : la '
                 'politique monétaire commune agit pleinement.'),
                ('Pourquoi la répartition des instruments en découle',
                 'La politique monétaire commune répond aux chocs symétriques, les '
                 'politiques budgétaires nationales aux chocs asymétriques. Cette '
                 'répartition n’est pas doctrinale : elle découle du régime de change '
                 'propre à chaque échelle.')],
           args=[{'a': 'La distinction lève la contradiction apparente entre '
                       '« la politique monétaire est inefficace dans la zone euro » et '
                       '« elle en est l’instrument principal » : les deux sont vraies, à '
                       'des échelles différentes.',
                  'lim': 'Elle ne résout pas le problème de fond : un État frappé seul '
                         'ne dispose que de son budget, lui-même encadré par des règles '
                         'européennes.'}],
           faits=[{'f': 'En juillet 2008, l’euro atteint un niveau historique proche de '
                        '1,60 dollar, parce que la Fed a abaissé ses taux plus vite et '
                        'plus fort que la BCE.',
                   'p': 'L’appréciation a pénalisé les économies dont la compétitivité '
                        'reposait sur les prix, au moment même où elles en avaient le '
                        'plus besoin.'}],
           termes=['policy mix', 'changes fixes', 'changes flottants',
                   'mundell-fleming', 'zone euro'],
           dos=['n15-policy-mix', 'n20-changes-fixes-flottants']),
        nd('espagne', 'Quand la politique commune amplifie', 'limite',
           'Des taux faibles au regard de la situation espagnole, que la BCE ne relève '
           'pas car l’inflation de la zone reste modérée : la politique unique a nourri '
           'la bulle au lieu de la freiner.',
           grp=4,
           defi='L’asymétrie du policy mix européen ne prive pas seulement un État de '
                'son instrument : elle peut jouer contre lui. Dans les années 2000, '
                'l’inflation espagnole est plus forte que la moyenne de la zone, donc '
                'son taux d’intérêt réel plus faible pour un même taux nominal commun. '
                'Le crédit immobilier accélère, les prix des logements montent, la valeur '
                'des garanties augmente, la capacité d’endettement suit. La BCE ne relève '
                'pas suffisamment ses taux, parce que l’inflation de l’ensemble de la '
                'zone reste modérée : une politique adaptée à la moyenne est inadaptée '
                'aux extrêmes.',
           mec=[('Le taux réel diverge à taux nominal commun',
                 'Pour un taux nominal de 4 %, un pays à 1 % d’inflation supporte un '
                 'taux réel de 3 %, un pays à 4 % un taux réel nul : la politique '
                 'commune est la plus accommodante là où l’économie est la plus en '
                 'tension.'),
                ('L’accélérateur financier',
                 'Taux faibles → crédit immobilier ↑ → prix des logements ↑ → valeur des '
                 'garanties ↑ → capacité d’endettement ↑ → nouveaux crédits : la boucle '
                 's’auto-entretient tant que les prix montent.'),
                ('La divergence des coûts salariaux',
                 'Demande intérieure soutenue → salaires progressant plus vite que la '
                 'productivité → coûts salariaux unitaires ↑ → compétitivité-prix ↓ → '
                 'déficit courant creusé, financé par les excédents du Nord.')],
           faits=[{'f': 'En 2007, l’Espagne présente une dette publique d’environ 36 % '
                        'du PIB — bien en deçà du seuil européen — et un déficit courant '
                        'proche de 10 % du PIB.',
                   'p': 'Le respect des critères budgétaires n’a nullement empêché '
                        'l’accumulation de fragilités financières : c’est l’argument qui '
                        'a justifié l’élargissement de la surveillance en 2011.'}],
           args=[{'a': 'Une politique monétaire unique peut amplifier les divergences '
                       'conjoncturelles au lieu de les réduire.',
                  'lim': 'L’État conservait son budget : une politique budgétaire plus '
                         'restrictive aurait pu contrer la surchauffe, ce que les règles '
                         'européennes n’exigeaient pas puisque les comptes publics '
                         'étaient excédentaires.'}],
           termes=['accélérateur financier', 'bulle immobilière',
                   'taux d’intérêt réel', 'coût salarial unitaire'],
           dos=['n15-policy-mix', 'n21-chocs-asymetriques']),
    ],
    liens=[
        ln('union', 'deux_echelles', 'se dédouble en', 'La configuration « ni change, ni '
           'taux national » ne vaut que vis-à-vis des partenaires : face au reste du '
           'monde, la zone dispose d’un change flottant et d’une politique monétaire '
           'pleinement efficace. Une même économie relève donc de deux configurations.',
           'conditionne'),
        ln('deux_echelles', 'espagne', 'produit cet effet pervers', 'Puisque le taux '
           'directeur est unique et que l’inflation ne l’est pas, le taux réel est le '
           'plus bas là où l’économie est la plus en tension : la politique commune '
           'amplifie la divergence au lieu de la corriger.', 'cause'),
        ln('espagne', 'contrainte', 'aggrave', 'La bulle alimentée par des taux réels '
           'trop faibles creuse le déficit courant, donc la dépendance aux financements '
           'extérieurs : la contrainte extérieure se referme au moment du retournement.',
           'renforce'),
    ],
    lecture_ajout=[
        ('La cinquième configuration : l’union monétaire',
         'Aux quatre configurations du tableau s’ajoute le cas de l’union monétaire, que '
         'le chapitre 9 de 2ᵉ année traite à part : le change n’est pas seulement fixe, '
         'il est irrévocable, et l’instrument monétaire n’est pas contraint mais '
         'supprimé. Le pays touché seul ne dispose plus que de la dévaluation interne.')],
)

# ============================================================ vz-dette-publique
enrichir(
    'vz-dette-publique',
    kicker='Chapitre 1 et 2ᵉ année, chapitres 5, 8 et 9 · un arbre de diagnostic',
    noeuds=[
        nd('regles2024', 'Ce que la réforme de 2024 a changé', 'pilier',
           'Les règles européennes jugent désormais une trajectoire, pas un solde '
           'annuel : baisse minimale du ratio selon le niveau de dette, et surveillance '
           'par la dépense primaire nette.',
           grp=5,
           defi='Le chapitre 9 de 2ᵉ année expose le cadre budgétaire entré en vigueur '
                'en 2024. Les États présentent des plans budgétaires et structurels à '
                'moyen terme définissant leur trajectoire. Une garantie de '
                'soutenabilité fixe une diminution annuelle moyenne minimale du ratio '
                'de dette : aucune en dessous de 60 % du PIB, 0,5 point entre 60 et '
                '90 %, 1 point au-delà. Surtout, l’indicateur de surveillance change : '
                'la dépense primaire nette, qui exclut les charges d’intérêts, la '
                'composante conjoncturelle des dépenses de chômage et certaines dépenses '
                'financées par l’Union, isole ce que les gouvernements contrôlent '
                'effectivement.',
           mec=[('Pourquoi le déficit effectif est un mauvais indicateur',
                 'Il dépend d’éléments que le gouvernement ne maîtrise pas à court '
                 'terme : une récession creuse les dépenses de chômage et réduit les '
                 'recettes, une remontée des taux alourdit la charge de la dette. Juger '
                 'une politique sur ce solde revient à la juger sur la conjoncture.'),
                ('Ce que la réforme cherche à éviter',
                 'Consolidation budgétaire → investissements publics ↓ → croissance '
                 'potentielle ↓ → soutenabilité future fragilisée. Le nouveau cadre '
                 'protège les investissements en allongeant la période d’ajustement '
                 'lorsqu’ils sont engagés.'),
                ('La contradiction qui subsiste',
                 'Consolidation → tensions sociales et politiques → incertitude ↑ → '
                 'anticipations dégradées → investissements privés ↓. Et des '
                 'consolidations nationales simultanées réduisent la demande européenne '
                 'de chacun : la somme des trajectoires nationales ne fait pas une '
                 'politique budgétaire optimale pour la zone.')],
           faits=[{'f': 'En 2019, la plupart des pays de la zone euro respectaient le '
                        'seuil de 3 % de déficit ; en 2025, plusieurs s’en écartent '
                        'largement, la dette française passant d’environ 98 à 116 % du '
                        'PIB entre ces deux dates.',
                   'p': 'C’est ce décrochage qui a rendu la réforme nécessaire : des '
                        'règles que personne ne respecte perdent leur pouvoir '
                        'd’influence sur les anticipations.'}],
           args=[{'a': 'Différencier les trajectoires répond à la principale critique '
                       'adressée aux règles traditionnelles : des seuils uniformes '
                       'appliqués à des situations très inégales produisent des '
                       'exigences économiquement incohérentes.',
                  'lim': 'La réforme améliore la différenciation sans coordonner la '
                         'somme : rien n’empêche des consolidations simultanées qui se '
                         'privent mutuellement de débouchés.'}],
           termes=['dépense primaire nette', 'pacte de stabilité',
                   'trajectoire budgétaire', 'consolidation budgétaire'],
           dos=['n15-soutenabilite-dette', 'n15-dette-publique']),
        nd('cliquet', 'L’effet de cliquet', 'limite',
           'La dette monte à chaque crise et ne redescend pas : depuis 1974, la France '
           'n’a pas connu deux années successives de baisse de son ratio. D’où les '
           'freins à l’endettement, comme le Schuldenbremse allemand.',
           grp=5,
           defi='L’effet de cliquet désigne une variable qui augmente à la suite d’un '
                'événement sans retrouver ensuite durablement son niveau initial. '
                'Appliqué à la dette publique, il décrit une trajectoire en escalier : '
                'crise économique, déficit, hausse du ratio, puis reprise sans '
                'désendettement suffisant, puis nouvelle crise sur un niveau plus élevé. '
                'Le chapitre 9 de 2ᵉ année en fait une singularité française, et fournit '
                'les contre-exemples : l’Allemagne a réduit son ratio de 21 points de '
                'PIB entre 2013 et 2019, la Belgique de 51 points et l’Italie de 26 '
                'points sur leurs périodes de désendettement.',
           mec=[('L’escalier',
                 'Crise → déficit ↑ → dette ↑ → reprise → diminution insuffisante du '
                 'ratio → nouvelle crise sur un niveau plus élevé. Chaque marche est '
                 'irréversible parce que la baisse de la phase haute ne compense pas la '
                 'hausse de la phase basse.'),
                ('Le frein institutionnel comme réponse',
                 'L’Allemagne a inscrit en 2009 un frein à l’endettement dans sa Loi '
                 'fondamentale, le Schuldenbremse ; la Suisse et l’Espagne disposent de '
                 'dispositifs analogues. La France a des règles de programmation, pas de '
                 'frein constitutionnel.')],
           faits=[{'f': 'Le FMI projette pour 2030 une dette publique de 137,7 % du PIB '
                        'en Italie, 128,4 % en France, 125,6 % en Belgique, 93 % en '
                        'Espagne et 74,9 % en Allemagne.',
                   'p': 'Ce sont des projections et non des données observées : elles '
                        'disent la trajectoire attendue à politique inchangée, pas un '
                        'destin.'}],
           args=[{'a': 'La hausse de la dette n’est pas irréversible : plusieurs pays '
                       'européens ont connu de véritables périodes de désendettement.',
                  'lim': 'Une baisse du ratio ne signifie pas une baisse du montant '
                         'nominal : un pays dont la dette augmente peut voir son ratio '
                         'reculer si le PIB progresse plus vite.'}],
           termes=['effet de cliquet', 'frein à l’endettement',
                   'ratio de dette publique', 'désendettement'],
           dos=['n15-dette-publique']),
    ],
    liens=[
        ln('cliquet', 'regles2024', 'justifie la réforme', 'Des règles que la plupart '
           'des États ne respectent plus perdent leur crédibilité, donc leur pouvoir '
           'd’influence sur les anticipations : c’est ce constat qui a conduit à juger '
           'une trajectoire plutôt qu’un solde annuel.', 'cause'),
        ln('regles', 'regles2024', 'aboutit à', 'Le débat sur les règles budgétaires a '
           'débouché en 2024 sur un cadre qui tente de concilier les deux exigences : '
           'différencier les trajectoires selon le niveau de dette, et surveiller un '
           'indicateur que les gouvernements maîtrisent.', 'renforce'),
        ln('austerite', 'cliquet', 'n’empêche pas', 'Les épisodes de consolidation '
           'n’ont pas suffi à inverser durablement la trajectoire française : la dette '
           'monte à chaque crise sans redescendre ensuite au niveau antérieur.',
           'limite'),
    ],
    lecture_ajout=[
        ('Le ratio dépend aussi de son dénominateur',
         'Une politique qui comprime la demande peut faire reculer le PIB plus vite que '
         'la dette, et donc faire monter le ratio qu’elle entendait réduire. La Grèce en '
         'donne la preuve : plus de 180 % du PIB en 2019 au terme de plusieurs années de '
         'consolidation.')],
)

# ============================================================== vz-contagion
enrichir(
    'vz-contagion',
    kicker='2ᵉ année, chapitres 8, 1, 7 et 9 · le trajet complet du choc',
    noeuds=[
        nd('banques_etats', 'Le cercle vicieux banques-États', 'pilier',
           'Dans une union monétaire, la contagion emprunte un canal supplémentaire : '
           'les banques détiennent la dette de leur État, et l’État garantit ses '
           'banques. Chacun fragilise l’autre.',
           grp=4,
           defi='Le chapitre 9 de 2ᵉ année décrit un canal de contagion propre aux '
                'unions monétaires. Les banques d’un pays détiennent une part importante '
                'de la dette souveraine de ce pays : lorsque le risque souverain monte, '
                'le prix de ces obligations baisse et leur solvabilité se dégrade. '
                'Inversement, des difficultés bancaires appellent des interventions '
                'publiques — recapitalisations, garanties — qui alourdissent les '
                'engagements de l’État et relèvent encore le risque souverain. Les deux '
                'fragilités se nourrissent sans qu’aucun choc extérieur nouveau ne soit '
                'nécessaire.',
           mec=[('Du souverain vers les banques',
                 'Risque souverain ↑ → prix des obligations publiques ↓ → pertes '
                 'potentielles pour les banques qui les détiennent → solvabilité '
                 'bancaire fragilisée → offre de crédit ↓.'),
                ('Des banques vers le souverain',
                 'Difficultés bancaires ↑ → risque de nouvelles interventions publiques '
                 '→ engagements financiers de l’État ↑ → risque souverain ↑. La zone '
                 'euro ne disposait pas, en 2008, d’une union bancaire permettant '
                 'd’organiser collectivement la résolution.'),
                ('La fragmentation financière',
                 'Les conditions de financement divergent fortement au sein d’une même '
                 'union monétaire : un même taux directeur n’a plus le même effet '
                 'partout, et la transmission de la politique monétaire est rompue.')],
           faits=[{'f': 'Avant 2008, les investisseurs jugeaient les dettes souveraines '
                        'de la zone euro presque équivalentes et les spreads étaient '
                        'quasi nuls ; à partir de 2010, ils s’écartent fortement.',
                   'p': 'La contagion ne vient pas d’un changement des fondamentaux, '
                        'mais de la réapparition brutale d’une hiérarchie des risques '
                        'que la monnaie unique avait fait oublier.'}],
           args=[{'a': 'L’union bancaire et les achats flexibles de titres ont pour '
                       'objet de couper ce canal : contenir les spreads, c’est préserver '
                       'la transmission de la politique monétaire.',
                  'lim': 'Tout dispositif de soutien crée un aléa moral : anticiper une '
                         'assistance automatique réduit l’incitation à la discipline '
                         'budgétaire, d’où les critères attachés à l’Instrument de '
                         'protection de la transmission annoncé en juillet 2022.'}],
           termes=['cercle vicieux banques-états', 'fragmentation financière',
                   'spread souverain', 'risque souverain'],
           dos=['n13-contagion-financiere', 'n13-alea-moral-sauvetages']),
        nd('anticipations29', 'Quand une phrase arrête la contagion', 'sortie',
           'Le 26 juillet 2012, Mario Draghi annonce qu’il fera « tout ce qu’il faudra ». '
           'Les spreads refluent sans qu’un euro soit dépensé : la contagion était '
           'autoréalisatrice.',
           grp=5,
           defi='Le chapitre 9 de 2ᵉ année tire de la crise des dettes souveraines une '
                'leçon sur la nature des anticipations financières. La défiance des '
                'investisseurs augmente le coût du refinancement, ce qui dégrade '
                'effectivement la situation budgétaire et valide la défiance initiale : '
                'l’anticipation se réalise par ses propres effets. Symétriquement, un '
                'engagement crédible suffit à l’interrompre. L’annonce du 26 juillet '
                '2012 a fait refluer les primes de risque sans mise en œuvre immédiate, '
                'et à la fin de 2019 la Grèce empruntait à taux négatif sur certaines '
                'échéances courtes alors que sa dette dépassait 180 % du PIB.',
           mec=[('La boucle de défiance',
                 'Doutes sur la soutenabilité → ventes d’obligations → prix ↓ → '
                 'rendements ↑ → coût du refinancement ↑ → charge d’intérêt ↑ → dette ↑ '
                 '→ nouveaux doutes.'),
                ('La boucle inverse',
                 'Engagement crédible de la banque centrale → risque perçu de '
                 'fragmentation ↓ → confiance ↑ → primes de risque ↓ → spreads ↓ → '
                 'soutenabilité effectivement améliorée.'),
                ('Pourquoi la crédibilité suffit',
                 'Si les investisseurs croient que la banque centrale interviendra, '
                 'parier contre la dette devient perdant : l’intervention n’a pas besoin '
                 'd’avoir lieu pour produire son effet.')],
           faits=[{'f': 'Le ratio de dette publique grecque passe d’environ 126 % du PIB '
                        'en 2009 à plus de 180 % en 2019, et la Grèce emprunte pourtant '
                        'à taux négatif sur certaines échéances courtes fin 2019.',
                   'p': 'Le niveau de dette ne détermine pas seul le coût du '
                        'financement : la confiance dans l’institution monétaire pèse '
                        'autant que les fondamentaux.'}],
           args=[{'a': 'Le caractère autoréalisateur des anticipations justifie une '
                       'banque centrale prêteuse en dernier ressort des États, au moins '
                       'contre les crises de liquidité.',
                  'lim': 'Rien ne distingue avec certitude une crise de liquidité d’une '
                         'crise de solvabilité : garantir la première revient parfois à '
                         'financer la seconde.'}],
           termes=['prophétie autoréalisatrice', 'whatever it takes',
                   'anticipations', 'prime de risque'],
           dos=['n13-contagion-financiere', 'n15-soutenabilite-dette']),
    ],
    liens=[
        ln('souverain', 'banques_etats', 'referme la boucle', 'Le passage du privé au '
           'souverain ne s’arrête pas là : l’État fragilisé fragilise à son tour les '
           'banques qui détiennent sa dette, et la boucle se referme sans qu’aucun choc '
           'nouveau ne soit nécessaire.', 'cause'),
        ln('banques_etats', 'anticipations29', 'se dénoue par', 'Le cercle vicieux '
           'banques-États n’a pas été rompu par un désendettement mais par un engagement '
           'monétaire : la contagion reposait sur des anticipations, c’est sur elles '
           'qu’il fallait agir.', 'limite'),
    ],
    lecture_ajout=[
        ('Une contagion sans risque de change',
         'Dans une union monétaire, le canal du change disparaît mais la contagion '
         'subsiste : elle passe par les bilans bancaires, les spreads souverains et la '
         'fragmentation des conditions de financement. Supprimer le risque de change ne '
         'supprime pas le risque de défaut.')],
)

# =========================================================== vz-desequilibres
enrichir(
    'vz-desequilibres',
    kicker='2ᵉ année, chapitres 1, 7, 8 et 9 · un arbre de diagnostic',
    noeuds=[
        nd('intra_euro', 'Les déséquilibres à l’intérieur d’une union monétaire', 'pilier',
           'En 2007, l’Allemagne affiche +7,4 % du PIB, l’Espagne près de −10 % et la '
           'Grèce près de −15 %. Entre membres d’une même monnaie, le change ne peut plus '
           'servir de soupape.',
           grp=4,
           defi='Le chapitre 9 de 2ᵉ année montre que les grands déséquilibres courants '
                'ne sont pas seulement mondiaux : ils existent à l’intérieur même d’une '
                'union monétaire, où ils sont plus dangereux puisque le taux de change ne '
                'peut pas les corriger. L’épargne supérieure à l’investissement au Nord '
                'dégage des capacités de financement dirigées vers le Sud, ce qui finance '
                'les déficits courants périphériques. Le flux profite initialement aux '
                'deux groupes, mais sa soutenabilité dépend entièrement de l’usage des '
                'capitaux : investissements productifs ou immobilier.',
           mec=[('Le financement par le Nord',
                 'Épargne > investissement au Nord → capacités de financement → flux de '
                 'capitaux vers le Sud → financement des déficits courants. '
                 'L’intégration financière permet de financer les déséquilibres, elle ne '
                 'garantit pas leur résorption.'),
                ('La dégradation de la compétitivité',
                 'Demande intérieure soutenue → salaires progressant plus vite que la '
                 'productivité → coûts salariaux unitaires ↑ → compétitivité-prix ↓ → '
                 'déficit commercial et courant aggravé, sans dévaluation possible.'),
                ('La résorption par la récession',
                 'Après 2012, les déficits se résorbent par la contraction de la demande '
                 'intérieure, donc des importations, et non par un redressement '
                 'productif : un solde revenu à l’équilibre ne signifie pas une économie '
                 'redressée.')],
           faits=[{'f': 'Les seuils d’alerte européens ne sont pas symétriques : 4 % du '
                        'PIB pour un déficit courant, 6 % pour un excédent.',
                   'p': 'La surveillance fait peser l’ajustement sur les pays '
                        'déficitaires, alors qu’un excédent peut traduire une '
                        'insuffisance de la demande intérieure ou de l’investissement '
                        'domestique.'},
                  {'f': 'Le seuil d’alerte de position extérieure nette est fixé à '
                        '−35 % du PIB, celui d’endettement privé consolidé à 133 % du '
                        'PIB.',
                   'p': 'La procédure concernant les déséquilibres macroéconomiques, '
                        'créée en 2011, surveille désormais des stocks et pas seulement '
                        'des flux budgétaires.'}],
           args=[{'a': 'Un déficit courant peut accompagner un rattrapage légitime : il '
                       'ne devient problématique que si les capitaux financent des '
                       'actifs peu productifs ou si les financements s’interrompent.',
                  'lim': 'Dans une union monétaire, l’interruption est plus brutale : '
                         'privé de politique monétaire comme de change, l’État touché ne '
                         'peut plus attirer les capitaux par ses propres instruments.'}],
           termes=['déséquilibres courants', 'position extérieure nette',
                   'sudden stop', 'coût salarial unitaire'],
           dos=['n20-desequilibres-mondiaux', 'n20-position-exterieure-nette']),
    ],
    liens=[
        ln('financement', 'intra_euro', 'se rejoue entre membres', 'La question du '
           'financement ne se pose pas seulement entre pays à monnaies distinctes : les '
           'excédents du Nord de la zone euro ont financé les déficits du Sud, avec les '
           'mêmes mécanismes et une soupape en moins.', 'cause'),
        ln('intra_euro', 'suddenstop', 'rend le retournement plus brutal',
           'Dans une union monétaire, un sudden stop ne peut être amorti ni par la '
           'dépréciation ni par une politique monétaire propre : l’ajustement se reporte '
           'entièrement sur la demande intérieure et l’emploi.', 'renforce'),
        ln('intra_euro', 'excedent', 'pose la question de l’asymétrie', 'Les seuils '
           'd’alerte européens — 4 % pour un déficit, 6 % pour un excédent — font peser '
           'l’ajustement sur les pays déficitaires, alors qu’un excédent durable peut '
           'traduire une insuffisance de la demande intérieure.', 'renforce'),
    ],
    lecture_ajout=[
        ('Le même déséquilibre est plus dangereux sans change',
         'Les critères de diagnostic de l’arbre valent aussi entre membres d’une union '
         'monétaire, mais la sanction y est plus dure : l’économie touchée ne dispose '
         'plus que de la dévaluation interne, dont la Grèce a montré le coût.')],
)

# ====================================================== vz-monnaie-internationale
enrichir(
    'vz-monnaie-internationale',
    kicker='2ᵉ année, chapitres 7, 8 et 9 · une boucle qui se referme',
    noeuds=[
        nd('euro_actifs', 'L’euro et les actifs sûrs qui lui manquent', 'limite',
           'Deuxième monnaie internationale, l’euro ne procure pourtant presque aucun '
           'privilège financier : l’Europe épargne beaucoup et n’offre pas assez d’actifs '
           'sûrs pour y placer cette épargne.',
           grp=1,
           defi='Le chapitre 9 de 2ᵉ année éclaire un paradoxe. L’euro est la deuxième '
                'grande monnaie internationale derrière le dollar, et sa crédibilité '
                'repose sur le poids économique de la zone. Mais l’Union n’en tire pas le '
                'privilège financier qui s’attache à l’émission d’une monnaie '
                'internationale, faute d’un marché d’actifs sûrs suffisamment profond et '
                'unifié. L’épargne des ménages européens atteint environ 1 600 milliards '
                'd’euros en 2025, contre 963 milliards aux États-Unis, mais elle se place '
                'en partie sur des actifs étrangers : le problème n’est pas la quantité '
                'des ressources, c’est leur allocation.',
           mec=[('Pourquoi le privilège reste inexploité',
                 'Épargne abondante → marchés de capitaux fragmentés et offre d’actifs '
                 'sûrs limitée → placements orientés vers les actifs étrangers, '
                 'notamment américains → le privilège financier de l’émetteur reste '
                 'largement théorique.'),
                ('Ce que changeraient des obligations communes',
                 'Émission d’obligations européennes → marché d’actifs sûrs en euros → '
                 'attractivité des placements en euros ↑ → demande internationale de la '
                 'monnaie ↑ → coût de financement de l’Union ↓.'),
                ('L’épargne de long terme',
                 'Les actifs des fonds de pension représentent environ 22 % du PIB dans '
                 'l’Union contre environ 155 % aux États-Unis : l’épargne européenne est '
                 'abondante mais courte, donc mal adaptée au financement du risque.')],
           faits=[{'f': 'En 2024, l’Europe compte 145 licornes contre plus de 800 aux '
                        'États-Unis.',
                   'p': 'Les financements européens accompagnent la création '
                        'd’entreprises innovantes puis deviennent insuffisants au stade '
                        'du changement d’échelle : c’est la conséquence visible du '
                        'défaut d’allocation.'}],
           args=[{'a': 'Enrico Letta soutient dans Much More Than a Market (avril 2024) '
                       'qu’une véritable union des marchés des capitaux permettrait à '
                       'l’euro de jouer pleinement son rôle international.',
                  'lim': 'Émettre des obligations communes suppose un degré de '
                         'solidarité budgétaire que les États n’ont accepté jusqu’ici '
                         'qu’à titre exceptionnel, avec NextGenerationEU.'}],
           aut=[{'n': 'Enrico Letta',
                 'i': 'Le marché unique est resté inachevé là où il compte le plus, le '
                      'financement : une union des marchés des capitaux conditionne '
                      'l’allocation de l’épargne européenne.'}],
           termes=['actifs sûrs', 'union des marchés des capitaux',
                   'monnaie internationale', 'capital-risque'],
           dos=['n21-monnaie-internationale', 'n12-allocation-epargne']),
    ],
    liens=[
        ln('actifs', 'euro_actifs', 'n’a pas son pendant européen', 'La demande '
           'mondiale d’actifs sûrs se porte sur les titres du Trésor américain faute '
           'd’une offre européenne comparable : l’euro reste une monnaie de transaction '
           'plus qu’une monnaie de réserve, et le privilège va à celui qui émet les '
           'actifs, non à celui qui émet la monnaie.', 'limite'),
        ln('euro_actifs', 'privilege', 'explique un privilège inexploité', 'L’Union '
           'remplit les conditions matérielles d’une monnaie internationale — taille, '
           'convertibilité, crédibilité — sans en recueillir les bénéfices : le '
           'privilège tient autant aux institutions financières qu’au statut '
           'monétaire.', 'limite'),
    ],
    lecture_ajout=[
        ('Le privilège ne vient pas de la monnaie seule',
         'L’euro remplit les conditions matérielles d’une monnaie internationale — '
         'taille, convertibilité, crédibilité — sans en recueillir les bénéfices, faute '
         'd’un marché d’actifs sûrs unifié. Le privilège exorbitant tient donc autant '
         'aux institutions financières qu’au statut monétaire.')],
)
