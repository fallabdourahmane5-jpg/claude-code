# -*- coding: utf-8 -*-
"""Carte interactive — deuxième année, chapitre 4 (clé 24)."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('24',
          'Régionalisation, gouvernance et régulations internationales',
          'Le chapitre part d’un renversement : les interdépendances, longtemps '
          'présentées comme un gage de paix et de prospérité, sont désormais lues comme '
          'des vulnérabilités. Il examine ensuite les trois réponses possibles — le '
          'multilatéralisme, la régionalisation, une gouvernance hybride — et les coûts '
          'estimés de la fragmentation.',
          'Réguler la mondialisation')

# =============================== 1. mondialisation et interdépendances
C.zone()
C.branche(
    'De la mondialisation heureuse aux interdépendances armées',
    partie(
        'Le consensus des années 1990 faisait de l’ouverture une source de prospérité et '
        'de paix. Il s’est renversé : les mêmes interdépendances sont aujourd’hui lues '
        'comme des dépendances, et le commerce est redevenu un instrument de puissance. '
        'Cette partie établit ce renversement avant d’examiner les régulations possibles.',
        ['On part du basculement d’un récit à l’autre, car tout le chapitre répond à la '
         'question qu’il pose : faut-il réguler autrement ?',
         'Les acteurs viennent ensuite : États, firmes et société civile n’ont ni les '
         'mêmes intérêts ni les mêmes moyens.',
         'La thèse du doux commerce est alors confrontée à ses critiques, ce qui prépare '
         'la lecture géoéconomique.',
         'Le retour de la géoéconomie conclut, avec son paradoxe : réduire '
         'l’interdépendance rend le conflit moins coûteux, donc plus probable.']),
    'mondialisation heureuse',
    schemas=['s1'],
    transversal=True,
    sous=(
        C.sous('Du récit heureux au récit dangereux',
               fait('Dans les années 1990, un large consensus présente l’ouverture et le '
                    'multilatéralisme comme un jeu gagnant pour tous : c’est la '
                    '« mondialisation heureuse ». Les crises successives, les ruptures '
                    'd’approvisionnement puis les tensions géopolitiques installent un '
                    'récit inverse, où les interdépendances deviennent des vulnérabilités '
                    'et des dépendances.',
                    'Ce basculement est le point de départ du chapitre. Richard Baldwin '
                    'en donne la formule : le commerce passe du statut d’opportunité à '
                    'celui de vulnérabilité stratégique. Il explique pourquoi la question '
                    'posée n’est plus « faut-il s’ouvrir ? » mais « comment réguler une '
                    'ouverture devenue un enjeu de sécurité ? », et pourquoi la '
                    'fragmentation géoéconomique — blocs, friendshoring, rivalités — '
                    'devient un scénario sérieux.',
                    pts=['Mondialisation heureuse : consensus des années 1990.',
                         'Mondialisation dangereuse : interdépendances devenues '
                         'dépendances.',
                         'Baldwin : du commerce-opportunité au commerce-vulnérabilité.']),
               'mondialisation heureuse', depuis=0),
        C.sous('Les acteurs et leurs intérêts',
               notion('Trois types d’acteurs façonnent la régulation. Les États, par leurs '
                      'politiques commerciales — ouverture ou protection, discriminante ou '
                      'non — et leurs politiques industrielles : montée en gamme au Sud, '
                      'réindustrialisation au Nord. Les firmes multinationales, '
                      'architectes des chaînes de valeur par leurs investissements directs. '
                      'La société civile enfin : citoyens, syndicats et organisations non '
                      'gouvernementales.',
                      dist=('Les intérêts des firmes et ceux des États',
                            'Les firmes multinationales sont structurellement favorables à '
                            'l’ouverture, parce que revenir sur les chaînes de valeur est '
                            'complexe et coûteux. Les États peuvent au contraire y trouver '
                            'un intérêt politique : l’opposition n’est pas idéologique '
                            'mais structurelle.'),
                      ex='Lionel Fontagné souligne les préférences contradictoires d’un '
                         'même individu : il gagne comme consommateur et comme épargnant, '
                         'il perd comme travailleur exposé. La société civile ne parle donc '
                         'pas d’une seule voix.'),
               'architectes des chaines de valeur', depuis=0),
        C.sous('Le doux commerce et ses critiques',
               auteur('Montesquieu formule en 1748, dans De l’esprit des lois, la thèse du '
                      'doux commerce : « partout où il y a du commerce, il y a des mœurs '
                      'douces ». L’échange adoucirait les rapports entre nations en les '
                      'rendant mutuellement dépendantes.',
                      'Le mécanisme est explicite : le commerce crée une interdépendance, '
                      'l’interdépendance élève le coût d’un conflit, et ce coût dissuade. '
                      'La Communauté européenne du charbon et de l’acier, créée en 1951, '
                      'en est l’application délibérée : mettre en commun les ressources de '
                      'la guerre pour la rendre matériellement impossible. Les analyses '
                      'marxistes objectent que tout échange n’est pas pacificateur : des '
                      'échanges asymétriques produisent de la dépendance et de la '
                      'domination, donc des conflits d’un autre type.',
                      'Le commerce ne pacifie que s’il est symétrique : c’est la '
                      'structure de l’échange, et non son volume, qui détermine s’il '
                      'rapproche ou s’il asservit.',
                      pts=['Montesquieu (1748) : le doux commerce.',
                           'CECA (1951) : rendre la guerre matériellement impossible.',
                           'Critique marxiste : l’asymétrie produit la domination.']),
               'Montesquieu', schemas=['s1'], depuis=0),
        C.sous('Le retour de la géoéconomie',
               meca('Edward Luttwak annonce en 1990 qu’après la fin de la guerre froide, '
                    'l’affrontement entre puissances se déplacera du terrain militaire au '
                    'terrain économique. Le mécanisme contemporain lui donne raison, avec '
                    'un paradoxe à la clé.',
                    [('Un État perçoit sa dépendance à un approvisionnement comme une '
                      'vulnérabilité.',
                      'Parce qu’une rupture — sanction, crise, conflit — peut être '
                      'imposée par le fournisseur ou subie du fait de la conjoncture.'),
                     ('Il cherche à réduire cette dépendance par le dérisquage et le '
                      'friendshoring.',
                      'Parce qu’il préfère désormais un partenaire fiable à un partenaire '
                      'efficace : le critère de choix cesse d’être le coût.'),
                     ('Les flux se réorganisent selon les alliances plutôt que selon les '
                      'avantages comparatifs.',
                      'Parce que la sécurité d’approvisionnement devient l’objectif '
                      'premier, ce qui déplace les échanges vers des blocs.'),
                     ('L’interdépendance entre blocs rivaux diminue.',
                      'Parce que chacun concentre ses échanges à l’intérieur de son '
                      'camp.')],
                    'Le paradoxe est alors complet : moins d’interdépendance signifie un '
                    'conflit moins coûteux, donc une dissuasion économique affaiblie. La '
                    'recherche de sécurité par la réduction des dépendances peut rendre '
                    'les tensions plus probables, exactement à l’inverse de la thèse du '
                    'doux commerce.',
                    hyp=['Si la dépendance est réciproque, la dissuasion joue dans les '
                         'deux sens : c’est l’asymétrie qui transforme une '
                         'interdépendance en instrument de pression.',
                         'Si le dérisquage passe par la diversification plutôt que par le '
                         'repli, l’interdépendance globale est préservée : tout dépend de '
                         'la méthode retenue.'],
                    pts=['Luttwak (1990) : l’affrontement devient économique.',
                         'Puissance américaine : technologique, commerciale et monétaire.',
                         'Dérisquage et friendshoring : le fiable plutôt que l’efficace.']),
               'Luttwak', schemas=['s1'], depuis=0),
    ))

# =============================== 2. gouvernance et multilatéralisme
C.zone('Les institutions d apres guerre instaurent un multilateralisme')
C.branche(
    'Gouvernance mondiale et multilatéralisme',
    partie(
        'Réguler la mondialisation suppose de produire des biens publics mondiaux, ce '
        'qu’aucun État n’a intérêt à faire seul. Cette partie expose les formes de '
        'coordination possibles, la difficulté propre aux biens publics mondiaux, '
        'l’architecture issue de 1947, et la transformation idéologique en cours.',
        ['On commence par les formes de coordination, du plus solitaire au plus '
         'collectif : le vocabulaire conditionne l’analyse.',
         'Les biens publics mondiaux expliquent ensuite pourquoi la coopération est '
         'nécessaire et pourquoi elle échoue si souvent.',
         'Le passage du GATT à l’OMC montre l’architecture concrète qui a été bâtie, et '
         'les contestations qu’elle suscite.',
         'Les transformations idéologiques concluent : la crise du multilatéralisme est '
         'aussi un changement de doctrine.']),
    'Les institutions d apres guerre instaurent un multilateralisme',
    schemas=['s2'],
    transversal=True,
    sous=(
        C.sous('Les formes de coordination',
               notion('Cinq degrés de coordination se distinguent. L’unilatéralisme : un '
                      'État décide seul de ses règles. Le bilatéralisme : deux États '
                      'négocient des concessions réciproques. Le plurilatéralisme : un '
                      'groupe limité de pays s’accorde, sans proximité géographique '
                      'nécessaire. Le régionalisme : la coopération s’organise dans un '
                      'accord commercial régional. Le multilatéralisme : des règles sont '
                      'négociées entre au moins trois États, fondées sur la réciprocité et '
                      'l’équité.',
                      dist=('Plurilatéralisme et régionalisme',
                            'Les deux réunissent un nombre limité de pays, mais le '
                            'régionalisme suppose une proximité géographique et un accord '
                            'commercial territorialisé, tandis que le plurilatéralisme peut '
                            'réunir des pays éloignés autour d’un sujet précis.'),
                      ex='L’intérêt de cette échelle est qu’elle permet de qualifier '
                         'précisément une politique : les droits de douane américains de '
                         '2025 relèvent de l’unilatéralisme, l’accord UE-Mercosur du '
                         'bilatéralisme entre blocs, l’OMC du multilatéralisme.'),
               'multilateralisme'),
        C.sous('Les biens publics mondiaux',
               meca('Un bien public mondial possède deux propriétés : la non-rivalité — la '
                    'consommation par un acteur n’empêche pas les autres d’en bénéficier — '
                    'et la non-exclusion — il est difficile d’empêcher un acteur d’en '
                    'profiter. Le climat, la stabilité financière, la stabilité du '
                    'commerce et des règles équitables en relèvent.',
                    [('Chaque État évalue le coût de sa contribution et le bénéfice qu’il '
                      'en retire.',
                      'Parce qu’il raisonne sur son intérêt propre, et non sur le gain '
                      'collectif.'),
                     ('Il constate qu’il bénéficiera du bien même s’il ne contribue pas.',
                      'Parce que la non-exclusion l’empêche d’être privé du résultat : '
                      'c’est la position du passager clandestin.'),
                     ('Chaque État a donc intérêt à laisser les autres supporter le coût.',
                      'Parce que le raisonnement vaut pour tous : s’abstenir est la '
                      'stratégie dominante.'),
                     ('Le bien est produit en quantité insuffisante, voire pas du tout.',
                      'Parce que la somme des comportements individuellement rationnels '
                      'aboutit à un résultat collectivement mauvais.')],
                    'L’équilibre atteint est un équilibre de Nash sous-optimal : aucun '
                    'acteur n’a intérêt à changer seul de stratégie, et pourtant tous '
                    'gagneraient à un accord. D’où la nécessité de règles de bonne '
                    'conduite et d’institutions capables de les faire respecter.',
                    hyp=['Si une puissance accepte de supporter seule le coût, le bien est '
                         'produit : c’est la thèse de la stabilité hégémonique, qui '
                         'suppose une puissance à la fois capable et désireuse.',
                         'Si le bien peut être rendu partiellement excluable — accès '
                         'conditionné, club fermé — l’incitation au passager clandestin '
                         'diminue : c’est la logique des accords plurilatéraux.']),
               'biens publics mondiaux', schemas=['s2'], depuis=0),
        C.sous('Du GATT à l’OMC',
               fait('L’Accord général sur les tarifs douaniers et le commerce est signé en '
                    '1947 par 23 pays, à défaut de l’Organisation internationale du '
                    'commerce que la Charte de La Havane n’a pas réussi à créer. Les '
                    'accords de Marrakech donnent naissance en 1995 à l’OMC, dotée d’un '
                    'cadre institutionnel permanent et d’un organe de règlement des '
                    'différends.',
                    'L’histoire de cette architecture éclaire sa fragilité actuelle. Elle '
                    'est contestée de trois côtés simultanément : par les pays en '
                    'développement, qui jugent les règles favorables au Nord ; par les '
                    'pays avancés, qui dénoncent une concurrence déloyale ; par la société '
                    'civile, qui lui impute des effets sur les inégalités et '
                    'l’environnement. Le rapport de l’OMC de juillet 2026 parle d’un '
                    'tournant décisif pour le multilatéralisme.',
                    pts=['GATT 1947 : 23 pays, faute d’OIC.',
                         'OMC 1995 : accords de Marrakech, organe de règlement des '
                         'différends.',
                         'Contestation sur trois fronts à la fois.']),
               'Charte de La Havane', depuis=0),
        C.sous('La transformation idéologique',
               auteur('Branko Milanovic décrit une grande transformation : le passage du '
                      'néolibéralisme à ce qu’il nomme un « libéralisme de marché '
                      'national » — libéral à l’intérieur des frontières, mercantiliste '
                      'dans les relations extérieures.',
                      'Le raisonnement relie la doctrine à la situation matérielle. '
                      'Arnaud Orain propose en 2025, dans Le Monde confisqué, une '
                      'explication complémentaire : le capitalisme entre dans un âge de la '
                      'finitude, où ressources et débouchés sont perçus comme limités. Dès '
                      'lors, le commerce cesse d’être lu comme un jeu à somme positive et '
                      'redevient un jeu à somme nulle, ce qui légitime la captation. '
                      'Kesslassy et Rodrigues décrivent en 2026 la même séquence : la '
                      'politique reprend la main, le multilatéralisme recule, la captation '
                      'des ressources structure les stratégies.',
                      'Le recul du multilatéralisme n’est pas seulement institutionnel : '
                      'il traduit un changement de représentation, le passage d’un monde '
                      'perçu comme extensible à un monde perçu comme fini.',
                      pts=['Milanovic : libéralisme à l’intérieur, mercantilisme à '
                           'l’extérieur.',
                           'Orain (2025) : le capitalisme de la finitude.',
                           'Jeu à somme nulle : la captation remplace la coopération.']),
               'Milanovic', depuis=0),
    ))

# =============================== 3. régionalisation
C.zone('La regionalisation des echanges une autre voie')
C.branche(
    'La régionalisation des échanges',
    partie(
        'Si le multilatéralisme s’enlise, la régionalisation apparaît comme une voie de '
        'rechange. Cette partie en donne la typologie, le critère d’évaluation, les cas '
        'concrets et les limites — notamment le risque que la multiplication des accords '
        'produise elle-même du désordre.',
        ['La typologie de Balassa vient d’abord : elle gradue les degrés d’intégration, '
         'du plus simple au plus politique.',
         'Les effets de Viner fournissent ensuite le critère d’évaluation : un accord '
         'peut créer ou détourner du trafic.',
         'Les exemples montrent ce que ces notions donnent en pratique, en Asie puis en '
         'Afrique.',
         'L’intégration profonde et le bol de spaghettis concluent sur les limites : '
         'plus les accords se multiplient, plus ils se gênent.']),
    'La regionalisation des echanges une autre voie',
    schemas=['s3', 's4'],
    sous=(
        C.sous('Les cinq degrés de Balassa',
               notion('Bela Balassa propose en 1961 une typologie en cinq degrés. La zone '
                      'de libre-échange supprime les droits internes mais laisse chaque '
                      'membre libre de sa politique extérieure. L’union douanière y ajoute '
                      'un tarif extérieur commun. Le marché commun libère en outre la '
                      'circulation du travail et du capital. L’union économique et '
                      'monétaire coordonne les politiques et peut adopter une monnaie '
                      'commune. L’intégration totale institue une autorité supranationale.',
                      dist=('Zone de libre-échange et union douanière',
                            'La différence tient au tarif extérieur commun. Sans lui, '
                            'chaque membre garde sa politique commerciale, ce qui impose '
                            'des règles d’origine pour éviter qu’un produit n’entre par le '
                            'pays le moins protégé.'),
                      ex='L’ACEUM et le RCEP sont des zones de libre-échange ; l’Union '
                         'européenne est au moins une union douanière, et une union '
                         'économique et monétaire pour les pays de la zone euro.',
                      note='La typologie est graduée mais pas nécessairement séquentielle : '
                           'un ensemble régional peut s’arrêter à un degré sans jamais '
                           'passer au suivant.'),
               'Balassa',
               schemas=['s3']),
        C.sous('Création et détournement de trafic',
               meca('Jacob Viner montre en 1950 qu’un accord régional n’est pas '
                    'nécessairement bénéfique : il faut comparer deux effets opposés, dont '
                    'la somme détermine le bilan.',
                    [('La suppression des droits entre membres fait baisser le prix des '
                      'produits du partenaire.',
                      'Parce que le droit de douane disparaît pour lui seul, pas pour les '
                      'fournisseurs extérieurs.'),
                     ('Une production nationale coûteuse est remplacée par une importation '
                      'moins chère venue du partenaire.',
                      'C’est la création de trafic : les ressources nationales se '
                      'redéploient vers des emplois plus efficaces, et le gain est réel.'),
                     ('Mais un fournisseur mondial plus efficace, resté soumis au droit, '
                      'peut être évincé par le partenaire.',
                      'C’est le détournement de trafic : l’importation change d’origine '
                      'sans gain d’efficacité, et la perte de recettes douanières s’y '
                      'ajoute.'),
                     ('On compare l’ampleur des deux effets.',
                      'Parce que seul leur solde dit si l’accord améliore ou dégrade le '
                      'bien-être, et non le volume des échanges intra-zone.')],
                    'Le bilan d’un accord régional dépend donc de l’effet qui domine. '
                    'C’est le critère décisif à mobiliser en dissertation : un accord qui '
                    'fait croître fortement les échanges internes peut très bien être '
                    'défavorable s’il repose sur du détournement.',
                    hyp=['Si les membres étaient déjà les fournisseurs les plus efficaces, '
                         'la création de trafic domine : l’accord entre économies '
                         'complémentaires est le plus favorable.',
                         'Si le tarif extérieur reste élevé, le détournement est plus '
                         'probable : c’est le niveau de protection vis-à-vis des tiers qui '
                         'commande le résultat.'],
                    pts=['Création de trafic : gain réel d’efficacité.',
                         'Détournement de trafic : changement d’origine sans gain.',
                         'Le volume des échanges intra-zone ne prouve rien.']),
               'Viner',
               schemas=['s4']),
        C.sous('Deux intégrations régionales : ASEAN et ZLECAf',
               fait('L’ASEAN, fondée en 1967 par cinq pays puis élargie à dix, a une '
                    'origine d’abord géopolitique avant de devenir un pivot des chaînes de '
                    'valeur asiatiques : sa part dans les exportations mondiales passe '
                    'd’environ 4 % en 1990 à environ 8 % aujourd’hui. La zone de '
                    'libre-échange continentale africaine vise, elle, à faire passer le '
                    'commerce intra-africain de 13,9 % en 2020 à 26,8 % en 2045.',
                    'La comparaison est instructive. L’ASEAN réussit parce que ses membres '
                    'sont complémentaires et insérés dans des chaînes de valeur '
                    'existantes. La ZLECAf se heurte à l’obstacle inverse : des structures '
                    'productives proches, donc peu complémentaires, et des infrastructures '
                    'insuffisantes. Le succès d’une intégration régionale dépend ainsi '
                    'moins de l’accord lui-même que de la structure productive des '
                    'économies qu’il réunit.',
                    pts=['ASEAN : environ 4 % des exportations mondiales en 1990, 8 % '
                         'aujourd’hui.',
                         'ZLECAf : de 13,9 % en 2020 à une projection de 26,8 % en 2045.',
                         '642 accords commerciaux régionaux notifiés à l’OMC, 388 en '
                         'vigueur au 1er septembre 2026.']),
               'ASEAN'),
        C.sous('Intégration profonde et bol de spaghettis',
               notion('Robert Lawrence distingue en 1996 l’intégration superficielle, qui '
                      'agit aux frontières en supprimant droits et quotas, et '
                      'l’intégration profonde, qui harmonise les règles internes : normes '
                      'techniques, sociales, environnementales, droit de la concurrence.',
                      dist=('Les deux degrés d’intégration',
                            'L’intégration superficielle laisse chaque pays maître de sa '
                            'réglementation ; l’intégration profonde touche à des choix '
                            'internes, ce qui explique qu’elle soit politiquement plus '
                            'contestée alors même qu’elle produit davantage d’effets.'),
                      ex='L’accord UE-Vietnam intègre des engagements sur les conventions '
                         'de l’Organisation internationale du travail ; l’accord '
                         'UE-Mercosur promet des gains industriels européens au prix '
                         'd’une exposition agricole, d’où le débat sur la réciprocité des '
                         'normes.',
                      note='Bhagwati dénonce en 1995 le « bol de spaghettis » : la '
                           'multiplication des accords superpose des règles d’origine '
                           'différentes et renchérit les procédures. L’effet domino '
                           'aggrave le phénomène, puisque plus les blocs se forment, plus '
                           'le coût d’en rester exclu augmente — d’où la formule de '
                           'Baldwin sur un « multilatéralisme sans OMC ».'),
               'Lawrence'),
    ))

# =============================== 4. gouvernance hybride
C.zone('Quelle regulation de l hypermondialisation')
C.branche(
    'Gouvernance hybride et défis contemporains',
    partie(
        'La régulation effective n’est ni purement multilatérale ni purement régionale : '
        'elle est hybride, répartie entre institutions, États, accords régionaux, firmes '
        'et société civile. Cette partie en décrit l’architecture, expose le trilemme qui '
        'en limite les possibilités, chiffre les coûts de la fragmentation et situe '
        'l’Europe.',
        ['L’architecture hybride vient d’abord : elle décrit ce qui existe réellement, '
         'avec ses risques de contradiction.',
         'Le trilemme de Rodrik fournit ensuite la grille théorique : on ne peut pas tout '
         'tenir à la fois.',
         'Les scénarios et leurs coûts estimés permettent de raisonner sur les '
         'conséquences, chiffres à l’appui.',
         'Les défis mondiaux et la position européenne concluent, en posant la question '
         'du leadership.']),
    'gouvernance hybride',
    schemas=['s5', 's6'],
    sous=(
        C.sous('L’architecture de la régulation',
               notion('La gouvernance de la mondialisation est hybride : elle combine '
                      'l’OMC, les États, les accords commerciaux régionaux, les firmes '
                      'multinationales, les forums comme le G7 et le G20, les '
                      'organisations régionales et la société civile. Aucun de ces niveaux '
                      'ne domine les autres.',
                      dist=('Gouvernance et gouvernement',
                            'Un gouvernement dispose d’une autorité et d’un monopole de la '
                            'contrainte ; la gouvernance coordonne des acteurs qui '
                            'conservent leur autonomie. C’est cette absence d’autorité '
                            'supérieure qui rend la régulation mondiale fragile.'),
                      ex='Le G20 illustre cette hybridité : réunion de ministres dès 1999, '
                         'il devient un sommet de chefs d’État en novembre 2008, et '
                         'accueille l’Union africaine en 2023. La coordination fiscale '
                         'autour d’un taux minimum de 15 % pour certaines grandes '
                         'multinationales en est un produit.',
                      note='Le risque principal est la multiplication des normes : '
                           'coordination plus difficile, règles parfois contradictoires. '
                           'S’y ajoute le pouvoir indirect des firmes, par le chantage à '
                           'la localisation et le moins-disant fiscal, social et '
                           'réglementaire — la question de la propriété intellectuelle et '
                           'de l’accès aux médicaments en donne l’illustration la plus '
                           'nette.'),
               'gouvernance hybride'),
        C.sous('Le trilemme de Rodrik',
               auteur('Dani Rodrik soutient qu’on ne peut pas tenir simultanément trois '
                      'objectifs : l’hypermondialisation, la démocratie et la souveraineté '
                      'nationale. Deux au plus sont accessibles.',
                      'Chaque couple définit une configuration identifiable. Souveraineté '
                      'et démocratie conduisent à limiter l’hypermondialisation : c’est le '
                      'compromis de Bretton Woods, où l’ouverture était encadrée pour '
                      'préserver l’autonomie des politiques nationales. '
                      'Hypermondialisation et souveraineté réduisent l’autonomie '
                      'démocratique, puisque les choix nationaux sont contraints par la '
                      'concurrence internationale : c’est la « camisole dorée ». '
                      'Hypermondialisation et démocratie supposent enfin une gouvernance '
                      'supranationale très approfondie, où la décision démocratique '
                      'changerait d’échelle. Rodrik observe que le rejet actuel a une base '
                      'sociale mesurable : aux États-Unis, le PIB par habitant et le revenu '
                      'médian divergent depuis 1984.',
                      'Toute régulation de la mondialisation arbitre entre ouverture, '
                      'démocratie et souveraineté : prétendre les concilier toutes les '
                      'trois revient à ignorer le trilemme, non à le résoudre.',
                      pts=['Trois objectifs, deux accessibles au plus.',
                           'Camisole dorée : l’ouverture contraint le choix démocratique.',
                           'Rodrik plaide pour des « good jobs » par la productivité des '
                           'services, pas seulement par la réindustrialisation.']),
               'Rodrik',
               schemas=['s5']),
        C.sous('Scénarios de fragmentation et coûts estimés',
               fait('Sébastien Jean distingue en 2019 trois scénarios : la continuité sous '
                    'tensions, une guerre froide économique, ou une réforme de l’OMC. La '
                    'fragmentation est déjà observable : les échanges entre alliés '
                    'américains ont progressé d’environ 40 %, ceux avec les alliés russes '
                    'ont reculé d’environ 80 %.',
                    'Les estimations chiffrées permettent de sortir du commentaire. '
                    'Bolhuis, Chen et Kett évaluent en 2023 pour le FMI le coût d’un '
                    'découplage limité à − 0,3 % du PIB mondial, celui d’une partition en '
                    'deux blocs à − 2,3 %, et jusqu’à − 7 % dans les configurations les '
                    'plus dures. L’OMC projette en 2026, à l’horizon 2050, − 5,1 % de PIB '
                    'et − 18,6 % d’exportations dans un monde fragmenté, − 6,9 % et '
                    '− 26,9 % dans un monde d’accords préférentiels, contre + 2,9 % et '
                    '+ 17,9 % en cas de coopération renforcée.',
                    pts=['Découplage limité : − 0,3 % ; deux blocs : − 2,3 % ; jusqu’à '
                         '− 7 %.',
                         'OMC 2026, horizon 2050 : − 5,1 % de PIB en monde fragmenté.',
                         'Coopération renforcée : + 2,9 % de PIB et + 17,9 '
                         '% d’exportations.'],
                    note='La menace porte d’abord sur la grande convergence : les pays en '
                         'développement dépendent des marchés, des investissements directs '
                         'et des transferts de technologie que la fragmentation '
                         'restreint.'),
               'Bolhuis',
               schemas=['s6']),
        C.sous('Les défis mondiaux et la place de l’Europe',
               notion('Deux défis illustrent la difficulté de la régulation. Le climat est '
                      'un bien public mondial exposé au passager clandestin, et appelle un '
                      'acteur moteur. Les minerais critiques posent un problème de '
                      'concentration : l’extraction l’est déjà, le raffinage l’est '
                      'davantage encore, avec un rôle central de la Chine.',
                      dist=('Puissance et légitimité',
                            'Une crise d’hégémonie ne signifie pas l’absence de puissances, '
                            'mais le fait qu’aucune ne cumule la capacité d’agir et la '
                            'légitimité de le faire. Ni les États-Unis ni la Chine ne '
                            'réunissent aujourd’hui les deux.'),
                      ex='L’Union européenne dispose d’atouts réels : un marché de '
                         '450 millions de consommateurs, une puissance normative, des '
                         'positions fortes en chimie, pharmacie, automobile, aéronautique, '
                         'spatial et défense, et un capital humain élevé. Le mécanisme '
                         'd’ajustement carbone aux frontières est son instrument climatique '
                         'le plus abouti.',
                      note='Bensidoun et Péron décrivent en 2026 une Europe prise dans un '
                           'étau, entre l’America First et la concurrence chinoise, et '
                           '« construite pour un autre monde » : elle oppose une logique '
                           'de règles à des logiques de puissance. L’issue envisagée est '
                           'plusieurs leaderships sectoriels plutôt qu’un hégémon '
                           'unique.'),
               '450 millions', depuis=2900),
    ))

# ============================================================== schémas
C.schema('s1', 'Le doux commerce et son retournement', 'chaine',
         chaine([
             ('Le commerce crée une interdépendance entre nations',
              'Chacune dépend des approvisionnements et des débouchés de l’autre.'),
             ('L’interdépendance élève le coût d’un conflit',
              'Rompre les échanges reviendrait à se priver soi-même : c’est la thèse de '
              'Montesquieu.'),
             ('Mais l’interdépendance peut être asymétrique',
              'Celui qui dépend le moins peut menacer de rompre : la dépendance devient '
              'une arme.'),
             ('Les États cherchent alors à réduire leurs dépendances',
              'Dérisquage et friendshoring : le partenaire fiable est préféré au '
              'partenaire efficace.'),
             ('L’interdépendance entre blocs rivaux diminue',
              'Les échanges se concentrent à l’intérieur de chaque camp.'),
             ('Le coût d’un conflit baisse, donc la dissuasion s’affaiblit',
              'C’est le paradoxe : chercher la sécurité par le repli rend les tensions '
              'plus probables.'),
         ]),
         'Lisez les trois premiers maillons pour la thèse classique, les trois derniers '
         'pour son retournement contemporain. Le point de bascule est le troisième : '
         'c’est l’asymétrie, et non l’interdépendance elle-même, qui transforme le '
         'commerce en instrument de puissance.',
         'Montesquieu')

C.schema('s2', 'Pourquoi un bien public mondial n’est pas produit', 'chaine',
         chaine([
             ('Le bien est non rival et non excluable',
              'En bénéficier n’empêche personne d’autre d’en bénéficier, et nul ne peut '
              'en être exclu.'),
             ('Chaque État compare son coût de contribution et son bénéfice propre',
              'Il raisonne sur son intérêt, pas sur le gain collectif.'),
             ('Il constate qu’il bénéficiera du bien sans contribuer',
              'C’est la position du passager clandestin.'),
             ('S’abstenir devient la stratégie dominante pour tous',
              'Le même raisonnement vaut pour chacun, quelle que soit la décision des '
              'autres.'),
             ('Le bien est sous-produit : équilibre de Nash sous-optimal',
              'Personne n’a intérêt à changer seul, et pourtant tous gagneraient à un '
              'accord.'),
             ('D’où la nécessité de règles et d’institutions',
              'Ou d’une puissance acceptant de supporter le coût : c’est la stabilité '
              'hégémonique.'),
         ]),
         'Ce schéma vaut pour le climat comme pour la stabilité financière ou la '
         'stabilité du commerce. Le dernier maillon ouvre les deux seules issues '
         'connues : la règle collective ou l’hégémon — ce qui donne le plan de toute '
         'dissertation sur la gouvernance mondiale.',
         'passager clandestin')

C.schema('s3', 'Les cinq degrés d’intégration régionale', 'chaine',
         chaine([
             ('1. Zone de libre-échange',
              'Droits supprimés entre membres, mais chacun garde sa politique commerciale '
              'extérieure — d’où des règles d’origine.'),
             ('2. Union douanière entre les membres',
              'S’y ajoute un tarif extérieur commun : les membres parlent d’une seule voix '
              'vis-à-vis des tiers.'),
             ('3. Marché commun : libre circulation des facteurs',
              'Le travail et le capital circulent librement, en plus des marchandises.'),
             ('4. Union économique et monétaire',
              'Les politiques économiques sont coordonnées, et une monnaie commune peut '
              'être adoptée.'),
             ('5. Intégration totale et supranationale',
              'Une autorité supranationale décide : l’intégration économique devient '
              'politique.'),
         ]),
         'La gradation est logique mais non obligatoire : un ensemble régional peut '
         's’arrêter à n’importe quel degré. Repérez le passage du premier au deuxième '
         'degré, qui fait disparaître les règles d’origine et change la nature de '
         'l’accord.',
         'Balassa')

C.schema('s4', 'Cet accord régional est-il favorable ?', 'arbre',
         arbre('Un accord régional supprime les droits entre ses membres : quel est son '
               'bilan ?',
               [('Les membres étaient déjà les fournisseurs les plus efficaces',
                 'La création de trafic domine : une production nationale coûteuse est '
                 'remplacée par une importation moins chère, et le gain d’efficacité '
                 'est réel.'),
                ('Un fournisseur extérieur plus efficace reste soumis au droit',
                 'Le détournement de trafic apparaît : l’importation change d’origine '
                 'sans gain d’efficacité, et l’État perd en outre la recette '
                 'douanière.'),
                ('Le tarif extérieur commun reste élevé',
                 'Le détournement est d’autant plus probable : c’est le niveau de '
                 'protection vis-à-vis des tiers qui commande le résultat.'),
                ('Les membres ont des structures productives très proches',
                 'Le potentiel d’échange est faible : c’est la difficulté que rencontre '
                 'la ZLECAf, là où la complémentarité fait le succès de l’ASEAN.')]),
         'Le critère n’est jamais le volume des échanges intra-zone : un accord peut '
         'faire exploser les flux internes tout en dégradant le bien-être. Comparez '
         'systématiquement les deux premières branches avant de conclure.',
         'Viner')

C.schema('s5', 'Le trilemme de Rodrik', 'compare',
         compare(['Ce qu’on garde', 'Ce qu’on abandonne', 'Configuration historique'],
                 [('Souveraineté + démocratie',
                   ['Souveraineté nationale et choix démocratique',
                    'L’hypermondialisation : l’ouverture reste encadrée',
                    'Le compromis de Bretton Woods, 1944-1971']),
                  ('Hypermondialisation + souveraineté',
                   ['Ouverture maximale et États formellement souverains',
                    'L’autonomie démocratique : les choix sont contraints',
                    'La « camisole dorée » des années 1990-2008']),
                  ('Hypermondialisation + démocratie',
                   ['Ouverture maximale et décision démocratique',
                    'La souveraineté nationale : la décision change d’échelle',
                    'Une gouvernance supranationale très approfondie, hypothétique']),
                  ]),
         'Lisez la deuxième colonne : c’est elle qui dit le prix de chaque combinaison. '
         'La troisième montre que les deux premières lignes ont réellement existé, ce qui '
         'interdit de traiter le trilemme comme une abstraction — et que la troisième '
         'reste un projet.',
         'Rodrik')

C.schema('s6', 'Ce que coûterait la fragmentation', 'compare',
         compare(['Effet sur le PIB mondial', 'Effet sur les exportations', 'Source'],
                 [('Découplage limité',
                   ['− 0,3 %', 'Non chiffré', 'Bolhuis, Chen et Kett, FMI, 2023']),
                  ('Partition en deux blocs',
                   ['− 2,3 %', 'Non chiffré', 'Bolhuis, Chen et Kett, FMI, 2023']),
                  ('Configuration la plus dure',
                   ['Jusqu’à − 7 %', 'Non chiffré', 'Bolhuis, Chen et Kett, FMI, 2023']),
                  ('Monde fragmenté à l’horizon 2050',
                   ['− 5,1 %', '− 18,6 %', 'OMC, 2026']),
                  ('Monde d’accords préférentiels',
                   ['− 6,9 %', '− 26,9 %', 'OMC, 2026']),
                  ('Coopération renforcée',
                   ['+ 2,9 %', '+ 17,9 %', 'OMC, 2026']),
                  ]),
         'La dernière ligne est la plus parlante : l’écart entre fragmentation et '
         'coopération renforcée dépasse huit points de PIB mondial. Notez aussi que le '
         'monde d’accords préférentiels coûte plus cher que la fragmentation elle-même, '
         'ce qui nuance l’idée que le régionalisme serait un moindre mal.',
         'Bolhuis')
