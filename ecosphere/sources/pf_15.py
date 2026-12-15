# -*- coding: utf-8 -*-
"""Retouches des dossiers de l'ensemble 15 — L'État et les politiques
économiques — à la lumière du chapitre 5 de 2ᵉ année (IS-LM-BP) et des
chapitres 6, 7 et 8."""

from pf_base import dossier, ap, mec, arg, crit, aut, fait, diss

# --------------------------------------------------------------- n15-islm
dossier(
    'n15-islm',
    defi=(
        'Le modèle IS-LM est la représentation graphique de la pensée keynésienne '
        'proposée par John Hicks dans son article de 1937 : l’économie est analysée '
        'par l’équilibre simultané du marché des biens, la courbe IS, et du marché '
        'de la monnaie, la courbe LM, dont l’intersection détermine un revenu et un '
        'taux d’intérêt d’équilibre. Le chapitre 5 de 2ᵉ année le prolonge en '
        'économie ouverte par l’ajout d’une troisième courbe, BP, qui représente '
        'l’équilibre de la balance globale : c’est le modèle IS-LM-BP, ou modèle de '
        'Mundell-Fleming, dont la conclusion est que l’efficacité des politiques '
        'conjoncturelles dépend du régime de change et de la mobilité des capitaux.'
    ),
    expl=(
        'Le cours présente le modèle IS-LM dans la synthèse néo-keynésienne, et ce '
        'contexte est décisif pour en comprendre l’ambition comme les critiques. Le '
        'projet des auteurs de cette synthèse est posé d’abord : ils admettent que le '
        'plein-emploi n’est pas garanti par le marché, que la demande effective joue '
        'un rôle central dans la détermination de la production et de l’emploi, et '
        'que l’État peut avoir un rôle stabilisateur, notamment à court terme ; mais '
        'ils cherchent à sauver Keynes sans rejeter entièrement la théorie '
        'néoclassique, en intégrant ses idées dans un cadre analytique rigoureux et '
        'compatible avec la microéconomie. John Hicks y joue un rôle central avec son '
        'article de 1937. La courbe IS représente les combinaisons de revenu et de '
        'taux d’intérêt pour lesquelles le marché des biens est à l’équilibre, '
        'c’est-à-dire pour lesquelles l’investissement égale l’épargne. La courbe LM '
        'représente celles pour lesquelles l’offre de monnaie égale la demande de '
        'monnaie. Leur intersection détermine un revenu d’équilibre et un taux '
        'd’intérêt d’équilibre. L’intérêt du modèle est d’articuler en un seul schéma '
        'les deux instruments conjoncturels, puisque la politique budgétaire déplace '
        'IS et la politique monétaire LM : il est donc le cadre naturel du policy mix. '
        'Le chapitre 5 de 2ᵉ année franchit ensuite l’étape décisive, celle de '
        'l’économie ouverte, et il la franchit par un graphique et non seulement par '
        'un arbitrage institutionnel. L’ouverture modifie d’abord la courbe IS, '
        'puisque la demande adressée aux producteurs nationaux comprend désormais les '
        'exportations et exclut les importations, de sorte que le taux de change entre '
        'dans l’équilibre du marché des biens. Elle impose surtout une troisième '
        'condition, que J. Marcus Fleming en 1962 et Robert Mundell en 1963 formalisent '
        'sous la forme de la courbe BP. Le cours prend soin de lever l’ambiguïté : BP '
        'ne représente pas l’équilibre comptable de la balance des paiements, qui est '
        'toujours vérifié par construction, mais l’équilibre de la balance globale, '
        'c’est-à-dire la compensation du solde courant par les mouvements autonomes de '
        'capitaux. BP est normalement croissante, parce qu’un revenu plus élevé '
        'augmente les importations et dégrade le solde courant, ce qu’un taux '
        'd’intérêt plus élevé peut compenser en attirant des capitaux ; et sa pente '
        'mesure directement la mobilité internationale des capitaux, d’autant plus '
        'horizontale que les capitaux réagissent fortement aux écarts de rendement. '
        'C’est de cette pente que tout découle. Avec une mobilité parfaite et des '
        'changes fixes, une expansion monétaire déplace LM vers la droite, abaisse le '
        'taux, provoque des sorties de capitaux et oblige la banque centrale à vendre '
        'des devises pour défendre la parité, ce qui annule l’expansion initiale : la '
        'politique monétaire est inefficace, la politique budgétaire très efficace. En '
        'changes flexibles, le résultat s’inverse exactement : l’expansion monétaire '
        'déprécie la monnaie, ce qui déplace IS vers la droite et amplifie son effet, '
        'tandis que la relance budgétaire apprécie la monnaie et voit son effet annulé '
        'par la dégradation des exportations nettes. Le triangle d’incompatibilité de '
        'Mundell n’est donc plus, dans ce cadre, une intuition parallèle au modèle : il '
        'en est la conséquence, le cours montrant que c’est l’obligation d’accompagner '
        'la défense de la parité par des opérations monétaires qui retire au pays son '
        'autonomie. Le modèle fournit enfin le cadre des dilemmes entre équilibre '
        'interne et équilibre externe, dont la relance française de 1981 et le tournant '
        'de la rigueur de 1983 constituent l’illustration historique. Le cours signale '
        'pour finir deux réserves : la réserve ancienne sur la formalisation elle-même, '
        'puisqu’en représentant ainsi Keynes, Hicks le rapproche du cadre néoclassique ; '
        'et une réserve propre à Mundell-Fleming, les résultats les plus nets ne valant '
        'que pour les cas extrêmes de mobilité parfaite ou nulle, l’efficacité des '
        'politiques dépendant davantage des hypothèses retenues lorsque la mobilité est '
        'imparfaite.'
    ),
    fix={
        'args': {4: arg(
            'Complété par la courbe BP, il devient un modèle d’économie ouverte à part '
            'entière : le modèle de Mundell-Fleming, dans lequel le régime de change et '
            'la mobilité des capitaux déterminent lequel des deux instruments conserve '
            'son efficacité.',
            'La construction suppose de distinguer l’équilibre comptable de la balance '
            'des paiements, toujours vérifié, et l’équilibre de la balance globale, que '
            'BP représente : c’est la précision sur laquelle le cours insiste le plus.',
            'Le cours borne lui-même la portée du résultat : les conclusions les plus '
            'nettes ne valent que pour les cas extrêmes de mobilité parfaite ou nulle ; '
            'avec une mobilité imparfaite, l’efficacité des politiques dépend davantage '
            'des hypothèses retenues.'
        )},
        'crit': {2: crit(
            'Le modèle est inopérant en économie ouverte, où la contrainte extérieure '
            'domine les deux équilibres internes.',
            'L’objection classique adressée à IS-LM, que le modèle de Mundell-Fleming '
            'prend au sérieux en ajoutant un troisième équilibre.',
            'Le cours y répond en construisant la courbe BP plutôt qu’en abandonnant le '
            'modèle : l’équilibre extérieur devient une condition graphique au même '
            'titre que les deux autres, et l’intersection IS-LM peut se situer au-dessus '
            'ou au-dessous de BP, ce qui identifie précisément le déséquilibre. La '
            'contrainte extérieure n’est donc pas extérieure au modèle, elle en est le '
            'troisième terme, et c’est de là que sort le triangle d’incompatibilité.'
        )},
        'faits': {3: fait(
            'Le modèle IS-LM-BP est développé par J. Marcus Fleming en 1962 et Robert '
            'Mundell en 1963 : on parle du modèle de Mundell-Fleming.',
            'La datation situe l’extension à l’économie ouverte un quart de siècle après '
            'l’article de Hicks, au moment précis où la mobilité des capitaux commence à '
            'remettre en cause le compromis de Bretton Woods.'
        )},
        'diss': {3: diss(
            'Sujet sur les limites des modèles macroéconomiques',
            'Un modèle vaut par ce qu’il met en évidence et par ce qu’il laisse de côté. '
            'IS-LM résout simultanément deux marchés et articule les deux instruments '
            'conjoncturels ; IS-LM-BP y ajoute l’équilibre extérieur et montre que '
            'l’efficacité des politiques dépend du régime de change et de la mobilité des '
            'capitaux. Mais le cours borne lui-même ces résultats : ils ne sont nets que '
            'pour les cas extrêmes de mobilité parfaite ou nulle, et l’efficacité dépend '
            'davantage des hypothèses retenues lorsque la mobilité est imparfaite. '
            'S’ajoutent les limites anciennes : le modèle est de court terme, il ne dit '
            'rien de la croissance potentielle, et en représentant ainsi Keynes, Hicks le '
            'rapproche du cadre néoclassique.',
            'On montre que les limites d’un modèle désignent les questions qu’il faut '
            'traiter ailleurs : ici, la dynamique de long terme relève de l’analyse de la '
            'croissance, et la mobilité imparfaite des capitaux relève d’un examen '
            'empirique des conditions de financement.',
            'La réserve explicite du cours : les résultats les plus nets concernent les '
            'cas extrêmes de mobilité parfaite des capitaux.'
        )},
    },
    add={
        'mec': [
            mec('La troisième condition : l’équilibre extérieur',
                'En économie ouverte, l’équilibre macroéconomique devient un triple '
                'équilibre. La courbe BP représente les couples revenu–taux d’intérêt '
                'pour lesquels la balance globale est équilibrée, c’est-à-dire pour '
                'lesquels les mouvements autonomes de capitaux compensent exactement le '
                'solde courant. Une intersection IS-LM située au-dessous de BP signale un '
                'déficit global, une intersection située au-dessus un excédent : le '
                'modèle fournit donc un diagnostic de déséquilibre, et pas seulement un '
                'niveau de revenu.'),
            mec('La pente de BP comme mesure de la mobilité des capitaux',
                'BP est croissante parce qu’une hausse du revenu augmente les importations '
                'et dégrade le solde courant, ce qu’une hausse du taux d’intérêt peut '
                'compenser en attirant des capitaux. Plus les capitaux sont mobiles, plus '
                'un faible écart de taux suffit à rétablir l’équilibre extérieur, donc '
                'plus BP est horizontale ; à la limite, la mobilité parfaite donne une BP '
                'horizontale au niveau du taux mondial. La pente de BP est ainsi la '
                'traduction graphique du degré d’ouverture financière.'),
            mec('L’inversion des efficacités selon le régime de change',
                'En changes fixes et mobilité parfaite, une expansion monétaire fait '
                'sortir les capitaux ; pour défendre la parité, la banque centrale vend '
                'des devises et détruit de la monnaie, ce qui ramène LM à sa position '
                'initiale : l’instrument monétaire est neutralisé, et le budgétaire est au '
                'contraire amplifié par l’afflux de capitaux. En changes flexibles, la '
                'relance budgétaire élève le taux, attire les capitaux, apprécie la '
                'monnaie et réduit les exportations nettes jusqu’à annuler son effet, '
                'tandis que l’expansion monétaire déprécie la monnaie et voit son effet '
                'doublé. Un même choc produit donc des résultats opposés selon le régime.'),
        ],
        'aut': [
            aut('J. Marcus Fleming',
                'L’équilibre d’une économie ouverte suppose une troisième condition, '
                'l’équilibre extérieur, dont dépend l’efficacité des politiques.',
                'Le cours date sa contribution de 1962 et l’associe à celle de Mundell en '
                '1963 pour former le modèle IS-LM-BP. L’apport propre de cette extension '
                'est de montrer qu’une économie peut être à l’équilibre sur ses deux '
                'marchés intérieurs tout en connaissant un déséquilibre extérieur, '
                'lequel entraîne alors une pression sur le change, une intervention de la '
                'banque centrale ou une modification de la production.'),
        ],
        'faits': [
            fait('Le tableau de synthèse du cours croise régime de change et mobilité des '
                 'capitaux : en changes fixes et forte mobilité, la politique budgétaire '
                 'est très efficace et la monétaire inefficace ; en changes flexibles et '
                 'forte mobilité, le résultat est exactement inversé.',
                 'C’est le résultat central du modèle de Mundell-Fleming : l’efficacité '
                 'd’un instrument n’est pas une propriété de l’instrument mais du cadre '
                 'institutionnel dans lequel il est employé.'),
            fait('Le cours avertit que les résultats les plus nets concernent les cas '
                 'extrêmes de mobilité parfaite des capitaux : lorsque la mobilité est '
                 'imparfaite, l’efficacité des politiques dépend davantage des hypothèses '
                 'retenues, et en changes flexibles avec faible mobilité les deux '
                 'instruments peuvent être très efficaces.',
                 'La réserve interdit de transformer le tableau en loi : il donne la '
                 'direction des effets dans deux cas limites, non une mesure de leur '
                 'ampleur dans un pays réel.'),
        ],
        'diss': [
            diss('Sujet du type « L’ouverture internationale prive-t-elle les États de '
                 'leurs instruments de politique économique ? »',
                 'La réponse du modèle de Mundell-Fleming est qu’elle ne les prive pas '
                 'mais les redistribue. Il faut poser les deux variables que le cours met '
                 'au centre : le régime de change et la mobilité des capitaux. En changes '
                 'fixes avec capitaux parfaitement mobiles, l’obligation de défendre la '
                 'parité annule toute expansion monétaire — la banque centrale vend des '
                 'devises et détruit la monnaie qu’elle venait de créer — tandis que la '
                 'relance budgétaire est amplifiée par l’afflux de capitaux qu’attire la '
                 'hausse du taux. En changes flexibles, l’appréciation annule au contraire '
                 'la relance budgétaire par la baisse des exportations nettes, et la '
                 'dépréciation double l’effet de l’expansion monétaire. Aucun des deux '
                 'régimes ne laisse donc l’État sans instrument : chacun en désactive un '
                 'et en renforce l’autre. On nuance ensuite par la zone euro, où les deux '
                 'échelles coexistent — un État membre est en changes irrévocablement '
                 'fixes vis-à-vis de ses partenaires, la zone prise comme un bloc est en '
                 'changes flexibles vis-à-vis du reste du monde — et par Hélène Rey, pour '
                 'qui la mobilité des capitaux réduit l’autonomie monétaire même en '
                 'changes flexibles.',
                 'Le raisonnement est solide parce qu’il remplace une question de degré — '
                 'l’État peut-il encore agir ? — par une question de structure : quel '
                 'instrument le cadre institutionnel retenu rend-il opérant ? Il permet '
                 'ainsi d’expliquer que le choix du régime de change soit lui-même une '
                 'décision de politique économique de premier rang.',
                 'La relance française de 1981, menée en changes quasi fixes dans le '
                 'Système monétaire européen, dont une partie fuit vers les importations '
                 'et qui débouche sur le tournant de la rigueur de 1983.'),
        ],
    },
    ch=['25'],
    voisins=['n20-triangle-incompatibilite', 'n20-balance-paiements'],
    apports=[
        ap('25', 'VI. Le modèle IS-LM-BP (Mundell-Fleming) : l’économie ouverte',
           'IS-LM-BP : l’ouverture comme troisième équilibre',
           'Le chapitre construit explicitement l’extension du modèle à l’économie '
           'ouverte, ce que les dossiers précédents ne pouvaient faire : l’ouverture ne '
           's’ajoute plus par un arbitrage institutionnel, elle entre dans le graphique '
           'sous la forme d’une troisième courbe. Le fil annoncé est précis : le régime '
           'de change et le degré de mobilité des capitaux deviennent les deux variables '
           'dont dépend l’efficacité des politiques.',
           'À mobiliser en ouverture de toute partie consacrée aux politiques '
           'conjoncturelles en économie ouverte : poser d’emblée que la question n’est '
           'pas « la politique budgétaire est-elle efficace ? » mais « dans quel régime '
           'de change et avec quelle mobilité des capitaux ? ».'),
        ap('25', '4. Fleming et Mundell complètent IS-LM par une courbe d’équilibre extérieur',
           'La paternité et la date : Fleming 1962, Mundell 1963',
           'Le passage donne les deux références et le nom consacré du modèle, ainsi que '
           'la formulation des trois conditions simultanées — IS pour le marché des biens, '
           'LM pour le marché de la monnaie, BP pour l’équilibre extérieur.',
           'Sert à dater précisément une copie : citer « le modèle de Mundell-Fleming, '
           'développé par Fleming en 1962 et Mundell en 1963 » vaut mieux que « le modèle '
           'IS-LM ouvert », et rattache immédiatement le triangle d’incompatibilité à son '
           'origine analytique.'),
        ap('25', '7. La balance globale compare les transactions courantes et les mouvements autonomes de capitaux',
           'Ce que BP représente exactement : la balance globale',
           'C’est la précision la plus utile du chapitre, et celle qui évite le '
           'contresens le plus fréquent. La balance des paiements est équilibrée par '
           'construction comptable ; BP ne représente donc pas son équilibre, mais celui '
           'de la balance globale, somme du solde courant et des mouvements autonomes de '
           'capitaux. Le cours précise même ce que la présentation simplifiée laisse de '
           'côté : les opérations sur réserves officielles, certains dérivés et le compte '
           'de capital.',
           'À placer dès qu’une copie parle de « déficit de la balance des paiements » : '
           'écrire que la balance des paiements est toujours équilibrée et que le '
           'déséquilibre porte sur la balance globale est un signe de maîtrise, et '
           'conditionne tout le raisonnement sur les réserves de change.'),
        ap('25', '15. La pente de BP dépend de la mobilité internationale des capitaux',
           'La pente de BP : lire la mobilité des capitaux sur un graphique',
           'Le passage transforme une notion qualitative — l’ouverture financière — en '
           'une propriété géométrique : plus les capitaux sont mobiles, plus BP est '
           'horizontale, jusqu’au cas limite de la mobilité parfaite où elle se confond '
           'avec le taux d’intérêt mondial. À l’inverse, une BP verticale décrit une '
           'économie où l’équilibre extérieur ne dépend que du commerce.',
           'Utile pour justifier que les mêmes politiques n’aient pas eu les mêmes effets '
           'avant et après la globalisation financière : on relie l’horizontalisation de '
           'BP aux trois D de Bourguinat et à la fin de Bretton Woods, plutôt que '
           'd’invoquer un changement de doctrine.'),
        ap('25', '89. Le tableau de synthèse distingue quatre configurations',
           'Le tableau 2 × 2 de l’efficacité des politiques',
           'Le croisement du régime de change et de la mobilité des capitaux donne quatre '
           'cases et le résultat le plus mobilisable du chapitre : en mobilité parfaite, '
           'les changes fixes favorisent le budgétaire et neutralisent le monétaire, les '
           'changes flexibles font exactement l’inverse. Le cours accompagne le tableau '
           'de sa propre limite, les résultats n’étant nets que dans les cas extrêmes.',
           'C’est le squelette d’une partie entière : construire le plan sur les quatre '
           'cases, en traitant chacune par son mécanisme — sorties de capitaux et défense '
           'de la parité d’un côté, appréciation et exportations nettes de l’autre — '
           'plutôt que par l’affirmation du résultat.'),
    ],
)

# --------------------------------------------- n15-multiplicateur-budgetaire
dossier(
    'n15-multiplicateur-budgetaire',
    defi=(
        'Le multiplicateur mesure l’effet total sur le revenu national d’une variation '
        'initiale de la dépense. Le cours en donne la démonstration algébrique : la '
        'variation du revenu égale celle de la dépense multipliée par un sur un moins la '
        'propension à consommer, soit cinq pour une propension de 0,8 en économie fermée. '
        'En économie ouverte, les importations constituent une seconde fuite et le '
        'multiplicateur devient 1 / (1 − c + m) : il tombe aux alentours de deux ou deux '
        'et demi selon la propension à importer retenue, ce qui mesure le coût de '
        'l’ouverture pour une relance menée isolément.'
    ),
    expl=(
        'Le cours démontre le multiplicateur plutôt que de l’énoncer, et cette '
        'démonstration est ce qui permet d’en discuter les conditions. Le point de départ '
        'est l’identité du revenu : la variation du revenu national se décompose en '
        'variation de la consommation et variation de l’investissement. La seconde '
        'relation est comportementale : la variation de la consommation est '
        'proportionnelle à celle du revenu, selon la propension à consommer. En '
        'substituant, on obtient que la variation du revenu multipliée par un moins la '
        'propension à consommer égale la variation de l’investissement, donc que la '
        'variation du revenu égale celle de l’investissement multipliée par un sur un '
        'moins la propension à consommer. Avec une propension de 0,8, le multiplicateur '
        'vaut cinq en économie fermée, c’est-à-dire sans importations. Le mécanisme '
        'sous-jacent est intuitif : la dépense initiale devient un revenu pour quelqu’un, '
        'qui en consomme quatre-vingts pour cent, ce qui devient un revenu pour un autre, '
        'et ainsi de suite ; la série converge d’autant plus haut que la fuite par '
        'l’épargne est faible. Le cours applique ce raisonnement à la politique budgétaire '
        'en donnant la chaîne complète : hausse des dépenses publiques, hausse de la '
        'demande, hausse de l’investissement des entreprises, hausse du produit intérieur '
        'brut, ce dernier maillon mobilisant le principe de l’accélérateur. C’est '
        'précisément ce bouclage que Samuelson formalise en 1939 sous le nom '
        'd’oscillateur. Le point sur lequel le chapitre 5 de 2ᵉ année apporte le plus est '
        'celui de l’économie ouverte, qu’il traite en nommant la seconde fuite : la '
        'propension marginale à importer. Le raisonnement est le même que pour l’épargne '
        '— une part de chaque revenu distribué quitte le circuit national — mais la fuite '
        's’ajoute au lieu de se substituer, de sorte que le multiplicateur devient '
        '1 / (1 − c + m) et que sa valeur diminue d’autant plus que l’économie est ouverte. '
        'L’ordre de grandeur retenu est une division par deux ou plus. Le chapitre tire '
        'de cette formule trois conséquences qui en font tout l’intérêt. La première est '
        'que la relance d’un pays stimule l’activité de ses partenaires, puisque ce qui '
        'fuit chez l’un entre chez l’autre sous forme de demande. La deuxième en découle '
        'directement : l’interdépendance crée une tentation de passager clandestin, chacun '
        'ayant intérêt à bénéficier de la relance des autres sans en supporter le coût '
        'budgétaire, ce qui explique l’insuffisance chronique des relances isolées. La '
        'troisième est la conclusion de politique économique : la coordination '
        'internationale renforce l’efficacité des politiques de relance, parce qu’elle '
        'fait de la fuite de chacun la demande adressée à tous. Le cas historique est la '
        'relance française de 1981, dont le cours montre qu’une partie fuit vers les '
        'importations et qui débouche, par la contrainte extérieure et le Système '
        'monétaire européen, sur le tournant de la rigueur de 1983. La valeur du '
        'multiplicateur dépend enfin du point d’entrée dans le circuit : de '
        'Y(1 − c) = C₀ − cT + cF + I + G on tire kG = 1 / (1 − c) = 5 pour une dépense '
        'publique, kF = c / (1 − c) = 4 pour un transfert et kT = − c / (1 − c) = − 4 pour '
        'un prélèvement, avec c = 0,8 — une dépense publique de 100 est immédiatement une '
        'demande, un transfert de 100 passe d’abord par le revenu disponible dont 80 '
        'seulement sont consommés.'
    ),
    fix={
        'mec': {4: mec(
            'La fuite par l’importation',
            'En économie ouverte, une part de chaque revenu distribué se porte sur des '
            'produits étrangers et quitte le circuit national : c’est la propension '
            'marginale à importer, m. Elle s’ajoute à la fuite par l’épargne, de sorte '
            'que le dénominateur devient 1 − c + m et que le multiplicateur diminue '
            'd’autant plus que l’économie est ouverte. Le cours en tire l’ordre de '
            'grandeur d’une division par deux ou davantage par rapport au cas fermé.'
        )},
        'faits': {2: fait(
            'Le multiplicateur de l’économie ouverte s’écrit 1 / (1 − c + m) : la '
            'propension marginale à importer s’ajoute à l’épargne comme seconde fuite du '
            'circuit.',
            'L’écart avec le multiplicateur fermé mesure exactement le coût de '
            'l’ouverture pour une relance isolée, et explique pourquoi la même politique '
            'budgétaire n’a pas le même rendement dans une petite économie très ouverte '
            'et dans une grande économie peu ouverte.'
        )},
        'crit': {3: crit(
            'En économie ouverte, le multiplicateur est trop faible pour justifier une '
            'relance, l’essentiel de l’effet partant à l’étranger.',
            'L’objection que le cours chiffre lui-même en comparant le multiplicateur '
            'fermé et le multiplicateur ouvert.',
            'Le cours accorde la réduction mais en retourne la conséquence. D’abord '
            'l’effet subsiste : même divisé par deux, le multiplicateur reste supérieur à '
            'un, donc la dépense engendre davantage que son propre montant. Ensuite et '
            'surtout, la fuite de l’un est la demande adressée à l’autre : le cours '
            'montre que la relance d’un pays stimule l’activité de ses partenaires, et en '
            'tire que l’interdépendance crée une tentation de passager clandestin. La '
            'conclusion n’est donc pas l’abandon de la relance mais sa coordination, '
            'puisqu’une relance simultanée fait revenir à chacun, sous forme '
            'd’exportations, ce qu’il avait perdu en importations.'
        )},
    },
    sup={'faits': [3]},
    add={
        'mec': [
            mec('De la fuite à la coordination',
                'La propension à importer transforme un paramètre comptable en problème '
                'd’action collective. Si un pays relance seul, il supporte le coût '
                'budgétaire et cède une part de la demande créée à ses partenaires, qui '
                'en profitent sans contribuer : c’est la configuration du passager '
                'clandestin que le cours décrit explicitement. Si tous relancent '
                'ensemble, les fuites se compensent par les exportations réciproques et '
                'le multiplicateur effectif de chacun se rapproche de sa valeur en '
                'économie fermée. L’efficacité du budgétaire dépend donc d’une décision '
                'qui n’appartient à aucun gouvernement seul.'),
        ],
        'faits': [
            fait('La relance française de 1981 voit une partie de son effet fuir vers les '
                 'importations, ce qui creuse le déficit extérieur ; la contrainte du '
                 'Système monétaire européen transforme ce déficit en tension de change '
                 'et conduit au tournant de la rigueur de 1983.',
                 'C’est le cas d’école de la relance non coordonnée : il relie en une '
                 'seule séquence la formule du multiplicateur ouvert, la contrainte '
                 'extérieure et le choix du régime de change, et fournit l’exemple '
                 'historique attendu sur ce sujet.'),
        ],
    },
    ch=['26'],
    voisins=['n15-islm', 'n21-coordination-politiques'],
    apports=[
        ap('25', '61. La propension marginale à importer diminue le multiplicateur',
           'La seconde fuite, nommée et formalisée',
           'Le passage nomme le paramètre que les présentations rapides laissent '
           'implicite. L’importation n’est pas une soustraction opérée une fois sur la '
           'dépense initiale : c’est une fuite qui opère à chaque tour du circuit, au '
           'même titre que l’épargne, ce qui justifie qu’elle figure au dénominateur sous '
           'la forme 1 − c + m.',
           'Permet d’écrire la formule au lieu d’annoncer un chiffre, et de faire varier '
           'le résultat avec le degré d’ouverture : la même relance a un rendement '
           'différent en Belgique et aux États-Unis, ce qui est une réponse directe à '
           'tout sujet comparant les marges de manœuvre budgétaires.'),
        ap('25', '62. La relance d’un pays peut stimuler l’activité de ses partenaires commerciaux',
           'La fuite de l’un est la demande de l’autre',
           'Le chapitre renverse l’interprétation habituelle de la fuite : ce qui sort du '
           'circuit national entre dans celui des partenaires sous forme de demande '
           'adressée à leurs producteurs. La perte pour l’un est donc un gain pour '
           'l’autre, et l’effet n’est pas détruit, il est déplacé.',
           'Sert à éviter la conclusion fataliste. Dans une copie, c’est l’argument qui '
           'fait passer du constat — l’ouverture affaiblit la relance — à la question '
           'utile : à quelles conditions institutionnelles la relance retrouve-t-elle son '
           'efficacité ?'),
        ap('25', '63. L’interdépendance crée une tentation de passager clandestin',
           'Le multiplicateur ouvert comme problème d’action collective',
           'Le passage requalifie la question : si chacun bénéficie de la relance des '
           'autres sans en payer le coût budgétaire, la relance est un bien dont la '
           'production collective est sous-optimale. On retrouve la structure du passager '
           'clandestin et de l’équilibre de Nash sous-optimal, appliquée cette fois à la '
           'politique conjoncturelle.',
           'Fait le pont entre l’ensemble 15 et le chapitre sur la gouvernance mondiale : '
           'c’est le même raisonnement que pour les biens publics mondiaux, ce qui permet '
           'de mobiliser le multiplicateur ouvert dans un sujet sur la coopération '
           'internationale.'),
        ap('25', '64. La coordination internationale peut renforcer l’efficacité des politiques de relance',
           'La réponse : relancer ensemble',
           'Le chapitre tire la conséquence normative du mécanisme précédent. Une relance '
           'simultanée des partenaires fait revenir à chacun, par ses exportations, la '
           'demande qu’il avait perdue par ses importations : le multiplicateur effectif '
           'de chacun remonte vers sa valeur en économie fermée.',
           'C’est la conclusion à viser sur tout sujet du type « une politique de relance '
           'est-elle encore possible dans une économie ouverte ? » : non pas isolément, '
           'oui collectivement — ce qui déplace le problème vers la capacité des États à '
           'se coordonner.'),
        ap('25', '49. La relance française de 1981 illustre les difficultés d’une politique nationale non coordonnée',
           'Le cas français de 1981-1983',
           'Le chapitre déroule la séquence complète : relance isolée, fuite vers les '
           'importations, dégradation du solde extérieur, tension sur le franc dans le '
           'Système monétaire européen, dévaluations successives, puis tournant de la '
           'rigueur de 1983 qui manifeste la priorité donnée à l’équilibre extérieur sur '
           'l’équilibre interne.',
           'L’exemple historique de référence sur le multiplicateur ouvert. Il a '
           'l’avantage de relier la formule à un arbitrage politique daté, ce qui permet '
           'de conclure sur la hiérarchie des objectifs plutôt que sur un chiffre.'),
    ],
)

# ---------------------------------------------------------- n15-policy-mix
dossier(
    'n15-policy-mix',
    defi=(
        'Le cours définit le policy mix en une phrase : s’il y a une articulation de la '
        'politique budgétaire et de la politique monétaire, on parle de policy mix. Le '
        'chapitre 5 de 2ᵉ année lui donne sa règle de composition, le principe '
        'd’affectation formulé par Mundell en 1963 : chaque instrument doit être affecté '
        'à l’objectif pour lequel il possède l’efficacité relative la plus grande, le '
        'budgétaire à l’équilibre interne et le monétaire à l’équilibre externe.'
    ),
    expl=(
        'Le cours de première année pose la définition dans la typologie des politiques '
        'publiques : les politiques conjoncturelles, de court terme, comprennent la '
        'politique monétaire ou budgétaire et la politique fiscale, et s’il y a une '
        'articulation de la politique budgétaire et de la politique monétaire, on parle '
        'de policy mix. Il fournit les deux instruments. Côté budgétaire, les politiques '
        'conjoncturelles utilisent le budget des administrations publiques pour soutenir '
        'ou freiner la demande, avec un effet mesuré par le multiplicateur. Côté '
        'monétaire, la banque centrale modifie ses taux directeurs, ce qui influence le '
        'marché interbancaire, les taux bancaires, le coût du crédit, la demande de '
        'financement, la création monétaire, la demande globale et l’inflation. Il donne '
        'un exemple de combinaison restrictive dans sa définition de l’austérité — l’État '
        'réduit les dépenses et les taux d’intérêt augmentent — et un cas où la '
        'combinaison devient nécessaire parce qu’un instrument est bloqué : en trappe à '
        'liquidité, baisser encore les taux ne suffit plus et l’instrument budgétaire '
        'conserve seul une prise directe sur la demande. Mais c’est le chapitre 5 de '
        '2ᵉ année qui donne au policy mix sa véritable grammaire, en trois temps. Premier '
        'temps, la règle de composition. Robert Mundell développe en 1963 le principe '
        'd’affectation des instruments : les autorités poursuivent plusieurs objectifs '
        'mais disposent d’un nombre limité d’instruments, et chaque instrument doit donc '
        'être affecté à l’objectif pour lequel son efficacité relative est la plus grande, '
        'faute de quoi les politiques deviennent contradictoires, amplifient les '
        'déséquilibres et rendent les ajustements instables. Comme la politique budgétaire '
        'agit directement sur la demande globale et la politique monétaire sur les taux '
        'd’intérêt et donc sur les mouvements de capitaux, la règle affecte le budgétaire '
        'à l’équilibre interne et le monétaire à l’équilibre externe. Deuxième temps, les '
        'quatre combinaisons qui en résultent, obtenues en croisant la situation interne '
        'et la situation externe : sous-emploi avec excédent extérieur appelle deux '
        'politiques expansionnistes ; inflation avec déficit extérieur appelle deux '
        'politiques restrictives ; mais sous-emploi avec déficit extérieur exige un '
        'budgétaire expansionniste et un monétaire restrictif, et inflation avec excédent '
        'l’inverse exact. Ce sont ces deux dernières configurations, les dilemmes, qui '
        'justifient l’existence même d’un policy mix : lorsque les deux objectifs '
        'commandent des orientations opposées, seule la séparation des instruments permet '
        'de les poursuivre ensemble. Le cours avertit toutefois que cette affectation '
        'relève d’un cadre théorique particulier et ne décrit pas les mandats juridiques '
        'des banques centrales contemporaines, la BCE ayant pour objectif principal la '
        'stabilité des prix. Troisième temps, le cas européen, que le modèle de '
        'Mundell-Fleming éclaire précisément parce qu’il faut y raisonner à deux échelles. '
        'Pour un État membre pris isolément, le change est irrévocablement fixe vis-à-vis '
        'de ses partenaires et les capitaux sont parfaitement mobiles : la politique '
        'monétaire nationale n’existe plus, et le budgétaire national devient l’instrument '
        'essentiel, tout en étant encadré par les critères de Maastricht. Pour la zone '
        'prise comme un bloc, le change est flexible vis-à-vis du reste du monde, '
        'configuration dans laquelle le monétaire est au contraire très efficace. Le '
        'policy mix européen est donc structurellement dissymétrique : une politique '
        'monétaire unique face à des politiques budgétaires nationales dispersées, sans '
        'budget fédéral de taille comparable, et confrontée à une hétérogénéité qui rend '
        'un taux unique trop restrictif pour les uns et trop accommodant pour les autres. '
        'Restent enfin les deux difficultés d’articulation que le cours de première année '
        'signalait : l’indépendance de la banque centrale, qui veut que les deux autorités '
        'ne soient pas commandées par la même volonté, et la confusion des rôles, que le '
        'cours range parmi les fortes limites de l’hélicoptère monétaire.'
    ),
    add={
        'mec': [
            mec('Le principe d’affectation : un instrument, un objectif',
                'La règle de Mundell part d’une contrainte de comptage : il faut au moins '
                'autant d’instruments que d’objectifs. Elle ajoute un critère '
                'd’attribution, l’efficacité relative. La politique budgétaire agissant '
                'directement sur la demande globale et la politique monétaire sur les '
                'taux d’intérêt donc sur les mouvements de capitaux, le budgétaire va à '
                'l’équilibre interne et le monétaire à l’équilibre externe. Une mauvaise '
                'affectation ne se contente pas d’être inefficace : le cours précise '
                'qu’elle peut rendre les ajustements instables.'),
            mec('Les deux dilemmes qui justifient l’articulation',
                'Croiser équilibre interne et équilibre externe donne quatre situations. '
                'Deux sont confortables, parce que les deux objectifs commandent la même '
                'orientation : sous-emploi avec excédent extérieur appelle deux politiques '
                'expansionnistes, inflation avec déficit extérieur deux politiques '
                'restrictives. Les deux autres sont des dilemmes : sous-emploi avec '
                'déficit extérieur impose un budgétaire expansionniste et un monétaire '
                'restrictif, inflation avec excédent l’inverse. C’est là que le policy mix '
                'cesse d’être un renforcement mutuel pour devenir une division du travail '
                'entre deux instruments tirant en sens contraire.'),
            mec('Le policy mix européen, dissymétrique par construction',
                'La zone euro combine une politique monétaire unique et des politiques '
                'budgétaires restées nationales, sans budget commun de taille comparable. '
                'Chaque État membre se trouve dans la configuration changes fixes et '
                'capitaux mobiles, où le monétaire est indisponible et le budgétaire '
                'décisif — mais encadré par les critères de Maastricht. La zone prise '
                'comme un bloc se trouve dans la configuration inverse. L’articulation ne '
                'se joue donc pas entre deux autorités d’un même pays, mais entre une '
                'autorité monétaire supranationale et dix-neuf autorités budgétaires.'),
        ],
        'aut': [
            aut('Robert Mundell',
                'Chaque instrument doit être affecté à l’objectif pour lequel il possède '
                'l’efficacité relative la plus importante.',
                'Le cours date de 1963 ce principe d’affectation et en déduit la '
                'répartition : la politique budgétaire à l’équilibre interne, parce '
                'qu’elle agit directement sur la demande globale ; la politique monétaire '
                'à l’équilibre externe, parce qu’elle agit sur les taux d’intérêt et donc '
                'sur les mouvements internationaux de capitaux. Il en tire quatre '
                'combinaisons selon la situation interne et externe, et avertit que cette '
                'affectation est un cadre théorique et non la description des mandats '
                'juridiques actuels — la BCE ayant pour objectif principal la stabilité '
                'des prix.'),
        ],
        'faits': [
            fait('La règle de Mundell donne quatre combinaisons : sous-emploi et excédent, '
                 'deux politiques expansionnistes ; inflation et excédent, budgétaire '
                 'restrictif et monétaire expansionniste ; sous-emploi et déficit, '
                 'budgétaire expansionniste et monétaire restrictif ; inflation et '
                 'déficit, deux politiques restrictives.',
                 'Le tableau fournit une grille complète : il permet de qualifier '
                 'n’importe quelle situation conjoncturelle et d’en déduire le policy mix '
                 'attendu, au lieu de discuter abstraitement de la coordination.'),
            fait('Le cours avertit que l’affectation du monétaire à l’équilibre externe '
                 'relève d’un cadre théorique particulier et ne décrit pas les missions '
                 'juridiques des banques centrales contemporaines : la BCE a pour '
                 'objectif principal la stabilité des prix.',
                 'La réserve est indispensable en dissertation : elle évite de présenter '
                 'la règle de Mundell comme la description du policy mix réel, et ouvre '
                 'au contraire la discussion sur l’écart entre le cadre théorique et les '
                 'mandats institutionnels.'),
        ],
        'diss': [
            diss('Sujet du type « Le policy mix est-il possible dans la zone euro ? »',
                 'Il faut d’abord établir que la question se pose en des termes '
                 'particuliers, parce que la zone euro doit être analysée à deux échelles. '
                 'Pour un État membre, le change est irrévocablement fixe à l’égard de ses '
                 'partenaires et les capitaux sont parfaitement mobiles : le modèle de '
                 'Mundell-Fleming prédit que la politique monétaire y est inefficace, et '
                 'de fait elle n’existe plus comme instrument national. Il ne reste donc '
                 'que le budgétaire, lui-même encadré par les critères de Maastricht, '
                 'trois pour cent de déficit et soixante pour cent de dette. Pour la zone '
                 'prise comme un bloc, le change est flexible et la politique monétaire '
                 'redevient très efficace, mais elle est unique. Le policy mix européen '
                 'n’articule donc pas deux instruments détenus par la même autorité : il '
                 'articule une politique monétaire supranationale et des politiques '
                 'budgétaires nationales dispersées, sans budget fédéral de taille '
                 'comparable à celle des budgets nationaux. Trois difficultés en '
                 'découlent. L’hétérogénéité d’abord : un taux unique est nécessairement '
                 'trop restrictif pour les économies en bas de cycle et trop accommodant '
                 'pour celles en haut de cycle. La coordination ensuite : rien ne garantit '
                 'que la somme des orientations budgétaires nationales soit celle que la '
                 'situation de la zone appellerait, et chacune a intérêt à bénéficier de '
                 'la relance des autres. La séquence de crise enfin, que le cours '
                 'illustre par les crises européennes. On conclut que le policy mix '
                 'européen est possible mais structurellement dissymétrique, et que les '
                 'propositions d’approfondissement — capacité budgétaire commune, dette '
                 'émise en commun — visent précisément à rétablir la symétrie que le '
                 'modèle de Mundell-Fleming suppose.',
                 'Le raisonnement vaut parce qu’il ne reproche pas à la zone euro de mal '
                 'coordonner : il montre que l’asymétrie est inscrite dans l’architecture, '
                 'une autorité monétaire face à plusieurs autorités budgétaires, et que le '
                 'remède doit donc être institutionnel et non seulement comportemental.',
                 'La séparation des instruments décrite par le cours : politique monétaire '
                 'commune confiée à la BCE, politiques budgétaires demeurées nationales et '
                 'encadrées par les critères de Maastricht.'),
        ],
    },
    ch=['25'],
    voisins=['n15-islm', 'n21-uem', 'n21-chocs-asymetriques'],
    apports=[
        ap('25', '101. La règle de Mundell : affecter chaque instrument à l’objectif pour lequel il est le plus efficace',
           'Le principe d’affectation (Mundell, 1963)',
           'Le chapitre donne au policy mix ce qui lui manquait : une règle de '
           'composition. Articuler deux instruments ne consiste pas à les orienter dans '
           'le même sens, mais à attribuer chacun à l’objectif pour lequel son efficacité '
           'relative est la plus grande, sous peine de politiques contradictoires et '
           'd’ajustements instables.',
           'À mobiliser comme définition de second niveau : après avoir rappelé que le '
           'policy mix est l’articulation des deux politiques, énoncer le principe '
           'd’affectation donne immédiatement un critère pour juger une combinaison '
           'observée, au lieu de se contenter de la décrire.'),
        ap('25', '105. La règle de Mundell permet de définir quatre combinaisons de politiques économiques',
           'Les quatre combinaisons, dont deux dilemmes',
           'Le croisement de la situation interne et de la situation externe produit une '
           'grille complète. Deux configurations appellent des politiques de même sens, '
           'deux autres des politiques de sens opposé — sous-emploi avec déficit '
           'extérieur, inflation avec excédent. Ce sont précisément ces dilemmes qui '
           'rendent nécessaire la séparation des instruments.',
           'Sert de plan tout fait pour un sujet sur la coordination des politiques : '
           'traiter d’abord les cas sans dilemme, où l’articulation renforce, puis les cas '
           'avec dilemme, où elle arbitre. L’exemple attendu du second cas est la France '
           'de 1981-1983.'),
        ap('25', '92. La politique monétaire est commune tandis que les politiques budgétaires demeurent nationales',
           'La dissymétrie fondatrice du policy mix européen',
           'Le passage nomme la particularité institutionnelle de la zone euro : une '
           'autorité monétaire unique face à des autorités budgétaires restées nationales. '
           'Le policy mix n’y est donc pas l’affaire d’un gouvernement et de sa banque '
           'centrale, mais d’une coordination entre niveaux de décision différents.',
           'C’est l’argument central de tout sujet sur les politiques économiques '
           'européennes : la difficulté n’est pas un défaut de volonté mais une '
           'architecture, ce qui permet d’enchaîner sur les propositions de capacité '
           'budgétaire commune.'),
        ap('25', '98. L’hétérogénéité économique rend difficile la conduite d’une politique monétaire unique',
           'Un taux unique pour des cycles divergents',
           'Le chapitre explique pourquoi l’unicité du taux directeur pose problème : les '
           'économies de la zone n’étant pas au même point de leur cycle, le même taux est '
           'trop restrictif pour les unes et trop accommodant pour les autres. La '
           'politique monétaire commune ne peut donc pas jouer le rôle d’ajustement que la '
           'règle de Mundell lui assigne.',
           'À articuler avec les chocs asymétriques : l’hétérogénéité explique pourquoi la '
           'charge de l’ajustement retombe sur le budgétaire national, alors même que '
           'celui-ci est encadré par les règles européennes — c’est le nœud du sujet.'),
    ],
)

# --------------------------------------------------- n15-politique-monetaire
dossier(
    'n15-politique-monetaire',
    expl=(
        'Le cours organise la politique monétaire par objectifs, puis par instruments, '
        'puis par canaux de transmission, et cette architecture en fait un dossier '
        'directement mobilisable. Les objectifs sont au nombre de trois. L’objectif '
        'traditionnel est la stabilité des prix, objectif central des banques centrales '
        'modernes, avec pour logique que si la création monétaire et le crédit progressent '
        'trop rapidement par rapport à la production, des tensions inflationnistes '
        'apparaissent ; le repère de la zone euro est une inflation autour de deux pour '
        'cent à moyen terme. Le second objectif est le soutien de la croissance : baisse '
        'des taux, hausse de l’investissement des entreprises, hausse de la consommation '
        'des ménages, hausse de la demande globale ; mais le cours signale aussitôt le '
        'dilemme classique, relancer l’activité ou maîtriser l’inflation. Le troisième '
        'objectif, devenu essentiel depuis la crise de 2008, est la stabilité financière : '
        'éviter les crises bancaires, les paniques de liquidité, le blocage du crédit, les '
        'faillites systémiques et les emballements spéculatifs, avec pour fonctions '
        'associées le prêteur en dernier ressort, le soutien à la liquidité du système '
        'bancaire et la prévention du risque systémique — au prix d’un risque d’aléa '
        'moral. Les instruments conventionnels reposent sur trois taux directeurs, le taux '
        'de facilité de dépôt qui constitue le taux plancher, le taux de facilité de prêt '
        'et le taux de refinancement. Les canaux de transmission sont énumérés : le canal '
        'du crédit bancaire d’abord, mais aussi le canal du prix des actifs, le canal des '
        'anticipations ou forward guidance, et le canal du taux de change. Lorsque ces '
        'instruments ne suffisent plus, en trappe à liquidité, le cours passe aux '
        'politiques non conventionnelles — rachat massif de titres, modification de la '
        'composition du bilan, taux négatifs — dont il fixe la limite principale, le '
        'risque d’aléa moral. Les chapitres 5, 6 et 7 de 2ᵉ année ajoutent la dimension '
        'qui manquait, celle de l’économie ouverte, et ils ne l’ajoutent pas comme une '
        'nuance mais comme une condition d’existence de l’instrument. Le chapitre 5 '
        'établit d’abord, par le modèle de Mundell-Fleming, que l’efficacité de la '
        'politique monétaire dépend entièrement du régime de change lorsque les capitaux '
        'sont mobiles. En changes flexibles, elle est très efficace parce qu’elle agit '
        'deux fois : la baisse du taux stimule directement l’investissement, et les '
        'sorties de capitaux qu’elle provoque déprécient la monnaie, ce qui améliore les '
        'exportations nettes et déplace encore IS vers la droite. En changes fixes, elle '
        'est au contraire inefficace : les sorties de capitaux obligent la banque centrale '
        'à vendre des devises pour défendre la parité, donc à détruire la monnaie qu’elle '
        'venait de créer, et LM revient à sa position initiale. Le chapitre 6 montre '
        'ensuite que le canal du taux de change est une arme à double tranchant, par la '
        'notion de peur du flottement : une appréciation pénalise les exportateurs, mais '
        'une dépréciation alourdit les dettes libellées en devises, de sorte que les '
        'autorités répugnent à laisser la monnaie varier dans les deux sens. Le chapitre 8 '
        'radicalise enfin le diagnostic avec Hélène Rey : la mobilité des capitaux '
        'transmet le cycle financier mondial au crédit domestique, de sorte que '
        'l’autonomie monétaire est limitée y compris en changes flottants — le trilemme se '
        'réduit alors à un dilemme entre mobilité des capitaux et autonomie monétaire, et '
        'le contrôle ciblé des flux redevient un instrument prudentiel légitime.'
    ),
    add={
        'mec': [
            mec('Le double canal en changes flexibles',
                'Avec des capitaux parfaitement mobiles et un change flexible, une '
                'expansion monétaire produit deux effets qui s’additionnent. Le premier '
                'est interne : la baisse du taux d’intérêt soutient l’investissement et la '
                'consommation. Le second est externe : le différentiel de taux provoque '
                'des sorties de capitaux, la monnaie se déprécie, les exportations nettes '
                's’améliorent et la courbe IS se déplace à son tour vers la droite. '
                'L’ajustement du change amplifie donc la politique monétaire au lieu de la '
                'contrarier : c’est la case la plus favorable du tableau de '
                'Mundell-Fleming.'),
            mec('La neutralisation en changes fixes',
                'Le même choc, en changes fixes, s’annule. La baisse du taux fait sortir '
                'les capitaux et exerce une pression à la dépréciation ; pour tenir la '
                'parité, la banque centrale vend des devises contre sa propre monnaie, ce '
                'qui réduit la base monétaire et ramène LM à son point de départ. '
                'L’instrument n’est pas affaibli, il est consommé par la défense de la '
                'parité — d’où la conclusion du triangle d’incompatibilité.'),
            mec('La peur du flottement, ou le canal du change bloqué dans les deux sens',
                'Le canal du taux de change ne fonctionne librement que si les autorités '
                'acceptent les variations qu’il implique. Or une appréciation pénalise les '
                'exportateurs et une dépréciation alourdit les dettes en devises : les '
                'autorités sont donc incitées à intervenir dans les deux cas. Cette peur '
                'du flottement explique le maintien de nombreux régimes d’ancrage '
                'officiellement flottants, et réduit en pratique la marge que le '
                'flottement était censé restituer.'),
        ],
        'faits': [
            fait('Selon le tableau de synthèse du chapitre 5, la politique monétaire est '
                 'inefficace en changes fixes avec forte mobilité des capitaux, et très '
                 'efficace en changes flexibles avec forte mobilité.',
                 'Le contraste établit que l’efficacité de l’instrument monétaire n’est pas '
                 'une propriété technique mais une conséquence du régime de change : '
                 'choisir un régime, c’est décider si l’on disposera ou non d’une politique '
                 'monétaire.'),
        ],
        'diss': [
            diss('Sujet du type « Une banque centrale est-elle encore autonome dans une '
                 'économie financièrement ouverte ? »',
                 'La réponse se construit en trois degrés d’exigence croissante. Premier '
                 'degré, le triangle d’incompatibilité : avec des capitaux mobiles, '
                 'l’autonomie monétaire suppose de renoncer à la fixité du change, et le '
                 'modèle de Mundell-Fleming en donne le mécanisme — en changes fixes, la '
                 'défense de la parité consomme exactement l’expansion monétaire décidée. '
                 'Deuxième degré, la peur du flottement : même les pays officiellement '
                 'flottants répugnent à laisser varier leur monnaie, parce qu’une '
                 'appréciation pénalise les exportateurs et qu’une dépréciation alourdit '
                 'les dettes en devises ; l’autonomie formelle n’est donc pas toujours '
                 'exercée. Troisième degré, et c’est le plus fort, Hélène Rey montre en '
                 '2015 que la mobilité des capitaux transmet le cycle financier mondial au '
                 'crédit domestique, de sorte que l’autonomie est limitée y compris en '
                 'changes flottants : le trilemme devient un dilemme entre mobilité des '
                 'capitaux et autonomie monétaire. On en tire la conséquence pratique que '
                 'le cours retient : le contrôle ciblé des flux de capitaux redevient un '
                 'instrument prudentiel, Gita Gopinath admettant en 2019 qu’il peut servir '
                 'à limiter l’accumulation de dette lorsque les financements étrangers '
                 'sont trop faciles. On conclut que l’autonomie n’est pas une propriété '
                 'juridique du mandat mais une capacité variable, dont le degré dépend du '
                 'statut international de la monnaie.',
                 'Le raisonnement progresse par resserrement : chaque degré restreint '
                 'davantage l’autonomie, ce qui évite la réponse binaire et montre que la '
                 'question du régime de change ne suffit pas à épuiser le problème.',
                 'Les instruments préventifs cités par le cours : réserve obligatoire non '
                 'rémunérée au Chili et en Colombie, taxation des flux entrants au Brésil '
                 'à partir de 2009, plafonds macroprudentiels sur les dettes en devises.'),
        ],
    },
    ch=['27', '28'],
    voisins=['n15-islm', 'n20-changes-fixes-flottants'],
    apports=[
        ap('25', '76. En changes flexibles et avec une parfaite mobilité des capitaux, la politique monétaire devient très efficace',
           'Le double canal du monétaire en changes flexibles',
           'Le chapitre décompose l’enchaînement en quatre étapes : déplacement de LM, '
           'baisse du taux, sorties de capitaux et dépréciation, puis déplacement de IS '
           'par les exportations nettes. L’ajustement du change ne contrarie pas la '
           'politique monétaire, il l’amplifie.',
           'C’est le mécanisme à écrire plutôt que d’affirmer que « le flottement rend la '
           'politique monétaire efficace » : détailler les quatre maillons montre que '
           'l’efficacité vient de l’addition d’un canal interne et d’un canal externe.'),
        ap('25', '69. La défense de la parité annule l’expansion monétaire initiale',
           'Pourquoi le monétaire est neutralisé en changes fixes',
           'Le passage donne l’opération précise qui détruit l’effet recherché : pour '
           'tenir la parité, la banque centrale vend des devises contre sa monnaie, ce qui '
           'réduit la base monétaire et ramène LM à sa position de départ. Le résultat '
           'n’est pas un affaiblissement mais une annulation.',
           'À citer dès qu’un sujet porte sur la contrainte qu’un ancrage fait peser sur '
           'la politique monétaire : c’est la démonstration du triangle d’incompatibilité, '
           'préférable à son énoncé.'),
        ap('26', '17. Calvo et Reinhart (2002) : la peur du flottement explique le maintien de nombreux régimes d’ancrage',
           'La peur du flottement',
           'Le chapitre explique pourquoi le canal du taux de change est bloqué dans les '
           'deux sens : l’appréciation pénalise les exportateurs, la dépréciation alourdit '
           'les dettes en devises et alimente l’inflation importée. Les autorités '
           'interviennent donc même lorsqu’elles ont officiellement adopté le flottement.',
           'Permet de nuancer la case « changes flexibles » du tableau de Mundell-Fleming : '
           'l’efficacité théorique du monétaire suppose que les autorités acceptent les '
           'variations de change, ce que l’observation dément largement pour les économies '
           'émergentes.'),
        ap('28', 'Hélène Rey (2015) : Du trilemme au dilemme',
           'Du trilemme au dilemme',
           'C’est la restriction la plus forte apportée à l’autonomie monétaire. La '
           'mobilité des capitaux transmet les variations des taux étrangers et de '
           'l’appétit pour le risque au crédit domestique, de sorte que l’autonomie est '
           'limitée y compris en changes flottants : le choix ne porte plus sur deux '
           'sommets parmi trois, mais sur un seul couple, mobilité des capitaux ou '
           'autonomie monétaire.',
           'À réserver pour le dépassement, en troisième partie : après avoir exposé le '
           'trilemme puis la peur du flottement, Rey permet de conclure que le flottement '
           'ne restitue pas l’autonomie promise, ce qui justifie le retour des contrôles '
           'ciblés comme instrument prudentiel.'),
    ],
)

# ------------------------------------------------- n15-contrainte-exterieure
dossier(
    'n15-contrainte-exterieure',
    defi=(
        'La contrainte extérieure désigne l’ensemble des limites que l’insertion '
        'internationale impose aux politiques nationales. Le cours lui donne quatre '
        'contenus : le triangle de Mundell, qui interdit de combiner libre circulation des '
        'capitaux, autonomie monétaire et change stable ; le dilemme entre équilibre '
        'interne et équilibre externe, que le modèle de Mundell-Fleming formalise et que '
        'la France de 1981-1983 illustre ; la dépendance des pays périphériques renforcée '
        'par la détérioration des termes de l’échange ; et la limite de la souveraineté '
        'économique dans une économie interdépendante.'
    ),
    expl=(
        'Le cours aborde la contrainte extérieure par quatre voies qui correspondent à '
        'quatre chapitres, et leur rapprochement en donne la portée complète. La première '
        'voie est monétaire : le triangle de Mundell, formulé dans les années soixante, '
        'énonce que la libre circulation des capitaux, l’autonomie de la politique '
        'monétaire et la stabilité des taux de change sont trois objectifs souhaitables '
        'dont on ne peut retenir que deux. Si un pays veut l’autonomie monétaire et la '
        'liberté des capitaux, il doit laisser flotter sa monnaie, comme les États-Unis ; '
        's’il veut la stabilité du change et la liberté des capitaux, il doit renoncer à '
        'son autonomie monétaire. La deuxième voie est macroéconomique, et c’est celle que '
        'le chapitre 5 de 2ᵉ année apporte : la contrainte extérieure y devient un '
        'dilemme formalisé, non une impossibilité abstraite. Les autorités poursuivent '
        'deux objectifs, l’équilibre interne — un revenu proche du plein emploi sans '
        'tensions inflationnistes — et l’équilibre externe, soit l’équilibre de la balance '
        'globale. Le croisement des deux fait apparaître quatre situations, dont deux sont '
        'des dilemmes véritables : le sous-emploi avec déficit extérieur, où relancer '
        'aggrave le déficit, et l’inflation avec excédent extérieur, où freiner renforce '
        'l’excédent. Jacques Généreux en donne une lecture simplifiée en comparant le '
        'revenu de plein emploi au revenu qui équilibre les transactions courantes : dans '
        'une économie structurellement déficitaire, le plein emploi aggrave '
        'mécaniquement le déficit courant, ce qui est la définition même d’une contrainte. '
        'L’illustration historique est française : la relance de 1981, dont une partie '
        'fuit vers les importations, creuse le déficit extérieur, que le Système monétaire '
        'européen transforme en tension de change ; le tournant de la rigueur de 1983 '
        'manifeste alors la priorité accordée à l’équilibre extérieur, avec des '
        'conséquences économiques et politiques durables. La troisième voie est '
        'commerciale et se trouve dans le chapitre sur le développement : les économies '
        'périphériques exportent des produits primaires et importent des produits '
        'industriels, de sorte que la détérioration des termes de l’échange renforce leur '
        'contrainte extérieure et leur dépendance au centre — en 1953 un tracteur valait '
        'quatre tonnes de café, quatre-vingts tonnes en 1975. La quatrième voie est '
        'politique : un pays totalement souverain prendrait ses décisions sans contrainte '
        'extérieure, mais dans une économie mondialisée l’indépendance absolue est '
        'irréaliste, d’où la notion plus nuancée d’autonomie stratégique. À ces quatre '
        'voies, les chapitres 6 et 8 ajoutent une restriction décisive : le flottement '
        'ne supprime pas la contrainte. Le Japon, en changes flexibles, continue de subir '
        'les dilemmes, et Hélène Rey montre en 2015 que la mobilité des capitaux transmet '
        'le cycle financier mondial au crédit domestique, ce qui ramène le trilemme à un '
        'dilemme entre mobilité des capitaux et autonomie monétaire. La contrainte '
        'extérieure n’est donc pas un héritage des changes fixes : elle change de forme '
        'avec le régime, elle ne disparaît pas avec lui.'
    ),
    add={
        'mec': [
            mec('Le dilemme entre équilibre interne et équilibre externe',
                'La contrainte prend sa forme la plus opératoire lorsqu’on croise deux '
                'objectifs poursuivis simultanément. Quatre situations apparaissent, dont '
                'deux posent un problème réel : le sous-emploi avec déficit extérieur, où '
                'la relance nécessaire à l’emploi creuse le déficit par les importations ; '
                'et l’inflation avec excédent, où la rigueur nécessaire aux prix renforce '
                'l’excédent. Dans ces deux cas, l’instrument qui résout un objectif dégrade '
                'l’autre : la contrainte extérieure n’est pas une interdiction, c’est un '
                'arbitrage imposé.'),
            mec('Le revenu de plein emploi contre le revenu d’équilibre extérieur',
                'Jacques Généreux simplifie l’analyse en raisonnant sur la seule balance '
                'des transactions courantes et en comparant deux niveaux de revenu : celui '
                'qui assure le plein emploi et celui qui équilibre les transactions '
                'courantes. Lorsque le second est inférieur au premier, l’économie est '
                'structurellement déficitaire et le plein emploi aggrave mécaniquement le '
                'déficit courant. La contrainte extérieure devient alors mesurable comme '
                'un écart, et non comme une impression.'),
        ],
        'faits': [
            fait('La relance française de 1981 voit une partie de son effet fuir vers les '
                 'importations ; le déficit extérieur devient une tension de change dans '
                 'le Système monétaire européen, et le tournant de la rigueur de 1983 '
                 'manifeste la priorité accordée à l’équilibre extérieur.',
                 'C’est le cas d’école de la contrainte extérieure dans un pays avancé : '
                 'il montre qu’elle n’oblige pas à renoncer à toute politique, mais '
                 'qu’elle impose un ordre entre les objectifs, avec des conséquences '
                 'économiques et politiques durables.'),
        ],
    },
    ch=['25'],
    voisins=['n15-policy-mix', 'n20-desequilibres-mondiaux'],
    apports=[
        ap('25', '39. Le croisement des équilibres interne et externe fait apparaître quatre situations',
           'Les quatre situations, et les deux dilemmes',
           'Le chapitre transforme la contrainte extérieure en tableau. En croisant '
           'sous-emploi ou inflation d’un côté, déficit ou excédent de l’autre, il isole '
           'les deux configurations où les objectifs commandent des politiques opposées. '
           'La contrainte cesse d’être une notion vague pour devenir la caractérisation '
           'd’une situation précise.',
           'Permet de qualifier un cas avant de le discuter : avant d’affirmer qu’un pays '
           'subit la contrainte extérieure, situer sa position dans le tableau. Un pays en '
           'sous-emploi avec excédent, comme l’Allemagne d’après-crise, ne la subit pas '
           'au même titre qu’un pays en sous-emploi avec déficit.'),
        ap('25', '44. Jacques Généreux simplifie l’analyse en raisonnant sur la balance des transactions courantes',
           'Généreux : mesurer la contrainte par un écart de revenus',
           'La simplification consiste à comparer le revenu de plein emploi et le revenu '
           'qui équilibre les transactions courantes. Si le second est inférieur, '
           'l’économie est structurellement déficitaire : atteindre le plein emploi '
           'implique un déficit courant. La contrainte devient un écart chiffrable entre '
           'deux niveaux de revenu.',
           'Donne une définition rigoureuse à opposer aux usages approximatifs du terme. '
           'En dissertation, c’est l’outil qui permet de distinguer un déficit conjoncturel '
           'd’une contrainte structurelle, donc de hiérarchiser les remèdes : relance '
           'coordonnée dans un cas, montée en gamme et politique d’offre dans l’autre.'),
        ap('25', '53. Le tournant de la rigueur de 1983 manifeste la priorité accordée à l’équilibre extérieur',
           '1983 : l’arbitrage rendu visible',
           'Le chapitre montre que la contrainte extérieure ne se manifeste pas comme une '
           'impossibilité technique mais comme une décision politique : abandonner la '
           'relance pour tenir la parité, c’est choisir l’équilibre externe contre '
           'l’équilibre interne. Le cours souligne les conséquences durables de ce choix.',
           'Exemple à privilégier sur tout sujet opposant souveraineté et ouverture : il '
           'documente un arbitrage réel, daté, et dont les effets politiques se prolongent, '
           'ce qui est plus convaincant qu’une référence générale à la mondialisation.'),
        ap('25', '58. Les changes flexibles ne font pas disparaître toutes les contraintes extérieures',
           'Le flottement ne supprime pas la contrainte',
           'Le chapitre corrige frontalement l’idée reçue selon laquelle le passage aux '
           'changes flexibles aurait libéré les politiques nationales. Il montre, en '
           'prenant l’exemple du Japon, que les dilemmes persistent en régime flottant, la '
           'variation du change créant ses propres contraintes au lieu de les abolir.',
           'Argument de nuance indispensable : il interdit de conclure une dissertation '
           'par « il suffit de laisser flotter ». À combiner avec Hélène Rey pour montrer '
           'que la contrainte s’est déplacée du change vers le cycle financier mondial.'),
    ],
)

# ---------------------------------------------------- n15-soutenabilite-dette
dossier(
    'n15-soutenabilite-dette',
    court='Ce n’est pas le niveau de la dette qui compte, mais ce qu’elle finance et comment elle est financée',
    expl=(
        'Le cours construit la soutenabilité dans le chapitre sur le développement, et ce '
        'cadre lui donne une précision que l’analyse des finances publiques seule n’aurait '
        'pas. Le point de départ est favorable à l’endettement : un pays en développement '
        'ne dispose pas toujours d’une épargne intérieure suffisante, d’un système fiscal '
        'assez performant ni d’un revenu national suffisant pour autofinancer ses '
        'investissements ; l’endettement permet alors de financer les infrastructures, '
        'l’éducation, la santé, les transports, l’énergie et l’industrialisation. Le cours '
        'pose ensuite la condition : cette logique favorable suppose que la dette reste '
        'soutenable, et dès que le service de la dette devient trop lourd, ce qui était un '
        'levier de développement se transforme en piège. La soutenabilité est définie par '
        'la capacité : le pays doit pouvoir payer les intérêts et rembourser le capital '
        'sans compromettre durablement sa croissance ni ses dépenses essentielles, '
        'c’est-à-dire que les revenus futurs, les exportations, les recettes publiques et '
        'la croissance doivent couvrir le service de la dette. D’où la formule décisive : '
        'ce n’est pas l’existence de la dette qui pose problème, mais son caractère '
        'insoutenable. Le chapitre 8 de 2ᵉ année donne à ce critère les quatre '
        'déterminants qui permettent de l’appliquer. Le premier est l’arithmétique : '
        'l’effet boule de neige énonce qu’à solde primaire nul, si le taux d’intérêt '
        'effectif sur la dette dépasse durablement la croissance du produit intérieur '
        'brut, le ratio dette sur PIB augmente de lui-même — en comparant taux nominal et '
        'croissance nominale, ou taux réel et croissance réelle. La soutenabilité devient '
        'ainsi une course entre le coût de l’argent et le rythme de l’économie, et elle '
        'peut se dégrader sans qu’aucune décision d’emprunt nouvelle ne soit prise. Le '
        'deuxième déterminant est l’usage des fonds : un investissement productif accroît '
        'la production et les revenus futurs, donc fait croître le dénominateur plus vite '
        'que le numérateur ; un surinvestissement produit des surcapacités dont les '
        'recettes sont inférieures aux prévisions ; une consommation durablement financée '
        'à crédit soutient la demande d’aujourd’hui au prix de celle de demain. Atif Mian '
        'ajoute que l’abondance de l’épargne des plus riches et des pays excédentaires a '
        'nourri une dette qui a surtout financé la consommation, avec peu d’effets sur les '
        'revenus futurs des débiteurs. Le troisième déterminant est la capacité de '
        'prélèvement : une base fiscale étroite, une économie informelle importante et une '
        'prime de risque élevée rendent insoutenable un ratio que d’autres portent sans '
        'difficulté. Le chapitre en donne la démonstration la plus frappante avec le Sri '
        'Lanka, où les seuls intérêts absorbent en 2022 plus de soixante-dix pour cent des '
        'recettes publiques, et avec l’Afrique subsaharienne, où le paiement des intérêts '
        'dépasse les dépenses de santé ou d’éducation dans quatre pays sur cinq. Le '
        'quatrième déterminant est la devise : lorsque la dette est libellée en monnaie '
        'étrangère, il ne suffit pas de lever l’impôt, il faut aussi obtenir des devises, '
        'donc des recettes d’exportation ou des réserves ; et une dépréciation alourdit '
        'mécaniquement la charge. Le cours en tire l’avertissement le plus utile : un '
        'ratio dette sur PIB modéré peut masquer une forte contrainte budgétaire ou '
        'extérieure. La dégradation suit enfin un chemin documenté. La hausse des taux '
        'américains de 1979 renchérit brutalement le coût de la dette du Tiers Monde, dont '
        'soixante-dix pour cent était à taux variable auprès de banques privées, et '
        'l’appréciation du dollar en alourdit le poids réel. La séquence se reproduit : '
        'normalisation monétaire américaine au milieu des années 2010, dépenses sanitaires '
        'de 2020-2021, resserrement et dollar fort à partir de 2022 — avec, en avril 2022, '
        'environ soixante pour cent des soixante-treize pays à faible revenu de '
        'l’échantillon du FMI déjà en situation de surendettement ou à risque élevé, '
        'contre moins de trente pour cent en 2015. Le même raisonnement éclaire le cas '
        'français, où la charge de la dette augmente fortement avec la hausse des taux et '
        'où la dégradation de la note conduit les investisseurs à demander plus de '
        'rendement.'
    ),
    add={
        'mec': [
            mec('L’effet boule de neige : la soutenabilité comme course entre r et g',
                'À solde primaire nul, le ratio dette sur PIB évolue selon l’écart entre '
                'le taux d’intérêt effectif sur la dette et le taux de croissance du PIB. '
                'Si le taux dépasse durablement la croissance, le ratio augmente de '
                'lui-même, sans aucun déficit nouveau : les intérêts s’ajoutent plus vite '
                'que le dénominateur ne grandit. La comparaison doit se faire à périmètre '
                'homogène, taux nominal contre croissance nominale ou taux réel contre '
                'croissance réelle. Ce mécanisme explique qu’une dette jugée soutenable '
                'devienne insoutenable par le seul effet d’une remontée des taux.'),
            mec('La capacité de prélèvement, chaînon manquant entre le ratio et la charge',
                'Un même ratio dette sur PIB ne pèse pas de la même manière selon ce que '
                'l’État parvient à prélever. Une base fiscale étroite, une économie '
                'informelle importante et une prime de risque élevée transforment un ratio '
                'modéré en contrainte budgétaire majeure. L’indicateur pertinent n’est '
                'donc pas la dette rapportée au PIB mais le service de la dette rapporté '
                'aux recettes publiques : au Sri Lanka, les seuls intérêts absorbent en '
                '2022 plus de soixante-dix pour cent des recettes.'),
            mec('La devise, seconde condition de remboursement',
                'Une dette en monnaie nationale se rembourse avec des ressources que '
                'l’État peut lever. Une dette en devises exige en plus de se procurer ces '
                'devises, donc des recettes d’exportation ou des réserves : deux '
                'conditions au lieu d’une. S’y ajoute la sensibilité au change, puisqu’une '
                'dépréciation augmente le montant dû exprimé en monnaie nationale sans que '
                'rien n’ait changé dans le budget. C’est ce qui distingue une crise de '
                'dette d’une simple tension budgétaire.'),
        ],
        'aut': [
            aut('Atif Mian',
                'La capacité d’emprunt des ménages et des États a pour contrepartie '
                'l’abondance de l’épargne des plus riches et des pays excédentaires, et '
                'une part importante de cette épargne a financé la consommation plutôt que '
                'l’investissement.',
                'Dans « Briser le supercycle de la dette », publié dans Finance & '
                'Development en mars 2024, Mian relie les deux versants de l’endettement. '
                'Le mécanisme qu’il décrit est celui de la demande endettée : épargne '
                'abondante, donc offre de crédit en hausse, donc consommation soutenue à '
                'court terme, puis remboursements qui compriment la consommation des '
                'débiteurs — et demande globale freinée si les créanciers ne consomment '
                'qu’une faible part des sommes reçues. L’argument déplace la question de '
                'la soutenabilité du niveau de la dette vers l’usage des fonds empruntés.'),
        ],
        'faits': [
            fait('En avril 2022, le FMI estime qu’environ 60 % des 73 pays à faible revenu '
                 'de son échantillon sont en situation de surendettement ou présentent un '
                 'risque élevé, contre moins de 30 % en 2015.',
                 'Le doublement en sept ans date le retournement et en identifie les '
                 'causes cumulées : normalisation monétaire américaine, choc sanitaire, '
                 'puis resserrement et dollar fort à partir de 2022.'),
            fait('Au Sri Lanka, les seuls intérêts absorbent en 2022 plus de 70 % des '
                 'recettes publiques selon la Banque mondiale ; en Afrique subsaharienne, '
                 'le paiement des intérêts dépasse les dépenses de santé ou d’éducation '
                 'dans quatre pays sur cinq.',
                 'Ces deux chiffres déplacent l’indicateur pertinent : ce n’est pas la '
                 'dette rapportée au PIB qui mesure la contrainte, mais le service de la '
                 'dette rapporté aux recettes publiques, donc à ce que l’État peut '
                 'réellement prélever.'),
            fait('Farah-Yacoub, Graf von Luckner, Ramalho et Reinhart (2022) étudient 131 '
                 'défauts souverains depuis 1900 : la croissance est inférieure de 3,6 '
                 'points la première année et de 2,4 points la deuxième, et dix ans après, '
                 'la production par habitant reste inférieure d’environ 17 % à la '
                 'trajectoire estimée sans défaut.',
                 'Le chiffrage de la « décennie perdue » donne le coût de l’insoutenabilité '
                 'avérée, et justifie que la prévention — maturité, devise, usage des '
                 'fonds — l’emporte sur la seule gestion de crise.'),
        ],
        'diss': [
            diss('Sujet du type « Un même niveau de dette est-il partout également '
                 'soutenable ? »',
                 'La réponse consiste à décomposer ce que le ratio dette sur PIB ne dit '
                 'pas. Premier facteur, l’arithmétique : l’effet boule de neige fait '
                 'croître le ratio de lui-même dès que le taux d’intérêt effectif dépasse '
                 'durablement la croissance, de sorte que deux pays au même ratio '
                 'divergent si l’un emprunte à trois pour cent avec deux pour cent de '
                 'croissance et l’autre l’inverse. Deuxième facteur, l’usage des fonds : '
                 'un emprunt qui finance un investissement productif augmente le '
                 'dénominateur, un emprunt qui finance la consommation courante ne le fait '
                 'pas — c’est l’argument d’Atif Mian sur le supercycle de la dette. '
                 'Troisième facteur, la capacité de prélèvement : à ratio égal, un État à '
                 'base fiscale étroite consacre une part bien plus lourde de ses recettes '
                 'au service de la dette, le Sri Lanka y consacrant en 2022 plus de '
                 'soixante-dix pour cent de ses recettes. Quatrième facteur, la devise et '
                 'la maturité : une dette en monnaie étrangère exige des devises en plus '
                 'des recettes, et s’alourdit mécaniquement à chaque dépréciation. On '
                 'conclut que le ratio est un indicateur de premier tri, et que la '
                 'soutenabilité se juge sur quatre dimensions dont aucune n’y figure — ce '
                 'qui explique qu’un pays à 114 % de dette emprunte sans difficulté quand '
                 'un autre fait défaut à 60 %.',
                 'Le plan par facteurs est préférable au plan pour-contre parce qu’il '
                 'répond à la question posée — « également » — au lieu de discuter du '
                 'danger de la dette en général. Il donne de surcroît un critère de '
                 'comparaison applicable à n’importe quel couple de pays.',
                 'La dette publique française, à environ 114 % du PIB et détenue à 55 % par '
                 'des non-résidents mais libellée en euros, comparée à celle du Ghana, '
                 'suspendue fin 2022 après la dépréciation du cedi et la hausse du coût du '
                 'financement.'),
        ],
    },
    ch=['27'],
    voisins=['n15-dette-publique', 'n20-crise-change', 'n20-position-exterieure-nette'],
    apports=[
        ap('28', 'La soutenabilité de la dette dépend de l’usage des fonds',
           'L’usage des fonds comme critère de soutenabilité',
           'Le chapitre range les emplois de l’emprunt en trois catégories aux effets '
           'opposés : investissement productif, qui accroît production et revenus futurs ; '
           'surinvestissement, qui produit des surcapacités aux recettes décevantes ; '
           'consommation durablement financée à crédit, qui déplace la dépense dans le '
           'temps sans accroître la capacité de remboursement.',
           'C’est le cœur d’une dissertation sur la dette : il permet de sortir du débat '
           'sur le niveau pour poser la vraie question, ce que l’emprunt a financé. On '
           'l’articule avec l’effet boule de neige, puisqu’un investissement viable fait '
           'croître le PIB plus vite que l’encours.'),
        ap('28', 'Le poids de la dette dépend des recettes, du taux et de la devise',
           'Les trois facteurs qui transforment un ratio en contrainte',
           'Le passage énumère ce que le ratio dette sur PIB ne mesure pas : l’étroitesse '
           'de la base fiscale, le niveau de la prime de risque, et la devise dans '
           'laquelle la dette est libellée. Il en tire explicitement qu’un ratio modéré '
           'peut masquer une forte contrainte budgétaire ou extérieure.',
           'Argument décisif contre les seuils. À mobiliser pour expliquer qu’un pays '
           'avancé supporte 100 % de dette quand un pays à faible revenu est en difficulté '
           'à 60 %, sans recourir à une explication par la confiance qui n’expliquerait '
           'rien.'),
        ap('28', 'Atif Mian, « Briser le supercycle de la dette », Finance & Development, mars 2024',
           'Mian : les deux versants de l’endettement',
           'L’apport est de refuser de traiter la dette comme un fait isolé : la capacité '
           'd’emprunt des uns a pour contrepartie l’abondance de l’épargne des autres, '
           'épargne des plus riches et des pays excédentaires. Mian souligne qu’une part '
           'importante de cette épargne a financé la consommation à crédit, avec peu '
           'd’effets sur les revenus futurs des débiteurs.',
           'Permet de relier la soutenabilité aux inégalités et aux déséquilibres '
           'mondiaux, donc de construire un dépassement : le problème n’est pas seulement '
           'la discipline des débiteurs, il est aussi la destination de l’épargne '
           'mondiale.'),
        ap('28', 'Repère : Le risque de surendettement',
           'Le chiffre du FMI : 60 % des pays à faible revenu',
           'Le repère date et quantifie le retournement : la proportion de pays à faible '
           'revenu en surendettement ou à risque élevé passe de moins de 30 % en 2015 à '
           'environ 60 % en avril 2022, sur un échantillon de 73 pays.',
           'Chiffre à citer pour établir que la question de la soutenabilité n’est pas '
           'théorique. Il introduit utilement la partie sur les réponses — rééchelonnement, '
           'décote, programmes du FMI, filet de sécurité financière mondial.'),
    ],
)

# -------------------------------------------------------- n15-dette-publique
dossier(
    'n15-dette-publique',
    expl=(
        'Le cours traite la dette publique par sa définition, ses chiffres, son coût et '
        'ses distinctions, et c’est cette précision chiffrée qui en fait un dossier '
        'directement mobilisable. La dette publique est la somme de tous les emprunts '
        'réalisés par les administrations publiques — État, collectivités locales, '
        'sécurité sociale — c’est-à-dire un stock accumulé au fil du temps, alors que le '
        'déficit public est un solde annuel ; la dette sert précisément à financer le '
        'déficit. Les chiffres sont donnés : environ trois mille quatre cents milliards '
        'd’euros en France, soit environ cent quatorze pour cent du produit intérieur '
        'brut. Le coût est détaillé par la charge de la dette, c’est-à-dire les intérêts : '
        'trente-neuf milliards d’euros en 2019, trente-six virgule quatre en 2021, '
        'cinquante-huit en 2024, et soixante-deux ou soixante-sept annoncés pour 2025 — la '
        'charge augmentant fortement avec la hausse des taux d’intérêt. Le cours expose '
        'ensuite un enchaînement qu’il qualifie d’impasse : réduire la dette permettrait '
        'de réduire la charge d’intérêts, qui représente environ deux pour cent du produit '
        'intérieur brut en 2024 ; mais les taux augmentent, l’instabilité politique ayant '
        'dégradé la note de la France et les investisseurs demandant plus de rendement, ce '
        'qui accroît encore la charge ; et pour compenser il faudrait augmenter les impôts, '
        'ce que les contribuables refusent. Le chapitre 8 de 2ᵉ année apporte à ce tableau '
        'deux clarifications que le cours de première année laissait implicites. La '
        'première est l’arithmétique de l’impasse, nommée effet boule de neige : à solde '
        'primaire nul, si le taux d’intérêt effectif sur la dette dépasse durablement la '
        'croissance du produit intérieur brut, le ratio dette sur PIB augmente de lui-même. '
        'L’impasse décrite par le cours n’est donc pas une fatalité politique mais une '
        'inégalité entre deux taux, ce qui indique les deux issues possibles : abaisser le '
        'coût de l’argent ou relever la croissance. La seconde clarification porte sur les '
        'créanciers, et elle corrige une confusion fréquente : la résidence des créanciers '
        'et la devise de la dette sont deux questions distinctes. Un État peut emprunter '
        'auprès de non-résidents dans sa propre monnaie — la dette grecque détenue à '
        'l’étranger était libellée en euros — et dans ce cas une dépréciation ne modifie '
        'pas le montant dû. Ce n’est que lorsque la dette est libellée en devise étrangère '
        'qu’une baisse de la monnaie augmente le coût de remboursement exprimé en monnaie '
        'nationale. Le chapitre détaille par ailleurs ce que chaque catégorie de créancier '
        'apporte et ce qu’elle fait courir : les résidents offrent un financement plus '
        'stable mais limité par l’épargne domestique ; les non-résidents privés donnent '
        'accès à des montants plus élevés, avec une stabilité qui dépend de leur horizon '
        'et de leur stratégie ; les créanciers publics étrangers et internationaux prêtent '
        'parfois sous conditions. La dette française, détenue à cinquante-cinq pour cent '
        'par des non-résidents contre vingt-cinq pour cent aux États-Unis et treize pour '
        'cent au Japon, est donc exposée au comportement des créanciers mais non au risque '
        'de change, puisqu’elle est libellée en euros. Le cours maintient enfin ses '
        'distinctions utiles : entre endettement sous contrainte, lorsque l’État emprunte '
        'pour financer des dépenses nécessaires, et endettement problématique, lorsque la '
        'dette devient difficile à rembourser ; entre dette publique et dette privée ; et '
        'le vocabulaire du roulement de la dette, lorsqu’on emprunte pour rembourser une '
        'dette venue à échéance. Le chapitre 8 complète ces distinctions par les deux '
        'justifications qu’il reconnaît à l’emprunt public — le choc exceptionnel, qui '
        'produit un effet de ciseaux entre recettes en baisse et dépenses en hausse, et la '
        'dépense dont les bénéfices s’étendent aux générations futures — et par le cas '
        'qu’il juge problématique, le déficit permanent destiné à financer des dépenses '
        'courantes sans recettes durables.'
    ),
    add={
        'mec': [
            mec('L’effet boule de neige, arithmétique de l’impasse',
                'Le ratio d’endettement rapporte un stock de dette à un produit intérieur '
                'brut. À solde primaire nul, il évolue selon l’écart entre le taux '
                'd’intérêt effectif et le taux de croissance : si le taux l’emporte '
                'durablement, les intérêts capitalisés gonflent le numérateur plus vite '
                'que l’activité ne gonfle le dénominateur, et le ratio croît sans '
                'qu’aucune dépense nouvelle ait été décidée. L’impasse que décrit le cours '
                '— réduire la dette exigerait des impôts, mais la hausse des taux accroît '
                'la charge — est exactement cette inégalité, ce qui désigne les deux '
                'leviers : le coût de l’argent et la croissance.'),
            mec('Deux questions à ne pas confondre : qui détient, et en quelle monnaie',
                'La résidence du créancier détermine la stabilité du financement et la '
                'sortie de revenus du territoire ; la devise détermine l’exposition au '
                'risque de change. Les deux ne coïncident pas : un État peut emprunter en '
                'euros auprès d’un fonds étranger, auquel cas une dépréciation ne change '
                'rien au montant dû. La dette française, très internationalisée mais '
                'libellée en euros, relève du premier risque et non du second — ce qui la '
                'distingue radicalement d’une dette émergente libellée en dollars.'),
        ],
        'faits': [
            fait('Le chapitre 8 distingue la résidence des créanciers et la devise de la '
                 'dette : un État peut emprunter auprès de non-résidents dans sa propre '
                 'monnaie, la dette grecque détenue à l’étranger étant libellée en euros.',
                 'La distinction empêche le raccourci le plus fréquent sur la dette '
                 'française : être détenue à 55 % par des non-résidents expose au '
                 'comportement des créanciers, non au risque de change, puisque le montant '
                 'dû est libellé dans la monnaie que la BCE émet.'),
        ],
    },
    ch=['28'],
    voisins=['n15-soutenabilite-dette', 'n20-position-exterieure-nette'],
    apports=[
        ap('28', 'Mécanisme : De la crise de change à la crise de dette',
           'L’effet boule de neige, énoncé et borné',
           'Le chapitre donne la formulation exacte : à solde primaire nul, si le taux '
           'd’intérêt effectif sur la dette dépasse durablement la croissance du PIB, le '
           'ratio dette sur PIB tend à augmenter — en comparant taux nominal et croissance '
           'nominale, ou taux réel et croissance réelle. La précision sur l’homogénéité '
           'des périmètres évite l’erreur de comparer un taux nominal à une croissance '
           'réelle.',
           'C’est l’outil qui transforme un commentaire sur la dette en démonstration. Il '
           'permet d’expliquer la dégradation française depuis 2022 sans invoquer de '
           'changement de politique budgétaire, et de poser les deux seules issues : '
           'abaisser le taux ou relever la croissance.'),
        ap('28', 'La résidence des créanciers et la devise de la dette sont deux questions distinctes',
           'Qui détient la dette, et en quelle monnaie',
           'Le chapitre sépare deux risques que l’on confond régulièrement. La résidence '
           'du créancier commande la stabilité du financement et le profil du prêteur, '
           'fonds de pension ou fonds spéculatif ; la devise commande l’exposition au '
           'change. Le cas grec sert d’illustration : dette détenue à l’étranger mais '
           'libellée en euros.',
           'À mobiliser dès qu’une copie commente les 55 % de dette française détenus par '
           'des non-résidents : préciser que cette dette est libellée en euros évite '
           'd’assimiler la France à un emprunteur émergent et permet de qualifier '
           'exactement le risque encouru.'),
        ap('28', 'Deux situations justifient particulièrement le recours à l’emprunt public',
           'Quand l’emprunt public est justifié',
           'Le chapitre nomme deux cas légitimes — le choc exceptionnel, par effet de '
           'ciseaux entre recettes et dépenses, et la dépense dont les bénéfices '
           's’étendent aux générations futures, qu’il s’agisse d’investissements '
           'climatiques, d’éducation ou de certaines dépenses de défense — et un cas '
           'problématique, le déficit permanent finançant des dépenses courantes sans '
           'recettes durables. Il ajoute la nuance que certaines dépenses classées en '
           'fonctionnement, comme l’éducation, produisent aussi des effets durables.',
           'Donne un critère de jugement en trois temps, préférable à la discussion sur le '
           'seuil : qualifier la dépense financée, puis juger la dette. C’est la structure '
           'attendue d’une deuxième partie sur « toute dette est-elle un fardeau ? ».'),
    ],
)
