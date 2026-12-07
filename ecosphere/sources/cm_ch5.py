# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 5."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('5',
          'Les défaillances du marché',
          'Une défaillance de marché est une situation dans laquelle le marché '
          'concurrentiel n’arrive pas à allouer les ressources de façon optimale : on '
          'produit trop ou pas assez, trop cher ou pas assez cher. Le chapitre en examine '
          'quatre — monopole naturel, biens collectifs et communs, externalités, '
          'asymétries d’information — puis les solutions et leurs limites.',
          'Les défaillances du marché')

# ======================================== 1. monopole
C.zone()
C.branche(
    'Le monopole comme défaillance',
    partie(
        'Le monopole n’est pas automatiquement une défaillance : tout dépend de son '
        'origine. Cette partie pose d’abord le critère d’efficacité — prix égal au coût '
        'marginal — puis examine quatre types de monopoles, dont un seul constitue une '
        'véritable défaillance structurelle.',
        ['Le critère d’efficacité vient d’abord : il sert de référence à toute la suite du '
         'chapitre.',
         'Le comportement du monopoleur montre ensuite pourquoi ce critère n’est pas '
         'respecté.',
         'Le monopole naturel est la véritable défaillance : le marché ne peut pas la '
         'résoudre seul.',
         'Les monopoles d’innovation, d’institution et de réseau concluent : ils peuvent '
         'être justifiés, mais restent coûteux.']),
    'LE MONOPOLE COMME DEFAILLANCE DE MARCHE',
    schemas=['s1', 's2'],
    sous=(
        C.sous('L’allocation efficace : P = Cm',
               notion('En microéconomie standard, une allocation est efficace lorsque les '
                      'ressources sont utilisées de manière optimale, et la condition '
                      'fondamentale est l’égalité du prix et du coût marginal. Lorsqu’elle '
                      'est respectée, la quantité produite est optimale, le surplus total '
                      'est maximal, il n’y a ni pénurie ni gaspillage, et le bien-être '
                      'collectif est maximisé.',
                      dist=('Référence théorique et description du réel',
                            'Cette situation correspond à la concurrence pure et parfaite, '
                            'qui sert de référence théorique. Toute structure de marché qui '
                            'empêche l’égalité du prix et du coût marginal conduit donc à '
                            'une allocation sous-optimale : c’est la définition opératoire '
                            'de la défaillance.'),
                      ex='En concurrence pure et parfaite, la demande adressée à la firme '
                         'est parfaitement élastique, ce qui garantit l’égalité entre le '
                         'prix, la recette marginale et le coût marginal. Dès que la '
                         'demande adressée à la firme n’est plus parfaitement élastique, '
                         'l’égalité se rompt.',
                      note='Arthur Pigou, successeur de Marshall et rival de Keynes, est '
                           'libéral, mais considère qu’il existe des situations où le '
                           'marché est défaillant et où l’État est légitime pour '
                           'intervenir : c’est le courant de l’économie du bien-être.'),
               'Principe de base l allocation efficace'),
        C.sous('Le comportement du monopoleur',
               meca('Un monopole est une situation où une seule entreprise produit et vend '
                    'un bien, sans substitut proche, et où le monopoleur est price maker. '
                    'Son comportement s’écarte systématiquement de l’optimum social.',
                    [('Le monopoleur choisit le couple prix-quantité qui maximise son '
                      'profit.',
                      'Parce qu’il n’est pas price taker : il peut choisir, contrairement à '
                      'la firme en concurrence pure et parfaite.'),
                     ('Il observe la demande et connaît la disposition à payer des '
                      'consommateurs.',
                      'Parce qu’étant seul, il fait face à la demande du marché tout '
                      'entier.'),
                     ('Il fixe son prix en fonction de cette disposition à payer, non du '
                      'coût marginal.',
                      'Parce que c’est ainsi qu’il capte le maximum de surplus : le prix de '
                      'monopole est le prix que les consommateurs acceptent de payer, non '
                      'le prix socialement optimal.'),
                     ('La quantité produite est plus faible et le prix plus élevé qu’en '
                      'concurrence.',
                      'Parce que réduire la quantité permet de maintenir un prix élevé : le '
                      'prix dépasse le coût marginal.')],
                    'Les conséquences sont au nombre de quatre : réduction du surplus du '
                    'consommateur, apparition d’une rente de monopole, perte sèche — le '
                    'triangle d’Harberger — et allocation sous-optimale des ressources. '
                    'L’équilibre de monopole se caractérise par l’égalité de la recette '
                    'marginale et du coût marginal, avec un prix supérieur au coût '
                    'marginal.',
                    hyp=['Si des substituts proches apparaissent, la demande adressée à la '
                         'firme devient plus élastique et le pouvoir de marché s’érode.',
                         'Si l’entrée est libre, la rente attire des concurrents et le '
                         'monopole ne dure pas : c’est pourquoi les barrières à l’entrée '
                         'sont la condition du monopole.'],
                    pts=['Price maker : le monopoleur choisit le couple prix-quantité.',
                         'Perte sèche : le triangle d’Harberger.',
                         'Rente de monopole : un profit dû à la seule position '
                         'dominante.']),
               'Le monopole definition et fonctionnement',
               schemas=['s1']),
        C.sous('Le monopole naturel : la véritable défaillance',
               notion('Un monopole naturel apparaît lorsque les coûts fixes sont très '
                      'élevés, les coûts marginaux très faibles et les rendements '
                      'croissants : une seule entreprise produit alors à moindre coût que '
                      'plusieurs entreprises concurrentes. C’est le cas de l’électricité, '
                      'des chemins de fer, des télécommunications et des réseaux.',
                      dist=('Monopole naturel et monopole de situation',
                            'Le monopole naturel ne résulte pas d’une stratégie mais de la '
                            'structure des coûts : la concurrence y serait collectivement '
                            'plus coûteuse. C’est pourquoi le marché ne peut pas résoudre '
                            'seul le problème, et c’est ce blocage structurel qui en fait '
                            'une véritable défaillance.'),
                      ex='Les solutions publiques possibles sont la nationalisation, la '
                         'régulation des prix par un prix plafond, la fixation du prix au '
                         'coût moyen, ou des subventions permettant d’atteindre l’égalité '
                         'du prix et du coût marginal. L’intervention publique y est '
                         'indispensable.'),
               'Le monopole naturel la veritable defaillance'),
        C.sous('Le monopole d’innovation et le brevet',
               auteur('Un monopole d’innovation apparaît lorsqu’un entrepreneur protège son '
                      'innovation par un brevet : un droit de propriété intellectuelle '
                      'donnant une exclusivité d’exploitation, pour une durée maximale de '
                      'vingt ans, sur un territoire donné. Joseph Schumpeter en donne la '
                      'justification théorique.',
                      'Le raisonnement de Schumpeter tient en deux propositions : la '
                      'concurrence doit être la règle, mais l’innovation doit être '
                      'protégée. Le monopole temporaire incite à innover, permet de '
                      'financer la recherche et développement, et favorise le progrès '
                      'technique. Les aspects positifs sont donc l’incitation à '
                      'l’innovation, la diffusion de nouvelles technologies et la '
                      'croissance à long terme. Les aspects négatifs sont l’accès limité '
                      'aux innovations — l’exemple des médicaments est donné — un '
                      'ralentissement possible de la diffusion si la protection est trop '
                      'large, et les stratégies de verrouillage par brevets abusifs.',
                      'Ce monopole est acceptable, mais doit rester temporaire : c’est la '
                      'formule la plus sûre, parce qu’elle énonce à la fois la '
                      'justification et sa limite. Le chapitre y revient avec la tragédie '
                      'des anti-communs de Heller.',
                      pts=['Brevet : exclusivité de vingt ans au maximum, sur un '
                           'territoire.',
                           'Schumpeter : la concurrence est la règle, l’innovation doit '
                           'être protégée.',
                           'Risque : verrouillage par brevets abusifs.']),
               'Les monopoles d innovation'),
        C.sous('Monopoles d’institution et effets de réseau',
               fait('Les monopoles d’institution sont créés par la loi ou la '
                    'réglementation, pour garantir un service public, contrôler des '
                    'secteurs sensibles ou protéger l’intérêt général : la Française des '
                    'jeux, la SNCF, les anciens monopoles énergétiques. Les monopoles '
                    'd’effet de réseau émergent lorsque l’utilité du service augmente avec '
                    'le nombre d’utilisateurs : réseaux sociaux, moteurs de recherche, '
                    'plateformes numériques.',
                    'Les deux cas s’opposent par leur origine mais se rejoignent par leurs '
                    'limites. L’État crée des monopoles d’institution pour éviter les abus '
                    'privés, assurer l’égalité d’accès, garantir la sécurité et stabiliser '
                    'certains secteurs : on y gagne la continuité du service et une logique '
                    'd’intérêt général, on y perd en efficacité, en concurrence et parfois '
                    'en innovation, avec des risques de bureaucratie et de défaillance de '
                    'l’État. Les monopoles de réseau apportent efficacité, standardisation '
                    'et innovation rapide, au risque d’une domination durable, d’un '
                    'verrouillage du marché, d’abus de position dominante et d’exploitation '
                    'des données.',
                    pts=['Monopoles d’institution : FDJ, SNCF, énergie.',
                         'Effets de réseau : l’utilité croît avec le nombre '
                         'd’utilisateurs.',
                         'Limite commune : l’égalité du prix et du coût marginal n’est pas '
                         'respectée.'],
                    note='Le bilan du cours est net : si certains monopoles peuvent être '
                         'justifiés par l’innovation, les rendements croissants ou '
                         'l’intérêt général, ils empêchent souvent l’égalité entre le prix '
                         'et le coût marginal, condition pourtant essentielle de '
                         'l’efficacité.'),
               'Les monopoles lies aux effets de reseau'),
    ))

# ======================================== 2. biens collectifs et communs
C.zone('Biens collectifs et biens communs')
C.branche(
    'Biens collectifs et biens communs',
    partie(
        'Certaines défaillances ne viennent pas de l’offre mais de la nature des biens '
        'échangés. Deux critères suffisent à les classer — la rivalité et '
        'l’excluabilité — et deux défaillances opposées en découlent : la sous-production '
        'des biens collectifs, la surexploitation des communs.',
        ['Les deux critères viennent d’abord : il ne faut surtout pas les confondre.',
         'Le passager clandestin explique ensuite pourquoi la non-excluabilité empêche de '
         'faire payer.',
         'Le statut des biens n’étant pas figé, la typologie dépend aussi de la technique '
         'et de la politique.',
         'Les deux défaillances concluent, symétriques : trop peu produit d’un côté, trop '
         'consommé de l’autre.']),
    'Biens collectifs et biens communs',
    schemas=['s2'],
    sous=(
        C.sous('Rivalité et excluabilité',
               notion('Deux critères permettent de classer les biens. La rivalité répond à '
                      'la question : est-ce que le fait que je consomme empêche quelqu’un '
                      'd’autre de consommer la même chose ? L’excluabilité répond à une '
                      'autre question : peut-on empêcher quelqu’un de consommer s’il ne '
                      'paie pas ?',
                      dist=('Rivalité et excluabilité',
                            'La rivalité est une propriété physique du bien : un pain au '
                            'chocolat mangé n’est plus disponible, l’éclairage public ne '
                            'gêne personne. L’excluabilité est une propriété technique ou '
                            'juridique : l’autoroute à péage est excluable, la lumière d’un '
                            'phare ne l’est pas. Les confondre rend toute la typologie '
                            'inopérante.'),
                      ex='Le croisement des deux critères donne quatre catégories : le bien '
                         'privé, rival et excluable ; le bien collectif pur, non rival et '
                         'non excluable ; le bien commun, rival et non excluable ; et le '
                         'bien de club, non rival mais excluable.',
                      note='La formule du cours résume le critère de rivalité : quand on '
                           'peut être plusieurs à consommer et que cela n’augmente pas le '
                           'coût, le bien est non rival.'),
               'Rivalite Excluabilite et typologie des biens'),
        C.sous('Le passager clandestin',
               meca('Le phare est l’exemple canonique du bien collectif pur : non rival, '
                    'puisque la lumière reste disponible pour un bateau comme pour cent ; '
                    'non excluable, puisqu’on ne peut mettre aucune barrière ni faire payer '
                    'un bateau en particulier. Le problème économique qui en découle est le '
                    'passager clandestin, analysé par Mancur Olson.',
                    [('Chaque bateau veut bénéficier de la lumière du phare.',
                      'Parce que le service lui est utile : la demande existe '
                      'réellement.'),
                     ('Mais aucun n’a intérêt à payer volontairement.',
                      'Parce que même sans payer, il profitera du phare : « pourquoi '
                      'paierais-je, puisque les autres vont en profiter aussi ? »'),
                     ('Personne ne finance, donc personne ne produit.',
                      'Parce qu’une entreprise privée ne peut ni faire payer ni contrôler '
                      'l’accès : elle ne peut donc pas être rentable.'),
                     ('Le bien n’existe pas, bien qu’il soit socialement utile.',
                      'Parce que le marché échoue complètement : c’est une défaillance par '
                      'excellence.')],
                    'Pour les biens collectifs purs, une seule solution existe réellement : '
                    'le financement par l’impôt. L’État collecte, finance '
                    'l’infrastructure, et fournit le bien à tous. Pour le phare, seul un '
                    'financement public permet son existence, car l’intérêt est collectif '
                    'alors qu’aucun intérêt privé individuel n’existe pour le produire.',
                    hyp=['Si une technique permet d’exclure les non-payeurs, le bien devient '
                         'un bien de club et peut être produit par le marché : c’est '
                         'exactement ce que montre la suite du chapitre sur le statut des '
                         'biens.',
                         'Si le nombre d’usagers est faible et qu’ils se connaissent, une '
                         'contribution volontaire devient possible : c’est la piste '
                         'qu’explorera Ostrom.'],
                    pts=['Free rider : consommer sans participer au financement.',
                         'Mancur Olson : l’analyse du passager clandestin.',
                         'Seule solution : le financement par l’impôt.']),
               'Le probleme economique le passager clandestin'),
        C.sous('Le statut des biens n’est pas figé',
               fait('Un bien n’est pas naturellement privé ou commun pour toujours : il '
                    'peut changer de catégorie dans le temps, sous l’effet de la '
                    'technologie, des règles institutionnelles ou de décisions politiques. '
                    'L’eau en est l’illustration : bien commun au puits ou à la fontaine, '
                    'elle devient contrôlable par la distribution par immeuble, puis '
                    'excluable par l’individualisation des compteurs.',
                    'Le cours insiste sur deux sens de circulation. Vers le privé : la '
                    'technique rend l’exclusion possible, et les enclosures en Angleterre '
                    'en sont l’exemple historique — un bien collectif devient privé. Vers '
                    'le commun : la réglementation empêche la privatisation totale, comme '
                    'pour l’eau des rivières, où l’État impose des règles, des quotas et le '
                    'maintien d’un débit minimal. Et le statut peut relever d’un choix '
                    'politique : les vaccins sont produits par des firmes privées et '
                    'protégés par des brevets, donc privés ; mais quand la santé publique '
                    'est en jeu, la question se pose de savoir si l’accès universel doit '
                    'primer, donc si un bien privé doit devenir commun.',
                    pts=['Trois leviers : technologie, réglementation, décision '
                         'politique.',
                         'L’eau : du puits collectif au compteur individuel.',
                         'Les enclosures : un bien collectif devenu privé.'],
                    note='La technologie ne suffit donc pas : le statut d’un bien dépend '
                         'aussi de choix politiques, et pas seulement de critères '
                         'économiques ou techniques.'),
               'le statut des biens n est pas fige'),
        C.sous('Les deux défaillances symétriques',
               notion('Les biens collectifs purs produisent une défaillance par '
                      'sous-production : la non-excluabilité rend impossible de faire payer '
                      'les utilisateurs, donc aucun producteur privé ne peut rentabiliser '
                      'la production, et l’on obtient une sous-production voire une absence '
                      'totale de production. Les biens communs produisent une défaillance '
                      'par surexploitation : on ne peut pas empêcher l’accès, mais chaque '
                      'usage réduit la quantité disponible.',
                      dist=('Sous-production et surexploitation',
                            'Les deux défaillances ont la même cause — la non-excluabilité, '
                            'qui empêche le système de prix de jouer son rôle — mais des '
                            'effets opposés, selon que le bien est rival ou non. Non rival, '
                            'il n’est pas produit ; rival, il est épuisé.'),
                      ex='Le raisonnement individuel diffère selon le cas. Pour le bien '
                         'collectif : « je peux bénéficier du bien même si je ne paie '
                         'pas. » Pour le bien commun : « si je ne consomme pas maintenant, '
                         'quelqu’un d’autre le fera. »',
                      note='Dans les deux cas, le prix ne joue plus son rôle d’allocation, '
                           'et l’allocation des ressources est sous-optimale. Les solutions '
                           'diffèrent : financement par l’impôt et production publique pour '
                           'les premiers, règles d’accès et quotas pour les seconds.'),
               'Les biens collectifs purs une defaillance par sous production',
               schemas=['s2']),
    ))

# ======================================== 3. Hardin et Olson
C.zone('Hardin Olson et la tragedie des communs')
C.branche(
    'Hardin, Olson et l’action collective',
    partie(
        'Deux auteurs formalisent la même rupture : ce qui est rationnel individuellement '
        'peut être désastreux collectivement. Hardin le montre sur la ressource, Olson sur '
        'le financement — et tous deux contredisent l’idée libérale selon laquelle la '
        'somme des intérêts individuels produit l’intérêt collectif.',
        ['Hardin pose la tragédie des communs : l’intérêt individuel détruit l’intérêt '
         'collectif.',
         'Le dilemme du prisonnier en fournit la structure logique.',
         'Olson généralise avec le paradoxe de l’action collective : même quand tous '
         'veulent le bien, personne ne veut payer.']),
    'Hardin Olson et la tragedie des communs',
    schemas=['s3'],
    sous=(
        C.sous('Hardin : la tragédie des communs',
               auteur('Garrett Hardin, dans The Tragedy of the Commons (1968), montre que '
                      'les biens communs ne conduisent pas naturellement au bien-être '
                      'collectif : lorsque l’usage est collectif et l’accès libre, les '
                      'individus tendent à gaspiller, surexploiter et épuiser la ressource.',
                      'Le mécanisme repose sur une dissymétrie entre le gain et le coût. '
                      'Chaque individu raisonne ainsi : si j’utilise plus la ressource, '
                      'j’y gagne directement ; or le coût de la dégradation est partagé par '
                      'tous. Le gain est donc individuel et la perte collective. Résultat : '
                      'chacun surexploite, la ressource est épuisée, une partie de la '
                      'communauté est appauvrie, et l’intérêt général n’est pas satisfait. '
                      'Ce qui est rationnel individuellement est catastrophique '
                      'collectivement.',
                      'Hardin casse l’idée selon laquelle l’intérêt individuel conduit '
                      'spontanément à l’intérêt général : ici c’est l’inverse, l’intérêt '
                      'individuel détruit l’intérêt collectif. C’est une remise en cause '
                      'directe de la thèse libérale classique selon laquelle la somme des '
                      'intérêts individuels produit l’intérêt collectif.',
                      pts=['The Tragedy of the Commons (1968).',
                           'Gain individuel, perte collective.',
                           'Les communs ne sont pas spontanément protecteurs du bien '
                           'commun.']),
               'L idee centrale de Hardin',
               schemas=['s3']),
        C.sous('La tragédie des communs comme dilemme du prisonnier',
               meca('La tragédie des communs s’explique par la structure du dilemme du '
                    'prisonnier, et le cours l’illustre avec l’exemple des terres de '
                    'pâture. Le raisonnement de chaque agriculteur est anticipatif.',
                    [('Chaque agriculteur a intérêt à faire paître le maximum de bêtes.',
                      'Parce que le bénéfice de chaque bête supplémentaire lui revient '
                      'entièrement.'),
                     ('Il ne sait pas ce que feront les autres.',
                      'Parce qu’il n’y a aucune coordination : l’accès est libre.'),
                     ('Il anticipe donc qu’ils vont surexploiter.',
                      'Parce que chacun fait le même calcul que lui.'),
                     ('Pour se protéger, il surexploite lui aussi.',
                      'Parce que se modérer seul reviendrait à laisser la ressource aux '
                      'autres sans rien y gagner.'),
                     ('Tous font pareil : la terre est détruite et tout le monde perd.',
                      'Parce que la stratégie individuellement rationnelle est '
                      'collectivement désastreuse.')],
                    'La structure est donc celle du dilemme du prisonnier : la coopération '
                    'serait collectivement préférable, mais chacun a intérêt à ne pas '
                    'coopérer, et l’anticipation du comportement des autres suffit à '
                    'déclencher la surexploitation. Le problème n’est pas un défaut de '
                    'rationalité, c’est un défaut de coordination.',
                    hyp=['Si les agents peuvent se coordonner et se surveiller mutuellement, '
                         'la modération devient rationnelle : c’est la piste d’Ostrom.',
                         'Si la ressource est appropriée, le coût de la dégradation retombe '
                         'sur le propriétaire : c’est la piste de Coase.'],
                    pts=['Individuellement rationnel, collectivement désastreux.',
                         'L’anticipation du comportement des autres suffit à déclencher '
                         'la surexploitation.']),
               'La tragedie des communs et le dilemme du prisonnier'),
        C.sous('Olson : le paradoxe de l’action collective',
               auteur('Mancur Olson, dans The Logic of Collective Action (1965), montre que '
                      'même quand tout le monde a intérêt à ce qu’un bien collectif existe, '
                      'il est rationnel individuellement de ne pas contribuer : le bénéfice '
                      'est collectif, le coût individuel.',
                      'Chacun se dit donc : pourquoi payer, puisque je profiterai du bien '
                      'même sans payer ? C’est le comportement du passager clandestin. '
                      'L’exemple des transports publics est développé dans le cours : ne '
                      'pas payer son billet est moralement condamnable et collectivement '
                      'destructeur, mais peut être individuellement rationnel, parce que la '
                      'probabilité d’être contrôlé est faible tandis que le gain immédiat '
                      'est certain. Le même raisonnement vaut pour la grève, où le gain '
                      'obtenu bénéficie à tous les salariés, y compris à ceux qui n’ont pas '
                      'perdu de salaire.',
                      'On parle de paradoxe parce que collectivement tout le monde veut des '
                      'biens collectifs, alors qu’individuellement chacun a intérêt à ne '
                      'pas payer : ce qui est souhaitable collectivement est contredit par '
                      'la rationalité individuelle.',
                      pts=['The Logic of Collective Action (1965).',
                           'Bénéfice collectif, coût individuel.',
                           'Applications : transports publics, grève.']),
               'Mancur Olson et le paradoxe de l action collective'),
    ))

# ======================================== 4. externalités
C.zone('Les externalites')
C.branche(
    'Les externalités',
    partie(
        'Avec les externalités, une partie de la réalité échappe au marché : soit un coût '
        'n’est pas payé, soit un bénéfice n’est pas rémunéré. Le prix de marché ne reflète '
        'donc pas le coût réel pour la collectivité, et l’allocation est sous-optimale '
        'dans les deux cas — mais en sens opposés.',
        ['Pigou et l’économie du bien-être fournissent le cadre de l’analyse.',
         'L’externalité négative conduit à une surproduction et à un prix trop bas.',
         'L’externalité positive conduit symétriquement à une sous-production et à un '
         'prix trop élevé.']),
    'Les externalites',
    schemas=['s4'],
    sous=(
        C.sous('Pigou et l’économie du bien-être',
               auteur('Arthur Pigou, successeur de Marshall et rival de Keynes, est '
                      'libéral, mais soutient qu’il existe des situations où le marché est '
                      'défaillant et où l’État est légitime pour intervenir. Il développe '
                      'cette position dans un courant appelé l’économie du bien-être.',
                      'Analyser le bien-être, c’est analyser une situation dans laquelle on '
                      'maximise l’utilité collective. Le raisonnement de Pigou est donc '
                      'interne au cadre néoclassique, et c’est ce qui en fait la force : il '
                      'ne conteste pas que le marché soit efficace quand ses conditions '
                      'sont réunies, il identifie les cas où elles ne le sont pas. Le cours '
                      'situe ainsi deux problèmes en économie : les défaillances et la '
                      'concurrence imparfaite — traiter de la concurrence pure et parfaite, '
                      'c’est traiter de tout ce qui la contrarie.',
                      'L’intervention de l’État est justifiée quand le marché échoue : '
                      'c’est la formule de Pigou, et c’est précisément celle que l’école '
                      'des choix publics renversera plus loin dans le chapitre.',
                      pts=['Économie du bien-être : maximiser l’utilité collective.',
                           'Un libéral qui justifie l’intervention sur des cas précis.',
                           'Deux problèmes : défaillances et concurrence imparfaite.']),
               'Arthur Pigou l economie du bien etre'),
        C.sous('L’externalité négative',
               meca('Une externalité négative apparaît lorsqu’une activité économique '
                    'impose un coût à d’autres agents sans contrepartie monétaire : une '
                    'usine qui pollue une rivière, une boîte de nuit à côté d’un EHPAD. Il '
                    'existe un coût réel pour la collectivité, qui n’est pas payé par celui '
                    'qui le provoque.',
                    [('L’offre repose sur le coût marginal privé.',
                      'Parce que c’est le seul coût supporté par l’entreprise : il ne '
                      'comprend ni la pollution ni les nuisances.'),
                     ('Le prix d’équilibre observé ne couvre que ce coût privé.',
                      'Parce que le coût externe n’entre dans aucun calcul : le prix est '
                      'artificiellement trop bas.'),
                     ('Le véritable coût est le coût marginal social, supérieur au coût '
                      'privé.',
                      'Parce qu’il ajoute le coût externe : graphiquement, la courbe de '
                      'coût social est au-dessus de la courbe de coût privé.'),
                     ('Avec le coût social, le prix optimal serait plus élevé et la '
                      'quantité plus faible.',
                      'Parce que si le coût réel était payé, moins de production serait '
                      'rentable.')],
                    'L’externalité négative conduit donc à une surproduction et à une '
                    'sous-évaluation du prix : le marché produit trop d’un bien socialement '
                    'coûteux. Le cours parle d’un mensonge économique — une partie du coût '
                    'est cachée — et énonce le principe : un coût ne devrait jamais être '
                    'gratuit.',
                    hyp=['Si le coût externe est internalisé par une taxe, le prix privé '
                         'rejoint le coût social : c’est la solution de Pigou.',
                         'Si les droits sont définis et négociables, les agents peuvent '
                         'internaliser eux-mêmes : c’est la solution de Coase.'],
                    pts=['Coût marginal privé inférieur au coût marginal social.',
                         'Prix trop bas, quantité trop élevée : surproduction.',
                         '« Social » signifie ici collectif, au sens '
                         'microéconomique.']),
               'Externalite negative un cout qui ne devrait jamais etre gratuit',
               schemas=['s4']),
        C.sous('L’externalité positive',
               notion('Une externalité positive apparaît lorsqu’une activité crée un '
                      'avantage pour d’autres sans être payée pour cela : la proximité '
                      'd’une université pour un commerce, par exemple. Il existe un gain '
                      'réel pour la collectivité, mais il est gratuit.',
                      dist=('Externalité négative et externalité positive',
                            'La négative fait que le coût social dépasse le coût privé, '
                            'donc qu’on produit trop à un prix trop bas. La positive fait '
                            'que le coût social est inférieur au coût privé — coût privé '
                            'diminué du bénéfice externe — donc qu’on produit trop peu à un '
                            'prix trop élevé. Les deux sont des allocations sous-optimales, '
                            'de sens contraire.'),
                      ex='Graphiquement, la courbe de coût social est en dessous de la '
                         'courbe de coût privé : le marché réel donne une production '
                         'insuffisante et un prix excessif, alors que l’optimum collectif '
                         'demanderait une production plus importante et un prix plus '
                         'faible.',
                      note='La correction est symétrique de la taxe : une subvention abaisse '
                           'le coût privé jusqu’au coût social, et rétablit la quantité '
                           'optimale.'),
               'Externalite positive un benefice qui n est pas remunere'),
    ))

# ======================================== 5. asymétrie d'information
C.zone('George Akerlof The Market for Lemons 1970')
C.branche(
    'Les asymétries d’information',
    partie(
        'Quatrième défaillance, et la plus troublante : elle ne suppose ni monopole ni '
        'externalité, seulement une information inégalement répartie. Deux formes se '
        'distinguent par leur moment — avant ou après la signature du contrat.',
        ['Akerlof montre d’abord que l’asymétrie peut faire disparaître un marché.',
         'La sélection adverse joue avant le contrat : les mauvais produits chassent les '
         'bons.',
         'L’aléa moral joue après : la protection modifie le comportement.',
         'Le statut de défaillance est enfin justifié : le problème vient uniquement de '
         'l’information.']),
    'George Akerlof The Market for Lemons 1970',
    schemas=['s5'],
    sous=(
        C.sous('Akerlof et la sélection adverse',
               auteur('George Akerlof, dans The Market for Lemons (1970), montre que '
                      'l’asymétrie d’information peut faire disparaître un marché. La '
                      'sélection adverse, ou antisélection, apparaît lorsque, à cause d’une '
                      'asymétrie avant l’échange, les produits de mauvaise qualité restent '
                      'sur le marché tandis que les bons en sortent.',
                      'Le mécanisme est cumulatif, et le cours le détaille sur le marché '
                      'des voitures d’occasion. Le vendeur sait si la voiture est bonne ou '
                      'mauvaise, l’acheteur ne le sait pas. L’acheteur devient donc méfiant '
                      'et baisse son consentement à payer. Le prix moyen baisse. Les '
                      'vendeurs de bonnes voitures renoncent à vendre, puisque le prix ne '
                      'couvre plus la valeur de leur bien. Il ne reste que des mauvaises '
                      'voitures. Le marché se dégrade, et il peut même disparaître. Le '
                      'crédit bancaire fournit un second exemple : la banque ne sait pas si '
                      'l’emprunteur est prudent ou risqué, elle augmente ses taux pour se '
                      'protéger, les emprunteurs prudents renoncent et les risqués '
                      'acceptent — elle attire donc surtout les mauvais profils.',
                      '« Les mauvaises voitures chassent les bonnes » : c’est l’application '
                      'de la loi de Gresham, selon laquelle la mauvaise monnaie chasse la '
                      'bonne. La formule permet de reconnaître une sélection adverse dans '
                      'n’importe quel contexte.',
                      pts=['The Market for Lemons (1970).',
                           'Avant le contrat : sélection adverse.',
                           'Loi de Gresham : les mauvais produits chassent les bons.']),
               'La selection adverse'),
        C.sous('L’aléa moral',
               notion('L’aléa moral apparaît lorsqu’un agent, une fois protégé, adopte un '
                      'comportement plus risqué qu’avant. Il se produit après la signature '
                      'du contrat, ce qui le distingue de la sélection adverse.',
                      dist=('Sélection adverse et aléa moral',
                            'La sélection adverse porte sur une information cachée avant '
                            'l’échange : on ne sait pas à qui l’on a affaire. L’aléa moral '
                            'porte sur un comportement qui change après : la protection '
                            'modifie l’incitation. Le moment est le critère décisif.'),
                      ex='Trois exemples du cours. La banque centrale prêteur en dernier '
                         'ressort protège le système bancaire, mais les banques, sachant '
                         'qu’elles seront sauvées, prennent plus de risques — c’est le too '
                         'big to fail. L’assurance protège contre les accidents, mais peut '
                         'encourager l’imprudence. L’annulation des dettes, si elle est '
                         'anticipée, encourage l’endettement risqué.',
                      note='L’ambiguïté est fondamentale et le cours la souligne : les '
                           'dispositifs de protection sont nécessaires pour stabiliser '
                           'l’économie, mais ils créent de l’aléa moral. La solution est '
                           'donc en même temps une partie du problème.'),
               'L alea moral',
               schemas=['s5']),
        C.sous('Pourquoi c’est une défaillance de marché',
               notion('L’asymétrie d’information est une défaillance parce que, même avec '
                      'des agents rationnels, même sans monopole ni externalité, le marché '
                      'n’alloue pas efficacement les ressources. Le problème vient '
                      'uniquement de l’information imparfaite.',
                      dist=('Transparence théorique et asymétrie réelle',
                            'La théorie de la concurrence parfaite repose sur l’hypothèse '
                            'de transparence de l’information. Or, dans la réalité, '
                            'certains agents disposent d’informations que les autres n’ont '
                            'pas : c’est la plus économe des défaillances, puisqu’elle ne '
                            'suppose de lever qu’une seule hypothèse.'),
                      ex='L’intérêt théorique de cette défaillance est précisément là : '
                         'elle montre que l’efficacité du marché ne dépend pas seulement de '
                         'sa structure — nombre d’acteurs, nature des biens — mais aussi de '
                         'ce que les acteurs savent.',
                      note='Le cours mentionne par ailleurs l’effet Jevons : grâce au '
                           'progrès technique, quand un bien coûte moins cher, on en '
                           'consomme davantage — de sorte qu’une réglementation incitant à '
                           'réduire la consommation d’énergies fossiles peut voir son effet '
                           'partiellement annulé.'),
               'Pourquoi c est une defaillance de marche', depuis=600),
    ))

# ======================================== 6. solutions
C.zone('L action par les regles la reglementation')
C.branche(
    'Trois façons d’intervenir',
    partie(
        'Face aux défaillances, l’intervention publique prend trois formes, qui agissent '
        'sur trois leviers distincts : les règles, les prix, les quantités. Aucune n’est '
        'parfaite, et le cours conclut qu’il n’existe que des arbitrages.',
        ['La réglementation agit par les règles : normes et interdictions.',
         'La taxation et la subvention agissent par les prix : c’est la solution de '
         'Pigou.',
         'Les quotas et les droits échangeables agissent par les quantités : c’est la '
         'piste de Coase.',
         'Les prix plancher et plafond concluent en montrant qu’une intervention sur les '
         'prix crée elle aussi une perte sèche.']),
    'L action par les regles la reglementation',
    schemas=['s6'],
    sous=(
        C.sous('L’action par les règles : la réglementation',
               notion('L’État impose directement des normes et des interdictions pour '
                      'encadrer les comportements. À chaque défaillance correspond un type '
                      'de règle : lois antitrust contre les monopoles — le Sherman Act de '
                      '1890, l’interdiction de certaines fusions ; quotas de pêche pour les '
                      'biens communs ; normes environnementales contre les externalités '
                      'négatives ; obligation d’information et garanties légales contre les '
                      'asymétries.',
                      dist=('Norme et incitation',
                            'Une norme fixe un seuil à ne pas dépasser : elle est peu '
                            'incitative, puisqu’on respecte la norme sans chercher à faire '
                            'mieux. Une taxe ou un quota échangeable crée au contraire une '
                            'incitation permanente à réduire davantage, parce que chaque '
                            'unité évitée rapporte.'),
                      ex='Les exemples donnés sont précis : interdiction des sacs '
                         'plastiques, normes automobiles, interdiction de certains '
                         'emballages, garantie légale de conformité portée à douze mois.',
                      note='Les limites sont au nombre de cinq : peu incitative, sensible '
                           'au lobbying, peu flexible, risque de contournement, et pas '
                           'toujours efficace économiquement.'),
               'L action par les regles la reglementation'),
        C.sous('L’action par les prix : la taxe pigouvienne',
               notion('Le principe est de corriger les prix pour qu’ils reflètent le vrai '
                      'coût ou le vrai bénéfice pour la société. Face à une externalité '
                      'négative, on applique une taxe pigouvienne selon le principe '
                      'pollueur-payeur : faire payer à l’entreprise le coût qu’elle impose '
                      'à la société, ce qui augmente son coût marginal privé jusqu’au coût '
                      'social.',
                      dist=('Taxer le producteur ou le consommateur',
                            'Le cours pose explicitement la question. Si l’on taxe le '
                            'producteur, celui-ci regarde l’élasticité de la demande avant '
                            'de répercuter la taxe dans ses prix : si la demande est '
                            'rigide, il la répercute ; si elle est élastique, il en '
                            'supporte une partie. L’incidence réelle de la taxe ne dépend '
                            'donc pas de qui la verse.'),
                      ex='L’exemple chiffré du cours est la taxe carbone instaurée au '
                         'Royaume-Uni en 2013 : la part du charbon dans la production '
                         'électrique passe de 40 % en 2012 à 4 % en 2019.',
                      note='L’État peut aussi produire lui-même au lieu de taxer ou de '
                           'subventionner : les Musgrave parlent de biens tutélaires, '
                           'biens institutionnellement pris en charge par l’État.'),
               'L action par les prix taxation et subvention'),
        C.sous('L’action par les quantités : quotas et droits échangeables',
               meca('On fixe une quantité maximale de pollution ou d’utilisation d’une '
                    'ressource, puis on crée un marché pour échanger ces droits. '
                    'L’application est le marché des quotas d’émission de CO₂ de l’Union '
                    'européenne.',
                    [('L’État fixe un plafond global d’émissions.',
                      'Parce que c’est la quantité, et non le prix, que l’on veut '
                      'contrôler : l’objectif environnemental est atteint par '
                      'construction.'),
                     ('Il attribue des quotas aux entreprises.',
                      'Parce qu’il faut un droit de propriété clairement défini pour que '
                      'l’échange soit possible.'),
                     ('Les entreprises échangent ces quotas entre elles.',
                      'Parce que celles qui polluent peu vendent et celles qui polluent '
                      'beaucoup achètent : un prix du carbone émerge du marché.'),
                     ('La pollution est réduite au moindre coût collectif.',
                      'Parce que la réduction est réalisée par celles pour qui elle coûte '
                      'le moins cher : c’est l’avantage économique décisif.')],
                    'Le mécanisme est donc très efficace économiquement et crée une '
                    'incitation permanente à innover. Ses limites sont un prix volatile, '
                    'une complexité élevée, un risque de spéculation, et le problème de la '
                    'répartition initiale des quotas.',
                    hyp=['Si les quotas sont trop généreux, le prix du carbone s’effondre '
                         'et l’incitation disparaît : le plafond est le paramètre '
                         'décisif.',
                         'Si les coûts de transaction sont élevés ou les acteurs trop '
                         'nombreux, l’échange ne se fait pas : c’est la condition même du '
                         'théorème de Coase.'],
                    pts=['Plafond global, puis attribution, puis échange.',
                         'La réduction se fait là où elle coûte le moins cher.',
                         'Limite : la répartition initiale des quotas.']),
               'L action par les quantites quotas et droits de propriete'),
        C.sous('Prix plancher, prix plafond et perte sèche',
               notion('En concurrence pure et parfaite, le marché atteint un équilibre où '
                      'les surplus du consommateur et du producteur sont maximaux : '
                      'l’allocation est optimale. Lorsque l’État impose un prix plancher — '
                      'prix minimum — ou un prix plafond contraignant, le marché s’éloigne '
                      'de cet équilibre.',
                      dist=('Prix plancher et prix plafond',
                            'Le plancher fixe un minimum, au-dessus de l’équilibre : '
                            'l’offre excède la demande. Le plafond fixe un maximum, en '
                            'dessous : la demande excède l’offre et la flexibilité des prix '
                            'disparaît. Dans les deux cas, les quantités échangées '
                            'deviennent sous-optimales et une perte sèche apparaît.'),
                      ex='Les deux exemples typiques de prix plancher sont le marché des '
                         'biens et services et le marché du travail. L’Institut des '
                         'politiques publiques, avec les travaux d’Avignon et Guigue sur la '
                         'politique agricole commune, montre qu’un prix plancher sur les '
                         'produits finaux peut avoir des effets pervers, mais devenir '
                         'efficace en situation de monopsone.',
                      note='Le bilan du cours est explicite : il n’existe pas de solution '
                           'parfaite, seulement des arbitrages, car s’ajoutent aux '
                           'défaillances de marché le lobbying, les effets pervers et les '
                           'problèmes d’acceptabilité politique.'),
               'PRIX PLANCHER PRIX PLAFOND ET ALLOCATION SOUS OPTIMALE',
               schemas=['s6']),
    ))

# ======================================== 7. Public Choice
C.zone('LE CONTREPIED A PIGOU')
C.branche(
    'Les défaillances de l’État : le Public Choice',
    partie(
        'Le raisonnement de Pigou se retourne : si le marché peut échouer, l’État aussi. '
        'L’école des choix publics applique à la décision politique l’individualisme '
        'méthodologique que la microéconomie appliquait aux agents économiques.',
        ['Le renversement vient d’abord : aux défaillances du marché répondent celles de '
         'l’État.',
         'L’hypothèse centrale est que les acteurs publics sont des agents rationnels '
         'comme les autres.',
         'La comparaison du monopole privé et du monopole public conclut : aucun des deux '
         'n’est intrinsèquement supérieur.']),
    'LE CONTREPIED A PIGOU',
    schemas=['s6'],
    sous=(
        C.sous('Le renversement de Pigou',
               auteur('Pigou soutenait que l’intervention de l’État est justifiée quand le '
                      'marché échoue. Dans les années 1970-1980 apparaît un courant qui lui '
                      'répond : il existe aussi des défaillances de l’État. C’est l’école '
                      'des choix publics, dont les principaux auteurs sont James Buchanan '
                      '(prix Nobel 1986), Gordon Tullock et George Stigler (prix Nobel '
                      '1982).',
                      'Le contexte explique la réception de cette thèse : retour du '
                      'libéralisme, Thatcher au Royaume-Uni, Reagan aux États-Unis, succès '
                      'de Milton Friedman, redécouverte de Hayek. L’argument n’est pas que '
                      'le marché est parfait, mais que la comparaison pertinente n’est pas '
                      'entre un marché défaillant et un État idéal : elle est entre deux '
                      'institutions imparfaites. Constater une défaillance de marché ne '
                      'suffit donc pas à justifier une intervention — il faut encore '
                      'montrer que l’intervention fera mieux.',
                      'La formule à retenir est celle du cours : il y a des défaillances de '
                      'marché, et des défaillances de l’État. Il n’existe pas de solution '
                      'parfaite, ce qui transforme toute question de politique économique '
                      'en comparaison de coûts.',
                      pts=['Buchanan (Nobel 1986), Tullock, Stigler (Nobel 1982).',
                           'Contexte : Thatcher, Reagan, Friedman, Hayek.',
                           'La comparaison se fait entre deux institutions '
                           'imparfaites.']),
               'Le renversement les defaillances de l etat'),
        C.sous('L’État n’est pas un acteur neutre',
               notion('L’hypothèse centrale est que l’État n’est pas un être neutre '
                      'au-dessus de la société : il est composé d’hommes politiques, de '
                      'hauts fonctionnaires, d’administrations et de groupes organisés, et '
                      'tous ces acteurs sont rationnels. On applique donc à l’État la même '
                      'logique qu’au marché : chacun cherche à maximiser son utilité.',
                      dist=('Intérêt général et somme d’intérêts',
                            'Avant, on analysait les consommateurs et les entreprises comme '
                            'rationnels mais l’État comme désintéressé. Le Public Choice '
                            'demande pourquoi les hommes politiques seraient différents des '
                            'agents économiques : l’État n’incarne donc pas automatiquement '
                            'l’intérêt général, il est une somme d’intérêts individuels.'),
                      ex='C’est l’application de l’individualisme méthodologique à la '
                         'politique : la même méthode qui fondait la microéconomie du '
                         'consommateur et du producteur est retournée contre la '
                         'justification de l’intervention publique.'),
               'Hypothese centrale de l ecole du choix public'),
        C.sous('Monopole privé et monopole public',
               notion('Le monopole privé recherche le profit maximal, dégage des rentes, '
                      'fixe des prix élevés, et peut être inefficace. Le monopole public '
                      'peut viser l’intérêt général, accepter une rentabilité plus faible, '
                      'maintenir des prix bas et assurer l’accès universel.',
                      dist=('Objectif affiché et fonctionnement réel',
                            'L’école des choix publics ajoute que l’entreprise publique '
                            'peut elle aussi être inefficace, bureaucratique, et servir des '
                            'intérêts politiques. La comparaison ne doit donc pas opposer '
                            'les objectifs affichés mais les fonctionnements observés.'),
                      ex='La rente de monopole est un profit élevé obtenu uniquement grâce '
                         'à la position dominante ; mais le monopoleur public peut rester '
                         'inefficace et l’État perdre le contrôle de l’entreprise qu’il '
                         'possède. Aucune des deux formes n’est donc intrinsèquement '
                         'supérieure.'),
               'Entreprise privee vs entreprise publique'),
    ))

# ======================================== 8. Coase
C.zone('RONALD COASE ET LA SOLUTION DE MARCHE')
C.branche(
    'Coase : la solution de marché',
    partie(
        'Coase déplace le problème : les externalités ne viennent pas seulement d’un '
        'comportement, mais d’un défaut d’organisation et de droits de propriété. Si l’on '
        'attribue clairement ces droits, les agents peuvent négocier et résoudre '
        'l’externalité par le marché — à des conditions strictes.',
        ['La critique de Pigou vient d’abord : pourquoi faire intervenir l’État si les '
         'agents peuvent s’entendre ?',
         'L’exemple des éléphants montre le mécanisme en action.',
         'Les droits de propriété et l’internalisation en donnent la condition de '
         'principe.',
         'Les coûts de transaction, puis les deux grandes limites, en fixent la portée '
         'réelle.']),
    'RONALD COASE ET LA SOLUTION DE MARCHE',
    schemas=['s7'],
    sous=(
        C.sous('La critique de la solution étatique',
               auteur('Ronald Coase part d’un constat : les externalités ne viennent pas '
                      'seulement d’un problème de comportement, mais surtout d’un problème '
                      'd’organisation et de droits de propriété. Il ne rejette pas '
                      'totalement l’État, mais critique l’idée que la taxe soit toujours la '
                      'meilleure solution.',
                      'Sa question centrale est la suivante : pourquoi faire intervenir '
                      'l’État si les agents peuvent s’entendre entre eux ? Le principe '
                      'fondamental en découle : si l’on attribue clairement des droits de '
                      'propriété, les agents peuvent négocier et résoudre l’externalité par '
                      'le marché. Autrement dit, on transforme un problème social en '
                      'échange marchand, et le marché devient la solution plutôt que le '
                      'problème.',
                      'Pigou corrige par la taxe, Coase par la négociation et le marché : '
                      'c’est l’opposition la plus nette du chapitre, et les deux '
                      'aboutissent au même objectif — internaliser l’externalité, '
                      'c’est-à-dire intégrer les coûts ou bénéfices externes dans le calcul '
                      'économique des agents.',
                      pts=['Les externalités sont un problème de droits de propriété.',
                           'Pigou : la taxe ; Coase : la négociation et le marché.',
                           'Internaliser : intégrer le coût externe au calcul des '
                           'agents.']),
               'La critique de la solution etatique'),
        C.sous('L’exemple des éléphants',
               meca('Le cours illustre la solution de Coase par un cas concret : la '
                    'protection des éléphants, ressource commune n’appartenant à personne, '
                    'chassée par les braconniers malgré des lois contournées — donc '
                    'surexploitée.',
                    [('On attribue à chaque éléphant ou troupeau un propriétaire '
                      'identifié.',
                      'Parce que la source du problème est l’absence de droit de '
                      'propriété : personne ne supporte le coût de la disparition.'),
                     ('Le propriétaire a désormais intérêt à protéger les éléphants.',
                      'Parce que la ressource constitue son patrimoine : sa destruction '
                      'est sa perte.'),
                     ('Il peut valoriser la ressource de façon durable.',
                      'Parce qu’une ressource vivante rapporte plus longtemps qu’une '
                      'ressource détruite : l’incitation s’inverse.'),
                     ('L’externalité est internalisée sans taxe ni interdiction.',
                      'Parce que le coût externe est devenu un coût privé pour celui qui '
                      'détient le droit.')],
                    'La logique est donc l’inverse de l’intuition : ce n’est pas en '
                    'interdisant qu’on protège, c’est en attribuant. Pour que cela '
                    'fonctionne, deux conditions sont nécessaires — des droits de propriété '
                    'clairement définis, précisant qui possède quoi, sur quelle ressource '
                    'et pendant combien de temps ; et des droits échangeables, que l’on '
                    'peut acheter et vendre, ce qui permet la création d’un marché.',
                    hyp=['Si le droit ne peut pas être attribué — l’océan, le climat — la '
                         'solution ne s’applique pas : la négociation n’a pas de titulaire.',
                         'Si les droits ne sont pas échangeables, aucun marché n’émerge et '
                         'l’allocation ne s’améliore pas.'],
                    pts=['Point de départ : une ressource qui n’appartient à personne.',
                         'Deux conditions : droits définis et droits échangeables.',
                         'Application moderne : le marché des quotas de CO₂.']),
               'L exemple des elephants'),
        C.sous('Les coûts de transaction',
               notion('Coase insiste sur un point crucial : le marché n’est pas gratuit. '
                      'Les coûts de transaction sont les coûts liés à son fonctionnement — '
                      'recherche d’information, négociation, rédaction des contrats, '
                      'contrôle et surveillance.',
                      dist=('Théorème de Coase et application du théorème',
                            'Le théorème énonce que la négociation privée conduit à une '
                            'allocation efficace quelles que soient les attributions '
                            'initiales de droits. Son application suppose trois conditions : '
                            'des coûts de transaction faibles, des acteurs peu nombreux, et '
                            'des droits de propriété faciles à définir.'),
                      ex='La solution fonctionne bien pour les terres agricoles, les quotas '
                         'd’émission, les concessions et les ressources naturelles '
                         'localisées. Elle pose problème pour les océans, le climat, et '
                         'certaines espèces très mobiles comme les abeilles, ou pour la '
                         'pollution diffuse : la négociation devient trop coûteuse et '
                         'l’intervention publique ou collective redevient nécessaire.',
                      note='Coase n’est pas anti-État : il affirme que l’État est '
                           'indispensable pour définir et faire respecter les droits de '
                           'propriété, sans lesquels aucun marché ne peut fonctionner.'),
               'Les couts de transaction',
               schemas=['s7']),
        C.sous('Les limites : marchandisation et anti-communs',
               auteur('Deux grandes critiques sont adressées à Coase. La première est que '
                      'tous les biens ne se prêtent pas à la propriété, à quoi s’ajoute une '
                      'critique philosophique et politique : la marchandisation du monde. '
                      'La seconde est celle de Michael Heller, qui formule en 1998 la '
                      'tragédie des anti-communs.',
                      'Heller retourne exactement l’argument de Hardin. La tragédie des '
                      'communs vient de ce qu’il y a trop peu de propriété ; la tragédie '
                      'des anti-communs, de ce qu’il y en a trop. L’exemple central est '
                      'l’industrie pharmaceutique : les brevets protègent des molécules, des '
                      'principes actifs et des procédés, pour encourager l’innovation et '
                      'rémunérer la recherche. Mais à force de multiplier les brevets, '
                      'chaque élément est protégé, et chaque innovation nouvelle exige de '
                      'payer des royalties et d’obtenir des autorisations multiples. La '
                      'recherche devient alors plus lente, plus coûteuse, parfois bloquée. '
                      'Par analogie avec les enclosures agricoles, on parle d’enclosures de '
                      'la connaissance : avant, un savoir partagé et cumulatif ; après, un '
                      'savoir fragmenté, privatisé, verrouillé.',
                      'Le droit de propriété, censé encourager l’innovation, peut donc finir '
                      'par la freiner : c’est exactement la tragédie des anti-communs, et '
                      'c’est la critique la plus forte de la solution par la propriété.',
                      pts=['Heller (1998) : la tragédie des anti-communs.',
                           'Trop peu de propriété chez Hardin, trop de propriété chez '
                           'Heller.',
                           'Enclosures de la connaissance : le savoir fragmenté.'],
                      note='Le bilan du cours est explicite : le marché peut être une '
                           'solution, mais pas toujours et pas sans effets pervers. Entre '
                           'l’État de Pigou, le marché de Coase et les communautés '
                           'd’Ostrom, il n’existe pas de solution unique.'),
               'Deuxieme grande critique Michael Heller'),
    ))

# ======================================== 9. Ostrom
C.zone('ELINOR OSTROM ET LA GESTION DES BIENS COMMUNS')
C.branche(
    'Ostrom : la troisième voie',
    partie(
        'Elinor Ostrom conteste l’alternative trop simple entre marché et État. Elle '
        'montre empiriquement qu’une troisième voie existe : la gestion collective par des '
        'communautés locales, qui créent leurs propres règles.',
        ['La critique de Hardin vient d’abord : la tragédie des communs n’est pas une '
         'fatalité.',
         'La gestion communautaire est établie sur des cas concrets observés dans le '
         'monde entier.',
         'Les arrangements institutionnels en sont l’instrument.',
         'Les conditions de réussite concluent, et délimitent la portée du modèle : il '
         'est local, non universel.']),
    'ELINOR OSTROM ET LA GESTION DES BIENS COMMUNS',
    schemas=['s8'],
    sous=(
        C.sous('La critique de Hardin',
               auteur('Elinor Ostrom (1933-2012), première femme à recevoir le prix Nobel '
                      'd’économie en 2009, s’inscrit dans la nouvelle économie '
                      'institutionnelle. Son travail part d’un constat : les économistes '
                      'présentent souvent une alternative trop simple — soit le marché '
                      'règle les problèmes, soit l’État intervient.',
                      'Hardin affirmait en 1968 que les biens communs sont forcément '
                      'surexploités, chacun cherchant son intérêt individuel, et que deux '
                      'solutions seulement existent : privatiser ou nationaliser. Ostrom '
                      'conteste cette vision sur le terrain empirique. Elle montre que de '
                      'nombreuses communautés parviennent à gérer durablement des biens '
                      'communs sans passer ni par l’État ni par le marché, ce qui suffit à '
                      'réfuter le caractère nécessaire de la tragédie.',
                      'La tragédie des communs n’est donc pas une fatalité : il existe une '
                      'troisième voie, la gestion collective par des communautés locales. '
                      'C’est la formulation la plus efficace, parce qu’elle ne nie pas le '
                      'mécanisme de Hardin — elle montre qu’on peut l’empêcher.',
                      pts=['Prix Nobel d’économie 2009.',
                           'Contre Hardin : ni privatisation, ni nationalisation.',
                           'La troisième voie : la gestion collective locale.']),
               'La critique de la tragedie des communs de Hardin'),
        C.sous('La gestion communautaire',
               fait('Ostrom étudie des cas concrets : la gestion de l’eau en Espagne, les '
                    'pâturages collectifs en Suisse, les forêts au Japon, les systèmes '
                    'd’irrigation en Asie, les communautés rurales en Afrique et en '
                    'Amérique latine. Elle y observe quatre traits communs : les individus '
                    'se connaissent, ils établissent ensemble des règles, ils contrôlent '
                    'l’usage de la ressource, ils sanctionnent les abus.',
                    'Ce que ces cas établissent, c’est l’existence d’une logique distincte '
                    'des deux autres : ni une logique de prix comme chez Coase, ni une '
                    'logique d’impôt comme chez Pigou, mais une logique de coopération. '
                    'On parle de gouvernance collective des biens communs. L’apport est '
                    'donc à la fois empirique et théorique : il montre que la coopération '
                    'est possible, que les individus ne sont pas seulement égoïstes, que '
                    'les institutions locales sont efficaces, et que la microéconomie doit '
                    'intégrer les normes sociales.',
                    pts=['Cas étudiés : Espagne, Suisse, Japon, Asie, Afrique, Amérique '
                         'latine.',
                         'Quatre traits : interconnaissance, règles, contrôle, '
                         'sanctions.',
                         'Ni logique de prix, ni logique d’impôt : une logique de '
                         'coopération.']),
               'La solution d Ostrom la gestion communautaire',
               schemas=['s8']),
        C.sous('Les arrangements institutionnels',
               notion('Ostrom appelle arrangements institutionnels les règles que les '
                      'communautés se donnent : des règles informelles ou formelles, '
                      'construites par les utilisateurs eux-mêmes, adaptées au contexte '
                      'local, flexibles et évolutives.',
                      dist=('Règle imposée et règle construite',
                            'Une réglementation publique est imposée de l’extérieur et '
                            'uniforme ; un arrangement institutionnel est construit par '
                            'les usagers et adapté à la ressource. C’est ce qui explique '
                            'qu’il soit mieux accepté, donc mieux respecté, sans coût de '
                            'contrôle externe.'),
                      ex='Les formes relevées sont concrètes : quotas décidés '
                         'collectivement, tours de rôle, surveillance mutuelle, sanctions '
                         'graduées, négociation permanente. La gradation des sanctions est '
                         'décisive : elle permet de corriger sans exclure.'),
               'Les arrangements institutionnels'),
        C.sous('Les conditions de réussite et les types de communs',
               notion('La solution d’Ostrom fonctionne surtout quand la communauté est '
                      'petite — souvent moins de cent personnes — que les acteurs se '
                      'connaissent, que la confiance existe, que la communication est '
                      'facile, que la surveillance est possible et que les règles sont '
                      'acceptées par tous. Ce modèle n’est donc pas universel, mais local.',
                      dist=('Un modèle local et une solution générale',
                            'C’est la limite que le cours énonce lui-même : les conditions '
                            'de réussite sont exigeantes et ne se rencontrent pas à grande '
                            'échelle. Ostrom propose une voie intermédiaire — ni marché '
                            'pur, ni État central, mais auto-organisation — et non un '
                            'remplacement des deux autres.'),
                      ex='Son cadre permet aujourd’hui d’analyser quatre familles de '
                         'communs : les communs naturels — eau, forêts, pâturages, '
                         'pêche ; les communs culturels — œuvres, savoirs, patrimoine ; '
                         'les communs numériques — logiciels libres, Wikipédia, données '
                         'ouvertes ; et les communs de la connaissance — recherche '
                         'scientifique, vaccins, brevets.',
                      note='Le débat sur le vaccin contre le Covid — bien privé ou bien '
                           'commun ? — relie directement cette typologie à la question du '
                           'statut des biens posée au début du chapitre.'),
               'Les conditions de reussite',
               schemas=['s8']),
    ))

# ============================================================== schémas
C.schema('s1', 'Quatre types de monopole, quatre jugements', 'compare',
         compare(['Monopole naturel', 'Monopole d’innovation',
                  'Monopole d’institution', 'Monopole de réseau'],
                 [('Origine',
                   ['Coûts fixes élevés et rendements croissants',
                    'Brevet protégeant une innovation',
                    'La loi ou la réglementation',
                    'L’utilité croît avec le nombre d’utilisateurs']),
                  ('Justification',
                   ['Une firme produit à moindre coût que plusieurs',
                    'Financer la R&D et inciter à innover (Schumpeter)',
                    'Service public, secteurs sensibles, intérêt général',
                    'Efficacité, standardisation, innovation rapide']),
                  ('Est-ce une défaillance ?',
                   ['Oui, véritable : le marché ne peut pas la résoudre',
                    'Non si temporaire, oui s’il verrouille',
                    'Non par principe, mais risque d’inefficacité',
                    'Oui lorsqu’il verrouille durablement le marché']),
                  ('Réponse publique',
                   ['Nationalisation, prix plafond, subvention',
                    'Durée limitée à vingt ans au maximum',
                    'Contrôle de la gestion et de la performance',
                    'Droit de la concurrence et régulation des données']),
                  ('Risque principal',
                   ['Prix trop élevé et quantité trop faible',
                    'Brevets abusifs et accès limité aux médicaments',
                    'Bureaucratie et défaillance de l’État',
                    'Abus de position dominante et exploitation des données']),
                  ]),
         'La troisième ligne est celle qui décide : seul le monopole naturel est une '
         'défaillance structurelle, parce que la concurrence y serait collectivement plus '
         'coûteuse. Les trois autres sont des arbitrages, pas des impasses.',
         'Le monopole est il toujours une defaillance de marche')

C.schema('s2', 'La typologie des biens par la rivalité et l’excluabilité', 'compare',
         compare(['Bien privé', 'Bien collectif pur', 'Bien commun', 'Bien de club'],
                 [('Rival ?', ['Oui', 'Non', 'Oui', 'Non']),
                  ('Excluable ?', ['Oui', 'Non', 'Non', 'Oui']),
                  ('Exemple du cours',
                   ['Le pain au chocolat', 'Le phare, l’éclairage public',
                    'Les pâturages, l’eau d’une rivière',
                    'L’autoroute à péage']),
                  ('Défaillance correspondante',
                   ['Aucune : le marché fonctionne',
                    'Sous-production : passager clandestin',
                    'Surexploitation : tragédie des communs',
                    'Aucune par nature, mais exclusion de non-payeurs']),
                  ('Solution avancée',
                   ['Le marché',
                    'Financement par l’impôt et production publique',
                    'Règles d’accès, quotas, gestion collective',
                    'Tarification de l’accès']),
                  ]),
         'Lisez les deux premières lignes comme un tableau à double entrée : c’est '
         'l’excluabilité qui détermine s’il y a défaillance, et la rivalité qui détermine '
         'laquelle. Un bien non excluable et non rival n’est pas produit ; non excluable '
         'et rival, il est épuisé.',
         'Rivalite Excluabilite et typologie des biens')

C.schema('s3', 'La tragédie des communs, étape par étape', 'chaine',
         chaine([
             ('Une ressource est rivale et non excluable',
              'Chaque usage réduit la quantité disponible, et personne ne peut être '
              'écarté.'),
             ('Utiliser plus la ressource rapporte directement à l’usager',
              'Le bénéfice de chaque unité prélevée lui revient entièrement.'),
             ('Le coût de la dégradation est partagé par tous',
              'Gain individuel, perte collective : c’est la dissymétrie décisive.'),
             ('Chacun anticipe que les autres vont surexploiter',
              'Il n’y a aucune coordination : se modérer seul ne protège rien.'),
             ('Chacun surexploite pour ne pas être le dernier servi',
              'La structure est celle du dilemme du prisonnier.'),
             ('La ressource est épuisée et tout le monde perd',
              'Ce qui était rationnel individuellement est catastrophique '
              'collectivement.'),
         ]),
         'Le maillon 3 est le cœur du mécanisme, et il désigne les deux remèdes : '
         'rapprocher le coût du bénéfice en attribuant la ressource (Coase), ou organiser '
         'la coordination que le maillon 4 suppose absente (Ostrom).',
         'Le mecanisme de la tragedie des communs')

C.schema('s4', 'Les deux externalités, symétriques', 'compare',
         compare(['Externalité négative', 'Externalité positive'],
                 [('Ce qui échappe au marché',
                   ['Un coût imposé sans contrepartie',
                    'Un bénéfice créé sans rémunération']),
                  ('Exemple du cours',
                   ['Usine qui pollue, boîte de nuit près d’un EHPAD',
                    'Commerce près d’une université']),
                  ('Coût social par rapport au coût privé',
                   ['Supérieur : coût privé plus coût externe',
                    'Inférieur : coût privé moins bénéfice externe']),
                  ('Position de la courbe',
                   ['Coût social au-dessus du coût privé',
                    'Coût social en dessous du coût privé']),
                  ('Résultat du marché',
                   ['Prix trop bas, quantité trop élevée : surproduction',
                    'Prix trop élevé, quantité trop faible : sous-production']),
                  ('Correction pigouvienne',
                   ['Taxe : le prix privé rejoint le coût social',
                    'Subvention : le coût privé rejoint le coût social']),
                  ]),
         'Les deux colonnes sont rigoureusement symétriques : même diagnostic — le prix '
         'ne dit pas la vérité du coût — et conclusions inverses. C’est pourquoi la taxe '
         'et la subvention sont le même instrument, appliqué dans les deux sens.',
         'Les externalites')

C.schema('s5', 'Sélection adverse et aléa moral : le moment décide', 'compare',
         compare(['Sélection adverse', 'Aléa moral'],
                 [('Moment',
                   ['Avant la signature du contrat',
                    'Après la signature du contrat']),
                  ('Nature du problème',
                   ['Une information cachée : on ne sait pas à qui l’on a affaire',
                    'Un comportement qui change : la protection modifie l’incitation']),
                  ('Mécanisme',
                   ['Le prix moyen chasse les bons produits du marché',
                    'L’agent protégé prend plus de risques qu’avant']),
                  ('Exemples du cours',
                   ['Voitures d’occasion, crédit bancaire',
                    'Prêteur en dernier ressort, assurance, annulation de dettes']),
                  ('Conséquence',
                   ['Le marché se dégrade et peut disparaître',
                    'Le risque augmente dans le système protégé']),
                  ('Formule à retenir',
                   ['Les mauvaises voitures chassent les bonnes (loi de Gresham)',
                    'La solution est en même temps une partie du problème']),
                  ]),
         'La première ligne suffit à ne plus les confondre : avant ou après le contrat. '
         'La dernière ligne de la colonne de droite est la plus utile en dissertation, '
         'parce qu’elle s’applique à tout dispositif de protection, du sauvetage bancaire '
         'à l’assurance chômage.',
         'Les deux grands types d asymetrie d information')

C.schema('s6', 'Quelle intervention face à quelle défaillance ?', 'arbre',
         arbre('Une défaillance est constatée : par quel levier intervenir, et à quel '
               'prix ?',
               [('Agir par les règles : réglementation',
                 'Normes et interdictions — antitrust, quotas de pêche, normes '
                 'environnementales, obligation d’information. Peu incitative, sensible au '
                 'lobbying, peu flexible.'),
                ('Agir par les prix : taxe ou subvention',
                 'La taxe pigouvienne fait payer le coût imposé à la société, la '
                 'subvention rémunère le bénéfice externe. L’incidence réelle dépend de '
                 'l’élasticité, non de qui verse la taxe.'),
                ('Agir par les quantités : quotas échangeables',
                 'L’État fixe un plafond, attribue des droits, les entreprises les '
                 'échangent. Très efficace, mais prix volatile et répartition initiale '
                 'contestée.'),
                ('Produire ou fournir directement',
                 'Financement par l’impôt pour les biens collectifs purs, biens tutélaires '
                 'au sens des Musgrave. Seule solution quand nul ne peut faire payer.'),
                ('Laisser négocier les agents',
                 'Attribution de droits de propriété clairs et échangeables (Coase), à '
                 'condition que les coûts de transaction soient faibles et les acteurs peu '
                 'nombreux.'),
                ('Confier la ressource à la communauté d’usagers',
                 'Arrangements institutionnels construits par les utilisateurs (Ostrom), '
                 'efficaces dans une petite communauté où la surveillance mutuelle est '
                 'possible.')]),
         'Les six branches ne s’excluent pas : le cours conclut qu’il n’existe pas de '
         'solution parfaite, seulement des arbitrages, parce qu’aux défaillances de marché '
         's’ajoutent celles de l’État, le lobbying et les effets pervers.',
         'Pourquoi toutes ces solutions sont imparfaites')

C.schema('s7', 'Le théorème de Coase et ses conditions', 'chaine',
         chaine([
             ('Une externalité existe : un coût n’est pas payé',
              'Point de départ commun à Pigou et à Coase.'),
             ('Coase y voit un défaut de droits de propriété',
              'Personne ne détient la ressource, donc personne ne supporte le coût de sa '
              'dégradation.'),
             ('On attribue des droits clairement définis',
              'Qui possède quoi, sur quelle ressource, pendant combien de temps.'),
             ('On rend ces droits échangeables',
              'Ce qui permet la création d’un marché : les quotas de CO₂ en sont '
              'l’application moderne.'),
             ('Les agents négocient et internalisent l’externalité',
              'Le coût externe devient un coût privé, sans taxe ni interdiction.'),
             ('Mais le marché n’est pas gratuit : il a des coûts de transaction',
              'Information, négociation, rédaction des contrats, contrôle et '
              'surveillance.'),
             ('La solution ne tient donc qu’à trois conditions',
              'Coûts de transaction faibles, acteurs peu nombreux, droits faciles à '
              'définir.'),
         ]),
         'Les maillons 3 à 5 sont le théorème, les maillons 6 et 7 sa portée réelle. '
         'C’est pourquoi la solution fonctionne pour des terres agricoles et échoue pour '
         'les océans ou le climat : la négociation y serait trop coûteuse et le titulaire '
         'du droit introuvable.',
         'Condition de validite du theoreme de Coase')

C.schema('s8', 'Quatre réponses au problème des communs', 'compare',
         compare(['Hardin', 'Pigou', 'Coase', 'Ostrom'],
                 [('Diagnostic',
                   ['L’accès libre mène à la surexploitation',
                    'Le prix ne reflète pas le coût social',
                    'Les droits de propriété sont mal définis',
                    'L’alternative marché-État est incomplète']),
                  ('Solution proposée',
                   ['Privatiser ou nationaliser',
                    'Taxer, réglementer, produire',
                    'Attribuer des droits et créer un marché',
                    'Gestion collective locale']),
                  ('Logique mobilisée',
                   ['Exclusion par la propriété ou par l’État',
                    'Logique d’impôt', 'Logique de prix',
                    'Logique de coopération']),
                  ('Condition de réussite',
                   ['Que l’exclusion soit possible',
                    'Que l’État soit compétent et non capturé',
                    'Coûts de transaction faibles, acteurs peu nombreux',
                    'Petite communauté, confiance, surveillance possible']),
                  ('Limite relevée par le cours',
                   ['Présente deux solutions comme les seules possibles',
                    'Défaillances de l’État et lobbying (Public Choice)',
                    'Marchandisation et tragédie des anti-communs (Heller)',
                    'Modèle local, non universel']),
                  ]),
         'Lisez la dernière ligne de gauche à droite : chaque solution rencontre une '
         'critique qui vient de la colonne suivante. C’est la structure de toute '
         'dissertation sur les biens communs, et elle interdit de conclure par une '
         'solution unique.',
         'Ostrom face aux autres solutions')
