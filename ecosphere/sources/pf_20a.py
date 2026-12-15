# -*- coding: utf-8 -*-
"""Retouches des dossiers de l'ensemble 20 — Les changes et les déséquilibres
internationaux — première série : régimes de change, dévaluation, courbe en J,
triangle d'incompatibilité."""

from pf_base import dossier, ap, mec, arg, crit, aut, fait, diss

# ------------------------------------------- n20-triangle-incompatibilite
dossier(
    'n20-triangle-incompatibilite',
    expl=(
        'Le cours expose le triangle de Mundell comme une théorie disant que trois '
        'objectifs économiques sont souhaitables dans un pays mais qu’il est impossible '
        'de les obtenir tous les trois en même temps. Les trois objectifs sont posés avec '
        'leurs justifications. La libre circulation des capitaux signifie que l’argent et '
        'les investissements circulent sans restriction entre les pays. L’autonomie de la '
        'politique monétaire signifie que le pays choisit librement ses taux d’intérêt, '
        'pour lutter contre l’inflation ou stimuler la croissance. La stabilité du taux '
        'de change signifie que la monnaie conserve une valeur stable par rapport aux '
        'autres devises. Le cours détaille ensuite les trois combinaisons, qui sont le '
        'cœur du raisonnement : autonomie monétaire et liberté des capitaux obligent à '
        'laisser flotter la monnaie, comme aux États-Unis ; stabilité du change et '
        'liberté des capitaux obligent à aligner les taux sur ceux du pays de référence, '
        'donc à renoncer à l’autonomie ; stabilité du change et autonomie monétaire '
        'exigent de contrôler les mouvements de capitaux, comme la Chine l’a longtemps '
        'fait. Les chapitres de deuxième année ajoutent trois choses à cette présentation. '
        'La première, et c’est la plus importante, est la démonstration : le chapitre 5 ne '
        'se contente pas d’énoncer l’incompatibilité, il la déduit du modèle de '
        'Mundell-Fleming. Avec des capitaux parfaitement mobiles et un change fixe, une '
        'expansion monétaire abaisse le taux d’intérêt, provoque des sorties de capitaux, '
        'et oblige la banque centrale à vendre des devises contre sa propre monnaie pour '
        'tenir la parité ; cette opération détruit exactement la monnaie qu’elle venait de '
        'créer, et la courbe LM revient à sa position initiale. L’autonomie monétaire '
        'n’est donc pas perdue par convention ou par traité : elle est consommée par la '
        'défense de la parité. La deuxième addition est historique. Le chapitre 6 lit '
        'l’histoire monétaire comme une suite d’arbitrages entre les trois sommets, '
        'selon la formule de Jean-Marc Daniel pour qui le monde a accompli une sorte de '
        'parcours complet en essayant toutes les éventualités offertes par le triangle : '
        'l’étalon-or de 1879 à 1914 associe fixité et mobilité des capitaux en renonçant '
        'à l’autonomie ; Bretton Woods associe fixité et autonomie en fermant le bas de '
        'la balance des paiements ; le flottement d’après 1976 associe mobilité et '
        'autonomie en renonçant à la fixité ; l’euro, enfin, renonce définitivement à '
        'l’autonomie nationale en supprimant la monnaie nationale elle-même. Le cas de '
        'l’union monétaire, que la présentation initiale laissait de côté, est donc traité : '
        'il constitue la forme la plus radicale du premier arbitrage, puisqu’il rend la '
        'parité irrévocable et transfère l’autonomie à un échelon supranational. La '
        'troisième addition est une restriction, et elle vient du chapitre 8 : Hélène Rey '
        'montre en 2015 que la mobilité des capitaux transmet le cycle financier mondial '
        'au crédit domestique, de sorte que l’autonomie monétaire est limitée y compris en '
        'changes flottants. Le trilemme se réduit alors à un dilemme entre mobilité des '
        'capitaux et autonomie monétaire : le flottement ne suffit plus à acheter '
        'l’autonomie, seul le contrôle des flux le permet. Le cours mobilise enfin la même '
        'structure de raisonnement dans un tout autre domaine, celui de la politique '
        'industrielle, avec le trilemme de la stratégie de croissance présenté par Ruchir '
        'Agarwal en 2023 : croissance économique, stabilité financière et budgétaire, et '
        'création de champions nationaux sont trois objectifs difficiles à maximiser '
        'ensemble.'
    ),
    fix={
        'args': {2: arg(
            'Elle explique la perte d’autonomie monétaire d’un pays à change ancré, et le '
            'cas limite de l’union monétaire, où les membres renoncent non seulement à '
            'aligner leurs taux mais à disposer d’une politique monétaire nationale.',
            'L’explication suppose le mécanisme du cours : avec stabilité du change et '
            'liberté des capitaux, il faut aligner ses taux sur ceux du pays de référence ; '
            'et dans une union monétaire, les taux directeurs sont décidés pour l’ensemble '
            'de la zone.',
            'Le renoncement n’a pas le même sens dans les deux cas : un pays à change ancré '
            'peut rompre son ancrage, un membre d’une union monétaire devrait recréer une '
            'monnaie nationale — le cours montre qu’elle serait plus faible, renchérirait '
            'les importations et alourdirait la dette libellée en euros ou en dollars.'
        ), 3: arg(
            'Elle justifie le recours au contrôle des capitaux comme choix cohérent et '
            'non comme archaïsme, et le chapitre 8 va jusqu’à le réhabiliter comme '
            'instrument prudentiel.',
            'Le raisonnement suppose que le contrôle soit effectif : le cours cite la '
            'réserve obligatoire non rémunérée au Chili et en Colombie, la taxation des '
            'flux entrants au Brésil à partir de 2009, et les plafonds macroprudentiels '
            'sur les dettes en devises.',
            'Le cours borne la portée de l’instrument : encadrer les entrées avant la '
            'crise réduit l’accumulation de dettes courtes en devises, mais freiner les '
            'sorties pendant la crise ne fait que gagner du temps, les engagements ayant '
            'déjà été contractés. Le contrôle est donc préventif par vocation.'
        )},
    },
    add={
        'mec': [
            mec('La démonstration par Mundell-Fleming, et non la simple assertion',
                'Le chapitre 5 déduit l’incompatibilité du modèle plutôt que de la poser. '
                'En changes fixes avec capitaux parfaitement mobiles, une expansion '
                'monétaire abaisse le taux d’intérêt domestique en dessous du taux '
                'mondial ; les capitaux sortent, la monnaie subit une pression à la '
                'baisse, et la banque centrale doit vendre des devises contre sa propre '
                'monnaie pour défendre la parité. Cette vente réduit la base monétaire '
                'exactement du montant créé : LM revient à son point de départ. '
                'L’autonomie monétaire est donc absorbée par l’obligation de tenir la '
                'parité, ce qui est le contenu précis du sommet sacrifié.'),
            mec('L’union monétaire, forme radicale du premier arbitrage',
                'Dans une union monétaire, la parité entre les membres n’est pas seulement '
                'fixe, elle est irrévocable, puisque la monnaie nationale a disparu. Le '
                'sommet abandonné n’est donc pas seulement l’autonomie monétaire d’un '
                'pays : c’est l’existence même d’une politique monétaire nationale, '
                'transférée à une banque centrale commune. Le cours en tire la conséquence '
                'qui fait la difficulté de la zone euro — face à un choc asymétrique, ni '
                'le change ni le taux directeur ne peuvent répondre à la situation '
                'particulière d’un pays, et l’ajustement retombe sur le budget national.'),
        ],
        'aut': [
            aut('Jean-Marc Daniel',
                '« Le monde a accompli une sorte de parcours complet en essayant toutes '
                'les éventualités offertes par le triangle des incompatibilités de Robert '
                'Mundell. »',
                'Le cours de 2015 que reprend le chapitre 6 lit l’histoire monétaire comme '
                'une succession d’arbitrages entre les trois sommets, et non comme un '
                'progrès vers un régime supérieur. L’étalon-or associe fixité et mobilité '
                'des capitaux ; Bretton Woods, fixité et autonomie, grâce au contrôle des '
                'capitaux ; le flottement de 1976, mobilité et autonomie ; l’euro, enfin, '
                'pousse le premier arbitrage à sa limite. La formule interdit la lecture '
                'téléologique : aucun régime n’est dépassé, chacun paie un prix différent.'),
            aut('Hélène Rey',
                'Avec la mobilité des capitaux, le trilemme se réduit à un dilemme : '
                'l’autonomie monétaire est limitée même en changes flottants.',
                'Les travaux de 2015 que le chapitre 8 mobilise montrent que les variations '
                'des taux étrangers et de l’appétit mondial pour le risque se transmettent '
                'au crédit domestique par les mouvements de capitaux. Le flottement '
                'n’achète donc pas l’autonomie qu’il promettait : le choix réel porte sur '
                'un seul couple, mobilité des capitaux ou autonomie monétaire, ce qui '
                'justifie le retour des contrôles ciblés comme instrument prudentiel.'),
        ],
        'faits': [
            fait('Le chapitre 6 range les grands régimes selon le sommet qu’ils sacrifient : '
                 'étalon-or 1879-1914, fixité et mobilité sans autonomie ; Bretton Woods, '
                 'fixité et autonomie grâce à la fermeture du bas de la balance des '
                 'paiements ; flottement depuis 1976, mobilité et autonomie sans fixité ; '
                 'euro depuis 1999, stabilité monétaire au prix de l’autonomie nationale.',
                 'La série transforme le triangle en grille de lecture historique : chaque '
                 'rupture de régime s’explique par le coût devenu insupportable du sommet '
                 'auquel on avait renoncé, et non par un changement de doctrine.'),
        ],
        'diss': [
            diss('Sujet du type « Le triangle d’incompatibilité est-il encore valable ? »',
                 'Le sujet appelle une réponse en trois temps, du plus solide au plus '
                 'discuté. Premier temps, la validité logique : l’incompatibilité n’est pas '
                 'une conjecture mais un résultat déduit du modèle de Mundell-Fleming, '
                 'puisqu’en changes fixes avec capitaux mobiles, la défense de la parité '
                 'oblige la banque centrale à détruire la monnaie qu’elle vient de créer. '
                 'Deuxième temps, la validité historique : le chapitre 6 montre que les '
                 'régimes successifs ont effectivement essayé les trois combinaisons, et '
                 'Jean-Marc Daniel parle d’un parcours complet du triangle — l’étalon-or '
                 'sacrifiant l’autonomie, Bretton Woods la mobilité, le flottement la '
                 'fixité, l’euro l’autonomie nationale. Troisième temps, la restriction '
                 'contemporaine, qui est le cœur du sujet : Hélène Rey montre en 2015 que '
                 'la mobilité des capitaux transmet le cycle financier mondial au crédit '
                 'domestique, de sorte que le flottement ne restitue pas l’autonomie '
                 'promise. Le trilemme devient un dilemme, ce qui ne l’invalide pas mais le '
                 'durcit : il n’y a plus trois combinaisons possibles mais deux. S’y ajoute '
                 'la peur du flottement de Calvo et Reinhart, selon laquelle beaucoup de '
                 'pays officiellement flottants n’exercent pas l’autonomie dont ils '
                 'disposent. On conclut que le triangle reste valable comme contrainte, '
                 'mais que son sommet « autonomie » doit être lu comme une autonomie de '
                 'droit, dont l’exercice effectif dépend du statut international de la '
                 'monnaie.',
                 'Cette progression est préférable à un plan pour-contre parce qu’elle '
                 'distingue trois niveaux d’examen — logique, historique, empirique — et '
                 'montre que la critique de Rey n’est pas une réfutation mais un '
                 'resserrement du résultat.',
                 'Le contraste entre les États-Unis, qui combinent effectivement '
                 'flottement et autonomie monétaire, et les économies émergentes, dont le '
                 'crédit domestique suit les décisions de la Réserve fédérale quel que soit '
                 'leur régime de change affiché.'),
        ],
    },
    ch=['25', '26', '28'],
    voisins=['n15-islm', 'n21-uem'],
    apports=[
        ap('25', '73. Le triangle des incompatibilités de Mundell montre les limites de l’autonomie monétaire',
           'Le triangle déduit du modèle, et non posé',
           'Le chapitre dérive l’incompatibilité des trois combinaisons de Mundell-Fleming '
           'au lieu de l’énoncer comme un principe. C’est ce qui donne au triangle sa '
           'force : il n’est pas une intuition sur la souveraineté mais la conséquence '
           'd’un mécanisme de bilan de banque centrale.',
           'À utiliser pour éviter la présentation scolaire du triangle. Écrire le '
           'mécanisme — sorties de capitaux, vente de devises, destruction de monnaie, '
           'retour de LM — vaut bien mieux que dessiner le triangle et citer trois '
           'exemples.'),
        ap('26', '1. Le triangle de Mundell : trois objectifs souhaitables mais incompatibles',
           'Le triangle comme clé de l’histoire des régimes de change',
           'Le chapitre 6 place le triangle en tête de sa partie historique et s’en sert '
           'pour classer les régimes successifs selon le sommet qu’ils sacrifient. Il '
           'ajoute un avantage que la présentation initiale ne mentionnait pas : la fixité '
           'limite aussi le risque de crise de change.',
           'Permet de bâtir une partie entière sur la périodisation : étalon-or, Bretton '
           'Woods, flottement, euro, chacun identifié par son renoncement. C’est le plan '
           'le plus sûr pour un sujet sur l’évolution du système monétaire international.'),
        ap('26', '6. Jean-Marc Daniel (2015) : l’histoire monétaire comme succession d’arbitrages',
           'Daniel : le parcours complet du triangle',
           'La citation donne à la périodisation sa formule : le monde a essayé toutes les '
           'éventualités offertes par le triangle. L’apport est interprétatif — il interdit '
           'de présenter le flottement comme un progrès sur la fixité, puisque chaque '
           'régime paie simplement un prix différent.',
           'Citation de conclusion idéale sur tout sujet comparant les régimes de change : '
           'elle évite la conclusion normative et recentre sur l’arbitrage, ce que le '
           'correcteur attend.'),
        ap('26', '13. L’euro (1999) : la stabilité monétaire au prix de l’autonomie nationale',
           'L’union monétaire, cas limite du triangle',
           'Le chapitre traite explicitement le cas que la présentation initiale laissait '
           'de côté. L’euro ne se contente pas de fixer les parités : il supprime les '
           'monnaies nationales, donc rend la fixité irrévocable et transfère l’autonomie '
           'à une banque centrale commune.',
           'Comble la lacune signalée par l’ancienne version du dossier. À mobiliser pour '
           'montrer que l’union monétaire est la forme la plus exigeante du premier '
           'arbitrage, et pour enchaîner sur les chocs asymétriques.'),
    ],
)

# ------------------------------------------------ n20-changes-fixes-flottants
dossier(
    'n20-changes-fixes-flottants',
    defi=(
        'En régime de change fixe, le taux de change d’une monnaie est fixé par l’État ou '
        'la banque centrale par rapport à une autre monnaie ; en régime flottant, sa '
        'valeur varie selon l’offre et la demande sur le marché des changes. Le chapitre 6 '
        'de 2ᵉ année montre que ces deux cas sont les bornes d’un continuum : entre la '
        'dollarisation et l’union monétaire, qui suppriment la monnaie nationale, et le '
        'flottement libre, s’intercalent la caisse d’émission, les régimes conventionnels '
        'de change fixe et les bandes de fluctuation.'
    ),
    expl=(
        'Le cours définit d’abord les deux régimes et en tire les conséquences de '
        'politique économique. Le régime fixe repose sur un principe simple : le taux de '
        'change est fixé par l’État ou la banque centrale par rapport à une autre monnaie. '
        'Le cours y rattache le vocabulaire de la monnaie d’ancrage, devise de référence à '
        'laquelle un pays fixe son taux — franc CFA ancré à l’euro, dollar de Hong Kong '
        'ancré au dollar américain — et celui de la monnaie d’intervention, que les '
        'banques centrales achètent ou vendent pour stabiliser leur propre taux. Le régime '
        'flottant repose sur le principe inverse : le marché détermine le taux selon la '
        'confiance, les taux d’intérêt et la croissance. L’arbitrage est posé '
        'explicitement : le flottement offre une grande flexibilité et permet une politique '
        'monétaire indépendante, mais expose à de fortes fluctuations ; la fixité réduit '
        'fortement le risque de change et favorise le commerce — une entreprise qui signe '
        'un contrat aujourd’hui et doit payer dans six mois subit un risque de perte que la '
        'fixité atténue — d’où l’enchaînement risque de change en baisse, coût d’assurance '
        'en baisse, commerce en hausse. Le chapitre 6 de 2ᵉ année refond cette opposition '
        'en trois temps. Premier temps, la typologie. Les régimes ne sont pas deux mais '
        'forment un continuum entre ancrage strict et flottement libre, et le choix du '
        'régime relève de la souveraineté monétaire. Au degré le plus contraignant, la '
        'dollarisation et l’euroïsation abandonnent purement la monnaie nationale, et '
        'l’union monétaire partage une monnaie et une politique monétaire. Vient ensuite la '
        'caisse d’émission, ou currency board, dans laquelle l’émission de monnaie centrale '
        'est étroitement liée aux réserves en devise. Puis les régimes conventionnels de '
        'change fixe, qui supposent de distinguer la parité centrale et les bandes de '
        'fluctuation autorisées autour d’elle. Enfin le flottement, qui n’exclut nullement '
        'les interventions : même en changes flottants les banques centrales interviennent, '
        'pour soutenir une monnaie ou pour freiner une appréciation, et le cours en donne '
        'les instruments — ventes et achats de devises, lignes de swap entre banques '
        'centrales — ainsi que les cas des accords du Plaza de 1985 et du Louvre de 1987. '
        'Les données de 2025 confirment cette diversité : vingt-neuf pays pratiquent un '
        'arrimage ferme, quatre-vingt-huit un arrimage souple, soixante-six un flottement. '
        'Deuxième temps, le débat doctrinal. Milton Friedman défend la supériorité des '
        'changes flottants, dont les avantages théoriques seraient l’ajustement '
        'automatique des déséquilibres et l’autonomie monétaire retrouvée ; le cours '
        'relève que ces avantages sont largement remis en cause par les faits, et que la '
        'crise de la dette des années 1980 démontre les limites de l’autonomie monétaire '
        'en changes flottants. Calvo et Reinhart formulent en 2002 l’objection décisive, '
        'la peur du flottement : beaucoup de pays officiellement flottants refusent en '
        'pratique de laisser varier leur monnaie, parce qu’une appréciation pénalise les '
        'exportateurs et qu’une dépréciation alourdit les dettes en devises et alimente '
        'l’inflation importée. Troisième temps, l’asymétrie des contraintes selon le '
        'régime, que le chapitre 8 établit face à un reflux des capitaux : en changes '
        'fixes, il faut vendre des réserves, puis dévaluer ou abandonner l’ancrage si la '
        'défense devient trop coûteuse ; en changes flottants, la monnaie se déprécie, ce '
        'qui renchérit les dettes en devises et fragilise les bilans. Aucun des deux '
        'régimes ne supprime l’ajustement : ils en changent la forme et le porteur. Le '
        'cours retrace enfin le basculement historique, de Bretton Woods à la suspension '
        'de la convertibilité en 1971 puis aux accords de la Jamaïque de janvier 1976, qui '
        'entérinent le flottement et suppriment le rôle officiel de l’or.'
    ),
    add={
        'mec': [
            mec('Le continuum, et non la dichotomie',
                'Entre l’ancrage strict et le flottement libre, le cours échelonne cinq '
                'degrés d’engagement décroissant : la dollarisation ou l’euroïsation, qui '
                'abandonnent la monnaie nationale ; l’union monétaire, qui partage une '
                'monnaie et une politique monétaire ; la caisse d’émission, qui lie '
                'l’émission aux réserves en devise ; les régimes conventionnels de change '
                'fixe, avec parité centrale et bandes de fluctuation ; et le flottement, '
                'qui n’interdit pas les interventions. Chaque degré correspond à une '
                'quantité différente de souveraineté monétaire cédée, ce qui explique que '
                'les pays se répartissent sur tout le continuum plutôt qu’à ses deux '
                'extrémités.'),
            mec('La caisse d’émission, fixité sans banque centrale discrétionnaire',
                'Le currency board est un régime dans lequel la monnaie nationale est '
                'convertible à une parité fixe et où l’émission de monnaie centrale est '
                'étroitement liée aux réserves en devise. L’engagement y est plus crédible '
                'que dans un ancrage conventionnel, puisqu’il est gagé sur un stock et non '
                'sur une promesse. Mais il supprime presque entièrement l’autonomie '
                'monétaire : l’Argentine, en parité avec le dollar, se trouve sans '
                'instrument lorsque survient la récession, ce qui conduit au défaut '
                'souverain de fin 2001 puis à l’abandon de la parité au début de 2002.'),
            mec('Le même reflux de capitaux, deux ajustements différents',
                'Face à un arrêt des entrées de capitaux, le régime détermine où la '
                'pression s’exerce. En changes fixes, elle s’exerce sur les réserves : la '
                'banque centrale vend des devises pour tenir la parité, et si la défense '
                'devient trop coûteuse elle dévalue ou abandonne l’ancrage. En changes '
                'flottants, elle s’exerce sur les bilans : la monnaie se déprécie, le coût '
                'en monnaie nationale des dettes en devises augmente, et la confiance peut '
                's’affaiblir davantage. Le choix du régime ne décide donc pas s’il y aura '
                'ajustement, mais qui le supportera.'),
        ],
        'aut': [
            aut('Milton Friedman',
                'Les changes flottants sont supérieurs parce qu’ils assurent un ajustement '
                'automatique des déséquilibres et restituent l’autonomie monétaire.',
                'Le chapitre 6 présente Friedman comme le défenseur le plus net du '
                'flottement, et relie la montée de ses thèses à la remise en cause du '
                'système de Bretton Woods. Mais il en examine aussitôt les promesses à '
                'l’épreuve des faits et conclut que les avantages théoriques du flottement '
                'sont largement remis en question : la crise de la dette des années 1980 '
                'démontre les limites de l’autonomie monétaire en changes flottants, '
                'puisque les pays endettés en dollars ont subi le choc Volcker quel que '
                'soit leur régime affiché.'),
        ],
        'faits': [
            fait('Le chapitre 6 échelonne les régimes en continuum : dollarisation et '
                 'euroïsation, union monétaire, caisse d’émission, régimes conventionnels '
                 'de change fixe avec parité centrale et bandes de fluctuation, puis '
                 'flottement — dans lequel les banques centrales peuvent encore '
                 'intervenir.',
                 'La typologie remplace une opposition binaire par une échelle '
                 'd’engagement, ce qui permet de situer précisément un pays : le franc CFA '
                 'et le dollar de Hong Kong ne relèvent pas du même degré de contrainte '
                 'que l’euro ou que le flottement administré du yuan.'),
            fait('Même en changes flottants, les banques centrales interviennent : le '
                 'cours cite les accords du Plaza de septembre 1985, destinés à faire '
                 'baisser le dollar, et les accords du Louvre de 1987, ainsi que les '
                 'lignes de swap entre banques centrales.',
                 'Le fait interdit d’assimiler flottement et absence de politique de '
                 'change : la distinction pertinente n’est pas entre intervention et '
                 'non-intervention, mais entre un engagement de parité et une '
                 'intervention discrétionnaire.'),
        ],
        'diss': [
            diss('Sujet du type « Existe-t-il un bon régime de change ? »',
                 'La question appelle d’abord un refus de la dichotomie : le cours montre '
                 'que les régimes forment un continuum entre ancrage strict et flottement '
                 'libre, de la dollarisation au flottement en passant par l’union '
                 'monétaire, la caisse d’émission et les bandes de fluctuation. La question '
                 'n’est donc pas de choisir entre deux régimes mais de situer un degré '
                 'd’engagement. On expose ensuite l’arbitrage par le triangle '
                 'd’incompatibilité : chaque degré achète de la stabilité en cédant de '
                 'l’autonomie, ou l’inverse. On confronte alors les deux promesses du '
                 'flottement, défendues par Milton Friedman — ajustement automatique et '
                 'autonomie monétaire — aux faits que le cours oppose : les avantages '
                 'théoriques du flottement sont largement remis en question, la crise de '
                 'la dette des années 1980 montre que l’autonomie n’a pas protégé les pays '
                 'endettés en dollars, et Calvo et Reinhart établissent en 2002 que '
                 'beaucoup de pays officiellement flottants n’osent pas laisser varier '
                 'leur monnaie. Symétriquement, la fixité réduit le risque de change et '
                 'favorise le commerce, mais n’élimine pas le déséquilibre : elle en '
                 'reporte l’ajustement sur les réserves puis sur les prix et l’activité '
                 'internes, et peut se briser, comme le currency board argentin en 2002. '
                 'On conclut que le bon régime est celui qui correspond à la structure du '
                 'pays : degré d’ouverture commerciale, devise de l’endettement, '
                 'profondeur des marchés financiers et crédibilité des institutions.',
                 'Le plan par continuum est supérieur au plan pour-contre parce qu’il '
                 'répond à la forme de la question : s’il n’existe pas un bon régime, c’est '
                 'parce que le critère de choix n’est pas le régime lui-même mais '
                 'l’appariement entre le régime et la structure de l’économie.',
                 'La répartition de 2025 : vingt-neuf pays en arrimage ferme, '
                 'quatre-vingt-huit en arrimage souple, soixante-six en flottement — la '
                 'majorité se tenant précisément entre les deux extrêmes.'),
        ],
    },
    ch=['28'],
    voisins=['n20-crise-change', 'n21-etalon-or'],
    apports=[
        ap('26', '4. Les régimes de change forment un continuum entre ancrage strict et flottement libre',
           'Le continuum des régimes',
           'Le chapitre remplace l’opposition binaire par une échelle. Il échelonne la '
           'dollarisation et l’euroïsation, l’union monétaire, la caisse d’émission, les '
           'régimes conventionnels de change fixe avec leurs bandes, puis le flottement. '
           'Il précise de surcroît que le choix du régime relève de la souveraineté '
           'monétaire : c’est une décision, non une donnée.',
           'Transforme l’introduction d’une dissertation sur les changes : au lieu '
           'd’opposer fixe et flottant, situer le pays étudié sur le continuum, ce qui '
           'permet de comparer franc CFA, dollar de Hong Kong, euro et yuan sans les '
           'confondre.'),
        ap('26', '7. La caisse d’émission ou currency board',
           'La caisse d’émission',
           'Le chapitre définit un régime intermédiaire que la présentation initiale '
           'ignorait : la convertibilité à parité fixe, avec une émission de monnaie '
           'centrale étroitement liée aux réserves en devise. L’engagement y est gagé sur '
           'un stock, donc plus crédible, mais l’autonomie monétaire y est presque nulle.',
           'Fournit l’exemple argentin de 2001-2002, où la parité avec le dollar prive le '
           'pays de tout instrument face à la récession et débouche sur le défaut puis '
           'l’abandon de la parité. C’est le cas limite à citer pour montrer que la '
           'crédibilité maximale a un coût maximal.'),
        ap('26', '11. Même en changes flottants, les banques centrales peuvent intervenir',
           'Le flottement n’est pas l’abstention',
           'Le chapitre démonte l’assimilation entre flottement et absence de politique de '
           'change. Il détaille les deux types d’intervention — soutenir la monnaie, '
           'freiner une appréciation — et leurs instruments, ventes et achats de devises, '
           'réserves de change, lignes de swap entre banques centrales.',
           'Permet de traiter les accords du Plaza de 1985 et du Louvre de 1987 à leur '
           'juste place : non comme des exceptions, mais comme la preuve qu’un régime '
           'flottant comporte une politique de change discrétionnaire.'),
        ap('26', '6. Les avantages théoriques du flottement sont pourtant largement remis en question par les faits',
           'Les promesses du flottement à l’épreuve des faits',
           'Le chapitre oppose la thèse de Friedman — ajustement automatique et autonomie '
           'retrouvée — à son démenti empirique, et fournit la démonstration la plus forte '
           'avec la crise de la dette des années 1980 : le recyclage des pétrodollars, puis '
           'le choc Volcker, montrent que le flottement n’a pas protégé les pays endettés '
           'en dollars.',
           'C’est l’antithèse attendue de tout sujet sur les régimes de change. Elle a '
           'l’avantage d’être historique plutôt que théorique : le flottement est jugé sur '
           'un épisode daté, ce qui évite la discussion abstraite sur les mérites du '
           'marché.'),
    ],
)

# --------------------------------------------- n20-devaluation-reevaluation
dossier(
    'n20-devaluation-reevaluation',
    defi=(
        'La dévaluation est une baisse du cours d’une monnaie décidée par l’État dans un '
        'système de change fixe, la réévaluation la décision symétrique de hausse ; le '
        'cours les oppose à la dépréciation et à l’appréciation, qui résultent du marché '
        'en régime flottant. Le chapitre 6 de 2ᵉ année ajoute la distinction décisive '
        'entre la dévaluation subie, imposée par un déficit persistant ou une attaque '
        'spéculative quand les réserves s’épuisent, et la dévaluation compétitive, '
        'décidée pour obtenir un avantage commercial.'
    ),
    expl=(
        'Le cours définit la dévaluation par contraste. La dépréciation est la baisse du '
        'cours d’une monnaie dans un système de change flottant ; la dévaluation est une '
        'baisse décidée par l’État dans un système de change fixe. Cette opposition '
        'suppose la distinction des régimes : modifier une parité est une décision '
        'publique, tandis qu’en régime flottant aucune décision n’est requise. Le '
        'chapitre 6 de 2ᵉ année reprend cette définition et en fait le point de départ '
        'd’une analyse complète de l’instrument, en cinq moments. Premier moment, la '
        'distinction entre subir et choisir. Une dévaluation est subie lorsqu’un pays '
        'connaît un déficit extérieur persistant ou une attaque spéculative, que la banque '
        'centrale tente de défendre la parité, et que l’insuffisance des réserves finit par '
        'contraindre à dévaluer. Elle est compétitive lorsque le pays réduit volontairement '
        'la valeur officielle de sa monnaie pour obtenir un avantage commercial. La '
        'différence n’est pas de degré mais de nature, et elle commande l’interprétation : '
        'la première est un échec de la défense d’une parité, la seconde un instrument de '
        'politique économique. Deuxième moment, l’encadrement international. Dans un système '
        'coordonné comme Bretton Woods, les États ne pouvaient pas modifier librement leurs '
        'parités ; le FMI surveillait les modifications, les changements cumulés dépassant '
        'dix pour cent relevant d’une procédure de consultation et d’examen. La raison est '
        'explicite : une dévaluation compétitive procure un avantage au détriment des '
        'partenaires, et si chaque pays adopte cette stratégie, les dévaluations '
        'compétitives dégénèrent en guerre des changes. Troisième moment, les effets '
        'attendus, que le cours décompose en quatre étapes — modification des prix relatifs, '
        'réaction des volumes échangés, amélioration du solde commercial, stimulation de '
        'l’activité — tout en élargissant le champ au-delà du commerce de marchandises : '
        'une dépréciation rend les actifs nationaux moins chers pour les investisseurs '
        'étrangers et peut favoriser les investissements productifs entrants, mais peut '
        'aussi provoquer des sorties de capitaux financiers si elle dégrade la confiance ; '
        'elle soutient les recettes touristiques, activité sensible au pouvoir d’achat des '
        'visiteurs étrangers ; elle alimente l’inflation importée par les biens de '
        'consommation et par les intrants ; et elle alourdit les dettes libellées en '
        'devises. Quatrième moment, les quatre conditions d’efficacité, qui sont l’apport '
        'majeur du chapitre. Il faut que les volumes réagissent, ce que formalise la '
        'condition de Marshall-Lerner : la somme des élasticités-prix des demandes '
        'd’exportations et d’importations, prises en valeur absolue, doit dépasser l’unité. '
        'Il faut que les exportations soient sensibles aux prix, ce qui dépend de la '
        'spécialisation : une spécialisation en compétitivité hors prix rend la dévaluation '
        'peu efficace, car les acheteurs privilégient la qualité, l’innovation, la marque '
        'et la technologie. Il faut que les importations soient substituables, ce qui '
        'exclut les importations indispensables comme le pétrole et suppose un appareil '
        'productif capable de prendre le relais — une économie fortement désindustrialisée '
        'ne peut donc pas réduire sa dépendance extérieure par une dévaluation. Il faut '
        'enfin que les entreprises répercutent le gain de change sur leurs prix plutôt que '
        'de l’absorber en marges, ce qu’un marché peu concurrentiel ne garantit pas. '
        'Cinquième moment, le risque d’enchaînement cumulatif : lorsque les gains sont '
        'insuffisants et que l’inflation importée s’accumule, le pays entre dans le cercle '
        'vicieux de la monnaie faible, où la dévaluation destinée à restaurer la '
        'compétitivité finit par entretenir l’inflation, les déficits et l’anticipation de '
        'nouvelles dévaluations. Le cours oppose à cette trajectoire la stratégie inverse, '
        'celle de la désinflation compétitive et de la monnaie forte.'
    ),
    fix={
        'args': {3: arg(
            'Elle éclaire par symétrie l’effet d’une réévaluation, et plus largement la '
            'stratégie inverse de la dévaluation compétitive : celle de la monnaie forte et '
            'de la désinflation compétitive, à laquelle le chapitre 6 consacre une partie '
            'entière.',
            'L’argument suppose l’énoncé du cours : une monnaie qui se réévalue rend les '
            'exportations moins compétitives, mais abaisse le coût des importations, donc '
            'contient l’inflation importée et préserve le pouvoir d’achat.',
            'Les deux stratégies ne s’évaluent pas sur le même horizon : la dévaluation '
            'cherche un gain de compétitivité immédiat au risque du cercle vicieux de la '
            'monnaie faible, la monnaie forte accepte une perte de compétitivité-prix '
            'immédiate pour contenir durablement les coûts — l’arbitrage porte donc sur ce '
            'que l’on préfère sacrifier, et non sur l’efficacité d’un instrument.'
        )},
    },
    sup={'aut': [1, 2, 3]},
    add={
        'aut': [
            aut('Alfred Marshall',
                'Une dévaluation n’améliore le solde commercial que si la somme des '
                'élasticités-prix des demandes d’exportations et d’importations, prises en '
                'valeur absolue, dépasse l’unité.',
                'Le chapitre 6 place le théorème des élasticités critiques de '
                'Marshall-Lerner au centre des conditions d’efficacité d’une dévaluation. '
                'Son apport est de déplacer l’attention de l’instrument vers la demande : '
                'ce qui décide du résultat n’est pas l’ampleur de la baisse décidée, mais '
                'la sensibilité des acheteurs étrangers et nationaux à la modification des '
                'prix relatifs. Le cours en tire la formule qui résume tout le chapitre : '
                'ce n’est pas la baisse du taux de change qui garantit l’amélioration du '
                'solde commercial, mais la réaction des volumes échangés.'),
            aut('Dominique Plihon',
                'Les effets d’une dévaluation ne sont pas immédiats : le solde commercial '
                'suit une courbe en J.',
                'Le graphique de Plihon que reprend le chapitre 6 représente l’évolution du '
                'solde commercial après une dévaluation, le temps en abscisse et le solde en '
                'ordonnée. Il rend visible le décalage entre les effets-prix, immédiats et '
                'défavorables, et les effets-volume, différés et favorables. C’est ce '
                'décalage qui explique qu’une dévaluation dégrade d’abord le solde, et '
                'pourquoi l’instrument expose politiquement celui qui l’emploie : le coût '
                'précède le bénéfice.'),
        ],
        'mec': [
            mec('Subir ou choisir : deux dévaluations de nature différente',
                'La dévaluation subie est l’issue d’une défense perdue : déficit extérieur '
                'persistant ou attaque spéculative, tentative de maintien de la parité, '
                'épuisement des réserves, puis dévaluation contrainte. La dévaluation '
                'compétitive est au contraire un choix, destiné à obtenir un avantage '
                'commercial. La conséquence pratique est importante : la première signale '
                'au marché que la parité n’était pas tenable, ce qui peut appeler de '
                'nouvelles attaques, tandis que la seconde peut appeler des représailles '
                'des partenaires.'),
            mec('Le comportement de marge, maillon souvent oublié',
                'Une dévaluation n’abaisse pas mécaniquement les prix à l’exportation : '
                'elle offre aux entreprises un gain de change dont elles choisissent '
                'l’affectation. Les répercuter sur les prix accroît les volumes vendus ; '
                'les conserver en marges accroît la capacité d’investissement. Le cours '
                'relie ce choix à l’intensité de la concurrence : un marché très '
                'concurrentiel pousse à répercuter, un marché peu concurrentiel permet de '
                'conserver. La transmission de la dévaluation aux prix est donc partielle, '
                'et d’autant plus faible que les entreprises disposent d’un pouvoir de '
                'marché.'),
            mec('Le cercle vicieux de la monnaie faible',
                'Lorsque les gains de compétitivité sont insuffisants, le cours décrit un '
                'enchaînement cumulatif : dévaluation initiale, inflation importée, perte '
                'du gain de compétitivité-prix, déficit extérieur persistant, anticipation '
                'de nouvelles dévaluations, pression accrue sur la monnaie. L’instrument '
                'se retourne alors contre son objectif, et le pays s’enferme dans une '
                'suite de dévaluations dont chacune appelle la suivante.'),
        ],
        'faits': [
            fait('Dans le dispositif initial de Bretton Woods, les changements cumulés de '
                 'parité dépassant 10 % relevaient d’une procédure de consultation et '
                 'd’examen par le FMI ; le cours avertit de ne pas présenter ce seuil, ni '
                 'celui de 15 % que la retranscription évoque, comme une règle générale et '
                 'permanente d’autorisation automatique.',
                 'La prudence du cours est à reprendre telle quelle : ce qui importe n’est '
                 'pas le chiffre mais le principe, les dévaluations étaient encadrées pour '
                 'éviter des stratégies concurrentielles déstabilisatrices.'),
            fait('Le cours illustre la transmission incomplète d’un gain de coût par '
                 'l’exemple des stocks stratégiques de diesel mis sur le marché pour faire '
                 'baisser les prix : les distributeurs peuvent choisir de ne pas '
                 'répercuter intégralement la baisse et d’augmenter leurs marges.',
                 'L’analogie éclaire le mécanisme de la dévaluation sans recourir au '
                 'change : c’est le même arbitrage entre prix et marge, et il se résout de '
                 'la même manière, par le degré de concurrence.'),
        ],
        'diss': [
            diss('Sujet du type « La dévaluation est-elle encore un instrument de '
                 'politique économique ? »',
                 'La réponse se construit par conditions emboîtées, en suivant les quatre '
                 'exigences que le cours énumère. Première condition, la réaction des '
                 'volumes : la condition de Marshall-Lerner exige que la somme des '
                 'élasticités-prix des exportations et des importations, en valeur absolue, '
                 'dépasse l’unité, faute de quoi la hausse de la facture importée l’emporte '
                 'sur le gain à l’exportation. Deuxième condition, la spécialisation : une '
                 'économie spécialisée en compétitivité hors prix, dont les acheteurs '
                 'privilégient la qualité, l’innovation et la marque, tire peu de profit '
                 'd’une baisse de prix — plus un pays monte en gamme, moins ses '
                 'exportations dépendent des prix. Troisième condition, la substituabilité '
                 'des importations : il faut que les consommateurs puissent renoncer aux '
                 'produits étrangers ou que des substituts nationaux existent, ce qu’une '
                 'économie désindustrialisée ne permet pas, et ce que les importations '
                 'indispensables comme le pétrole excluent. Quatrième condition, le '
                 'comportement de marge : les entreprises peuvent conserver le gain de '
                 'change au lieu de le répercuter, d’autant plus que la concurrence est '
                 'faible. On ajoute la contrainte institutionnelle : l’instrument n’existe '
                 'que dans un régime de change fixe ou administré, et il a disparu pour les '
                 'membres d’une union monétaire. On conclut que la dévaluation reste un '
                 'instrument disponible pour certains pays, mais que son efficacité dépend '
                 'de la structure productive bien plus que de l’ampleur de la baisse — et '
                 'qu’à défaut de ces conditions, elle enclenche le cercle vicieux de la '
                 'monnaie faible plutôt que la remontée du J.',
                 'Le plan par conditions est le bon parce que le cours lui-même construit '
                 'ainsi sa démonstration : ce n’est pas la baisse du taux de change qui '
                 'garantit l’amélioration du solde commercial, mais la réaction des '
                 'volumes échangés. Chaque condition manquante fournit une partie.',
                 'Le contraste franco-allemand du début des années 2000 : modération '
                 'salariale et réformes Hartz d’un côté, pressions sur les marges et '
                 'délocalisations de l’autre, deux stratégies de compétitivité qui se '
                 'jouent sur les coûts et les marges plutôt que sur le change.'),
        ],
    },
    ch=['28'],
    voisins=['n20-condition-de-marshall-lerner', 'n19-competitivite-hors-prix'],
    apports=[
        ap('26', '1. Dévaluation subie et dévaluation compétitive',
           'Subir ou choisir une dévaluation',
           'Le chapitre introduit la distinction que la définition par contraste ne '
           'donnait pas. La dévaluation subie résulte de contraintes économiques ou '
           'financières — déficit persistant, attaque spéculative, réserves insuffisantes ; '
           'la dévaluation compétitive est une décision visant volontairement un avantage '
           'commercial.',
           'Permet de qualifier un épisode avant de l’évaluer. Présenter la dévaluation du '
           'franc de 1983 ou celle du peso en 1994 comme des choix serait un contresens : '
           'ce sont des défenses perdues, ce qui change entièrement la leçon qu’on en tire.'),
        ap('26', '2. Un encadrement international des dévaluations',
           'Pourquoi les dévaluations étaient encadrées',
           'Le chapitre explique la logique collective de l’encadrement : une dévaluation '
           'compétitive procure un avantage au détriment des partenaires, et sa '
           'généralisation produit une guerre des changes. Le FMI surveillait donc les '
           'modifications de parité dans le dispositif de Bretton Woods.',
           'Relie la dévaluation au problème de l’action collective, donc aux biens publics '
           'mondiaux et au dumping monétaire. C’est le pont à emprunter pour passer d’un '
           'sujet technique sur le change à un sujet sur la coopération internationale.'),
        ap('26', '17. Le comportement de marge peut limiter les gains de compétitivité',
           'Le comportement de marge',
           'Le chapitre introduit un maillon que les présentations rapides omettent : '
           'entre la baisse du taux de change et la baisse des prix à l’exportation '
           's’intercale une décision d’entreprise. Répercuter le gain accroît les volumes, '
           'le conserver accroît les marges et la capacité d’investissement — et le degré '
           'de concurrence détermine lequel des deux l’emporte.',
           'Fournit une condition d’efficacité supplémentaire, distincte des élasticités. '
           'Elle permet d’expliquer qu’une dévaluation de même ampleur ait des effets '
           'différents selon la structure des marchés, et de faire le lien avec la '
           'stratégie allemande de préservation des marges au début des années 2000.'),
        ap('26', '21. Le cercle vicieux d’une monnaie faible',
           'Le cercle vicieux de la monnaie faible',
           'Le chapitre décrit en huit étapes le retournement de l’instrument contre son '
           'objectif : la dévaluation initiale nourrit l’inflation importée, qui érode le '
           'gain de compétitivité, ce qui entretient le déficit et l’anticipation de '
           'nouvelles dévaluations.',
           'C’est la conclusion critique à réserver pour la dernière partie d’un sujet sur '
           'la politique de change. Elle s’oppose terme à terme à la stratégie de '
           'désinflation compétitive et de monnaie forte, ce qui donne une alternative '
           'claire plutôt qu’une réserve vague.'),
    ],
)

# --------------------------------------------------------- n20-courbe-en-j
dossier(
    'n20-courbe-en-j',
    defi=(
        'La courbe en J décrit la trajectoire du solde commercial après une dépréciation : '
        'le solde se dégrade d’abord, parce que les prix varient immédiatement alors que '
        'les volumes restent rigides, puis se redresse lorsque les effets-volume '
        'apparaissent. Le chapitre 6 de 2ᵉ année en donne la représentation graphique '
        'd’après Dominique Plihon, en distingue trois phases et nomme la condition du '
        'retournement : le théorème des élasticités critiques de Marshall-Lerner.'
    ),
    expl=(
        'Le cours de première année introduit la courbe en J comme la contrepartie du '
        'cercle vicieux des monnaies faibles. Ce cercle est le suivant : un déficit '
        'extérieur déprécie la monnaie, la dépréciation renchérit les importations, ce qui '
        'aggrave le déficit et déprécie encore la monnaie ; et comme de nombreux biens sont '
        'libellés en dollars — pétrole, matières premières, biens importés — les mêmes '
        'quantités coûtent davantage en monnaie nationale, ce qui peut produire une '
        'inflation importée voire, dans les cas extrêmes, une hyperinflation, le cours '
        'citant l’Argentine, le Liban et la Turquie. Mais ce cercle ne s’enclenche pas '
        'nécessairement, car une monnaie plus faible rend aussi les exportations moins '
        'chères pour les étrangers : si elles réagissent suffisamment, le gain de '
        'compétitivité-prix peut à terme améliorer le solde extérieur. Le chapitre 6 de '
        '2ᵉ année donne à cette intuition sa forme complète. Il représente la courbe '
        'd’après le graphique de Dominique Plihon, avec le temps en abscisse et le solde '
        'commercial en ordonnée, et distingue trois phases. Phase 1, à court terme : les '
        'contrats et commandes ont déjà été conclus, les volumes restent inchangés, mais '
        'la dépréciation modifie immédiatement les prix relatifs ; les effets-prix '
        'dominent donc les effets-volume, et le solde se dégrade. Le cours apporte ici une '
        'précision décisive sur l’origine de cette dégradation : elle dépend de la monnaie '
        'de facturation. Si les importations sont facturées en devises et que leurs prix '
        'restent inchangés, leur coût en monnaie nationale augmente immédiatement, tandis '
        'que les recettes d’exportation exprimées en monnaie nationale ne diminuent pas '
        'nécessairement — un exportateur qui maintient ses prix en monnaie nationale voit '
        'ses produits devenir moins chers pour les acheteurs étrangers sans que ses '
        'recettes unitaires baissent. La dégradation initiale provient donc principalement '
        'du renchérissement des importations, et non d’une perte sur les exportations. '
        'Phase 2, à moyen terme : les consommateurs et les entreprises adaptent leurs '
        'achats, les producteurs nationaux augmentent leur production pour satisfaire la '
        'demande étrangère supplémentaire, et le solde commence à s’améliorer. Pourquoi ce '
        'délai ? Parce que les entreprises étrangères ne changent pas instantanément de '
        'fournisseur, que les consommateurs ne remplacent pas immédiatement leurs produits '
        'importés, et que les capacités de production ne s’ajustent pas du jour au '
        'lendemain. Phase 3, à plus long terme : si les effets-volume sont suffisants, le '
        'déficit diminue voire laisse place à un excédent ; mais si l’inflation importée '
        'renchérit durablement les coûts nationaux, les gains de compétitivité '
        'disparaissent progressivement. La remontée n’est donc pas acquise, et le chapitre '
        'nomme précisément ce dont elle dépend : la sensibilité des quantités exportées et '
        'importées aux variations de prix, c’est-à-dire les élasticités, dont le théorème '
        'de Marshall-Lerner établit le seuil critique. La courbe en J et la condition de '
        'Marshall-Lerner forment ainsi un couple : la première décrit la trajectoire dans '
        'le temps, la seconde énonce à quelle condition cette trajectoire remonte. Enfin, '
        'la courbe éclaire par symétrie la politique de dévaluation, qui produit le même '
        'profil temporel — une dégradation initiale puis un redressement conditionnel — ce '
        'qui explique que l’instrument soit à la fois attrayant et décevant à court terme, '
        'et pourquoi il expose politiquement celui qui l’emploie.'
    ),
    fix={
        'args': {2: arg(
            'Elle fait dépendre le résultat de la réaction des volumes, ce que le théorème '
            'de Marshall-Lerner transforme en condition chiffrable : la somme des '
            'élasticités-prix des demandes d’exportations et d’importations, prises en '
            'valeur absolue, doit être supérieure à l’unité.',
            'Le cours précise les hypothèses sous lesquelles cette condition simple est '
            'valable : une situation initiale de commerce équilibré, et des hypothèses '
            'particulières de prix et de facturation.',
            'Les élasticités ne sont pas des données : elles dépendent de la spécialisation '
            'productive et de la structure des importations, de sorte que la condition est '
            'moins un critère à vérifier qu’un programme d’analyse de l’appareil '
            'productif.'
        ), 3: arg(
            'Elle éclaire directement la politique de dévaluation, dont elle explique '
            'l’efficacité différée : le chapitre 6 présente d’ailleurs la courbe à propos '
            'd’une dévaluation, et non d’une simple dépréciation de marché.',
            'Le graphique de Dominique Plihon que reprend le cours porte en abscisse le '
            'temps écoulé depuis la dévaluation et en ordonnée le solde commercial : la '
            'trajectoire décrite est donc bien celle d’une décision publique en régime de '
            'change fixe ou administré.',
            'La symétrie entre dévaluation et dépréciation a une limite : une dévaluation '
            'décidée signale au marché que la parité était difficile à tenir, ce qui peut '
            'appeler de nouvelles attaques, alors qu’une dépréciation de marché ne porte '
            'pas ce signal.'
        )},
    },
    sup={'aut': [0, 1, 2, 3]},
    add={
        'mec': [
            mec('Pourquoi le solde se dégrade d’abord : la monnaie de facturation',
                'La dégradation initiale n’est pas symétrique entre exportations et '
                'importations, et le cours en donne la raison. Si les importations sont '
                'facturées en devises et que leurs prix restent inchangés, leur coût en '
                'monnaie nationale augmente immédiatement. En revanche, un exportateur qui '
                'maintient ses prix en monnaie nationale voit ses produits devenir moins '
                'chers pour les acheteurs étrangers sans que ses recettes unitaires '
                'baissent. La branche descendante du J provient donc principalement du '
                'renchérissement de la facture importée, non d’une perte à '
                'l’exportation.'),
            mec('La condition de remontée : les élasticités critiques',
                'La remontée de la courbe dépend de la sensibilité des quantités aux '
                'variations de prix. Le théorème de Marshall-Lerner en fixe le seuil : la '
                'somme des élasticités-prix des demandes d’exportations et d’importations, '
                'prises en valeur absolue, doit dépasser l’unité. Au-dessous, les volumes '
                'réagissent trop peu et la hausse de la facture importée l’emporte '
                'durablement ; le solde ne remonte pas, et la courbe n’a plus la forme '
                'd’un J.'),
            mec('La troisième phase : amélioration ou érosion',
                'Le cours ajoute une phase que les présentations en deux temps omettent. '
                'À plus long terme, deux issues sont possibles. Si les effets-volume sont '
                'suffisants, le déficit se réduit voire se renverse. Mais si l’inflation '
                'importée renchérit durablement les coûts nationaux, le gain de '
                'compétitivité initial s’érode et le solde se dégrade à nouveau. La courbe '
                'en J n’est donc pas une loi de retour à l’équilibre : c’est une '
                'trajectoire dont la fin dépend de la transmission de la dépréciation aux '
                'prix internes.'),
        ],
        'aut': [
            aut('Dominique Plihon',
                'La trajectoire du solde commercial après une dévaluation prend la forme '
                'd’un J : dégradation initiale, puis redressement progressif.',
                'Le chapitre 6 construit sa présentation de la courbe en J à partir du '
                'graphique de Plihon, avec le temps écoulé depuis la dévaluation en '
                'abscisse et le solde commercial en ordonnée. L’apport de cette '
                'représentation est de rendre visible le décalage entre effets-prix, '
                'immédiats, et effets-volume, différés : c’est ce décalage, et non une '
                'quelconque inefficacité de l’instrument, qui explique la dégradation '
                'initiale du solde.'),
            aut('Alfred Marshall',
                'Une dévaluation n’améliore le solde commercial que si les quantités '
                'échangées réagissent suffisamment aux prix.',
                'Le cours désigne sous le nom de théorème des élasticités critiques de '
                'Marshall-Lerner la condition qui gouverne la remontée de la courbe en J : '
                'la somme des élasticités-prix des demandes d’exportations et '
                'd’importations, prises en valeur absolue, doit être supérieure à l’unité. '
                'Au-dessous de ce seuil, l’effet-prix défavorable sur la facture importée '
                'l’emporte sur l’effet-volume favorable aux exportations, et la dévaluation '
                'dégrade le solde au lieu de l’améliorer.'),
        ],
        'faits': [
            fait('Le chapitre 6 distingue trois phases : à court terme les effets-prix '
                 'dominent et le solde se dégrade ; à moyen terme les effets-volume '
                 'apparaissent et le solde s’améliore ; à plus long terme les gains '
                 'peuvent s’amplifier ou s’éroder si l’inflation importée renchérit '
                 'durablement les coûts nationaux.',
                 'La troisième phase est ce qui distingue une analyse complète d’une '
                 'présentation scolaire : elle rappelle que la remontée du J n’est pas un '
                 'point d’arrivée, et relie la courbe au cercle vicieux de la monnaie '
                 'faible.'),
            fait('L’illustration chiffrée du cours compare deux dévaluations de 10 % à '
                 'partir d’un solde nul : avec des élasticités élevées, exportations 108 et '
                 'importations 103,4, soit un solde de + 4,6 ; avec des élasticités faibles, '
                 'un solde de 103 − 107,8 = − 4,8.',
                 'Le même choc produit des effets opposés : la démonstration établit que ce '
                 'n’est pas l’ampleur de la dévaluation qui commande le résultat mais la '
                 'réaction des volumes. Le cours précise qu’il s’agit d’une illustration '
                 'simplifiée et non d’une démonstration exacte du théorème.'),
        ],
    },
    ch=['26'],
    voisins=['n20-condition-de-marshall-lerner', 'n14-inflation-importee'],
    apports=[
        ap('26', '11. La courbe en J : les effets bénéfiques ne sont pas immédiats',
           'La courbe en J, en trois phases',
           'Le chapitre donne la représentation graphique d’après Dominique Plihon et '
           'décompose la trajectoire en trois phases au lieu de deux : domination des '
           'effets-prix, apparition des effets-volume, puis amplification ou érosion des '
           'gains selon la transmission de la dépréciation aux coûts internes.',
           'La troisième phase est le gain principal pour une copie : elle permet de ne pas '
           'conclure sur la remontée, et d’enchaîner sur le cercle vicieux de la monnaie '
           'faible — ce qui transforme une description en problème.'),
        ap('26', '12. Précision sur la mesure du solde commercial',
           'La monnaie de facturation explique la branche descendante',
           'Le chapitre explique précisément d’où vient la dégradation initiale : des '
           'importations facturées en devises, dont le coût en monnaie nationale augmente '
           'immédiatement, alors que les recettes d’exportation en monnaie nationale ne '
           'diminuent pas nécessairement.',
           'Évite l’explication approximative selon laquelle « on vend moins cher ». La '
           'précision sur la facturation est exactement ce qui distingue une copie qui a '
           'compris le mécanisme d’une copie qui le récite.'),
        ap('26', '13. La condition de Marshall-Lerner : les élasticités critiques',
           'Le théorème des élasticités critiques',
           'Le chapitre nomme et formalise la condition dont dépend la remontée du J : la '
           'somme des élasticités-prix des demandes d’exportations et d’importations, '
           'prises en valeur absolue, doit dépasser l’unité. Il en distingue les trois cas '
           '— somme supérieure, égale, inférieure à un — et signale les hypothèses de la '
           'formulation simple.',
           'Comble le manque que signalait l’ancienne version de ce dossier. La courbe en J '
           'et Marshall-Lerner doivent désormais être mobilisées ensemble : la première '
           'décrit la trajectoire, la seconde énonce à quelle condition elle remonte.'),
        ap('26', '14. Illustration : des élasticités fortes ou faibles changent le résultat',
           'Deux dévaluations identiques, deux résultats opposés',
           'Le tableau comparatif du cours montre qu’une dévaluation de 10 % améliore le '
           'solde de + 4,6 avec des élasticités élevées et le dégrade de − 4,8 avec des '
           'élasticités faibles, à partir d’un solde initialement nul.',
           'Chiffrage simple et mémorisable, qui remplace avantageusement une affirmation '
           'théorique. Le cours avertit qu’il s’agit d’une illustration simplifiée : le '
           'reprendre avec cette précaution montre la maîtrise du statut de l’exemple.'),
    ],
)
