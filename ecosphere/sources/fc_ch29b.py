# -*- coding: utf-8 -*-
"""Deuxième année — chapitre 9 (ch. 29), seconde partie.

Intégration monétaire, BCE et policy mix, zone monétaire optimale, crise des
dettes souveraines, tournant de 2020, règles budgétaires réformées,
décrochage européen et réponses.
"""
from cm_base import trouver
from fc_base import lot, c

L = lot(29)

DEB = trouver('29', 'II. L’INTÉGRATION MONÉTAIRE DE LA ZONE EURO')


def B(motif, depuis=None):
    return trouver('29', motif, DEB if depuis is None else depuis)


# =============================================== du SME à l’euro
c('Quelle formule Jacques Rueff emploie-t-il en 1949 au sujet de l’Europe ?',
  '« L’Europe se fera par la monnaie ou ne se fera pas. »',
  x='La phrase ouvre l’analyse de l’intégration monétaire, du serpent de 1972 au rapport Delors, mais se discute : la monnaie unique existe sans l’union budgétaire.',
  t='aut', b=B('Rueff'))

c('Qu’était le serpent monétaire européen ?',
  'Un dispositif créé en 1972 pour limiter les fluctuations entre monnaies européennes après l’effondrement de Bretton Woods.',
  x='Il est remplacé en 1979 par le Système monétaire européen, organisé autour de l’ECU et de marges de fluctuation plus formalisées.',
  t='def', b=B('serpent'))

c('Quelles étaient les marges de fluctuation du Système monétaire européen ?',
  'Plus ou moins 2,25 % autour des cours pivots, élargies à plus ou moins 15 % après les crises de 1992-1993.',
  x='L’élargissement acte l’échec de la défense des parités dans un monde de capitaux libres, et prépare le passage à la monnaie unique.',
  t='fait', b=B('2,25'))

c('Qu’était l’ECU dans le Système monétaire européen ?',
  'Une unité de compte européenne définie comme un panier de monnaies des États membres.',
  x='Elle servait de référence aux cours pivots du Système monétaire européen, sans jamais circuler comme moyen de paiement.',
  t='def', b=B('ECU'))

c('Comment Maurice Obstfeld explique-t-il les crises de change de deuxième génération ?',
  'Les marchés anticipent que les autorités préféreront abandonner la parité plutôt qu’en supporter le coût en activité, et cette anticipation se vérifie elle-même.',
  x='Le modèle de 1994 éclaire l’effondrement du SME en 1992-1993, dans un contexte de taux allemands élevés après la réunification.',
  t='aut', b=B('Obstfeld'))

c('Quelles sont les trois étapes prévues par le rapport Delors de 1989 ?',
  'La libération complète des mouvements de capitaux, la convergence des politiques avec l’Institut monétaire européen, puis la fixation irrévocable des parités et la monnaie unique.',
  x='La logique est contrainte : avec des capitaux libres, le triangle de Mundell interdit de tenir des changes fixes tout en gardant une politique monétaire autonome.',
  t='fait', b=B('Delors'))

c('Quels sont les critères de convergence fixés par le traité de Maastricht ?',
  'Un déficit public sous 3 % du PIB, une dette sous 60 %, une inflation et des taux longs proches des meilleurs élèves, et un change stable.',
  x='Ils visent la convergence nominale des économies avant l’unification monétaire, et non la convergence réelle des niveaux de vie.',
  t='fait', b=B('critères de Maastricht'))

c('Quelle est la particularité du mandat de la Banque centrale européenne ?',
  'Il est hiérarchique : la stabilité des prix prime, le soutien aux politiques économiques générales ne vient qu’ensuite.',
  x='La Réserve fédérale dispose au contraire d’un double mandat, plaçant au même niveau la stabilité des prix et le plein emploi.',
  t='dist', b=B('mandat'))

c('Que faut-il distinguer entre le SEBC et l’Eurosystème ?',
  'Le premier réunit la BCE et toutes les banques centrales nationales de l’Union, le second seulement celles des États ayant adopté l’euro.',
  x='La distinction est régulièrement demandée : elle découle du fait que vingt États sur vingt-sept partagent la monnaie unique.',
  t='dist', b=B('SEBC'))

c('Qu’annonce Mario Draghi le 26 juillet 2012 ?',
  'Qu’il fera « tout ce qu’il faudra », dans le cadre du mandat de la BCE, pour préserver l’euro.',
  x='L’annonce fait refluer les spreads souverains sans achat massif préalable : la crise était pour partie une crise d’anticipations autoréalisatrices.',
  t='fait', b=B('whatever'))

c('Qu’appelle-t-on policy mix ?',
  'La combinaison des politiques monétaire et budgétaire mises en œuvre dans une économie.',
  x='Dans la zone euro, il est asymétrique : une politique monétaire unique confiée à la BCE, des politiques budgétaires nationales seulement encadrées.',
  t='def', b=B('Policy mix'))

c('Qu’est-ce qu’un choc asymétrique ?',
  'Un choc qui affecte différemment les économies d’une union monétaire, ou de la même façon mais avec des effets distincts selon leurs structures.',
  x='Il constitue la principale difficulté d’une union monétaire, puisque la banque centrale ne peut pas fixer un taux directeur par pays.',
  t='def', b=B('Choc symétrique'))

c('Qu’appelle-t-on externalité budgétaire dans une union monétaire ?',
  'L’effet de la politique budgétaire d’un État sur ses partenaires, par les échanges, les taux communs ou la perception du risque souverain.',
  x='Elle justifie l’encadrement européen des budgets nationaux : aucun État ne supporte seul les conséquences de ses choix budgétaires.',
  t='def', b=B('Externalité budgétaire'))

c('Qu’oppose-t-on sous les termes de domination monétaire et de domination budgétaire ?',
  'Dans le premier cas, la banque centrale poursuit ses objectifs propres et le budget s’adapte ; dans le second, les contraintes des finances publiques limitent la politique monétaire.',
  x='Une dette élevée crée une pression pour contenir les taux, au détriment de l’objectif de stabilité des prix : c’est le risque que l’encadrement budgétaire doit prévenir.',
  t='dist', b=B('Domination fiscale'))

c('Quels gains Michael Emerson attribue-t-il en 1990 à la monnaie unique ?',
  'Au niveau micro, la fin des coûts de conversion et du risque de change intra-zone ; au niveau macro, la crédibilité, des taux plus bas et la fin des crises de change internes.',
  x='Le rapport One Market, One Money ne traite pas avec la même précision les coûts liés aux chocs asymétriques, que la crise des dettes souveraines révélera.',
  t='aut', b=B('Emerson'))

c('Qu’est-ce qu’une zone monétaire optimale ?',
  'Un ensemble d’économies pour lesquelles les avantages d’une monnaie commune compensent la perte des politiques monétaires et de change nationales.',
  x='La notion est formalisée par Robert Mundell en 1961, et complétée par McKinnon en 1963 puis par Kenen en 1969.',
  t='def', b=B('Zone monétaire optimale'))

c('Quel critère d’optimalité Robert Mundell retient-il ?',
  'La mobilité des facteurs de production, et singulièrement du travail, qui remplace le taux de change comme mécanisme d’ajustement.',
  x='Dans la zone euro, la libre circulation juridique ne garantit pas la mobilité effective, freinée par la langue, la culture et la diversité des protections sociales.',
  t='aut', b=B('Mundell, « A Theory'))

c('Quel critère Ronald McKinnon ajoute-t-il en 1963 ?',
  'Le degré d’ouverture : plus les économies commercent entre elles, plus la monnaie commune rapporte et moins le change leur sert.',
  x='C’est le seul critère que la zone euro satisfait pleinement, les échanges intra-européens représentant l’essentiel du commerce des États membres.',
  t='aut', b=B('McKinnon'))

c('Que retient Peter Kenen comme critère d’optimalité en 1969 ?',
  'La diversification des structures productives : une économie diversifiée amortit un choc sectoriel par ses autres branches.',
  x='Le critère est mal rempli dans la zone euro : l’Irlande dépend du numérique et de la pharmacie, la Grèce du tourisme, l’Allemagne de l’automobile.',
  t='aut', b=B('Kenen'))

c('Que soutiennent Frankel et Rose en 1998 sur l’optimalité monétaire ?',
  'Les critères peuvent être satisfaits après l’adoption de la monnaie : l’union intensifie les échanges, ce qui synchronise les cycles et rend les chocs plus symétriques.',
  x='La thèse de l’endogénéité justifie une adhésion qui précède la convergence, et s’oppose directement à l’analyse de Krugman sur l’agglomération.',
  t='aut', b=B('endogen'))

c('Que répond Paul Krugman en 1993 à la thèse de l’endogénéité ?',
  'L’intégration peut concentrer les activités dans les régions les mieux dotées et renforcer les spécialisations, donc l’asymétrie des chocs.',
  x='L’opposition entre les deux thèses constitue la controverse décisive de tout sujet sur l’optimalité de la zone euro.',
  t='aut', b=B('agglomération'))

c('Que recouvre la dévaluation interne ?',
  'La restauration de la compétitivité-prix par la baisse des coûts, notamment salariaux, faute de pouvoir dévaluer la monnaie.',
  x='Elle améliore la compétitivité mais comprime la demande intérieure, et perd son efficacité lorsque plusieurs pays la mènent simultanément.',
  t='def', b=B('Dévaluation interne'))

# =============================================== première décennie
c('Comment Artus et Virard analysent-ils la première décennie de l’euro ?',
  'Comme un rattrapage des économies périphériques financé par des entrées de capitaux, qui a nourri des bulles et dégradé leur compétitivité.',
  x='Les coûts salariaux unitaires du Sud dépassent de quelque 15 points la moyenne de la zone pendant que ceux du Nord reculent d’environ 12 points.',
  t='aut', b=B('G. La première décennie'))

c('Pourquoi un taux directeur commun peut-il amplifier les divergences nationales ?',
  'Parce que le taux d’intérêt réel est plus bas dans les pays où l’inflation est forte, ce qui y stimule davantage le crédit et la demande.',
  x='Avec un taux nominal de 4 %, un pays dont l’inflation atteint 4 % emprunte à taux réel nul, quand un pays à 1 % d’inflation paie 3 %.',
  t='mec', b=B('taux d’intérêt réel'))

c('Qu’est-ce qu’un effet de richesse positif ?',
  'L’augmentation des dépenses d’un agent liée à la hausse de la valeur de son patrimoine.',
  x='La montée des prix immobiliers enrichit en apparence les propriétaires et améliore la valeur des garanties, ce qui autorise de nouveaux crédits.',
  t='def', b=B('Effet de richesse positif'))

c('Comment se calcule le coût salarial unitaire ?',
  'En rapportant le coût du travail à la productivité du travail.',
  x='Si le coût du travail progresse de 10 % et la productivité de 2 %, le coût salarial unitaire augmente d’environ 7,8 % : la compétitivité-prix se dégrade.',
  t='form', b=B('Coût salarial unitaire'))

c('Quel excédent courant l’Allemagne présentait-elle en 2007 ?',
  'Environ 7,4 % du PIB, quand l’Espagne affichait un déficit proche de 10 % et la Grèce un déficit proche de 15 %.',
  x='Les excédents du Nord finançaient les déficits du Sud : l’intégration financière permettait les déséquilibres sans les résorber.',
  t='fait', b=B('7,4'))

c('Quel était le niveau de dette publique espagnole en 2007 ?',
  'Environ 36 % du PIB, contre près de 60 % en 2000.',
  x='Le cas interdit de réduire la crise européenne à une indiscipline budgétaire : l’Espagne respectait les critères tout en accumulant des déséquilibres privés.',
  t='fait', b=B('36 %'))

# =============================================== crise des dettes souveraines
c('Qu’est-ce qu’un crédit subprime ?',
  'Un crédit accordé à un emprunteur dont la solvabilité est faible, et dont le risque de défaut est donc plus élevé.',
  x='Aux États-Unis, ces prêts étaient souvent à taux variable, garantis par hypothèque et titrisés, ce qui a diffusé les pertes dans le système financier mondial.',
  t='def', b=B('subprime'))

c('Que désigne l’effet de ciseaux budgétaire ?',
  'La dégradation du solde public résultant d’une hausse des dépenses et d’une baisse simultanée des recettes.',
  x='En récession, les allocations chômage et prestations augmentent pendant que les recettes liées à la consommation, aux bénéfices et aux revenus reculent.',
  t='def', b=B('Effet de ciseaux'))

c('Que sont les stabilisateurs automatiques ?',
  'Des mécanismes budgétaires qui atténuent spontanément les fluctuations de l’activité, sans nouvelle décision discrétionnaire.',
  x='Allocations chômage et progressivité de l’impôt en relèvent : ils expliquent une partie de la dégradation des soldes publics après 2008.',
  t='def', b=B('Stabilisateurs automatiques'))

c('Que signifie l’expression too big to fail ?',
  'Qu’une institution financière est si importante que sa faillite déstabiliserait une partie du système financier et de l’économie.',
  x='Faute d’union bancaire en 2008, les États européens ont supporté le coût des recapitalisations : les pertes privées sont devenues publiques.',
  t='def', b=B('Too big to fail'))

c('Pourquoi un ratio de dette publique peut-il augmenter deux fois plus vite que la dette elle-même ?',
  'Parce que la contraction du PIB réduit le dénominateur en même temps que le numérateur progresse.',
  x='Une dette de 80 pour un PIB de 90 donne 88,9 %, là où 60 pour 100 donnait 60 % : l’effet dénominateur est décisif en récession.',
  t='form', b=B('88,9'))

c('Qu’appelle-t-on un sudden stop ?',
  'L’arrêt brutal ou le retournement des entrées de capitaux étrangers dans une économie.',
  x='Il transforme un déséquilibre courant jusque-là financé sans difficulté en crise de financement, au moment où les besoins sont les plus élevés.',
  t='def', b=B('Sudden stop'))

c('Comment se calcule un spread souverain ?',
  'En retranchant du taux souverain national le taux de référence de même maturité, l’obligation allemande à dix ans dans la zone euro.',
  x='Un taux grec de 12 % face à un taux allemand de 2 % donne un écart de 10 points de pourcentage, soit 1 000 points de base.',
  t='form', b=B('Spread souverain'))

c('Quelle est la formule approchée de l’effet boule de neige de la dette ?',
  'La variation du ratio ≈ (i − g) × d − solde primaire, avec i le taux nominal moyen et g la croissance nominale.',
  x='Lorsque le taux d’intérêt dépasse la croissance nominale, la charge d’intérêt pousse d’elle-même le ratio de dette à la hausse.',
  t='form', b=B('boule de neige'))

c('En quoi consiste le cercle vicieux banques-États ?',
  'Les difficultés bancaires fragilisent les finances publiques, qui garantissent les banques, et les difficultés de l’État fragilisent en retour des bilans qui détiennent sa dette.',
  x='La crise devient systémique lorsque États, banques et marchés s’affaiblissent mutuellement, ce que l’absence d’union bancaire rendait inévitable.',
  t='mec', b=B('cercle vicieux banques'))

c('De combien le PIB grec a-t-il reculé entre 2008 et 2013 ?',
  'D’environ 25 %, la production restant ensuite environ 20 % inférieure à son niveau de 2007.',
  x='Le chômage atteint 27,6 % de la population active en 2014 et le taux de pauvreté 32,3 % en 2012 : la résorption d’une crise financière ne ramène pas l’économie à sa trajectoire.',
  t='fait', b=B('25 %'))

c('Quelle formule Michel Aglietta emploie-t-il en 2014 sur la réponse européenne ?',
  '« Ce n’est pas que rien n’a été fait, mais toujours trop peu, trop tard. »',
  x='Le reproche porte sur le calendrier : BCE moins réactive que la Fed, hausse des taux en 2011, achats massifs d’actifs seulement à partir de 2015.',
  t='aut', b=B('Aglietta'))

c('Comment calcule-t-on un output gap ?',
  'En rapportant l’écart entre PIB effectif et PIB potentiel au PIB potentiel.',
  x='Un résultat négatif signale une économie produisant sous ses capacités : une politique budgétaire restrictive y devient procyclique.',
  t='form', b=B('Output gap'))

c('Qu’est-ce qu’une politique procyclique ?',
  'Une politique qui amplifie les fluctuations en agissant dans le même sens que le cycle : relance en expansion, rigueur en récession.',
  x='Les politiques budgétaires européennes le deviennent dès 2010-2011, alors que l’output gap restait négatif.',
  t='def', b=B('Politique contracyclique'))

c('En quoi a consisté le quantitative easing de la BCE ?',
  'Une politique d’achats importants de titres par la banque centrale, destinée à assouplir les conditions de financement de l’économie.',
  x='La hausse de la demande de titres élève leur prix et abaisse leur rendement : la Fed y recourt dès fin 2008, la BCE seulement à partir de 2015.',
  t='def', b=B('Quantitative easing'))

c('Que défend Alberto Alesina sous le nom d’austérité expansionniste ?',
  'Qu’une réduction des déficits peut, sous conditions, favoriser la croissance en rassurant les investisseurs et en abaissant les taux d’intérêt.',
  x='La thèse suppose des investisseurs réactifs et des ménages non contraints financièrement : Blanchard et Leigh montreront que ces conditions n’étaient pas réunies.',
  t='aut', b=B('Alesina'))

c('Qu’établit l’équivalence ricardienne de Robert Barro ?',
  'Les agents anticipent la hausse future des impôts nécessaire au remboursement d’une relance par la dette et épargnent le supplément de revenu.',
  x='Le multiplicateur budgétaire est alors faible, mais le résultat suppose des ménages capables d’épargner — ce que le chômage et la pauvreté rendent improbable.',
  t='aut', b=B('Barro'))

c('Qu’ont montré Blanchard et Leigh en 2013 sur les multiplicateurs budgétaires ?',
  'Les prévisions retenaient une valeur proche de 0,5, alors que les résultats suggèrent un intervalle de 0,9 à 1,7 sur la période.',
  x='Plus un pays avait annoncé un ajustement important, plus sa croissance avait été surestimée : l’austérité a donc été plus récessive que prévu.',
  t='aut', b=B('Blanchard'))

c('Comment s’écrit le multiplicateur keynésien en économie ouverte ?',
  'k = 1 / (1 − c + m), avec c la propension marginale à consommer et m la propension marginale à importer.',
  x='Plus la propension à importer est faible et plus celle à consommer est forte, plus le multiplicateur est élevé : d’où son augmentation en période de chômage.',
  t='form', b=B('1 − c + m'))

c('Quelle capacité de prêt le FESF puis le MES offraient-ils ?',
  '440 milliards d’euros pour le fonds temporaire créé en 2010, 500 milliards pour le mécanisme permanent de 2012.',
  x='Le MES dispose d’un capital souscrit de 700 milliards d’euros et constitue une forme de filet de sécurité financière régional.',
  t='fait', b=B('FESF'))

c('Qu’appelle-t-on conditionnalité d’une assistance financière ?',
  'Le fait de subordonner son octroi au respect de conditions économiques, budgétaires ou institutionnelles.',
  x='Pendant la crise des dettes souveraines, elle a imposé des politiques procycliques à des économies déjà en profonde récession.',
  t='def', b=B('Conditionnalité'))

c('Quelle part de la dette grecque le FESF détenait-il en juillet 2015 ?',
  '141,8 milliards d’euros sur 321,7 milliards, soit environ 44 %.',
  x='La crise a transformé la structure des créanciers : les difficultés grecques sont devenues un problème collectif pour les autres États européens.',
  t='fait', b=B('141,8'))

# =============================================== tournant de 2020
c('Que surveille la procédure concernant les déséquilibres macroéconomiques ?',
  'Les déséquilibres susceptibles de compromettre le fonctionnement d’un État membre ou de l’union monétaire, au-delà des seules finances publiques.',
  x='Mise en place à partir de 2011, elle tire la leçon du cas espagnol : des finances publiques saines peuvent coexister avec de lourds déséquilibres privés.',
  t='def', b=B('PDM'))

c('Quels seuils d’alerte le tableau de bord européen retient-il ?',
  'Un déficit courant sous −4 % du PIB, un excédent au-dessus de +6 %, une position extérieure nette sous −35 %, un endettement privé consolidé au-dessus de 133 %.',
  x='Le dépassement constitue un signal, non une sanction automatique, et le solde courant s’apprécie sur une moyenne de trois ans.',
  t='fait', b=B('133'))

c('Que mesure la position extérieure nette d’un pays ?',
  'La différence entre les actifs financiers détenus par ses résidents sur le reste du monde et ses engagements envers les non-résidents.',
  x='C’est un stock, à distinguer du solde courant qui est un flux : la valorisation des actifs la modifie sans qu’aucun flux nouveau n’intervienne.',
  t='dist', b=B('Position extérieure nette'))

c('En quoi la surveillance européenne des soldes courants est-elle asymétrique ?',
  'Le seuil d’alerte est de 4 % du PIB pour un déficit mais de 6 % pour un excédent.',
  x='Plusieurs pays du Nord ont durablement dépassé le second sans mesure correctrice comparable à celles imposées aux pays déficitaires du Sud.',
  t='fait', b=B('asymétrique'))

c('Pourquoi la crise sanitaire est-elle qualifiée de choc exogène ?',
  'Parce qu’elle ne résulte pas de l’accumulation de déséquilibres financiers mais d’un événement extérieur au fonctionnement de l’économie.',
  x='Elle frappe simultanément l’offre, par la fermeture des entreprises, et la demande, par les restrictions de déplacement et de consommation.',
  t='def', b=B('Choc exogène'))

c('Qu’appelle-t-on une crise en V ?',
  'Une crise caractérisée par une contraction brutale de l’activité suivie d’une reprise relativement rapide.',
  x='Au deuxième trimestre 2020, le PIB recule d’environ 14 % dans la zone euro, 18 % en France et 22 % en Espagne, avant un fort rebond dès le trimestre suivant.',
  t='def', b=B('Crise en V'))

c('Pourquoi une hausse de 20 % après une chute de 20 % ne ramène-t-elle pas au point de départ ?',
  'Parce que la hausse s’applique à une base plus faible : partant de 100, on tombe à 80 puis on remonte à 96 seulement.',
  x='Il faut une progression de 25 % pour revenir de 80 à 100 : la remarque vaut pour toute lecture de rebond après une récession profonde.',
  t='form', b=B('seulement 96'))

c('Quel montant le PEPP a-t-il atteint ?',
  '1 850 milliards d’euros, après une dotation initiale de 750 milliards portée à 1 350 en juin puis relevée en décembre 2020.',
  x='Les achats nets cumulés de l’Eurosystème atteignent environ 5 000 milliards d’euros fin mai 2023, dont environ 86 % de titres publics.',
  t='fait', b=B('PEPP'))

c('Pourquoi la flexibilité des achats du PEPP était-elle décisive ?',
  'Elle permet d’orienter les rachats vers les titres des pays dont les écarts de taux se creusent, et donc de limiter la fragmentation financière.',
  x='L’objectif est d’éviter qu’un État fragile ne renonce à soutenir son économie faute de pouvoir emprunter à un coût supportable.',
  t='mec', b=B('Fragmentation financière'))

c('Sur quel marché la BCE intervient-elle lorsqu’elle achète des titres publics ?',
  'Sur le marché secondaire, et non à l’émission : elle ne finance donc pas directement les États.',
  x='La précision est juridique autant qu’économique, et elle évite la confusion fréquente entre soutien monétaire et financement monétaire du déficit.',
  t='dist', b=B('marché secondaire'))

c('Qu’a permis la clause dérogatoire générale activée le 20 mars 2020 ?',
  'Aux États de s’écarter temporairement de leurs obligations d’ajustement budgétaire en raison d’une grave récession.',
  x='Activée pour la première fois, elle est restée en vigueur jusqu’à la fin de 2023 : la discipline budgétaire a cessé d’être la priorité immédiate.',
  t='fait', b=B('clause derogatoire'))

c('Comment se décompose le plan NextGenerationEU ?',
  'En 390 milliards d’euros de subventions et 360 milliards de prêts, soit 750 milliards aux prix de 2018.',
  x='La nouveauté tient au financement : la Commission emprunte au nom de l’Union, avec un remboursement étalé jusqu’en 2058.',
  t='fait', b=B('390'))

c('Quels pays ont été les principaux bénéficiaires des subventions du plan de relance ?',
  'L’Italie avec 82 milliards d’euros et l’Espagne avec 77, devant la France, la Pologne et l’Allemagne.',
  x='La répartition suit les besoins et non les contributions : les fonds vont aux économies dont les marges budgétaires sont les plus étroites.',
  t='fait', b=B('82 milliards'))

c('Quelles parts minimales la facilité pour la reprise impose-t-elle aux plans nationaux ?',
  'Au moins 37 % des dépenses pour la transition climatique et 20 % pour la transition numérique.',
  x='Le plan articule ainsi soutien conjoncturel et transformation structurelle, dépassant la distinction traditionnelle entre les deux types de politiques.',
  t='fait', b=B('37 %'))

c('Pour quel motif des financements européens ont-ils été retardés en Pologne et en Hongrie ?',
  'Des préoccupations relatives à l’État de droit, à l’indépendance de la justice et à la protection des droits fondamentaux.',
  x='Le budget européen devient ainsi un instrument d’incitation au respect des engagements institutionnels communs.',
  t='fait', b=B('État de droit'))

# =============================================== règles budgétaires
c('Que distingue le déficit structurel du déficit conjoncturel ?',
  'Le premier subsiste indépendamment des fluctuations de l’activité, le second résulte de la conjoncture et se résorbe avec la reprise.',
  x='Le solde effectif se décompose en solde structurel, solde conjoncturel et mesures temporaires : seul le premier appelle des décisions durables.',
  t='dist', b=B('Déficit conjoncturel'))

c('Quelle limite de déficit structurel le pacte budgétaire européen fixe-t-il ?',
  '0,5 % du PIB en principe, une limite de 1 % pouvant être admise pour certains pays faiblement endettés.',
  x='Le traité sur la stabilité, la coordination et la gouvernance, signé en 2012, est entré en vigueur en 2013.',
  t='fait', b=B('0,5 % du PIB'))

c('Qu’est-ce que la Schuldenbremse allemande ?',
  'Un frein à l’endettement inscrit dans la Loi fondamentale en 2009, limitant le déficit structurel fédéral à 0,35 % du PIB.',
  x='La règle est plus restrictive que la limite européenne de 0,5 %, tout en prévoyant des exceptions en cas de circonstances exceptionnelles.',
  t='fait', b=B('Schuldenbremse'))

c('Que désigne l’effet de cliquet appliqué à la dette publique française ?',
  'Le fait que le ratio d’endettement franchisse un nouveau palier à chaque crise, sans jamais redescendre durablement.',
  x='Depuis 1974, la France n’a pas connu plus de deux années successives de diminution de son ratio, et le FMI projette 128,4 % du PIB en 2030.',
  t='def', b=B('cliquet'))

c('Comment un ratio dette/PIB peut-il baisser alors que la dette augmente ?',
  'Lorsque le PIB progresse plus vite que l’encours : 1 020 rapportés à 1 050 donnent environ 97,1 %, contre 100 % l’année précédente.',
  x='La croissance économique constitue donc un moyen de désendettement à part entière, à côté de l’excédent primaire.',
  t='form', b=B('97,1'))

c('Qu’appelle-t-on un comportement de passager clandestin entre États ?',
  'Le fait de bénéficier des efforts budgétaires des autres sans y contribuer à proportion.',
  x='L’Allemagne du début des années 2000 en offre l’illustration : des politiques restrictives chez elle, des relances chez ses partenaires dont une partie profite à ses exportations.',
  t='def', b=B('Passager clandestin'))

c('Quelles exigences de désendettement la réforme de 2024 introduit-elle ?',
  'Une diminution annuelle moyenne minimale de 0,5 point de PIB entre 60 et 90 % de dette, et de 1 point au-delà de 90 %.',
  x='Les trajectoires sont individualisées sur quatre ans, extensibles à sept en contrepartie de réformes et d’investissements préservés.',
  t='fait', b=B('Diminution annuelle moyenne minimale'))

c('Que mesure la dépense primaire nette ?',
  'Les dépenses publiques hors charges d’intérêts, corrigées notamment de l’effet des nouvelles mesures discrétionnaires de recettes.',
  x='L’indicateur isole les décisions des gouvernements des effets de la conjoncture et des taux d’intérêt, que ceux-ci ne contrôlent pas.',
  t='def', b=B('Dépense primaire nette'))

c('À combien peuvent s’élever les sanctions prévues par le cadre budgétaire réformé ?',
  'Jusqu’à 0,05 % du PIB par semestre, soit environ 1,5 milliard d’euros pour un PIB de 3 000 milliards.',
  x='L’accès à certains financements européens peut en outre être suspendu : le volet correctif cherche à restaurer la crédibilité des règles.',
  t='fait', b=B('0,05 %'))

c('Quel paradoxe la consolidation budgétaire peut-elle produire ?',
  'En réduisant les investissements pour diminuer la dette aujourd’hui, un État compromet la croissance potentielle dont dépend son désendettement futur.',
  x='Le paradoxe justifie la préservation des investissements publics introduite par la réforme de 2024, et la proposition de l’OFCE de les exclure du calcul du déficit.',
  t='mec', b=B('Paradoxe : en cherchant'))

c('Que critique Joseph Stiglitz dans la conception de l’euro ?',
  'Qu’elle n’ait pas tenu compte des conditions nécessaires à son bon fonctionnement, de sorte que la monnaie commune peut accentuer les divergences.',
  x='Il envisage une réorganisation monétaire européenne, pouvant passer par des clubs regroupant des économies plus homogènes.',
  t='aut', b=B('Stiglitz'))

c('Quelle métaphore Creel et Saraceno emploient-ils en 2019 au sujet de l’euro ?',
  'Celle d’une adolescence difficile : créé en 1999, il a entre onze et treize ans lors de la crise des dettes souveraines.',
  x='Ils décrivent une croissance déséquilibrée — déficits au Sud, excédents au Nord — et des réponses inadaptées, monétaires comme budgétaires.',
  t='aut', b=B('adolescence'))

c('Pourquoi une sortie de l’euro alourdirait-elle la dette du pays sortant ?',
  'Parce que ses engagements restés libellés en euros doubleraient en monnaie nationale si celle-ci perdait la moitié de sa valeur.',
  x='Une dette de 100 milliards d’euros représenterait 200 milliards de drachmes, alors que les recettes fiscales resteraient en monnaie nationale.',
  t='mec', b=B('drachme'))

c('Qu’est-ce qu’une prophétie autoréalisatrice sur les marchés souverains ?',
  'Une anticipation qui provoque les comportements contribuant à réaliser l’événement anticipé.',
  x='L’anticipation d’une sortie de l’euro déclenche des ventes de titres, une hausse des rendements et un sudden stop qui rendent la sortie plus probable.',
  t='def', b=B('Prophétie autoréalisatrice'))

c('Qu’est-ce que l’aléa moral appliqué au soutien européen ?',
  'Le fait qu’un État anticipant une assistance automatique soit moins incité à assurer la soutenabilité de ses finances publiques.',
  x='D’où les critères attachés à l’Instrument de protection de la transmission annoncé en juillet 2022 : respect du cadre budgétaire et soutenabilité de la dette.',
  t='def', b=B('Aléa moral'))

c('Qu’est-ce que le fédéralisme budgétaire ?',
  'Une organisation où une autorité centrale dispose de compétences budgétaires propres et peut organiser des transferts entre territoires.',
  x='Il amortirait automatiquement un choc asymétrique : les recettes fédérales prélevées dans la région touchée reculent pendant que les prestations augmentent.',
  t='def', b=B('Fédéralisme budgétaire'))

c('Quel écart sépare le budget européen du budget fédéral américain ?',
  'Environ 1,6 % du PIB par an avec NextGenerationEU, contre un ordre de grandeur de 25 % aux États-Unis.',
  x='La comparaison porte sur des compétences très différentes, mais elle mesure la faiblesse de la capacité budgétaire supranationale européenne.',
  t='fait', b=B('25 % du PIB'))

# =============================================== décrochage
c('Que signifie le décrochage économique européen ?',
  'Une progression du PIB par habitant moins rapide que celle d’économies comparables, donc une dégradation relative du niveau de vie.',
  x='Le PIB par habitant de la zone euro passe d’environ 85 % du niveau américain au début des années 2000 à 78,4 % en 2023.',
  t='def', b=B('Décrochage économique'))

c('Que permet d’estimer la règle des 70 ?',
  'Le temps nécessaire au doublement d’une grandeur, en divisant 70 par son taux de croissance annuel exprimé en pourcentage.',
  x='À 1,3 % par an, le niveau de vie américain double en environ 54 ans ; à 0,7 %, le niveau de vie français met environ 100 ans.',
  t='form', b=B('regle des 70'))

c('Quelles fragilités le chapitre relève-t-il dans le modèle allemand ?',
  'Une croissance extravertie, une vulnérabilité énergétique, un sous-investissement public et un vieillissement démographique.',
  x='Les caractéristiques qui faisaient sa force deviennent des sources de faiblesse, face au protectionnisme américain et à la montée en gamme chinoise.',
  t='fait', b=B('L’Allemagne voit son modèle'))

c('Pourquoi le second choc chinois menace-t-il davantage l’industrie européenne ?',
  'Il repose sur la montée en gamme et l’innovation technologique, et non plus sur de faibles coûts et des activités intensives en travail.',
  x='Il concurrence directement l’automobile, la chimie, les équipements industriels et les technologies vertes, spécialisations historiques de l’Europe.',
  t='dist', b=B('second choc chinois'))

c('Quel excédent commercial la Chine présente-t-elle vis-à-vis de l’Union fin 2025 ?',
  'Environ 260 milliards d’euros, contre un ordre de grandeur de 40 milliards au début des années 2000.',
  x='Selon certaines estimations, 29 millions d’emplois seraient exposés à cette concurrence, soit environ 27 % des emplois du périmètre étudié.',
  t='fait', b=B('260 milliards'))

c('Quel écart de productivité sépare la zone euro des États-Unis depuis 2002 ?',
  'La productivité du travail progresse d’environ 45 % outre-Atlantique contre 10 % dans la zone euro.',
  x='Les gains américains ont donc été environ 4,5 fois plus importants sur la période, ce qui explique l’essentiel de la divergence des niveaux de vie.',
  t='fait', b=B('45 %'))

c('Quels « faux coupables » du décrochage l’OFCE écarte-t-il ?',
  'La désindustrialisation et la faiblesse du temps de travail européen.',
  x='L’Union conserve une place plus importante pour l’industrie que les États-Unis, et le temps de travail relève de la croissance extensive, non intensive.',
  t='fait', b=B('faux coupables'))

c('Quelle part de l’écart de PIB par habitant le rapport Draghi attribue-t-il à la productivité ?',
  'Environ 70 % de l’écart entre l’Union européenne et les États-Unis.',
  x='Publié en septembre 2024, le rapport présente plus de 170 propositions destinées à enrayer le décrochage européen.',
  t='aut', b=B('70 %'))

c('Quel est le niveau des dépenses européennes de recherche et développement ?',
  'Environ 2,3 % du PIB, contre un objectif de 3 % fixé par la stratégie de Lisbonne et environ 3,6 % aux États-Unis.',
  x='L’écart tient surtout au privé : 1,5 % du PIB dans l’Union contre 2,8 % outre-Atlantique, et 4 % du chiffre d’affaires des grandes entreprises technologiques contre 12 %.',
  t='fait', b=B('2,3'))

c('Qu’est-ce qu’un effet d’aubaine en matière d’aide publique ?',
  'Le fait qu’un agent bénéficie d’un soutien pour une action qu’il aurait entreprise de toute façon.',
  x='Philippe Aghion l’invoque à propos du crédit d’impôt recherche, dont une partie bénéficie à de grandes entreprises déjà décidées à investir.',
  t='def', b=B('Effet d’aubaine'))

c('Qu’a montré l’OFCE sur les marges des entreprises européennes entre 2000 et 2019 ?',
  'Les prix de production n’ont progressé que de 1,22 % par an en Allemagne et 1,26 % en France, contre 2,07 % aux États-Unis.',
  x='La compression des marges a préservé la compétitivité-prix mais réduit les ressources disponibles pour financer la montée en gamme.',
  t='fait', b=B('1,22'))

c('Qu’appelle-t-on la phase de scale-up d’une entreprise ?',
  'Le moment où une jeune entreprise change d’échelle en augmentant fortement son activité, ses effectifs et ses capacités de production.',
  x='Les entreprises européennes de plus de 25 ans sont environ huit fois plus petites que leurs homologues américaines en effectifs moyens.',
  t='def', b=B('Scale-up'))

c('Qu’est-ce qu’une barrière non tarifaire ?',
  'Un obstacle aux échanges qui ne prend pas la forme d’un droit de douane : normes, réglementations, fiscalité, procédures administratives.',
  x='Le FMI estime leur coût intra-européen à l’équivalent de droits de douane de 44 % sur les biens et 110 % sur les services.',
  t='def', b=B('Barrière non tarifaire'))

c('Pourquoi le crédit bancaire convient-il mal au financement de l’innovation ?',
  'Parce qu’une jeune entreprise innovante n’offre ni garanties matérielles ni profits immédiats, et présente un risque d’échec élevé.',
  x='Les banques doivent respecter des règles prudentielles limitant leurs risques : le financement en fonds propres leur est préférable pour ces projets.',
  t='mec', b=B('règles prudentielles'))

c('Qu’est-ce que le capital-risque ?',
  'Le financement en fonds propres d’entreprises jeunes et innovantes à fort potentiel de croissance et à risque élevé d’échec.',
  x='L’investisseur devient propriétaire d’une partie de l’entreprise et supporte directement le risque, en échange d’une plus-value potentielle.',
  t='def', b=B('Capital-risque'))

c('Combien de licornes l’Europe comptait-elle en 2024 ?',
  '145, contre plus de 800 aux États-Unis, soit plus de cinq fois moins.',
  x='Une licorne est une entreprise non cotée dont la valorisation atteint au moins un milliard de dollars : l’écart traduit la faiblesse du capital-risque européen.',
  t='fait', b=B('145'))

c('Qu’est-ce qu’un bien public européen ?',
  'Un bien ou service dont les bénéfices dépassent les frontières nationales et dont la production exige une coordination ou un financement européens.',
  x='Défense, transition écologique et innovation en relèvent : leur financement se heurte au comportement de passager clandestin entre États.',
  t='def', b=B('Bien public européen'))

c('Que distingue une politique industrielle verticale d’une politique horizontale ?',
  'La première cible des branches, des entreprises ou des technologies jugées stratégiques ; la seconde améliore l’environnement général des entreprises.',
  x='L’Union est passée de la seconde à la première sous l’effet des tensions géopolitiques et de ses dépendances stratégiques.',
  t='dist', b=B('Politique industrielle verticale'))

c('Quel écart de moyens sépare le NZIA des dispositifs américains ?',
  '16 à 18 milliards d’euros de soutiens communautaires, contre environ 400 milliards de dollars pour l’Inflation Reduction Act et 280 pour le CHIPS and Science Act.',
  x='Les plans nationaux, dont France 2030 avec 54 milliards d’euros, complètent les soutiens européens grâce à l’assouplissement des aides d’État.',
  t='fait', b=B('NZIA'))

c('Que recouvrent les émissions importées ?',
  'Les émissions de gaz à effet de serre générées à l’étranger lors de la production de biens consommés sur le territoire national.',
  x='Une économie peut réduire ses émissions territoriales tout en consommant des produits dont la fabrication émet beaucoup ailleurs.',
  t='def', b=B('Émissions importées'))

c('À combien le rapport Draghi chiffre-t-il les besoins d’investissement européens ?',
  '750 à 800 milliards d’euros supplémentaires par an, soit plus de 4 % du PIB européen.',
  x='Ces montants incluent les investissements publics et privés, quand le fonds européen pour la compétitivité envisagé représenterait environ 57 milliards par an.',
  t='fait', b=B('750'))

c('Quel niveau d’épargne des ménages l’Union européenne présentait-elle en 2025 ?',
  'Environ 1 600 milliards d’euros, contre environ 963 milliards aux États-Unis.',
  x='Le paradoxe européen tient donc à l’allocation et non au volume : une partie de cette épargne finance les investissements américains.',
  t='fait', b=B('1 600'))

c('Quel poids les fonds de pension représentent-ils de part et d’autre de l’Atlantique ?',
  'Environ 22 % du PIB dans l’Union européenne, contre environ 155 % aux États-Unis.',
  x='Le rapport Draghi retient 32 % contre 142 % sur les données de 2022 : dans les deux cas, l’Europe manque d’investisseurs institutionnels de long terme.',
  t='fait', b=B('fonds de pension'))

c('Quels chantiers Antonin Bergeaud identifie-t-il en 2026 ?',
  'Le capital humain, l’orientation de l’épargne vers des investissements productifs de long terme, et la transformation de l’État bureaucrate en État investisseur.',
  x='Il insiste sur la nécessité de réconcilier les Européens avec le risque, la France illustrant le contraste entre épargne élevée et sous-investissement.',
  t='aut', b=B('Bergeaud'))

c('Quel est l’objet du rapport Letta publié en avril 2024 ?',
  'Approfondir le marché unique, en commençant par l’intégration des marchés de capitaux.',
  x='La Commission relance ce projet en mars 2025 sous le nom d’Union de l’épargne et des investissements, avec les mêmes objectifs.',
  t='aut', b=B('Letta'))

c('Que reproche Paul Krugman aux responsables économiques européens en 2024 ?',
  'D’accorder une importance excessive aux risques d’inflation et d’endettement, au détriment des politiques favorables à la croissance.',
  x='En cherchant à limiter le risque financier à court terme, l’Europe accroît selon lui le risque de stagnation économique à long terme.',
  t='aut', b=B('Krugman, dans un article'))

c('Pourquoi la comparaison du policy mix américain doit-elle être nuancée ?',
  'Parce que les États-Unis bénéficient du statut international du dollar et émettent les actifs sûrs recherchés par les investisseurs.',
  x='Rogoff chiffre ce différentiel de rendement entre 0,5 et 1 % du PIB par an : il leur permet d’accepter des déficits bien plus élevés.',
  t='mec', b=B('statut international du dollar'))

c('Quelle thèse Bensidoun et Péron défendent-elles en 2026 au sujet de l’Europe ?',
  'Qu’elle n’est pas une puissance en déclin mais une puissance inadaptée, dont les règles ont été conçues pour un autre environnement international.',
  x='Elle dispose de trois atouts — puissance régulatrice, marché intérieur, politique industrielle naissante — mais quatre freins les neutralisent.',
  t='aut', b=B('puissance inadaptee'))

c('Quels freins à l’affirmation de la puissance européenne le chapitre retient-il ?',
  'Des financements insuffisants, des contradictions stratégiques, une temporalité de décision inadaptée et les divisions entre États membres.',
  x='Le problème tient donc autant à la capacité d’agir collectivement qu’aux ressources économiques disponibles.',
  t='fait', b=B('Les quatre freins'))
