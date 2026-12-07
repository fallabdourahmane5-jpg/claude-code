# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 3 (clé 23)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('23',
          'L’analyse économique du commerce international',
          'Le chapitre répond à deux questions distinctes : pourquoi les pays '
          'échangent-ils, et que vaut cet échange ? Les théories traditionnelles '
          'expliquent la spécialisation par les écarts de productivité ou de dotations ; '
          'les théories contemporaines expliquent les échanges entre pays semblables ; '
          'le débat libre-échange contre protectionnisme tranche la question normative.',
          'Le commerce international')

# ================================================= 1. introduction
C.zone()
C.branche(
    'Comment l’analyse du commerce a évolué',
    partie(
        'La théorie du commerce international n’a cessé de relâcher ses hypothèses. '
        'Partie d’un monde de concurrence parfaite et de produits homogènes, elle a dû '
        'intégrer les économies d’échelle, la différenciation et l’hétérogénéité des '
        'firmes. Cette partie met en place le vocabulaire nécessaire à tout le chapitre.',
        ['Les deux questions fondamentales viennent d’abord : déterminants et '
         'conséquences, qui ne relèvent pas du même type d’analyse.',
         'L’évolution de la pensée montre ensuite que les conclusions dépendent des '
         'hypothèses, et que leur relâchement change les résultats.',
         'La distinction entre analyse positive et analyse normative permet de séparer '
         'l’explication du jugement.',
         'Le retour du protectionnisme s’éclaire enfin : des gains agrégés peuvent '
         'coexister avec des pertes très concentrées.']),
    'comment l analyse du commerce international a t elle evolue',
    schemas=['s1'],
    sous=(
        C.sous('Les deux questions fondamentales',
               notion('La théorie du commerce international répond à deux ordres de '
                      'questions. Les déterminants : pourquoi des pays échangent-ils, et '
                      'comment se répartissent les spécialisations ? Les conséquences : '
                      'quels effets sur la croissance, les prix, l’emploi, les salaires, '
                      'les inégalités et la structure productive des économies ?',
                      dist=('Expliquer et évaluer',
                            'Les déterminants relèvent d’une analyse positive, qui décrit '
                            'ce qui est ; les conséquences appellent une analyse '
                            'normative, qui évalue le bien-être. Mélanger les deux conduit '
                            'à déduire un jugement d’une explication.'),
                      ex='Dire que la France se spécialise dans l’aéronautique relève du '
                         'premier registre ; dire qu’elle a raison de le faire relève du '
                         'second, et suppose un critère explicite.'),
               'comment l analyse du commerce international a t elle evolue'),
        C.sous('Du modèle parfait au relâchement des hypothèses',
               fait('Les premières théories supposent la concurrence pure et parfaite, des '
                    'produits homogènes et des rendements constants. Les théories '
                    'contemporaines relâchent ces hypothèses : elles admettent la '
                    'concurrence imparfaite, les économies d’échelle et la différenciation '
                    'des produits.',
                    'Ce relâchement n’est pas un détail technique : il change les '
                    'conclusions. Avec des rendements croissants, la spécialisation peut '
                    'résulter d’un accident historique plutôt que d’un avantage '
                    'préexistant, et le commerce entre pays semblables devient explicable. '
                    'Paul Krugman illustre ce déplacement : auteur en 1996 de La '
                    'mondialisation n’est pas coupable, il réexamine ses conclusions en '
                    '2019 à la lumière des effets concentrés du choc chinois.',
                    pts=['Hypothèses initiales : concurrence parfaite, produits '
                         'homogènes, rendements constants.',
                         'Relâchement : concurrence imparfaite, économies d’échelle, '
                         'différenciation.',
                         'Krugman 1996, puis son réexamen de 2019.']),
               'Krugman'),
        C.sous('Pourquoi le protectionnisme revient',
               meca('Les travaux empiriques établissent que l’ouverture produit un gain '
                    'agrégé pour l’économie prise dans son ensemble. Le retour du '
                    'protectionnisme n’est pourtant pas irrationnel, et le mécanisme qui '
                    'l’explique est politique autant qu’économique.',
                    [('Les gains de l’ouverture sont diffus : baisse des prix, variété '
                      'accrue, gains de productivité.',
                      'Parce qu’ils se répartissent sur l’ensemble des consommateurs, par '
                      'petites sommes individuellement imperceptibles.'),
                     ('Les pertes sont concentrées sur des secteurs et des territoires '
                      'précis.',
                      'Parce qu’un bassin d’emploi spécialisé subit l’essentiel du choc, '
                      'alors que le gain se disperse à l’échelle du pays.'),
                     ('Les perdants ont donc une incitation forte à se mobiliser, les '
                      'gagnants une incitation faible.',
                      'Parce que l’enjeu individuel est considérable d’un côté et '
                      'négligeable de l’autre : c’est l’asymétrie déjà relevée par Pareto '
                      'en 1906.'),
                     ('Un bloc social protectionniste se constitue et obtient la '
                      'protection.',
                      'Parce que la décision politique répond à l’intensité de la '
                      'mobilisation plus qu’au montant agrégé des gains et des pertes.')],
                    'Le retour du protectionnisme n’est donc un paradoxe qu’en apparence : '
                    'il s’explique par la structure de répartition des gains, non par une '
                    'erreur de raisonnement. Milanović ajoute la dimension mondiale, avec '
                    'la stagnation des classes populaires du Nord que décrit la courbe de '
                    'l’éléphant.',
                    hyp=['Si les perdants sont compensés par des transferts ou des '
                         'politiques d’accompagnement, la mobilisation s’affaiblit : la '
                         'compensation est la condition politique de l’ouverture.',
                         'Si le choc est diffus plutôt que concentré, le bloc '
                         'protectionniste ne se forme pas : c’est la concentration '
                         'géographique qui rend la mobilisation possible.']),
               'Pareto', schemas=['s1'], depuis=2930),
    ))

# ================================= 2. théories traditionnelles
C.zone('Les theories traditionnelles de l echange international')
C.branche(
    'Les théories traditionnelles de l’échange',
    partie(
        'Les théories traditionnelles expliquent le commerce par des différences entre '
        'pays : différences de productivité chez Smith et Ricardo, différences de '
        'dotations factorielles chez Heckscher et Ohlin. Elles aboutissent toutes à '
        'recommander la spécialisation, et c’est précisément ce que contestent les '
        'approches critiques.',
        ['Smith ouvre avec l’avantage absolu, qui exige d’être meilleur pour échanger.',
         'Ricardo lève cette condition avec l’avantage comparatif : il suffit d’être '
         'relativement meilleur, ce qui généralise la portée du résultat.',
         'Mill complète en montrant comment le gain se partage entre les partenaires.',
         'Le modèle HOS déplace l’explication de la productivité vers les dotations, et '
         'en tire des conséquences sur la rémunération des facteurs.',
         'Les critiques marxistes et structuralistes contestent enfin la neutralité du '
         'cadre, et les vérifications empiriques en montrent les limites.']),
    'Les theories traditionnelles de l echange international',
    schemas=['s2', 's3'],
    sous=(
        C.sous('Smith et l’avantage absolu',
               auteur('Adam Smith étend en 1776 son analyse de la division du travail à '
                      'l’échelle internationale : chaque pays doit se spécialiser dans la '
                      'production pour laquelle il est le plus productif, et échanger le '
                      'reste.',
                      'Le raisonnement reprend les trois gains de la division du travail : '
                      'la dextérité acquise par la répétition, l’économie du temps de '
                      'passage d’une tâche à l’autre, et l’innovation que suscite la '
                      'spécialisation. Transposés à l’échelle internationale, ils font de '
                      'l’échange un jeu à somme positive : la richesse totale augmente, '
                      'au lieu d’être redistribuée. Smith insiste sur un point souvent '
                      'oublié : les importations sont la finalité de l’échange, les '
                      'exportations n’en sont que le moyen — ce qui inverse la logique '
                      'mercantiliste.',
                      'Pour Smith, l’échange international n’est pas un affrontement mais '
                      'une extension de la division du travail : il augmente la richesse '
                      'totale au lieu de la déplacer.',
                      pts=['Spécialisation selon l’avantage absolu de productivité.',
                           'Trois gains : dextérité, économie de temps, innovation.',
                           'Les importations sont la finalité de l’échange.'],
                      note='Limite du critère : un pays sans aucun avantage absolu serait '
                           'exclu de l’échange. C’est cette impasse que Ricardo lève.'),
               'avantage absolu'),
        C.sous('Ricardo et l’avantage comparatif',
               meca('Ricardo part en 1817 d’un cas que Smith ne peut pas traiter : le '
                    'Portugal produit le drap et le vin avec moins de travail que '
                    'l’Angleterre dans les deux cas. L’échange a-t-il encore un intérêt ?',
                    [('On compare non pas les coûts absolus, mais les coûts relatifs.',
                      'Parce que la question n’est pas de savoir où la production coûte le '
                      'moins, mais à quoi chaque pays renonce en produisant l’un plutôt '
                      'que l’autre : c’est le coût d’opportunité.'),
                     ('Le Portugal est relativement meilleur en vin, l’Angleterre '
                      'relativement meilleure en drap.',
                      'Parce qu’avec 80 et 90 pour le Portugal, 120 et 100 pour '
                      'l’Angleterre, les rapports internes diffèrent : chacun sacrifie '
                      'moins en se spécialisant où son désavantage est le plus faible.'),
                     ('Chaque pays se spécialise selon son avantage comparatif.',
                      'Parce que redéployer le travail vers la production où le coût '
                      'd’opportunité est le plus bas libère des ressources.'),
                     ('La production mondiale augmente à travail inchangé.',
                      'Parce que les mêmes heures produisent davantage : dans l’exemple, '
                      'on passe de 4 à 4,325 unités, ou l’on économise 30 unités de '
                      'travail à production constante.')],
                    'L’échange devient avantageux même pour le pays le moins productif '
                    'partout : c’est le résultat le plus robuste de la théorie du commerce '
                    'international, et celui que toutes les analyses ultérieures discutent '
                    'sans jamais le réfuter frontalement.',
                    hyp=['Si les facteurs de production sont mobiles internationalement, '
                         'le raisonnement s’effondre : il suppose explicitement leur '
                         'immobilité, sans quoi le capital irait simplement là où la '
                         'productivité est la plus élevée.',
                         'Si les rendements d’échelle sont croissants, la spécialisation '
                         'peut s’auto-renforcer et figer des positions, ce que le modèle '
                         'à rendements constants ne prévoit pas.',
                         'Si les rapports de force sont inégaux, la spécialisation n’est '
                         'pas choisie : le traité anglo-portugais de Methuen rappelle que '
                         'l’exemple ricardien a une histoire politique.'],
                    pts=['Portugal 80 (vin) et 90 (drap) ; Angleterre 120 et 100.',
                         'Gain : 4 → 4,325 unités, ou 30 unités de travail économisées.']),
               'Ricardo',
               schemas=['s2']),
        C.sous('Mill et le partage du gain',
               auteur('John Stuart Mill complète Ricardo en 1848 sur un point que celui-ci '
                      'laissait ouvert : Ricardo démontre qu’il y a un gain à l’échange, '
                      'mais ne dit pas comment il se répartit entre les partenaires.',
                      'Mill établit que le prix relatif international doit se situer entre '
                      'les deux rapports d’échange internes, faute de quoi l’un des deux '
                      'pays n’aurait aucun intérêt à échanger. Dans l’exemple ricardien, '
                      'ces bornes s’écrivent 0,88 < Pv/d < 1,2 d’un côté, 0,83 < Pd/v < '
                      '1,125 de l’autre. La position effective du prix à l’intérieur de '
                      'cet intervalle détermine le partage : plus il est proche d’une '
                      'borne, plus le gain revient au pays dont c’est le rapport interne '
                      'qui est le moins sollicité. Ce prix dépend des demandes '
                      'réciproques, donc de la taille et des préférences des pays.',
                      'Ricardo démontre l’existence du gain, Mill en gouverne le partage : '
                      'l’échange est mutuellement avantageux, mais pas également '
                      'avantageux, et c’est la demande réciproque qui tranche.',
                      pts=['Le prix international se situe entre les deux rapports '
                           'internes.',
                           'Bornes de l’exemple : 0,88 < Pv/d < 1,2.',
                           'Le partage dépend des demandes réciproques.']),
               'Stuart Mill'),
        C.sous('Le modèle HOS et les dotations factorielles',
               notion('Heckscher en 1919 et Ohlin en 1933 déplacent l’explication : ce ne '
                      'sont plus les écarts de productivité qui fondent la spécialisation, '
                      'mais les dotations relatives en facteurs. Le théorème Heckscher-'
                      'Ohlin énonce qu’un pays se spécialise dans la production qui '
                      'utilise intensivement le facteur dont il est relativement le mieux '
                      'doté.',
                      dist=('L’abondance absolue et l’abondance relative',
                            'Un pays peut disposer de plus de capital qu’un autre en '
                            'valeur absolue tout en étant relativement mieux doté en '
                            'travail. C’est le rapport entre facteurs, et non leur '
                            'quantité, qui commande la spécialisation.'),
                      ex='Trois prolongements en découlent. Stolper et Samuelson (1941) : '
                         'l’ouverture profite au facteur abondant et pénalise le facteur '
                         'rare. Samuelson : l’échange tend à égaliser le prix des '
                         'facteurs entre pays. Rybczynski (1955) : les dotations se '
                         'construisent, comme le montrent la Corée du Sud et la Chine.',
                      note='Le paradoxe de Leontief (1953) met le modèle en difficulté : '
                           'les États-Unis, pays le mieux doté en capital, exportaient des '
                           'biens à forte intensité en travail. Baldwin propose en 1971 '
                           'une explication par l’hétérogénéité du travail, le travail '
                           'qualifié étant lui-même une forme de capital.'),
               'Heckscher',
               schemas=['s3']),
        C.sous('Les critiques marxistes et structuralistes',
               auteur('Un ensemble de travaux conteste la neutralité du cadre traditionnel '
                      'en soutenant que l’échange reproduit une domination. Marx y voit '
                      'dès 1848 un prolongement de la domination capitaliste ; Lénine en '
                      '1916 relie l’impérialisme à l’exportation de capitaux.',
                      'Les économistes du développement prolongent cette critique sur un '
                      'terrain empirique. Prebisch établit en 1950 la dégradation des '
                      'termes de l’échange des produits primaires entre 1875 et 1938 : à '
                      'volume constant, la périphérie obtient toujours moins de produits '
                      'manufacturés. Arghiri Emmanuel formule en 1969 la théorie de '
                      'l’échange inégal, fondée sur l’écart des rémunérations du travail à '
                      'productivité comparable. Bhagwati ajoute en 1958 la possibilité '
                      'd’une croissance appauvrissante, lorsque l’effet prix l’emporte sur '
                      'l’effet volume. Amin en tire une recommandation de déconnexion.',
                      'Ces analyses ne réfutent pas l’avantage comparatif : elles '
                      'contestent que la spécialisation soit librement choisie et '
                      'également avantageuse, ce qui déplace le débat de l’efficacité vers '
                      'la répartition.',
                      pts=['Prebisch (1950) : dégradation des termes de l’échange, '
                           '1875-1938.',
                           'Emmanuel (1969) : l’échange inégal par les écarts de '
                           'salaires.',
                           'Limite : ces analyses naissent de la grande divergence et '
                           'datent de son apogée.']),
               'Prebisch'),
        C.sous('Ce que disent les faits',
               fait('Les avantages comparatifs révélés, calculés notamment par le CEPII, '
                    'permettent de confronter la théorie aux spécialisations observées : '
                    'ils confirment des profils nets pour la France, le Brésil ou la '
                    'Chine. Mais ils révèlent aussi des évolutions que la théorie '
                    'n’anticipait pas, comme la reprimarisation de certaines économies ou '
                    'la désindustrialisation précoce décrite par Dani Rodrik.',
                    'La limite décisive est ailleurs : le commerce entre la France et '
                    'l’Allemagne porte massivement sur des produits semblables, échangés '
                    'dans les deux sens. Aucune théorie fondée sur les différences entre '
                    'pays ne peut expliquer ce commerce intra-branche. C’est ce constat '
                    'qui rend nécessaires les théories contemporaines.',
                    pts=['Avantages comparatifs révélés : un outil de vérification.',
                         'Reprimarisation et désindustrialisation précoce (Rodrik).',
                         'Le commerce intra-branche échappe aux théories '
                         'traditionnelles.']),
               'avantages comparatifs reveles'),
    ))

# ================================= 3. théories contemporaines
C.zone('Les theories contemporaines de l echange international')
C.branche(
    'Les théories contemporaines',
    partie(
        'Les théories contemporaines expliquent ce que les précédentes laissaient de '
        'côté : les échanges entre pays semblables, portant sur des produits semblables. '
        'Elles y parviennent en introduisant la technologie, la demande, puis les '
        'économies d’échelle et la différenciation.',
        ['Les approches néo-factorielles et néo-technologiques viennent d’abord : elles '
         'prolongent le cadre traditionnel en affinant les facteurs.',
         'Le rôle de la demande suit : ce n’est plus l’offre qui explique l’échange, '
         'mais la préférence pour la variété.',
         'Les économies d’échelle concluent : elles rendent la spécialisation '
         'auto-renforçante et expliquent le commerce intra-branche.']),
    'Les theories contemporaines de l echange international',
    schemas=['s4'],
    sous=(
        C.sous('Capital humain et écart technologique',
               notion('Les approches néo-factorielles affinent le facteur travail en y '
                      'distinguant les qualifications : Keesing montre en 1966 que le '
                      'capital humain explique une part des spécialisations que le modèle '
                      'HOS ne captait pas. Les approches néo-technologiques ajoutent le '
                      'temps : Posner décrit en 1961 un écart technologique qui procure un '
                      'avantage temporaire, érodé par l’imitation.',
                      dist=('Un avantage de dotation et un avantage technologique',
                            'Un avantage de dotation est stable tant que les dotations ne '
                            'changent pas ; un avantage technologique est par nature '
                            'temporaire, puisqu’il repose sur une avance que les '
                            'concurrents rattrapent.'),
                      ex='Vernon formalise en 1966 le cycle de vie international du '
                         'produit en quatre phases : innovation dans le pays développé, '
                         'croissance et exportation, maturité et délocalisation de la '
                         'production, déclin avec importation depuis le pays devenu '
                         'producteur. Les téléviseurs à écran plat en donnent la '
                         'trajectoire : Japon, Corée, Chine, Vietnam.'),
               'Keesing',
               schemas=['s4']),
        C.sous('La demande explique aussi l’échange',
               notion('Lassudrie-Duchêne introduit la demande de différence : les '
                      'consommateurs recherchent la variété, et importent des produits '
                      'proches de ceux que leur pays produit déjà. Linder complète avec la '
                      'demande représentative : un pays exporte d’abord ce pour quoi il '
                      'existe un marché intérieur important, et commerce surtout avec des '
                      'pays dont le niveau de revenu est comparable.',
                      dist=('L’explication par l’offre et par la demande',
                            'Les théories traditionnelles expliquent l’échange par les '
                            'conditions de production — productivité, dotations. Ici '
                            'l’explication vient des préférences : ce n’est plus le coût '
                            'qui crée l’échange, mais le goût pour la variété.'),
                      ex='L’hypothèse de Linder prédit que les échanges les plus intenses '
                         'se produisent entre pays de niveau de vie proche, ce que '
                         'l’observation confirme : les flux entre pays développés dominent '
                         'le commerce mondial.'),
               'Lassudrie'),
        C.sous('Économies d’échelle et commerce intra-branche',
               meca('Deux pays identiques en tout — même technologie, mêmes dotations, '
                    'mêmes préférences — échangent pourtant massivement. Les théories '
                    'traditionnelles prédisent qu’ils n’ont aucune raison de le faire. '
                    'Krugman montre comment les rendements croissants résolvent '
                    'l’énigme.',
                    [('La production d’une variété comporte des coûts fixes importants.',
                      'Parce que la conception, l’outillage et la mise au point doivent '
                      'être engagés avant toute production.'),
                     ('Le coût unitaire baisse donc avec la quantité produite.',
                      'Parce que les coûts fixes se répartissent sur davantage d’unités : '
                      'ce sont des économies d’échelle internes.'),
                     ('Chaque pays se spécialise dans un nombre limité de variétés, qu’il '
                      'produit en grande série.',
                      'Parce que disperser la production sur toutes les variétés '
                      'interdirait d’atteindre les volumes qui abaissent le coût.'),
                     ('Les consommateurs des deux pays veulent accéder à toutes les '
                      'variétés.',
                      'Parce que la préférence pour la variété ne s’arrête pas aux '
                      'frontières : chacun veut ce que l’autre produit.')],
                    'Les deux pays échangent donc des produits appartenant à la même '
                    'branche : c’est le commerce intra-branche, qui domine les échanges '
                    'entre pays développés. Le gain n’est plus l’accès à un produit qu’on '
                    'ne saurait produire, mais la combinaison de prix plus bas et d’une '
                    'variété plus large.',
                    hyp=['Si les rendements étaient constants, rien ne justifierait la '
                         'concentration de chaque variété dans un seul pays : ce sont les '
                         'coûts fixes qui créent la spécialisation.',
                         'Si la spécialisation initiale résulte d’un accident historique, '
                         'elle devient irréversible par auto-renforcement : les économies '
                         'd’échelle figent les positions acquises.'],
                    pts=['Le commerce intra-branche domine les échanges entre pays '
                         'développés.',
                         'Gain : prix plus bas et variété plus large.',
                         'La spécialisation peut résulter de l’histoire plutôt que d’un '
                         'avantage préexistant.']),
               'intra branche',
               schemas=['s4']),
    ))

# ================================= 4. libre-échange et protectionnisme
C.zone('Les enjeux du debat libre echange protectionnisme')
C.branche(
    'Libre-échange ou protectionnisme ?',
    partie(
        'La question normative occupe la dernière partie. Elle se traite en trois temps : '
        'les instruments et leurs effets mesurables, les arguments théoriques qui '
        'justifient la protection, et les institutions qui encadrent le recours à ces '
        'instruments.',
        ['On commence par les instruments et l’analyse en surplus, car elle permet de '
         'chiffrer gagnants et perdants plutôt que de les postuler.',
         'Les arguments théoriques du protectionnisme viennent ensuite : ils sont '
         'nombreux et de valeur inégale, ce qui impose de les hiérarchiser.',
         'Les institutions multilatérales montrent comment la communauté internationale '
         'a tenté d’encadrer ces pratiques, et pourquoi cet encadrement s’affaiblit.',
         'L’histoire et le retour contemporain concluent, en montrant que le '
         'protectionnisme a changé d’objectifs.']),
    'Les enjeux du debat libre echange protectionnisme',
    schemas=['s5', 's6'],
    sous=(
        C.sous('Les instruments et l’analyse en surplus',
               meca('Un pays instaure un droit de douane sur un produit importé. '
                    'L’analyse en surplus permet d’en mesurer les effets sur chaque '
                    'catégorie, au lieu de se contenter d’une appréciation globale.',
                    [('Le prix intérieur du produit augmente du montant du droit.',
                      'Parce que l’importateur répercute la taxe, sauf si le pays pèse '
                      'assez lourd pour faire baisser le prix mondial.'),
                     ('Les producteurs nationaux gagnent : ils vendent plus cher et '
                      'davantage.',
                      'Parce que la hausse du prix intérieur rend rentables des '
                      'productions qui ne l’étaient pas.'),
                     ('Les consommateurs perdent : ils paient plus cher et consomment '
                      'moins.',
                      'Parce que la hausse du prix réduit leur surplus, sur la totalité '
                      'des quantités achetées.'),
                     ('L’État encaisse le produit du droit sur les quantités encore '
                      'importées.',
                      'Parce que la taxe s’applique aux importations résiduelles, dont le '
                      'volume a diminué.')],
                    'Pour un petit pays, la somme algébrique est négative : les pertes de '
                    'surplus des consommateurs excèdent les gains des producteurs et de '
                    'l’État. Pour un grand pays, un gain est possible si le droit fait '
                    'baisser le prix mondial, ce qui améliore les termes de l’échange — '
                    'mais au détriment des partenaires.',
                    hyp=['Si les partenaires exercent des représailles, le gain de termes '
                         'de l’échange disparaît : la guerre commerciale a la structure '
                         'd’un dilemme du prisonnier.',
                         'Si les firmes contournent la barrière en produisant sur place — '
                         'tariff jumping — l’effet protecteur se dissipe, et les flux se '
                         'détournent au profit de pays tiers.'],
                    pts=['Petit pays : perte nette.',
                         'Grand pays : gain possible par les termes de l’échange.',
                         'Pareto (1906) : gains concentrés, pertes diffuses — et '
                         'inversement pour la protection.']),
               'droits de douane'),
        C.sous('Les arguments théoriques du protectionnisme',
               notion('Les justifications de la protection sont de valeur inégale. '
                      'L’argument fiscal est faible dans les pays développés mais '
                      'significatif dans certains pays en développement, où le droit de '
                      'douane reste une recette publique majeure. L’argument keynésien '
                      'invoque le multiplicateur et les fuites par les importations — '
                      'Keynes va jusqu’à défendre en 1933 une certaine autosuffisance '
                      'nationale. L’argument de l’industrie naissante, formulé par '
                      'Hamilton puis List en 1841, reste le plus solide.',
                      dist=('Protection éducatrice et protection défensive',
                            'La protection éducatrice vise une industrie naissante '
                            'appelée à devenir compétitive : elle est temporaire par '
                            'construction. La protection des industries vieillissantes — '
                            'les « canards boiteux » de Kaldor (1966) — vise au contraire '
                            'à retarder un déclin : elle n’a pas de terme naturel.'),
                      ex='Krugman énonce trois conditions de réussite d’une protection '
                         'éducatrice : un seuil critique de production atteignable, une '
                         'protection effectivement temporaire, et l’absence de capture par '
                         'les intérêts protégés. Brander et Spencer montrent en 1983, à '
                         'partir du cas Airbus-Boeing, qu’une subvention peut déplacer la '
                         'rente d’oligopole — mais déclenche une guerre des subventions.',
                      note='List décrit trois phases : libre-échange tant que l’industrie '
                           'n’existe pas, protection pendant la construction, retour au '
                           'libre-échange une fois la maturité atteinte. Le Zollverein '
                           'puis Bismarck en fournissent l’application allemande.'),
               'industrie naissante', schemas=['s5'], depuis=2964),
        C.sous('Les institutions du multilatéralisme',
               fait('Le GATT en 1947, puis l’OMC en 1995, organisent la négociation de '
                    'règles communes. Deux principes les structurent : la clause de la '
                    'nation la plus favorisée, qui interdit de discriminer entre '
                    'partenaires, et la réciprocité, qui conditionne les concessions à '
                    'celles des autres.',
                    'Ce cadre est une réponse explicite à l’entre-deux-guerres : le tarif '
                    'Hawley-Smoot de 1930 et les représailles qu’il déclenche servent de '
                    'contre-exemple fondateur. Son affaiblissement actuel — échec du cycle '
                    'de Doha, paralysie de l’organe d’appel — explique que les conflits '
                    'commerciaux se règlent de nouveau par le rapport de force bilatéral.',
                    pts=['GATT en 1947, puis OMC en 1995.',
                         'Nation la plus favorisée et réciprocité entre partenaires.',
                         'Échec du cycle de Doha : retour du bilatéral.']),
               'GATT'),
        C.sous('Le protectionnisme dans l’histoire',
               fait('Paul Bairoch conteste le récit d’un XIXe siècle libre-échangiste : il '
                    'décrit au contraire un « océan de protectionnisme » dans lequel les '
                    'épisodes d’ouverture font figure d’exceptions. Jean-Marc Daniel '
                    'prolonge en soutenant que les pratiques sont tendanciellement '
                    'protectionnistes.',
                    'Cette lecture historique sert à deux choses. Elle interdit de '
                    'présenter le protectionnisme contemporain comme une rupture avec une '
                    'norme libre-échangiste qui n’a jamais vraiment régné. Elle attire '
                    'aussi l’attention sur le protectionnisme furtif : les mesures non '
                    'tarifaires — normes, procédures, marchés publics — sont plus '
                    'discrètes et souvent plus efficaces que les droits de douane. Les '
                    'engagements pris au G20 après 2008 n’ont pas empêché leur '
                    'multiplication.',
                    pts=['Bairoch : le XIXe siècle est un « océan de protectionnisme ».',
                         'Protectionnisme furtif : les mesures non tarifaires.',
                         'Crise de 2008 : engagements du G20 peu suivis d’effets.']),
               'Bairoch', depuis=3900),
        C.sous('Le retour contemporain et ses nouveaux objectifs',
               notion('Le protectionnisme contemporain change d’objectifs. Il ne vise plus '
                      'seulement à protéger un secteur, mais à répondre à des objectifs '
                      'sociaux, environnementaux et sécuritaires. Vuillemey parle en 2022 '
                      'de protectionnisme social et environnemental ; Rodrik en 2022 d’un '
                      'paradigme productiviste ; Emlinger, Guimbard et Lefebvre en 2023 '
                      'd’une nouvelle hiérarchie des objectifs.',
                      dist=('Protéger un secteur et poursuivre un objectif global',
                            'Le protectionnisme classique défend des producteurs '
                            'identifiés ; le protectionnisme nouveau invoque un objectif '
                            'collectif — climat, sécurité, emploi de qualité — ce qui en '
                            'change la justification et rend la frontière avec la '
                            'politique industrielle très mince.'),
                      ex='Les mesures récentes en donnent la mesure : acier à 25 % et '
                         'aluminium à 10 % en 2018, droits sur la Chine passant de 3,1 % à '
                         '21,5 %, véhicules électriques de 25 % à 100 % sous Biden, IRA et '
                         'CHIPS Act en 2022, puis un droit moyen passant de 5 % à 23,7 % '
                         'après le « Liberation Day » du 2 avril 2025.',
                      note='Sur le volet environnemental, Grossman et Krueger (1995) '
                           'distinguent les effets d’échelle, de composition et de '
                           'technique ; le système européen d’échange de quotas et le '
                           'mécanisme d’ajustement carbone aux frontières en sont les '
                           'instruments. Guimbard, Vicard et Wibaux résument les options '
                           'ouvertes : négocier, diversifier ou confronter.'),
               'Liberation Day',
               schemas=['s6']),
    ))

# ============================================================== schémas
C.schema('s1', 'Pourquoi le protectionnisme revient malgré les gains agrégés', 'chaine',
         chaine([
             ('L’ouverture produit un gain agrégé',
              'Baisse des prix, variété accrue, gains de productivité : le total est '
              'positif.'),
             ('Les gains se répartissent sur tous les consommateurs',
              'Chaque bénéficiaire gagne peu, et souvent sans s’en apercevoir.'),
             ('Les pertes se concentrent sur des secteurs et des bassins d’emploi',
              'Un même choc frappe durement quelques territoires spécialisés.'),
             ('L’incitation à se mobiliser est asymétrique',
              'Beaucoup à défendre d’un côté, presque rien à défendre de l’autre : '
              'c’est l’asymétrie relevée par Pareto en 1906.'),
             ('Un bloc social protectionniste obtient la protection',
              'La décision politique suit l’intensité de la mobilisation, pas le solde '
              'des gains et des pertes.'),
         ]),
         'Ce schéma ne démontre pas que le protectionnisme est justifié : il explique '
         'pourquoi il advient. Utilisez-le pour éviter la conclusion paresseuse selon '
         'laquelle le retour des barrières relèverait de l’irrationalité — et pour '
         'introduire la question de la compensation des perdants.',
         'Pareto', depuis=2930)

C.schema('s2', 'L’exemple ricardien, pas à pas', 'compare',
         compare(['Portugal', 'Angleterre'],
                 [('Coût en travail du vin', ['80', '120']),
                  ('Coût en travail du drap', ['90', '100']),
                  ('Avantage absolu', ['Sur les deux produits', 'Sur aucun']),
                  ('Coût d’opportunité du vin',
                   ['80/90 ≈ 0,89 unité de drap', '120/100 = 1,2 unité de drap']),
                  ('Avantage comparatif',
                   ['Le vin : il sacrifie moins de drap',
                    'Le drap : elle sacrifie moins de vin']),
                  ('Résultat de la spécialisation',
                   ['Production mondiale de 4 à 4,325 unités',
                    'Ou 30 unités de travail économisées à production constante']),
                  ]),
         'Lisez les deux premières lignes puis sautez à la quatrième : c’est le coût '
         'd’opportunité, et non le coût absolu, qui détermine la spécialisation. La '
         'troisième ligne montre que le Portugal est meilleur partout, ce qui est '
         'exactement le cas que Smith ne pouvait pas traiter.',
         'Ricardo')

C.schema('s3', 'Deux explications de la spécialisation', 'compare',
         compare(['Ricardo', 'Heckscher-Ohlin-Samuelson'],
                 [('Origine de l’avantage',
                   ['Écarts de productivité du travail',
                    'Dotations relatives en facteurs']),
                  ('Facteurs retenus',
                   ['Le travail seul', 'Travail et capital, cadre 2 × 2 × 2']),
                  ('Nature de l’avantage',
                   ['Technologique', 'Structurel, lié aux ressources disponibles']),
                  ('Conséquence sur les revenus',
                   ['Non traitée explicitement',
                    'Stolper-Samuelson : le facteur rare est pénalisé']),
                  ('Prédiction sur les prix des facteurs',
                   ['Aucune', 'Égalisation internationale (Samuelson)']),
                  ('Démenti empirique principal',
                   ['Ne dit rien du commerce intra-branche',
                    'Paradoxe de Leontief (1953)']),
                  ]),
         'La quatrième ligne est la plus utile en dissertation : HOS fournit le canal par '
         'lequel l’ouverture agit sur les inégalités internes, ce que Ricardo laissait de '
         'côté. La dernière ligne donne à chaque modèle sa limite propre.',
         'Heckscher')

C.schema('s4', 'Pourquoi des pays semblables échangent', 'chaine',
         chaine([
             ('Produire une variété exige des coûts fixes élevés',
              'Conception, outillage et mise au point sont engagés avant toute '
              'production.'),
             ('Le coût unitaire baisse avec la quantité produite',
              'Les coûts fixes se répartissent : ce sont les économies d’échelle '
              'internes.'),
             ('Chaque pays concentre sa production sur quelques variétés',
              'Disperser interdirait d’atteindre les volumes qui abaissent le coût.'),
             ('Les consommateurs des deux pays veulent toutes les variétés',
              'La demande de différence ne s’arrête pas aux frontières.'),
             ('Les deux pays échangent des produits de la même branche',
              'C’est le commerce intra-branche, dominant entre pays développés.'),
             ('Le gain est double : prix plus bas et choix plus large',
              'Il ne s’agit plus d’accéder à un bien qu’on ne saurait produire.'),
         ]),
         'Ce schéma répond à la question que les théories traditionnelles laissaient '
         'sans réponse : pourquoi la France et l’Allemagne s’échangent-elles des '
         'automobiles ? Retenez le troisième maillon : c’est la concentration de chaque '
         'variété, et non une différence entre pays, qui crée l’échange.',
         'intra branche')

C.schema('s5', 'Faut-il protéger cette industrie ?', 'arbre',
         arbre('Un secteur demande une protection : à quelles conditions l’accorder ?',
               [('C’est une industrie naissante, avec un seuil critique atteignable',
                 'L’argument de List et Hamilton s’applique : protection acceptable si '
                 'elle est temporaire, conditionnée à des résultats et accompagnée '
                 'd’une stratégie de montée en compétitivité.'),
                ('C’est une industrie en déclin structurel',
                 'La protection retarde l’ajustement sans le supprimer : ce sont les '
                 '« canards boiteux » de Kaldor. Un accompagnement des travailleurs est '
                 'préférable à une protection du secteur.'),
                ('C’est un oligopole mondial où une rente est en jeu',
                 'Brander et Spencer (1983) montrent qu’une subvention peut déplacer la '
                 'rente — Airbus contre Boeing — mais elle déclenche une guerre des '
                 'subventions dont le coût peut excéder le gain.'),
                ('C’est un approvisionnement critique pour la sécurité nationale',
                 'La justification change de nature : elle n’est plus économique mais '
                 'stratégique, et le critère devient la diversification des sources '
                 'plutôt que la production nationale intégrale.')]),
         'Les quatre branches ne se valent pas : seule la première a une justification '
         'économique classique et un terme prévisible. Utilisez la troisième avec '
         'prudence en dissertation — c’est le cas le plus cité, et le plus fragile.',
         'Kaldor')

C.schema('s6', 'Le retour du protectionnisme, 2018-2025', 'frise',
         frise([
             ('1930', 'Tarif Hawley-Smoot et représailles : le contre-exemple fondateur '
                      'du multilatéralisme.'),
             ('1947-1995', 'GATT puis OMC : règles communes, nation la plus favorisée, '
                           'réciprocité.'),
             ('2008', 'Crise financière : engagements du G20 contre le protectionnisme, '
                      'peu suivis d’effets.'),
             ('2018', 'Droits américains sur l’acier à 25 % et l’aluminium à 10 % ; droit '
                      'moyen sur la Chine de 3,1 % à 21,5 %.'),
             ('2022', 'IRA et CHIPS Act : la subvention devient l’instrument principal, '
                      'devant le droit de douane.'),
             ('2024', 'Droits sur les véhicules électriques chinois portés de 25 % à '
                      '100 %.'),
             ('2 avril 2025', '« Liberation Day » : le droit moyen américain passe '
                              'd’environ 5 % à 23,7 %.'),
         ]),
         'Comparez les deux premières lignes aux cinq suivantes : l’ordre multilatéral '
         'est né d’une crise protectionniste, et c’est une autre crise qui le défait. '
         'Notez le déplacement de l’instrument, du droit de douane vers la subvention, '
         'qui échappe en partie aux règles de l’OMC.',
         'Liberation Day')
