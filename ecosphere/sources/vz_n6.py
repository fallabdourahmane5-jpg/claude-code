# -*- coding: utf-8 -*-
"""Quand la dette publique devient-elle un problème ?

Sources : 1re année, chapitre 1 (financement des administrations publiques,
charge de la dette, contraintes européennes, solutions à l'endettement),
2ᵉ année, chapitre 8 (soutenabilité, créanciers et devise, notation, défaut et
restructuration, effet boule de neige, Mian), chapitre 5 (multiplicateur,
effet d'éviction, règles budgétaires, crises européennes), chapitre 1
(déficits jumeaux), chapitre 7 (ajustement structurel et conditionnalité).
"""

from vz_base import nd, ln, v

N = [
    nd('question', 'Quand la dette publique devient-elle un problème ?', 'coeur',
       'Un même ratio d’endettement ne pèse pas du tout de la même façon selon ce qu’il '
       'finance, qui le détient, dans quelle monnaie, et à quel taux comparé à la croissance.',
       grp=1,
       defi='La dette publique est le stock de tous les emprunts accumulés par les '
            'administrations publiques — État, collectivités locales, sécurité sociale. Elle ne '
            'se confond ni avec le déficit, qui est un flux annuel, ni avec la dette privée des '
            'ménages et des entreprises. Le cours distingue d’emblée un endettement sous '
            'contrainte, lorsque l’État emprunte pour financer des dépenses nécessaires, et un '
            'endettement problématique, lorsque la dette devient trop élevée et difficile à '
            'rembourser. Toute la question est de savoir où passe la frontière.',
       mec=[('Quatre questions, pas un seuil',
             'L’usage des fonds, l’identité des créanciers, la devise d’emprunt et l’écart entre '
             'le taux d’intérêt et la croissance : ce sont ces quatre variables qui décident, et '
             'non le niveau du ratio pris isolément.'),
            ('Ce que le ratio mesure vraiment',
             'Le ratio d’endettement rapporte un stock de dette à un flux annuel de production : '
             'il peut baisser sans qu’aucun euro ne soit remboursé, pourvu que le PIB progresse '
             'plus vite que l’encours.'),
            ('Pourquoi la comparaison entre pays trompe',
             'Un même ratio pèse différemment selon la base fiscale mobilisable, la prime de '
             'risque exigée et la devise de la dette : trois États à 100 % du PIB ne sont pas '
             'dans la même situation.')],
       faits=[{'f': 'France : environ 3 400 milliards d’euros de dette publique, soit environ '
                    '114 % du PIB.',
               'p': 'Le stock est considérable, mais c’est sa trajectoire et son coût annuel, '
                    'non son niveau, qui déterminent la contrainte réelle sur le budget.'},
              {'f': 'La dette publique mondiale pourrait remonter vers 100 % du PIB mondial à la '
                    'fin de la décennie selon une projection d’avril 2025.',
               'p': 'La question n’est donc pas propre à un pays : elle structure la politique '
                    'économique de la plupart des États après 2020.'}],
       termes=['dette publique', 'deficit public', 'soutenabilite',
               'administrations publiques'],
       dos=['n15-dette-publique', 'n15-soutenabilite-dette']),

    nd('pourquoi', 'Pourquoi un État s’endette', 'pilier',
       'Deux justifications tiennent : amortir un choc exceptionnel, et étaler le coût d’une '
       'dépense dont les bénéfices s’étendent aux générations futures.',
       grp=2,
       defi='Le cours identifie deux situations qui justifient particulièrement l’emprunt public. '
            'Le choc exceptionnel d’abord : récession, crise sanitaire, catastrophe ou conflit '
            'font baisser les recettes et monter les dépenses — c’est l’effet de ciseau —, et le '
            'déficit qui en résulte est temporaire. La dépense dont les bénéfices s’étendent dans '
            'le temps ensuite : investissements climatiques, éducation, certaines dépenses de '
            'défense profitent aux générations futures, ce qui justifie d’en répartir le coût par '
            'l’emprunt.',
       mec=[('L’effet de ciseau',
             'Récession, puis recettes fiscales en baisse et dépenses sociales en hausse : le '
             'déficit se creuse même sans décision nouvelle, par le jeu des stabilisateurs '
             'automatiques.'),
            ('Le « quoi qu’il en coûte »',
             'Pendant la crise sanitaire, l’État prend en charge des coûts fixes d’entreprises '
             'privées de chiffre d’affaires, finance le chômage partiel et garantit des prêts : '
             'la dette publique absorbe un choc qui aurait détruit des capacités productives.'),
            ('Le point de vigilance',
             'Un déficit permanent destiné à financer des dépenses courantes sans recettes '
             'durables pose une question de soutenabilité — même si certaines dépenses classées '
             'en fonctionnement, comme l’éducation, produisent des effets durables.')],
       faits=[{'f': 'Prêts garantis par l’État pendant la crise sanitaire : de l’ordre de 140 à '
                    '170 milliards d’euros.',
               'p': 'L’État endosse le risque de défaut des entreprises : la dette publique sert '
                    'alors d’assurance collective contre un choc exogène.'}],
       termes=['stabilisateurs automatiques', 'effet de ciseau', 'depense publique',
               'relance'],
       dos=['n15-stabilisateurs-automatiques', 'n15-politique-budgetaire']),

    nd('stock_flux', 'Déficit, dette et charge : trois grandeurs distinctes', 'pilier',
       'Le déficit est un flux annuel, la dette un stock accumulé, la charge de la dette le coût '
       'des intérêts — et c’est elle qui pèse sur le budget courant.',
       grp=2,
       defi='Le déficit public est le solde négatif entre recettes et dépenses des '
            'administrations sur une année ; la dette publique est le stock cumulé des emprunts. '
            'Le service de la dette regroupe les intérêts versés et le principal à rembourser sur '
            'la période ; la charge de la dette désigne les intérêts, qui pèsent chaque année sur '
            'le budget. Lorsqu’un État emprunte pour rembourser une dette arrivée à échéance, il '
            'roule sa dette : il repousse l’échéance sans réduire le stock.',
       mec=[('Le roulement de la dette',
             'Emprunter pour rembourser revient à remplacer un créancier par un autre : '
             'l’opération est indolore tant que le marché accepte de refinancer, et brutale le '
             'jour où il refuse ou exige beaucoup plus.'),
            ('Pourquoi la charge augmente sans que la dette bouge',
             'Le stock se refinance progressivement aux taux du moment : une hausse des taux ne '
             'renchérit pas immédiatement toute la dette, mais elle se diffuse à chaque '
             'échéance.'),
            ('Ce que la charge évince',
             'Chaque euro d’intérêt est un euro qui ne finance ni l’éducation, ni la santé, ni '
             'l’investissement : la contrainte ne vient pas du stock mais de ce que son coût '
             'déplace dans le budget.')],
       faits=[{'f': 'Charge de la dette française : 39 Md€ en 2019, 36,4 Md€ en 2021, 58 Md€ en '
                    '2024, 62 à 67 Md€ en 2025.',
               'p': 'Le stock n’a pas doublé entre 2021 et 2025 : c’est la remontée des taux qui '
                    'renchérit le refinancement, poste par poste.'},
              {'f': 'La charge d’intérêts représente environ 2 % du PIB en 2024.',
               'p': 'Réduire la dette permettrait de libérer cette somme, mais l’ajustement '
                    'nécessaire pèserait lui-même sur l’activité et sur les recettes.'}],
       termes=['charge de la dette', 'service de la dette', 'roulement de la dette',
               'deficit public'],
       dos=['n15-deficit-public', 'n15-dette-publique']),

    nd('usage', 'Première question : ce que la dette finance', 'pilier',
       'Un investissement viable fait croître le PIB plus vite que l’encours ; une consommation '
       'financée à crédit laisse des remboursements sans revenus supplémentaires.',
       grp=3,
       defi='La soutenabilité dépend de l’usage des fonds. L’investissement productif — '
            'équipements, infrastructures, innovation, formation — élève la production et les '
            'revenus futurs, donc facilite le remboursement si le projet est viable. Le '
            'surinvestissement produit des surcapacités dont les recettes sont inférieures aux '
            'prévisions. La consommation durablement financée à crédit soutient la demande '
            'aujourd’hui et la comprime demain, lorsque les remboursements arrivent sans que les '
            'revenus aient augmenté.',
       mec=[('Le critère du ratio',
             'Si l’investissement financé par emprunt fait progresser le PIB plus vite que '
             'l’encours de dette, le ratio d’endettement baisse : la dette se rembourse par la '
             'croissance qu’elle a permise.'),
            ('La demande endettée',
             'Épargne abondante, puis offre de crédit en hausse, puis consommation soutenue à '
             'court terme, puis remboursements, puis consommation des débiteurs en baisse : la '
             'demande globale finit freinée si les créanciers consomment peu de ce qu’ils '
             'reçoivent.'),
            ('Le cas des dépenses d’avenir',
             'Investissements climatiques, éducation, certaines dépenses de défense : leurs '
             'bénéfices s’étalent sur des décennies, ce qui justifie d’en répartir le coût entre '
             'générations plutôt que de le faire porter par la seule année en cours.')],
       aut=[{'n': 'Atif Mian',
             'i': 'La capacité d’emprunt des ménages et des gouvernements a pour contrepartie '
                  'l’abondance de l’épargne des plus riches et de certains pays excédentaires ; '
                  'une large part a financé la consommation à crédit, avec peu d’effets sur les '
                  'revenus futurs des débiteurs.'}],
       faits=[{'f': 'Atif Mian rapproche la hausse de la dette totale de la faible progression de '
                    'l’investissement.',
               'p': 'Le problème n’est pas le volume de dette en soi, mais le fait qu’elle '
                    'finance de moins en moins ce qui pourrait la rembourser.'}],
       termes=['investissement public', 'soutenabilite de la dette', 'croissance',
               'consommation a credit'],
       dos=['n15-soutenabilite-dette', 'n1-investissement']),

    nd('creanciers', 'Deuxième question : qui détient, et en quelle monnaie', 'pilier',
       'Résidents ou non-résidents, créanciers publics ou privés, dette en monnaie nationale ou '
       'en devises : trois distinctions, trois expositions différentes.',
       grp=3,
       defi='La résidence du créancier et la devise de la dette sont deux questions distinctes '
            'qu’il ne faut jamais confondre. Un financement par des résidents est généralement '
            'plus stable et mieux informé des conditions nationales, mais limité par l’épargne '
            'domestique. Les non-résidents privés donnent accès à des montants plus élevés, avec '
            'une stabilité qui dépend de leur horizon. Les créanciers publics étrangers et '
            'internationaux peuvent assortir leurs prêts de conditions. Et un État peut emprunter '
            'à l’étranger dans sa propre monnaie : la dette grecque détenue hors du pays était '
            'libellée en euros.',
       mec=[('Pourquoi la devise change tout',
             'Lorsqu’un État emprunte en devise étrangère, une baisse de sa monnaie augmente '
             'mécaniquement le coût du remboursement exprimé en monnaie nationale : le fardeau '
             'croît sans qu’aucune dépense nouvelle n’ait été engagée.'),
            ('La notation et la prime de risque',
             'Risque de défaut perçu en hausse, puis prime de risque exigée en hausse, puis coût '
             'du nouvel emprunt en hausse, puis refinancement plus difficile : l’évaluation des '
             'créanciers agit sur la réalité qu’elle évalue.'),
            ('La dépendance aux marchés',
             'Une part importante de la dette française est détenue par des non-résidents : ils '
             'peuvent vendre leurs titres, ce qui rend le pays dépendant des conditions de '
             'marché et de la confiance.')],
       faits=[{'f': 'Échelle de notation : AAA au sommet, BBB− dernier échelon de la catégorie '
                    'investment grade, BB+ et au-dessous en catégorie spéculative, D en défaut.',
               'p': 'Le franchissement d’un seuil peut exclure un émetteur du portefeuille '
                    'd’investisseurs contraints par leur mandat, ce qui réduit brutalement la '
                    'demande pour ses titres.'},
              {'f': 'L’instabilité politique a contribué à dégrader la note de la France, les '
                    'investisseurs demandant davantage de rendement.',
               'p': 'La prime de risque ne mesure pas seulement des ratios : elle intègre la '
                    'capacité politique à décider d’un budget.'}],
       termes=['dette exterieure', 'creanciers', 'notation financiere',
               'prime de risque'],
       dos=['n15-dette-publique', 'n20-position-exterieure-nette']),

    nd('taux', 'Troisième question : le taux contre la croissance', 'pilier',
       'À solde primaire nul, si le taux d’intérêt effectif dépasse durablement la croissance, '
       'le ratio d’endettement monte tout seul : c’est l’effet boule de neige.',
       grp=3,
       defi='Le ratio d’endettement rapporte l’encours de dette au PIB. Sa dynamique dépend de '
            'trois éléments : le solde primaire, le taux d’intérêt effectif payé sur la dette et '
            'le taux de croissance. À solde primaire nul, si le taux dépasse durablement la '
            'croissance, le ratio augmente mécaniquement, même sans nouvelle dépense. Il faut '
            'comparer les grandeurs homogènes entre elles : taux nominal et croissance nominale, '
            'ou taux réel et croissance réelle.',
       mec=[('La mécanique de la boule de neige',
             'Taux supérieur à la croissance, puis intérêts qui progressent plus vite que la '
             'capacité de remboursement, puis ratio dette sur PIB en hausse, puis défiance et '
             'prime de risque accrue, puis taux encore plus élevé : la dynamique s’auto-entretient.'),
            ('Pourquoi l’inflation allège la dette',
             'L’inflation réduit la valeur réelle d’une dette libellée en monnaie nationale et à '
             'taux fixe : la croissance nominale dépasse alors le taux, et le ratio baisse — mais '
             'les nouveaux emprunts intègrent rapidement l’inflation anticipée.'),
            ('Ce que le solde primaire change',
             'Un excédent primaire ralentit ou inverse la dynamique ; mais l’obtenir suppose un '
             'ajustement budgétaire qui, en récession, peut réduire la croissance et donc '
             'aggraver le ratio qu’il devait corriger.')],
       faits=[{'f': 'La charge de la dette française augmente fortement avec la remontée des taux '
                    'd’intérêt.',
               'p': 'Le passage d’un régime de taux bas à des taux plus élevés change la nature '
                    'du problème : la même dette devient beaucoup plus coûteuse à porter.'}],
       termes=['effet boule de neige', 'taux d interet', 'croissance',
               'solde primaire'],
       dos=['n15-soutenabilite-dette', 'n15-politique-budgetaire']),

    nd('spirale', 'L’engrenage de la défiance', 'limite',
       'Doute, prime de risque, refinancement plus coûteux, doute renforcé : la soutenabilité '
       'dépend d’une confiance qui peut se retourner sans qu’aucun seuil n’ait été franchi.',
       grp=4,
       defi='La dette d’un État n’est soutenable que tant que des créanciers acceptent de la '
            'refinancer. Si les investisseurs doutent, ils exigent une prime de risque plus '
            'élevée, ce qui renchérit le refinancement, dégrade la trajectoire et justifie '
            'rétrospectivement leur doute. Cet engrenage explique que des pays à ratio '
            'comparable connaissent des sorts opposés, et que la dégradation soit souvent '
            'brutale plutôt que graduelle.',
       mec=[('La boucle de défiance',
             'Doute sur la soutenabilité, puis baisse de la demande de titres, puis hausse des '
             'taux exigés, puis renchérissement du refinancement, puis dégradation de la '
             'trajectoire : la prophétie se vérifie elle-même.'),
            ('L’impasse politique',
             'Compenser une charge d’intérêts croissante suppose d’augmenter les impôts ou de '
             'réduire les dépenses ; si ces décisions sont rejetées, le doute porte moins sur les '
             'ratios que sur la capacité à décider.'),
            ('Du privé au public',
             'Prêts risqués, puis défauts des ménages, puis pertes bancaires, puis crise '
             'financière et récession, puis interventions publiques et recettes fiscales en '
             'baisse : la dette privée de 2008 devient la dette publique des années suivantes.')],
       faits=[{'f': 'Environ 250 épisodes de défaut souverain au XXᵉ siècle, avec une perte '
                    'moyenne de l’ordre de 40 % pour les créanciers.',
               'p': 'Le défaut n’est pas une anomalie historique : c’est une issue régulière, '
                    'dont le coût se répartit entre créanciers et débiteurs.'},
              {'f': 'Sri Lanka, avril 2022 : suspension des paiements sur une partie de la dette '
                    'extérieure, les intérêts absorbant plus de 70 % des recettes publiques.',
               'p': 'La soutenabilité dépend des recettes que l’État peut réellement mobiliser, '
                    'et non du seul ratio rapporté au PIB.'}],
       termes=['defaut souverain', 'prime de risque', 'refinancement',
               'restructuration'],
       dos=['n15-soutenabilite-dette', 'n20-crise-change']),

    nd('austerite', 'Le coût de l’ajustement', 'limite',
       'Réduire le déficit en pleine récession comprime la demande et les recettes : la '
       'correction peut aggraver le ratio qu’elle devait réduire.',
       grp=4,
       defi='L’ajustement budgétaire a un coût macroéconomique. En pleine récession, une hausse '
            'rapide des impôts ou une baisse des dépenses comprime la demande, donc l’activité, '
            'donc les recettes fiscales : le dénominateur du ratio recule en même temps que le '
            'numérateur. Le rythme de l’ajustement, la protection des ménages vulnérables et le '
            'traitement de la dette existante décident donc des effets réels d’un programme de '
            'redressement.',
       mec=[('L’ajustement procyclique',
             'Récession, puis effort budgétaire, puis demande comprimée, puis activité et '
             'recettes en baisse, puis ratio d’endettement toujours élevé : l’effort se perd dans '
             'la contraction qu’il provoque.'),
            ('La conditionnalité des programmes',
             'Crise de la dette, puis négociation avec les créanciers et soutien financier '
             'éventuel du FMI, puis programme d’ajustement : élargissement de la base fiscale, '
             'supervision bancaire, réformes sectorielles et filet de protection sociale.'),
            ('La contrainte renforcée en union monétaire',
             'Sans dévaluation ni politique monétaire propre, l’ajustement d’un État membre '
             'passe entièrement par la demande intérieure : le coût social en est d’autant plus '
             'élevé.')],
       opp=[{'t': 'Il faut d’abord rétablir les équilibres budgétaires : la confiance restaurée '
                  'ramènera ensuite la croissance.',
             'qui': 'Lecture par l’ajustement',
             'rep': 'Krugman critique les ajustements trop centrés sur l’austérité lorsque '
                    'l’urgence vient des banques et du manque de liquidités ; le cours souligne '
                    'que le rythme de l’ajustement et le traitement de la dette changent '
                    'entièrement ses effets.'}],
       faits=[{'f': 'Après 2008, la Grèce cumule crise budgétaire, crise de financement et '
                    'récession profonde.',
               'p': 'Les politiques d’ajustement visaient la soutenabilité financière mais '
                    'réduisaient la demande intérieure : le cours invite à ne pas expliquer '
                    'l’épisode par le seul modèle IS-LM-BP.'}],
       termes=['austerite', 'ajustement structurel', 'politique de rigueur',
               'conditionnalite'],
       dos=['n15-politique-rigueur', 'n3-ajustement']),

    nd('issues', 'Les issues, et ce qu’elles coûtent', 'pilier',
       'Croissance, inflation, rachats par la banque centrale, impôt exceptionnel, '
       'restructuration : cinq voies, aucune gratuite.',
       grp=5,
       defi='Le cours recense les solutions à l’endettement public et, pour chacune, leur revers. '
            'La croissance est la voie la plus favorable : elle augmente les recettes sans effort '
            'supplémentaire. L’inflation réduit la valeur réelle de la dette, mais déstabilise '
            'l’économie si elle devient forte. Les rachats de titres par la banque centrale '
            'abaissent les taux et soutiennent la liquidité, au risque de créer d’autres '
            'déséquilibres. L’impôt exceptionnel pèse sur les patrimoines. L’annulation, enfin, '
            'soulage le budget mais fait perdre la confiance des créanciers et expose à '
            'l’isolement financier.',
       mec=[('La restructuration et ses formes',
             'Décote, qui réduit le montant dû ; rééchelonnement, qui repousse ou allonge les '
             'échéances ; réduction des intérêts, parfois combinée aux deux : chaque forme '
             'répartit différemment la perte entre créanciers et débiteur.'),
            ('Le coût durable d’un défaut',
             'Sur 131 défauts souverains depuis 1900, la croissance est inférieure de 3,6 points '
             'la première année et de 2,4 points la deuxième ; dix ans après, la production par '
             'habitant reste inférieure d’environ 17 % à la trajectoire sans défaut.'),
            ('Pourquoi la croissance ne suffit pas toujours',
             'Elle dépend elle-même de l’investissement, donc en partie de la dépense publique '
             'que l’ajustement vient réduire : la voie la plus favorable est aussi celle que la '
             'contrainte budgétaire rend la plus difficile.')],
       faits=[{'f': 'Grèce, 2012 : l’une des plus importantes restructurations de titres détenus '
                    'par des créanciers privés.',
               'p': 'La restructuration n’est pas un échec exceptionnel : c’est un instrument, '
                    'coûteux, qui répartit une perte déjà constatée.'},
              {'f': 'Ghana, fin 2022 : suspension des paiements, puis programme du FMI approuvé '
                    'en mai 2023, le 17ᵉ depuis l’indépendance.',
               'p': 'La récurrence des programmes montre qu’un rééchelonnement sans changement '
                    'de la structure du financement ne fait souvent que reporter le problème.'}],
       termes=['restructuration', 'quantitative easing', 'inflation',
               'annulation de dette'],
       dos=['n15-politique-monetaire', 'n14-inflation']),

    nd('regles', 'Les règles budgétaires en débat', 'debat',
       'Déficit sous 3 % du PIB, dette sous 60 % : des références qui disciplinent, mais que '
       'le cours refuse de présenter comme des interdictions absolues.',
       grp=5,
       defi='Les traités européens, à travers le Pacte de stabilité et de croissance, retiennent '
            'des références de 3 % du PIB pour le déficit public et de 60 % pour la dette, issues '
            'des critères de convergence de Maastricht. Ces règles visent à favoriser la '
            'discipline budgétaire et à limiter les déséquilibres susceptibles d’affecter la '
            'stabilité de l’union monétaire. Le cours précise cependant que ces seuils ne doivent '
            'pas être présentés comme des interdictions absolues et inconditionnelles, et que le '
            'Pacte a connu plusieurs réformes.',
       mec=[('L’argument de la règle',
             'Dans une union monétaire, le surendettement d’un membre peut affecter tous les '
             'autres : la règle protège le bien commun qu’est la stabilité de la monnaie '
             'partagée.'),
            ('L’argument de la flexibilité',
             'Une règle uniforme appliquée en récession oblige à un ajustement procyclique ; elle '
             'peut aussi décourager l’investissement public, dont les effets sont précisément de '
             'long terme.'),
            ('Le lien avec les déficits jumeaux',
             'Un déficit public creuse la demande intérieure et, par les importations, le déficit '
             'courant : la règle budgétaire a donc aussi une dimension extérieure.')],
       aut=[{'n': 'Pierre Rosanvallon',
             'i': 'La crise de l’État-providence combine un problème de financement, une crise '
                  'd’efficacité et une crise de légitimité : la contestation de la dépense '
                  'publique précède et accompagne celle de la dette.'}],
       faits=[{'f': 'Références européennes : déficit public inférieur ou égal à 3 % du PIB, '
                    'dette publique inférieure ou égale à 60 % du PIB.',
               'p': 'Ces valeurs encadrent les politiques nationales dans une zone qui partage la '
                    'même monnaie mais pas le même budget.'}],
       termes=['pacte de stabilite', 'criteres de maastricht', 'regles budgetaires',
               'discipline budgetaire'],
       dos=['n15-regles-discretion', 'n21-uem']),

    nd('verdict', 'Ce qui décide réellement', 'sortie',
       'Pas un seuil, mais une trajectoire : ce que la dette finance, qui la détient, dans '
       'quelle monnaie, et si la croissance dépasse le taux.',
       grp=5,
       defi='La dette publique devient un problème lorsque quatre conditions se dégradent '
            'ensemble : elle finance des dépenses qui n’augmentent pas les revenus futurs, elle '
            'est détenue par des créanciers volatils, elle est libellée dans une monnaie que '
            'l’État ne contrôle pas, et le taux d’intérêt dépasse durablement la croissance. '
            'Inversement, une dette élevée mais investie, détenue en monnaie nationale et portée '
            'par une croissance supérieure au taux peut se résorber sans ajustement brutal. Le '
            'ratio ne se lit donc jamais seul.',
       mec=[('Un diagnostic, pas un seuil',
             'Comparer deux États au même ratio suppose d’examiner leur base fiscale, la '
             'structure de leurs créanciers, la devise de leur dette et l’écart entre leur taux '
             'et leur croissance : ce sont ces quatre éléments qui séparent la contrainte du '
             'danger.'),
            ('La dimension temporelle',
             'La dette déplace une charge dans le temps : elle est justifiée quand ce qu’elle '
             'finance profite aux générations qui la rembourseront, et contestable quand elle '
             'reporte une dépense courante sur elles.'),
            ('La dimension politique',
             'La soutenabilité suppose la capacité de décider : lever l’impôt, réorienter la '
             'dépense ou négocier avec les créanciers sont des actes politiques, et c’est souvent '
             'là que la contrainte devient crise.')],
       args=[{'a': 'Juger une dette sur sa trajectoire plutôt que sur son niveau permet '
                   'd’expliquer pourquoi le Japon supporte un ratio très élevé tandis que des '
                   'économies bien moins endettées font défaut : la composition et le coût du '
                   'financement priment sur le montant.',
              'lim': 'Cette approche ne fournit aucun seuil opérationnel : elle décrit les '
                     'conditions de la soutenabilité sans dire à partir de quand une trajectoire '
                     'devient irréversible.'}],
       faits=[{'f': 'En avril 2022, le FMI estime qu’environ 60 % des 73 pays à faible revenu de '
                    'son échantillon sont surendettés ou à risque élevé, contre moins de 30 % en '
                    '2015.',
               'p': 'La dégradation tient moins à une dérive des dépenses qu’au cumul du choc '
                    'sanitaire, du resserrement monétaire américain et de la hausse du coût du '
                    'financement.'}],
       termes=['soutenabilite de la dette', 'trajectoire', 'credibilite',
               'finances publiques'],
       dos=['n15-soutenabilite-dette', 'n15-dette-publique']),
]

L = [
    ln('question', 'pourquoi', 'commence par', 'Avant de juger un niveau d’endettement, il faut '
       'savoir pourquoi l’État a emprunté : amortir un choc et financer une dépense d’avenir '
       'sont deux justifications que le cours retient explicitement.', 'mesure'),
    ln('question', 'stock_flux', 'suppose de distinguer', 'Confondre le déficit annuel, le stock '
       'de dette et la charge d’intérêts rend tout diagnostic impossible : ce sont trois '
       'grandeurs de nature différente, qui n’évoluent pas ensemble.', 'mesure'),
    ln('pourquoi', 'usage', 'pose la question de l’usage', 'Si l’emprunt se justifie par ce qu’il '
       'finance, alors le critère décisif n’est pas le montant mais la nature de la dépense : '
       'investissement productif, surcapacité ou consommation à crédit.'),
    ln('stock_flux', 'taux', 'rend sensible au taux', 'Puisque le stock se refinance '
       'continuellement, le niveau des taux pilote la charge : la même dette coûte deux fois plus '
       'cher si le refinancement se fait à des conditions plus dures.'),
    ln('stock_flux', 'creanciers', 'dépend de qui refinance', 'Rouler la dette suppose que '
       'quelqu’un accepte de la reprendre : l’identité des créanciers et la devise d’emprunt '
       'décident de la solidité de ce renouvellement permanent.', 'conditionne'),
    ln('usage', 'taux', 'agit sur le dénominateur', 'Un investissement viable fait progresser le '
       'PIB plus vite que l’encours : il déplace l’écart entre le taux et la croissance, qui est '
       'le cœur de la dynamique de la dette.'),
    ln('taux', 'spirale', 'enclenche', 'Quand le taux dépasse durablement la croissance, le ratio '
       'monte sans décision nouvelle : la trajectoire alimente le doute, et le doute renchérit '
       'encore le taux.'),
    ln('creanciers', 'spirale', 'décide de la brutalité', 'Des créanciers résidents et une dette '
       'en monnaie nationale amortissent le choc ; des créanciers volatils et une dette en '
       'devises le transforment en crise de refinancement.', 'conditionne'),
    ln('spirale', 'austerite', 'impose un ajustement', 'Dès que le refinancement devient coûteux, '
       'la pression à réduire le déficit s’impose, souvent au pire moment : en récession, quand '
       'l’ajustement coûte le plus cher en activité.'),
    ln('austerite', 'taux', 'peut aggraver le ratio', 'Comprimer la demande fait reculer '
       'l’activité et les recettes : le dénominateur du ratio baisse en même temps que le '
       'numérateur, et l’effort peut ne pas améliorer la trajectoire.', 'limite'),
    ln('issues', 'spirale', 'tente d’interrompre', 'Croissance, inflation, rachats de titres, '
       'impôt exceptionnel ou restructuration visent tous à casser la boucle de défiance, en '
       'déplaçant la charge vers un autre acteur ou vers le futur.', 'limite'),
    ln('issues', 'usage', 'ramène à la question initiale', 'Aucune issue ne dispense d’examiner '
       'ce que la dette finance : une restructuration réussie sans changement d’usage prépare le '
       'programme suivant.', 'renforce'),
    ln('regles', 'austerite', 'peut imposer la procyclicité', 'Une référence chiffrée appliquée '
       'en récession oblige à corriger quand il faudrait soutenir : c’est l’argument central '
       'contre les règles rigides.', 'oppose'),
    ln('regles', 'question', 'encadre sans trancher', 'Les seuils européens fournissent un repère '
       'commun, mais le cours refuse d’y voir des interdictions absolues : ils ne remplacent pas '
       'le diagnostic de soutenabilité.', 'limite'),
    ln('spirale', 'verdict', 'révèle le vrai critère', 'Puisque des pays à ratio comparable '
       'connaissent des sorts opposés, le seuil ne peut pas être le critère : ce sont la '
       'composition et le coût du financement qui décident.'),
    ln('issues', 'verdict', 'se juge à son coût', 'Chaque solution déplace la charge — vers les '
       'créanciers, les épargnants, les contribuables ou les générations futures : le choix est '
       'donc politique autant qu’économique.'),
    ln('verdict', 'question', 'reformule', 'La question devient opérationnelle : non pas « la '
       'dette est-elle trop élevée ? », mais « que finance-t-elle, qui la détient, en quelle '
       'monnaie, et la croissance dépasse-t-elle le taux ? ».', 'renforce'),
]

v('vz-dette-publique',
  'Quand la dette publique devient-elle un problème ?',
  'Chapitre 1 et 2ᵉ année, chapitres 5 et 8 · un arbre de diagnostic',
  'arbre',
  'Aucun seuil ne sépare une dette soutenable d’une dette dangereuse : des États très endettés '
  'se financent sans difficulté quand d’autres, moins endettés, font défaut. Cette visualisation '
  'descend l’arbre du diagnostic : pourquoi un État s’endette, comment distinguer le déficit, le '
  'stock et la charge, puis les trois questions qui décident — ce que la dette finance, qui la '
  'détient et dans quelle monnaie, et si la croissance dépasse le taux —, enfin les deux '
  'engrenages qui transforment une contrainte en crise et les issues possibles, avec leur coût.',
  [('Trois grandeurs à ne jamais confondre',
    'Le déficit est un flux annuel, la dette un stock accumulé, la charge le coût des intérêts. '
    'La charge peut exploser sans que le stock bouge, simplement parce que le refinancement se '
    'fait à des taux plus élevés.'),
   ('Le critère décisif est un écart, pas un niveau',
    'À solde primaire nul, si le taux d’intérêt effectif dépasse durablement la croissance, le '
    'ratio d’endettement monte de lui-même. C’est cet écart, et non le montant, qui rend une '
    'trajectoire explosive ou soutenable.'),
   ('Résidence et devise sont deux questions distinctes',
    'Un État peut emprunter à des non-résidents dans sa propre monnaie — la dette grecque '
    'détenue à l’étranger était en euros. C’est la devise, et non la nationalité du créancier, '
    'qui crée l’effet de bilan en cas de dépréciation.'),
   ('Aucune issue n’est gratuite',
    'Croissance, inflation, rachats par la banque centrale, impôt exceptionnel, restructuration : '
    'chacune déplace la charge vers un acteur différent. Une dissertation gagne à nommer qui paie '
    'dans chaque scénario.')],
  N, L,
  bandes=[(1, 'La question'), (2, 'Les grandeurs à distinguer'),
          (3, 'Les trois questions qui décident'), (4, 'Les deux engrenages'),
          (5, 'Les issues et le verdict')],
  fam='Marché, État et théories')
