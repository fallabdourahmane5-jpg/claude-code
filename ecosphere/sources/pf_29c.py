# -*- coding: utf-8 -*-
"""Apports du chapitre 9 de 2ᵉ année aux dossiers des ensembles 19 — La
compétitivité, l'industrie et la souveraineté économique —, 13 — Les crises et
l'instabilité —, 22 — Les inégalités et la justice sociale —, 5 — Le marché et
la concurrence — et 12 — Le financement de l'économie."""

from pf_base import dossier, ap, mec, arg, crit, aut, fait, diss

# ================================================ n19-politique-industrielle
dossier(
    'n19-politique-industrielle',
    ch=['29'],
    add={
        'mec': [
            mec('Du horizontal au vertical, et ce que cela suppose',
                'L’Union a longtemps privilégié une politique industrielle horizontale '
                '— infrastructures, formation, concurrence, normes — avant de revenir à '
                'des soutiens verticaux ciblant des branches et des technologies. Ce '
                'retour suppose d’assouplir les règles sur les aides d’État : celles-ci, '
                'longtemps comprises entre 0,6 et 1 % du PIB, atteignent près de 2,5 % '
                'en 2020-2021.'),
            mec('La justification par les externalités',
                'Externalités positives de l’innovation → rendement social supérieur au '
                'rendement privé → investissement privé spontanément insuffisant → '
                'soutien public justifié. Le même raisonnement vaut pour les '
                'technologies de décarbonation, dont les bénéfices dépassent '
                'l’entreprise qui les développe.'),
        ],
        'faits': [
            fait('Face au CHIPS and Science Act américain — 280 milliards de dollars — '
                 'et à l’Inflation Reduction Act — environ 400 milliards sur dix ans —, '
                 'le Net-Zero Industry Act européen mobilise 16 à 18 milliards d’euros '
                 'de soutiens communautaires, France 2030 représentant 54 milliards '
                 'd’euros.',
                'Il chiffre l’écart de moyens entre les politiques industrielles des '
                'deux rives de l’Atlantique, et nuance l’idée d’un simple alignement '
                'européen sur la stratégie américaine.'),
            fait('À décembre 2023, sept projets importants d’intérêt européen commun '
                 'sont autorisés — microélectronique, batteries, hydrogène, cloud — '
                 'associant chacun de 5 à 15 États et de 17 à 56 entreprises, pour un '
                 'financement public de 1,2 à 8,1 milliards d’euros par projet.',
                'Il donne l’ordre de grandeur réel de l’instrument européen de '
                'politique industrielle verticale, que le rapport Draghi propose de '
                'développer.'),
        ],
    },
    apports=[
        ap('29', 'Le retour d’une véritable politique industrielle européenne',
           'Le retour du vertical et le prix à payer',
           'Le chapitre montre que le retour de la politique industrielle verticale '
           'suppose d’adapter les règles de concurrence et d’aides d’État, et que cet '
           'assouplissement se justifie par les externalités positives de l’innovation '
           'et de la décarbonation.',
           'C’est la façon de traiter la politique industrielle sans l’opposer '
           'frontalement à la politique de la concurrence : les deux sont articulées par '
           'la théorie des externalités, non par un rapport de force doctrinal.'),
        ap('29', 'Le développement de programmes industriels européens',
           'NZIA, PIIEC et la comparaison transatlantique',
           'Le cours met en regard les enveloppes — CHIPS Act, Inflation Reduction Act, '
           'NZIA, France 2030 — et détaille les PIIEC : sept projets autorisés à '
           'décembre 2023, de 5 à 15 États et de 17 à 56 entreprises par projet.',
           'Chiffres indispensables pour discuter la souveraineté industrielle '
           'européenne : ils montrent que l’Union a les instruments mais pas les '
           'montants, ce qui déplace la question vers le financement.'),
        ap('29', 'Le rapport Draghi identifie trois grandes priorités industrielles',
           'Les trois priorités du rapport Draghi',
           'Le rapport de septembre 2024 présente plus de 170 propositions autour de '
           'trois priorités : préserver les spécialisations historiques, développer les '
           'technologies propres, rattraper le retard numérique et dans '
           'l’intelligence artificielle. Il chiffre les besoins entre 750 et 800 '
           'milliards d’euros d’investissements supplémentaires par an.',
           'Référence contemporaine incontournable : elle donne une structure et un '
           'chiffrage à toute dissertation sur la stratégie industrielle européenne.'),
    ],
)

# ================================================== n19-champions-nationaux
dossier(
    'n19-champions-nationaux',
    ch=['29'],
    add={
        'mec': [
            mec('Pourquoi la protection ne fabrique pas la compétitivité',
                'Protection excessive → pression concurrentielle ↓ → incitations à '
                'améliorer les performances ↓ → compétitivité internationale '
                'potentiellement dégradée. Thomas Philippon appelle « syndrome du PSG » '
                'le cas d’une entreprise dominant son marché domestique sans parvenir à '
                's’imposer à l’international.'),
        ],
        'faits': [
            fait('Entre 2004 et 2024, sur 7 103 opérations de concentration examinées '
                 'par la Commission européenne, 15 ont été interdites, soit environ '
                 '0,2 %.',
                'Il relativise l’idée que la politique européenne de la concurrence '
                'empêcherait l’émergence de grandes entreprises : l’affaire '
                'Alstom-Siemens est emblématique, non représentative.'),
            fait('Les GAFAM ont réalisé plus de 600 acquisitions entre 1991 et 2018, '
                 'pour un montant proche de 150 milliards de dollars.',
                'Il montre que la constitution de géants passe souvent par le rachat de '
                'concurrents potentiels — les acquisitions prédatrices — plutôt que par '
                'la seule croissance interne.'),
        ],
        'aut': [
            aut('Thomas Philippon',
                'Dominer son marché domestique n’est pas être compétitif à '
                'l’international : la protection d’un champion affaiblit les '
                'incitations qui le rendraient performant.',
                '« Concurrence : le syndrome du PSG » (2019)'),
        ],
    },
    apports=[
        ap('29', 'L’affaire Alstom-Siemens : politique industrielle contre politique de la concurrence',
           'Alstom-Siemens : la question du marché pertinent',
           'Le chapitre expose le conflit de logiques : les gouvernements invoquaient la '
           'concurrence du chinois CRRC, la Commission a retenu le marché européen comme '
           'marché pertinent. Il rappelle aussitôt que les interdictions de fusion '
           'restent exceptionnelles — 15 sur 7 103 opérations examinées entre 2004 et '
           '2024.',
           'Exemple à manier avec le chiffre : il permet de reconnaître le conflit sans '
           'accréditer l’idée d’une Commission systématiquement hostile aux grandes '
           'entreprises. La délimitation du marché pertinent commande la décision.'),
        ap('29', 'La grande taille ne garantit pas l’efficacité productive et l’innovation',
           'Kodak, Nokia et les routines organisationnelles',
           'Le cours mobilise Richard Nelson et Sidney Winter, An Evolutionary Theory of '
           'Economic Change (1982) : les routines qui font l’efficacité d’une grande '
           'entreprise rendent difficile son adaptation à une rupture technologique. '
           'Kodak et Nokia en sont les illustrations.',
           'Argument décisif contre le réflexe du champion protégé : la taille et la '
           'rente ne garantissent ni l’innovation ni la survie. À nuancer toutefois '
           'avec le cas de l’intelligence artificielle, où les grandes entreprises '
           'dominent la recherche.'),
        ap('29', 'Le syndrome du PSG',
           'Le syndrome du PSG',
           'Thomas Philippon tire de l’exemple sportif une leçon économique : une '
           'position dominante sur un marché domestique protégé n’assure pas la '
           'compétitivité internationale, faute d’une pression concurrentielle '
           'suffisante. Le cours y voit une limite du protectionnisme éducateur.',
           'Formule mémorable et transposable : elle relie le dossier des champions '
           'nationaux à celui du protectionnisme éducateur, et fournit une objection '
           'courte et claire.'),
    ],
)

# ================================================= n19-autonomie-strategique
dossier(
    'n19-autonomie-strategique',
    ch=['29'],
    add={
        'mec': [
            mec('La fuite de carbone et l’ajustement aux frontières',
                'Contrainte climatique plus forte en Europe → coût du carbone pour les '
                'entreprises européennes ↑ → risque de perte de compétitivité et de '
                'déplacement des activités émettrices → mise en place d’un ajustement '
                'carbone aux frontières → réduction de l’écart de coût environnemental '
                'entre productions européennes et importations.'),
        ],
        'args': [
            arg('L’Europe est moins une puissance en déclin qu’une puissance inadaptée',
                'elle conserve trois atouts — puissance régulatrice, taille du marché '
                'intérieur, politique industrielle en construction — mais ses '
                'institutions ont été conçues pour un monde de coopération et de règles '
                'multilatérales',
                'quatre freins subsistent : financements insuffisants, contradictions '
                'stratégiques, temporalité trop lente des décisions et divisions entre '
                'États membres'),
        ],
    },
    apports=[
        ap('29', 'D. L’Europe : une puissance en déclin ou une puissance inadaptée ?',
           'Puissance inadaptée plutôt que puissance en déclin',
           'Isabelle Bensidoun et Mathilde Péron montrent que l’Union est prise dans un '
           'étau entre un protectionnisme américain assumé et une stratégie '
           'industrielle chinoise offensive, alors que ses institutions ont été bâties '
           'pour un monde coopératif. Elles recensent trois atouts et quatre freins, '
           'dont des contradictions stratégiques et une temporalité de décision '
           'inadaptée.',
           'Cadre de conclusion très utile : il permet de ne pas trancher entre déclin '
           'et puissance, et de porter le diagnostic sur les institutions plutôt que '
           'sur les ressources — un diagnostic réversible, donc discutable.'),
        ap('29', 'Des dépendances économiques devenues des vulnérabilités',
           'Les dépendances européennes comme vulnérabilités',
           'Le chapitre recense les dépendances — énergie, minerais critiques, '
           'technologies — et montre comment la guerre en Ukraine les a transformées en '
           'vulnérabilités : approvisionnements perturbés, prix de l’énergie en hausse, '
           'coûts de production alourdis, compétitivité-prix dégradée.',
           'Matière factuelle pour justifier l’autonomie stratégique sans rester dans '
           'l’abstraction : la dépendance n’est pas un risque théorique, elle a eu un '
           'coût mesurable.'),
        ap('29', 'La souveraineté industrielle et numérique',
           'Souveraineté industrielle et numérique',
           'Le cours présente les instruments européens — PIIEC, programmes industriels, '
           'ajustement carbone aux frontières — et les relie à la notion de bien public '
           'européen, dont la production répond à un double objectif de souveraineté et '
           'de compétitivité.',
           'À mobiliser pour montrer que l’autonomie stratégique n’est pas seulement '
           'défensive : elle est présentée comme un levier de compétitivité, ce qui en '
           'fait un argument plus solide.'),
    ],
)

# ================================================= n13-alea-moral-sauvetages
dossier(
    'n13-alea-moral-sauvetages',
    ch=['29'],
    add={
        'mec': [
            mec('L’aléa moral des filets de sécurité européens',
                'Anticipation d’une assistance automatique → incitation à la discipline '
                'budgétaire ↓ → risque d’endettement excessif ↑. C’est pourquoi '
                'l’Instrument de protection de la transmission, annoncé par la BCE en '
                'juillet 2022, est assorti de critères tenant notamment au respect du '
                'cadre budgétaire européen.'),
            mec('La tension que tout dispositif de soutien doit arbitrer',
                'D’un côté préserver l’intégrité de la zone euro, en empêchant une '
                'fragmentation financière injustifiée ; de l’autre limiter l’aléa '
                'moral, en ne garantissant pas automatiquement toutes les dettes '
                'souveraines. Les critères attachés aux interventions sont la réponse à '
                'cet arbitrage.'),
        ],
        'faits': [
            fait('Le FESF, créé en 2010, disposait d’une capacité de prêt de 440 '
                 'milliards d’euros ; le MES, permanent depuis 2012, d’une capacité '
                 'maximale de 500 milliards. En juillet 2015, le FESF détenait à lui '
                 'seul environ 44 % de la dette grecque.',
                'Il montre que le sauvetage a transformé la structure des créanciers : '
                'le risque est passé des créanciers privés aux États et institutions '
                'européennes.'),
        ],
    },
    apports=[
        ap('29', 'Les mécanismes de stabilisation financière limitent le risque de fragmentation',
           'Stabiliser sans encourager l’imprudence',
           'Le chapitre formule l’arbitrage dans les deux sens : empêcher une '
           'fragmentation financière injustifiée, sans garantir automatiquement toutes '
           'les dettes souveraines. Les critères du TPI, annoncé en juillet 2022, sont '
           'la réponse institutionnelle à ce dilemme.',
           'Formulation plus précise que l’opposition habituelle entre sauvetage et '
           'discipline : elle montre que l’aléa moral se gère par la conditionnalité, '
           'non par le refus d’intervenir.'),
        ap('29', 'L’austérité constitue la contrepartie de l’aide financière européenne',
           'La conditionnalité et son coût',
           'Le cours expose le mécanisme du financement collectif — emprunter ensemble à '
           'un taux inférieur à celui qu’obtiendrait le pays seul, puis lui prêter sous '
           'conditions — et son revers : aide conditionnée → dépenses ↓ et prélèvements '
           '↑ → demande intérieure ↓ → récession aggravée.',
           'À mobiliser pour montrer que la réponse à l’aléa moral a elle-même un coût : '
           'la conditionnalité limite l’imprudence future mais aggrave la récession '
           'présente.'),
    ],
)

# =================================================== n13-contagion-financiere
dossier(
    'n13-contagion-financiere',
    ch=['29'],
    add={
        'mec': [
            mec('Le cercle vicieux banques-États',
                'Risque souverain ↑ → prix des obligations publiques ↓ → pertes '
                'potentielles pour les banques qui les détiennent → solvabilité bancaire '
                'fragilisée → risque de nouvelles interventions publiques → engagements '
                'de l’État ↑ → risque souverain ↑. La contagion est ici interne à un '
                'pays avant d’être internationale.'),
        ],
        'faits': [
            fait('En 2009, la révélation de la sous-estimation des déficits publics '
                 'grecs déclenche une défiance qui se propage aux autres économies '
                 'périphériques, les spreads souverains, quasi nuls avant 2008, '
                 's’écartant fortement à partir de 2010.',
                'Il montre que la contagion peut toucher des pays qui n’étaient pas '
                'initialement en crise de financement, par le seul jeu des '
                'anticipations.'),
        ],
    },
    apports=[
        ap('29', 'La divergence des taux souverains révèle la fragmentation financière',
           'Les spreads comme indicateur de contagion',
           'Le chapitre montre que les investisseurs jugeaient les dettes souveraines de '
           'la zone presque équivalentes avant 2008, et que la crise fait réapparaître '
           'brutalement la hiérarchie des risques. La fragmentation financière désigne '
           'cette divergence des conditions de financement au sein d’une même union '
           'monétaire.',
           'Notion précieuse : elle nomme une forme de contagion propre à une union '
           'monétaire, où l’absence de risque de change ne protège en rien du risque de '
           'défaut.'),
        ap('29', 'Quatre raisons économiques justifient l’encadrement des politiques budgétaires nationales',
           'La contagion comme externalité négative',
           'Le cours présente la contagion comme une externalité : difficultés '
           'financières d’un pays → méfiance des investisseurs → anticipation de '
           'difficultés ailleurs → ventes de titres souverains → hausse des taux dans '
           'des pays initialement épargnés.',
           'C’est l’une des quatre justifications économiques de l’encadrement '
           'budgétaire européen : elle relie le dossier de la contagion à celui des '
           'règles budgétaires.'),
        ap('29', 'L’intervention de Mario Draghi montre le rôle des anticipations',
           'Comment une annonce interrompt une contagion',
           'Le chapitre montre le caractère autoréalisateur des anticipations : '
           'engagement crédible de la BCE → risque perçu de fragmentation ↓ → confiance '
           'des investisseurs ↑ → primes de risque ↓ → spreads souverains ↓. À la fin '
           'de 2019, la Grèce empruntait même à taux négatif sur certaines échéances '
           'courtes malgré une dette supérieure à 180 % du PIB.',
           'Exemple le plus frappant du pouvoir des anticipations : la contagion s’est '
           'arrêtée sur une phrase, ce qui prouve qu’elle n’était pas seulement fondée '
           'sur les fondamentaux.'),
    ],
)

# ====================================================== n22-etat-providence
dossier(
    'n22-etat-providence',
    ch=['29'],
    add={
        'mec': [
            mec('Les quatre régimes d’État-providence',
                'Le régime libéral confie la protection au marché, avec une assistance '
                'ciblée ; le régime social-démocrate à l’État, selon l’universalisme ; '
                'le régime corporatiste au système professionnel, selon une logique '
                'd’assurance ; le régime familialiste à la famille, complétée par des '
                'dispositifs mixtes. Ce sont des idéaux-types : les systèmes réels '
                'combinent plusieurs logiques.'),
            mec('La démarchandisation comme critère',
                'Elle mesure la capacité de la protection sociale à permettre aux '
                'individus de satisfaire leurs besoins sans dépendre entièrement de leur '
                'participation au marché du travail. Élevée dans le modèle '
                'social-démocrate, faible dans le modèle libéral, elle classe les '
                'régimes selon leur générosité.'),
        ],
        'aut': [
            aut('Gøsta Esping-Andersen',
                'Les États-providence se répartissent en quelques régimes qui diffèrent '
                'par l’instance qui protège — marché, État, profession ou famille — et '
                'par leur degré de démarchandisation.',
                'The Three Worlds of Welfare Capitalism (1990)'),
        ],
        'faits': [
            fait('Les dépenses sociales publiques représentent environ 31 % du PIB en '
                 'Autriche et en Finlande, 30 % en France, 28 % en Allemagne, pour une '
                 'moyenne OCDE de 21 %, 20 % aux États-Unis et 14 % en Irlande.',
                'Il donne la mesure de l’écart entre régimes et situe l’Europe '
                'continentale face au modèle libéral.'),
        ],
    },
    apports=[
        ap('29', 'Esping-Andersen distingue plusieurs régimes d’État-providence',
           'La typologie d’Esping-Andersen',
           'Le chapitre expose les trois régimes de The Three Worlds of Welfare '
           'Capitalism (1990) et le quatrième, familialiste, ajouté ensuite pour les '
           'économies méditerranéennes. Il les classe selon trois critères : logique '
           'd’assurance ou d’assistance, instance principale de protection, degré de '
           'générosité.',
           'C’est la grille de référence du dossier. Elle permet de comparer les '
           'États-providence sans les hiérarchiser, et d’expliquer pourquoi '
           'l’harmonisation sociale européenne est si difficile : les pays ne partagent '
           'pas la même conception de la protection.'),
        ap('29', 'Pourquoi l’Europe sociale reste-t-elle difficile à construire ?',
           'La triple crise et les trois freins',
           'Le cours reprend les trois dimensions de la crise décrites par Pierre '
           'Rosanvallon en 1981 — financement, efficacité, légitimité — et y ajoute les '
           'trois freins identifiés par Gilles Le Garrec : économique, identitaire et '
           'institutionnel. Bernard Magliulo parlait dès 1991 de la « jambe boiteuse » '
           'de l’Europe.',
           'Enchaînement complet pour une partie sur les difficultés de l’État-'
           'providence : la crise est nationale par ses causes, mais l’échelle '
           'européenne y ajoute la concurrence socio-fiscale et le défaut de sentiment '
           'd’appartenance.'),
        ap('29', 'L’Europe sociale existe lorsqu’on la compare aux États-Unis',
           'Un État-providence qui tient la comparaison',
           'Le chapitre oppose les trajectoires d’inégalités : la part du revenu '
           'national captée par les 1 % les plus riches passe de 11 à 20 % aux '
           'États-Unis entre 1980 et 2016, contre 10 à 12 % en Europe occidentale, '
           'tandis que la part des 50 % les plus modestes tombe de 21 à 13 % là-bas '
           'contre 24 à 22 % ici.',
           'Contrepoint indispensable au discours du déclin : l’Europe conserve un '
           'avantage relatif en matière de redistribution, ce qui nuance la comparaison '
           'des seuls niveaux de vie.'),
    ],
)

# ===================================================== n22-protection-sociale
dossier(
    'n22-protection-sociale',
    ch=['29'],
    add={
        'mec': [
            mec('La concurrence socio-fiscale entre territoires',
                'Faibles prélèvements sociaux et fiscaux dans un pays → attractivité '
                'pour les investissements directs ↑ → risque de délocalisation dans les '
                'autres pays → pression à la baisse sur leurs prélèvements → '
                'concurrence socio-fiscale renforcée. Chaque État peut améliorer son '
                'attractivité individuelle tout en réduisant collectivement les '
                'capacités de financement.'),
            mec('Pourquoi une protection sociale faible peut peser sur la croissance',
                'Faibles ressources publiques → investissements insuffisants dans la '
                'santé, l’éducation et la formation → accumulation de capital humain '
                'limitée → productivité et croissance potentielle fragilisées. Un '
                'avantage de compétitivité-prix à court terme peut devenir un obstacle '
                'au développement à long terme.'),
        ],
        'faits': [
            fait('Au second semestre 2026, le salaire minimum mensuel brut varie de '
                 '620 € en Bulgarie à 2 771 € au Luxembourg au sein de l’Union '
                 'européenne.',
                'Il mesure l’hétérogénéité sociale que la directive de 2022 sur les '
                'salaires minimaux adéquats cherche à encadrer sans l’uniformiser.'),
        ],
        'args': [
            arg('La faiblesse de l’Europe sociale est un problème économique et pas '
                'seulement un problème de justice',
                'sans mécanismes communs d’absorption, un choc asymétrique se traduit '
                'directement en chômage ; et la concurrence socio-fiscale érode les '
                'ressources qui financent le capital humain',
                'l’harmonisation par le haut renchérirait les coûts salariaux des pays '
                'qui tirent avantage de leur modération : d’où le blocage que décrit '
                'Gilles Le Garrec'),
        ],
    },
    apports=[
        ap('29', 'La faiblesse de l’Europe sociale constitue un problème économique',
           'Pourquoi l’Europe sociale est un enjeu d’efficacité',
           'Le chapitre articule trois raisons : l’absence de mécanismes communs '
           'd’absorption des chocs asymétriques, l’effet d’une protection insuffisante '
           'sur l’accumulation de capital humain et donc sur la croissance potentielle, '
           'et la pression de la concurrence entre territoires sur les recettes '
           'publiques.',
           'C’est l’argument qui fait sortir la protection sociale du registre moral : '
           'il la relie à la croissance potentielle et à la soutenabilité de la zone '
           'euro, et prépare le lien avec la mobilité du travail et le critère de '
           'Mundell.'),
        ap('29', 'La directive européenne sur les salaires minimaux',
           'La directive de 2022 sur les salaires minimaux adéquats',
           'Le cours précise ce que fait la directive et ce qu’elle ne fait pas : elle '
           'définit des critères d’adéquation sans imposer un montant unique ni obliger '
           'les États à créer un salaire minimum légal, puisque plusieurs reposent sur '
           'des conventions collectives.',
           'Exemple d’harmonisation réaliste : l’Europe sociale n’avance pas par '
           'uniformisation mais par garanties communes. À mobiliser contre l’idée que '
           'seule l’uniformisation vaudrait harmonisation.'),
        ap('29', 'La diversité des modèles sociaux entretient une concurrence entre les territoires',
           'Le dumping social et ses limites',
           'Le chapitre définit le dumping social, en détaille le mécanisme et le '
           'nuance : les salaires minimaux progressent rapidement en Bulgarie, en '
           'Pologne et en Roumanie, et un même taux de pauvreté ne recouvre pas le même '
           'niveau de vie puisque le seuil est calculé relativement au niveau de vie '
           'médian national.',
           'À mobiliser pour traiter la concurrence sociale sans caricature : l’écart se '
           'réduit, et les comparaisons de taux de pauvreté entre pays demandent des '
           'précautions de lecture.'),
    ],
)

# ================================================== n5-politique-concurrence
dossier(
    'n5-politique-concurrence',
    ch=['29'],
    add={
        'mec': [
            mec('Du contrôle ex post à la régulation ex ante',
                'Dans les industries de réseau et les plateformes, les effets de réseau '
                'et les acquisitions prédatrices verrouillent les positions : l’amende '
                'arrive trop tard pour rétablir la contestabilité. Le Digital Markets '
                'Act, adopté en 2022, impose donc des obligations définies en amont aux '
                'très grandes plateformes qualifiées de contrôleurs d’accès.'),
            mec('Pourquoi un programme de clémence déstabilise une entente',
                'George Stigler montre en 1964 qu’une entente tient par la surveillance '
                'mutuelle. Le programme de clémence réduit ou supprime la sanction du '
                'premier qui dénonce : la défection devient individuellement '
                'rationnelle, et la coordination tacite s’effondre.'),
        ],
        'args': [
            arg('La rigueur concurrentielle européenne est un avantage',
                'Thomas Philippon montre dans The Great Reversal (2019) que les marchés '
                'américains se sont concentrés tandis que les marchés européens se sont '
                'ouverts, grâce au marché unique et à une autorité indépendante des '
                'pressions nationales',
                'l’OFCE montre qu’entre 2000 et 2019 les entreprises européennes ont '
                'davantage comprimé leurs marges, ce qui a limité leur autofinancement, '
                'donc leur R&D : des coûts maîtrisés mais des gammes entravées'),
        ],
        'faits': [
            fait('Entre 2000 et 2019, les prix de production progressent en moyenne de '
                 '1,22 % par an en Allemagne et 1,26 % en France, contre 2,07 % aux '
                 'États-Unis.',
                'Il chiffre la compression des marges européennes, et nuance la thèse '
                'de Philippon en montrant le coût de la pression concurrentielle sur le '
                'financement de l’innovation.'),
        ],
    },
    apports=[
        ap('29', 'M. L’importance de la politique de la concurrence en Europe',
           'La concurrence comme politique européenne à part entière',
           'Le chapitre consacre une section entière à la politique de la concurrence : '
           'ses fondements microéconomiques, ses instruments — lutte contre les '
           'ententes, encadrement des aides d’État, abus de position dominante, '
           'contrôle des concentrations — et ses débats contemporains.',
           'C’est la matière la plus développée de l’application sur ce dossier. Elle '
           'permet de traiter la politique de la concurrence comme une politique '
           'européenne, et non comme un simple chapitre de microéconomie.'),
        ap('29', 'La relation entre concurrence et innovation n’est pas linéaire',
           'La relation en U inversé d’Aghion',
           'Le cours expose le résultat de Philippe Aghion et ses coauteurs (2005) et '
           'les deux effets qui le produisent : l’effet d’échappement, qui pousse à '
           'innover pour distancer ses concurrents et croît avec la concurrence, et '
           'l’effet de rente attendue, qui joue en sens inverse puisqu’une concurrence '
           'forte réduit les profits espérés de l’innovation.',
           'C’est le résultat qui interdit de conclure « plus de concurrence, donc plus '
           'd’innovation ». Il est indispensable pour articuler politique de la '
           'concurrence et politique industrielle.'),
        ap('29', 'Le grand renversement entre les États-Unis et l’Europe',
           'Philippon et le grand renversement',
           'Le chapitre présente The Great Reversal (2019) : depuis les années 2000, la '
           'concurrence s’est affaiblie aux États-Unis et renforcée dans plusieurs '
           'secteurs européens, grâce au marché unique et à une autorité de concurrence '
           'indépendante des pressions politiques nationales.',
           'Renversement de perspective très rentable : il permet de défendre la '
           'politique européenne de la concurrence par les faits, avant de la nuancer '
           'par les marges comprimées que documente l’OFCE.'),
        ap('29', 'Le Digital Markets Act introduit une régulation davantage préventive',
           'Le Digital Markets Act',
           'Le cours oppose ligne à ligne la régulation traditionnelle et le DMA : '
           'intervention ex post contre obligations définies en amont, enquêtes longues '
           'contre obligations directement applicables, sanction après infraction contre '
           'rapports de conformité.',
           'À mobiliser pour montrer que la politique de la concurrence s’adapte à la '
           'nature des marchés : dans le numérique, l’amende arrive trop tard pour '
           'rétablir la contestabilité.'),
    ],
)

# ==================================================== n12-allocation-epargne
dossier(
    'n12-allocation-epargne',
    ch=['29'],
    add={
        'mec': [
            mec('Le paradoxe européen de l’épargne',
                'Épargne européenne abondante → placements productifs européens '
                'insuffisants → acquisition d’actifs financiers étrangers → financement '
                'des investissements d’autres économies, notamment américaine. Le '
                'problème n’est pas la quantité des ressources mais leur allocation.'),
            mec('Pourquoi l’endettement bancaire convient mal à l’innovation',
                'Un projet innovant peut échouer, et un prêteur n’est pas rémunéré par '
                'la réussite : le crédit supporte mal ce profil de risque. Le '
                'capital-risque finance en fonds propres des entreprises jeunes à fort '
                'potentiel et à fort risque — d’où l’enchaînement : premiers '
                'financements européens → développement → besoins accrus → insuffisance '
                'des financements européens → recours à des capitaux étrangers.'),
        ],
        'faits': [
            fait('L’épargne des ménages atteint environ 1 600 milliards d’euros dans '
                 'l’Union européenne en 2025, contre environ 963 milliards aux '
                 'États-Unis, tandis que les actifs des fonds de pension représentent '
                 'environ 22 % du PIB dans l’Union contre environ 155 % outre-'
                 'Atlantique.',
                'Il établit que le déficit européen n’est pas un déficit d’épargne mais '
                'un défaut d’orientation de cette épargne vers le financement de long '
                'terme.'),
            fait('En 2024, l’Europe compte 145 licornes contre plus de 800 aux '
                 'États-Unis.',
                'Il mesure la conséquence : les financements européens accompagnent la '
                'création d’entreprises innovantes, puis deviennent insuffisants au '
                'stade du changement d’échelle.'),
        ],
    },
    apports=[
        ap('29', 'Le paradoxe d’une Europe riche en épargne mais pauvre en investissement',
           'Une épargne abondante mal orientée',
           'Le chapitre articule le paradoxe à l’identité CC = S − I : l’épargne de la '
           'zone euro dépasse son investissement depuis le début des années 2010, donc '
           'elle dégage une capacité de financement vis-à-vis du reste du monde — '
           'autrement dit elle finance des investissements étrangers alors que les '
           'besoins européens sont considérables.',
           'C’est le cœur du dossier revu à l’échelle européenne : l’allocation de '
           'l’épargne n’est pas un problème d’offre de fonds mais d’intermédiation et '
           'de marchés.'),
        ap('29', 'Des modes de financement européens mal adaptés à l’innovation',
           'Endettement bancaire contre capital-risque',
           'Le cours explique que les entreprises européennes se financent surtout par '
           'endettement, alors que l’innovation risquée appelle des fonds propres, et '
           'en tire la conséquence : les entreprises les plus prometteuses finissent '
           'par dépendre de capitaux étrangers.',
           'Argument qui relie la structure financière à la performance productive : le '
           'problème européen tient moins à l’absence d’innovation qu’à l’incapacité de '
           'ses structures financières à l’accompagner.'),
        ap('29', 'Construire une véritable union des marchés des capitaux',
           'L’union des marchés des capitaux selon Letta',
           'Le chapitre présente la proposition d’Enrico Letta (avril 2024) et les deux '
           'instruments associés : des obligations européennes communes pour créer un '
           'marché d’actifs sûrs en euros, et le développement de l’épargne de long '
           'terme, les fonds de pension européens ne représentant qu’environ 22 % du '
           'PIB. L’exemple du Livret A illustre la préférence pour les placements '
           'liquides et peu risqués.',
           'Conclusion opérationnelle du dossier : mieux allouer l’épargne européenne '
           'suppose des institutions financières, pas seulement des incitations '
           'individuelles.'),
    ],
)
