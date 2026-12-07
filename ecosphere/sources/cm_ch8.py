# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 8."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('8',
          'Révolutions industrielles, entreprise, travail et IA',
          'Le chapitre part de l’industrialisation comme processus long et cumulatif, '
          'cherche les causes de la précocité anglaise, puis suit le capitalisme dans ses '
          'formes successives — organisation du travail, gouvernance de l’entreprise, '
          'révolution numérique — jusqu’aux effets de l’intelligence artificielle sur '
          'l’emploi.',
          'Industrialisation et capitalisme')

# ======================================== 1. les révolutions industrielles
C.zone()
C.branche(
    'Qu’est-ce qu’une révolution industrielle ?',
    partie(
        'Le mot révolution est trompeur : l’industrialisation est un processus long, '
        'progressif, sectoriel et cumulatif. Cette partie en donne la définition, montre '
        'qu’elle est multidimensionnelle, et justifie la distinction de plusieurs '
        'révolutions successives.',
        ['La définition générale vient d’abord, et corrige l’idée de rupture brutale.',
         'Le caractère multidimensionnel montre que l’industrialisation combine plusieurs '
         'révolutions simultanées.',
         'La logique cumulative et circulaire remplace la causalité linéaire.',
         'La distinction des révolutions industrielles successives conclut, avec leurs '
         'technologies et leurs énergies.']),
    'Une definition generale',
    schemas=['s1'],
    sous=(
        C.sous('Un processus progressif et cumulatif',
               notion('L’industrialisation est un processus progressif, sectoriel et '
                      'cumulatif : elle ne touche pas tous les secteurs en même temps, elle '
                      'progresse par étapes, et chaque avancée rend la suivante possible. '
                      'Le terme de révolution désigne l’ampleur du changement, non sa '
                      'soudaineté.',
                      dist=('Révolution et processus',
                            'Une révolution suggère une rupture datée ; un processus '
                            'suppose une durée et des rythmes différents selon les '
                            'secteurs. Le cours insiste sur le second terme : la '
                            'mécanisation est progressive et ne supprime pas immédiatement '
                            'le travail humain.'),
                      ex='La coexistence durable du domestic system, des ateliers et des '
                         'usines en est la preuve : pendant des décennies, les trois formes '
                         'd’organisation existent côte à côte, et la machine recompose le '
                         'travail plus qu’elle ne l’élimine d’un seul coup.'),
               'L industrialisation est un processus progressif sectoriel et cumulatif'),
        C.sous('Une industrialisation multidimensionnelle',
               notion('La révolution industrielle est en réalité un ensemble de révolutions '
                      'simultanées : révolution agricole, révolution démographique, '
                      'révolution des transports, révolution énergétique, révolution '
                      'scientifique et technique, révolution de l’organisation productive.',
                      dist=('Causalité linéaire et logique cumulative',
                            'Le cours récuse l’idée d’une cause première : il ne s’agit pas '
                            'de dire que la révolution agricole a provoqué '
                            'l’industrialisation, mais que les transformations se '
                            'renforcent mutuellement dans une logique cumulative et '
                            'circulaire.'),
                      ex='La relation entre agriculture et industrie est réciproque, et non '
                         'univoque : la révolution agricole libère de la main-d’œuvre et '
                         'nourrit les villes, mais l’industrialisation accroît en retour la '
                         'demande de produits agricoles et fournit les équipements qui '
                         'améliorent les rendements.',
                      note='C’est cette réciprocité qui explique que la croissance '
                           'industrielle devienne progressivement auto-entretenue : chaque '
                           'secteur fournit des débouchés et des moyens aux autres.'),
               'La revolution industrielle est en realite un processus multidimensionnel'),
        C.sous('Les quatre révolutions industrielles',
               fait('Il est pertinent de distinguer plusieurs révolutions industrielles, '
                    'chacune associée à une énergie, à des technologies et à une forme '
                    'd’organisation. La première repose sur le charbon, la machine à vapeur '
                    'et le textile ; la deuxième sur l’électricité, le pétrole, la chimie '
                    'et l’acier ; la troisième sur l’électronique, l’informatique et les '
                    'télécommunications ; la quatrième sur le numérique, les données et '
                    'l’intelligence artificielle.',
                    'La distinction est utile parce qu’elle ne porte pas seulement sur des '
                    'inventions mais sur des systèmes : chaque révolution associe une '
                    'source d’énergie, des secteurs moteurs, une organisation du travail et '
                    'un mode de transport dominant. C’est pourquoi un changement '
                    'd’énergie — du charbon au pétrole, puis à l’électricité — est '
                    'inséparable d’un changement industriel. Les débats historiographiques '
                    'portent précisément sur ce découpage : certains historiens contestent '
                    'le terme de révolution, d’autres le nombre et les dates des phases.',
                    pts=['Première RI : charbon, vapeur, textile.',
                         'Deuxième RI : électricité, pétrole, chimie, acier.',
                         'Troisième et quatrième : électronique, puis numérique et IA.']),
               'Il est pertinent de distinguer plusieurs revolutions industrielles',
               schemas=['s1']),
    ))

# ======================================== 2. précocité anglaise
C.zone('Les differentes revolutions qui composent l industrialisation')
C.branche(
    'Pourquoi l’Angleterre d’abord ?',
    partie(
        'La question de la précocité anglaise est le cas d’école de l’analyse '
        'multifactorielle : aucun facteur ne suffit, et le cours en examine six familles, '
        'des conditions agricoles aux institutions.',
        ['Le textile cotonnier fournit le secteur pionnier et le factory system.',
         'La révolution agricole crée les conditions du décollage.',
         'Le charbon et les transports fournissent la base énergétique et logistique.',
         'Allen, North puis Acemoglu et Robinson apportent les explications par les prix '
         'relatifs et par les institutions.']),
    'Le textile cotonnier constitue le secteur pionnier de la premiere '
    'industrialisation',
    schemas=['s2'],
    sous=(
        C.sous('Le textile cotonnier et le factory system',
               fait('Le textile cotonnier est le secteur pionnier de la première '
                    'industrialisation : le coton est le cœur du premier décollage '
                    'britannique. Les innovations textiles provoquent des gains de '
                    'productivité spectaculaires, jusqu’au perfectionnement mécanique de '
                    'Roberts en 1825.',
                    'Le changement décisif n’est pourtant pas seulement technique mais '
                    'organisationnel : le passage au factory system marque la montée de '
                    'l’entreprise industrielle moderne. Le factory system repose sur la '
                    'concentration spatiale de la production — rassembler les ouvriers, les '
                    'machines et l’énergie en un même lieu — ce qui permet la surveillance, '
                    'la division du travail et l’usage d’une force motrice centralisée. '
                    'C’est de là qu’émerge l’entreprise industrielle moderne, avec sa '
                    'hiérarchie et sa discipline horaire. Le domestic system, les ateliers '
                    'et les usines coexistent longtemps avant que le factory system ne '
                    'devienne majoritaire.',
                    pts=['Le coton : secteur pionnier du décollage britannique.',
                         'Roberts (1825) : perfectionnement mécanique.',
                         'Factory system : concentration spatiale et entreprise '
                         'moderne.']),
               'Le coton est central car il beneficie'),
        C.sous('La révolution agricole',
               meca('La révolution agricole anglaise augmente les capacités productives de '
                    'l’économie et crée les premières conditions du décollage industriel. '
                    'L’enchaînement est le suivant, à condition de ne pas le lire comme une '
                    'causalité unique.',
                    [('Les techniques agricoles progressent : rotation, sélection, '
                      'enclosures.',
                      'Parce que la mise en culture privée et les nouvelles pratiques '
                      'élèvent le rendement par hectare.'),
                     ('La production alimentaire augmente plus vite que la population '
                      'agricole.',
                      'Parce que la productivité du travail agricole s’élève : moins de '
                      'bras suffisent pour nourrir davantage de personnes.'),
                     ('De la main-d’œuvre est libérée vers l’industrie.',
                      'Parce qu’elle n’est plus nécessaire aux champs : c’est le mécanisme '
                      'que Lewis formalisera sous le nom de dualisme.'),
                     ('La population urbaine peut être nourrie.',
                      'Parce que le surplus agricole est commercialisable : sans lui, '
                      'aucune ville industrielle n’est possible.'),
                     ('La transition démographique s’amorce.',
                      'Parce que la meilleure alimentation fait baisser la mortalité, ce '
                      'qui élargit la population et donc les marchés.')],
                    'La relation est toutefois réciproque : l’industrialisation accroît en '
                    'retour la demande de produits agricoles et d’équipements, de sorte que '
                    'la croissance devient auto-entretenue. Le cours souligne aussi une '
                    'thèse inverse ou complémentaire, selon laquelle c’est la demande '
                    'industrielle qui a stimulé l’agriculture.',
                    hyp=['Si le surplus agricole n’est pas commercialisable — faute de '
                         'transports ou de marchés — la main-d’œuvre libérée ne peut pas '
                         'être nourrie en ville : la révolution des transports est donc '
                         'une condition jointe.',
                         'Si la propriété reste collective, les gains de productivité ne '
                         'sont pas appropriables et l’investissement agricole ne se fait '
                         'pas : les enclosures sont une condition institutionnelle.'],
                    pts=['Rendement et productivité ne doivent pas être confondus : le '
                         'premier rapporte la production à la surface, le second au '
                         'travail.',
                         'La main-d’œuvre libérée alimente l’industrie.',
                         'La relation agriculture-industrie est réciproque.']),
               'La revolution agricole cree les premieres conditions',
               schemas=['s2']),
        C.sous('Le charbon, les transports et la géographie',
               fait('Le charbon constitue la base énergétique de la première révolution '
                    'industrielle, et les transports en rendent possible la montée en '
                    'puissance. Le canal de Bridgewater en 1761 ouvre l’ère des canaux, et '
                    'l’inauguration de la ligne Liverpool-Manchester en 1830 celle du '
                    'chemin de fer, avec un développement ferroviaire majeur à partir des '
                    'années 1830-1840.',
                    'Les facteurs géographiques et commerciaux jouent dans le même sens : '
                    'l’Angleterre dispose de charbon accessible, d’un réseau fluvial et '
                    'côtier dense, d’une position commerciale maritime et d’un empire '
                    'colonial fournissant débouchés et matières premières. Mais le cours '
                    'énonce aussitôt la réserve décisive : disposer de ressources ne suffit '
                    'pas. D’autres pays avaient du charbon sans s’industrialiser d’abord. '
                    'C’est ce qui oblige à passer des dotations aux incitations et aux '
                    'institutions.',
                    pts=['1761 : canal de Bridgewater ; 1830 : Liverpool-Manchester.',
                         'Charbon accessible, réseau fluvial, position maritime, empire.',
                         'Les ressources sont une condition nécessaire, non '
                         'suffisante.']),
               'Le charbon constitue la base energetique'),
        C.sous('Allen : les prix relatifs rendent la mécanisation rationnelle',
               auteur('Robert Allen, dans son Introduction à l’histoire économique mondiale '
                      '(2014), propose une explication par la structure des prix relatifs : '
                      'en Angleterre, les salaires étaient élevés et l’énergie bon marché, '
                      'ce qui rendait la mécanisation économiquement rationnelle.',
                      'Le raisonnement est microéconomique et décisif. Mécaniser consiste à '
                      'substituer du capital et de l’énergie au travail. Cette substitution '
                      'n’est rentable que si le travail est cher relativement au capital et '
                      'à l’énergie. Or c’était précisément la configuration anglaise : des '
                      'salaires élevés, du charbon abondant et peu coûteux. Ailleurs, avec '
                      'une main-d’œuvre bon marché, la même invention n’aurait pas été '
                      'rentable à adopter : l’innovation existe mais n’est pas diffusée, '
                      'faute d’intérêt économique.',
                      'Allen permet donc de répondre à la question « pourquoi l’Angleterre '
                      'et pas ailleurs ? » sans invoquer ni génie national ni hasard : la '
                      'même technique n’a pas la même rentabilité selon la structure des '
                      'prix. C’est l’argument le plus économique du dossier.',
                      pts=['Introduction à l’histoire économique mondiale (2014).',
                           'Salaires élevés, énergie bon marché.',
                           'La mécanisation devient rationnelle parce qu’elle économise le '
                           'facteur cher.']),
               'Robert Allen la structure des prix relatifs'),
        C.sous('North, Acemoglu et Robinson : les institutions',
               auteur('Douglass North met en avant la stabilité institutionnelle après '
                      '1688 : la limitation du pouvoir royal, la sécurité des droits de '
                      'propriété et la fiabilité des contrats favorisent '
                      'l’investissement. Acemoglu et Robinson, dans Pourquoi les nations '
                      'échouent, en tirent une thèse générale : la qualité des institutions '
                      'oriente la trajectoire économique.',
                      'L’argument de North est que l’investissement industriel engage des '
                      'capitaux sur de longues périodes : il suppose donc la certitude que '
                      'les profits ne seront pas confisqués et que les contrats seront '
                      'exécutés. La Glorieuse Révolution de 1688, en soumettant le pouvoir '
                      'royal au Parlement, fournit cette garantie. Acemoglu et Robinson '
                      'généralisent avec l’opposition entre institutions inclusives et '
                      'extractives : les premières protègent les droits, ouvrent la '
                      'concurrence et permettent la destruction créatrice ; les secondes '
                      'protègent les rentes d’une élite et bloquent l’innovation. Le cours '
                      'relève aussi la présence d’entrepreneurs ambitieux dans un cadre '
                      'propice : le facteur humain n’est pas absent, mais il agit dans un '
                      'cadre qui le rend fécond.',
                      'La leçon méthodologique est la plus importante : aucun facteur ne '
                      'suffit seul. Le hasard peut jouer un rôle, mais ne constitue pas une '
                      'explication suffisante — c’est la formule du cours, et elle vaut '
                      'comme règle générale pour toute question de ce type.',
                      pts=['North : la stabilité institutionnelle après 1688.',
                           'Acemoglu et Robinson : institutions inclusives et '
                           'extractives.',
                           'Le hasard n’est pas une explication suffisante.'],
                      note='Le résultat est que la Grande-Bretagne devient la première '
                           'puissance industrielle mondiale et un centre du capitalisme '
                           'mondial, avant que les followers de la seconde révolution '
                           'industrielle — Allemagne, États-Unis — ne contestent son '
                           'avance.'),
               'Douglass North la stabilite institutionnelle apres 1688'),
    ))

# ======================================== 3. Schumpeter
C.zone('SCHUMPETER L INNOVATION COMME MOTEUR DU CAPITALISME')
C.branche(
    'Schumpeter : l’innovation comme moteur',
    partie(
        'Schumpeter opère trois ruptures avec l’analyse dominante : regarder la dynamique '
        'plutôt que l’équilibre, placer l’entrepreneur au centre, et faire de la '
        'destruction créatrice le mécanisme même du capitalisme.',
        ['La première rupture est méthodologique : la dynamique, non l’équilibre.',
         'Les formes de l’innovation donnent le contenu du moteur.',
         'L’entrepreneur innovateur en est la figure centrale, puis l’entreprise prend le '
         'relais.',
         'La destruction créatrice et les cycles concluent, jusqu’aux contradictions '
         'internes du capitalisme.']),
    'SCHUMPETER L INNOVATION COMME MOTEUR DU CAPITALISME',
    schemas=['s3'],
    sous=(
        C.sous('Les formes de l’innovation',
               notion('Pour Schumpeter, l’innovation est le moteur fondamental du '
                      'capitalisme, et elle prend des formes diverses : nouveau produit, '
                      'nouvelle méthode de production, nouveau marché, nouvelle source de '
                      'matières premières, nouvelle organisation de la production.',
                      dist=('Invention et innovation',
                            'L’invention est une découverte technique ; l’innovation est '
                            'son introduction effective dans l’économie. Une invention qui '
                            'reste au laboratoire n’a aucun effet économique : c’est '
                            'l’entrepreneur qui transforme l’une en l’autre.'),
                      ex='La première rupture de Schumpeter est méthodologique : il faut '
                         'regarder la dynamique et non l’équilibre. L’économie n’est pas un '
                         'système qui tend vers un état stable, c’est un processus '
                         'd’évolution permanente, et l’innovation en est le moteur. '
                         'L’automobile en fournit l’application complète : nouveau produit, '
                         'nouvelle méthode avec la chaîne, nouveaux marchés, nouvelle '
                         'organisation.'),
               'L innovation est le moteur fondamental du capitalisme'),
        C.sous('L’entrepreneur innovateur',
               auteur('L’entrepreneur innovateur est la figure centrale du capitalisme '
                      'schumpétérien : c’est lui qui introduit l’innovation, prend le '
                      'risque et bouscule les positions établies.',
                      'Sa fonction est précise et ne se confond pas avec celles du '
                      'capitaliste ou du gestionnaire. Il n’est pas défini par la propriété '
                      'du capital — il peut emprunter — ni par la gestion courante, mais '
                      'par l’acte d’introduire du nouveau. Sa récompense est un profit '
                      'temporaire, celui du monopole d’innovation, qui disparaît avec '
                      'l’imitation : c’est précisément ce caractère transitoire qui pousse '
                      'à innover de nouveau. Schumpeter observe ensuite un déplacement '
                      'historique : l’entreprise devient le lieu stratégique de '
                      'l’innovation, avec ses laboratoires de recherche et ses équipes, de '
                      'sorte que la fonction entrepreneuriale se bureaucratise.',
                      'Ce déplacement est le cœur des contradictions du capitalisme selon '
                      'Schumpeter : son succès même routinise l’innovation, affaiblit la '
                      'figure de l’entrepreneur et érode les bases sociales et culturelles '
                      'qui le soutenaient.',
                      pts=['L’entrepreneur se définit par l’acte d’innover, non par la '
                           'propriété.',
                           'Profit d’innovation temporaire, érodé par l’imitation.',
                           'Déplacement : l’entreprise devient le lieu de '
                           'l’innovation.']),
               'L entrepreneur innovateur est la figure centrale'),
        C.sous('La destruction créatrice et les cycles',
               meca('La destruction créatrice est le cœur du capitalisme schumpétérien : '
                    'l’innovation crée en détruisant. Le mécanisme s’enchaîne, puis se '
                    'répète par vagues, ce qui explique les cycles économiques.',
                    [('Un entrepreneur introduit une innovation.',
                      'Parce qu’il en attend un profit de monopole temporaire.'),
                     ('Les entreprises et les activités anciennes perdent leur '
                      'compétitivité.',
                      'Parce que la nouvelle façon de produire ou le nouveau produit les '
                      'rend obsolètes : des emplois et des capitaux sont détruits.'),
                     ('Les imitateurs se précipitent, et l’innovation se diffuse.',
                      'Parce que le profit attire : la grappe d’innovations engendre une '
                      'phase d’expansion.'),
                     ('Le profit d’innovation s’érode à mesure de l’imitation.',
                      'Parce que la concurrence rétablit les conditions normales : '
                      'l’expansion s’épuise.'),
                     ('La phase de dépression prépare la grappe suivante.',
                      'Parce que la destruction libère les ressources et pousse à chercher '
                      'du nouveau.')],
                    'Les innovations se diffusent donc par grappes et structurent les '
                    'cycles économiques. Le cours distingue trois cycles emboîtés : '
                    'Kitchin, le plus court, lié aux stocks ; Juglar, de moyen terme, lié à '
                    'l’investissement ; Kondratiev, de longue durée, lié aux grandes vagues '
                    'technologiques — et c’est ce dernier que Schumpeter rattache aux '
                    'révolutions industrielles.',
                    hyp=['Si les innovations arrivent de façon régulière et dispersée, les '
                         'cycles s’atténuent : c’est l’hypothèse des grappes qui produit la '
                         'cyclicité.',
                         'Si les entreprises installées parviennent à bloquer l’entrée, la '
                         'destruction créatrice est empêchée et la croissance ralentit : '
                         'c’est l’argument que reprendra Aghion.'],
                    pts=['L’innovation crée en détruisant.',
                         'Trois cycles : Kitchin, Juglar, Kondratiev.',
                         'Les grappes d’innovations structurent les phases.'],
                    note='La troisième rupture de Schumpeter porte sur l’avenir du '
                         'capitalisme : il prévoit son affaiblissement non par ses échecs '
                         'mais par ses réussites — routinisation de l’innovation, '
                         'bureaucratisation des grandes entreprises, hostilité croissante '
                         'des élites intellectuelles.'),
               'La destruction creatrice', depuis=900,
               schemas=['s3']),
    ))

# ======================================== 4. organisation du travail
C.zone('ORGANISATION DU TRAVAIL DU TAYLORISME AU TOYOTISME')
C.branche(
    'Du taylorisme au toyotisme',
    partie(
        'Trois modèles d’organisation du travail se succèdent, et chacun répond aux '
        'dysfonctionnements du précédent : le taylorisme rationalise, le fordisme produit '
        'en masse, le toyotisme flexibilise.',
        ['Le taylorisme naît d’une critique de l’organisation traditionnelle.',
         'Le fordisme y ajoute la chaîne, la standardisation et les hauts salaires.',
         'Les dysfonctionnements du modèle tayloro-fordiste appellent une autre '
         'organisation.',
         'Le toyotisme répond par la flexibilité et l’ajustement à la demande.']),
    'ORGANISATION DU TRAVAIL DU TAYLORISME AU TOYOTISME',
    schemas=['s4'],
    sous=(
        C.sous('Le taylorisme',
               meca('Le taylorisme naît d’une critique de l’organisation traditionnelle : '
                    'Taylor observe que les ouvriers détiennent le savoir-faire et '
                    'règlent eux-mêmes leur rythme, ce qu’il nomme la flânerie '
                    'systématique. Sa réponse est une rationalisation scientifique du '
                    'travail, en quatre principes enchaînés.',
                    [('On étudie scientifiquement les gestes pour trouver la meilleure '
                      'façon de faire.',
                      'Parce que le savoir-faire doit passer de l’ouvrier à la direction : '
                      'c’est la condition du contrôle.'),
                     ('On sépare la conception et l’exécution : c’est la division '
                      'verticale.',
                      'Parce que penser le travail et l’exécuter deviennent deux fonctions '
                      'distinctes, confiées à des personnes différentes.'),
                     ('On décompose le travail en tâches élémentaires : c’est la division '
                      'horizontale.',
                      'Parce que la répétition d’un geste simple élève la vitesse '
                      'd’exécution et réduit le temps d’apprentissage.'),
                     ('On rémunère au rendement.',
                      'Parce que le salaire aux pièces aligne l’intérêt de l’ouvrier sur '
                      'la productivité recherchée.')],
                    'La productivité augmente fortement, mais la parcellisation entraîne '
                    'des conséquences que le cours détaille : monotonie, perte de sens, '
                    'absence d’autonomie. Les dysfonctionnements sociaux qui en résultent — '
                    'absentéisme, rotation du personnel, malfaçons, conflits — finissent '
                    'par peser sur la productivité elle-même.',
                    hyp=['Si les ouvriers acceptent la prescription des gestes, le gain de '
                         'productivité est maximal : le modèle suppose une main-d’œuvre '
                         'peu qualifiée et peu organisée.',
                         'Si le travail exige de l’initiative ou de la variété, la '
                         'décomposition en tâches élémentaires devient contre-productive : '
                         'le taylorisme est inadapté aux productions non répétitives.'],
                    pts=['Division verticale : conception séparée de l’exécution.',
                         'Division horizontale : tâches élémentaires répétitives.',
                         'Rémunération au rendement, au nombre de pièces.']),
               'LE TAYLORISME UNE RATIONALISATION SCIENTIFIQUE DU TRAVAIL'),
        C.sous('Le fordisme',
               meca('Ford prolonge Taylor avec la chaîne, et en fait un modèle économique '
                    'complet. Trois éléments s’articulent : la chaîne de montage, la '
                    'standardisation et les hauts salaires — le fameux five dollars a day.',
                    [('La chaîne de montage impose le rythme au lieu de le prescrire.',
                      'Parce que le convoyeur fixe la cadence : le contrôle du temps '
                      'devient technique et non plus hiérarchique.'),
                     ('La standardisation du produit permet la production de masse.',
                      'Parce qu’un modèle unique autorise des séries très longues, donc '
                      'des économies d’échelle.'),
                     ('Ford augmente fortement les salaires.',
                      'Parce que le turnover coûte cher : en payant plus que les autres '
                      'entreprises, il fixe la main-d’œuvre et réduit la rotation.'),
                     ('Les hauts salaires créent des débouchés pour la production de '
                      'masse.',
                      'Parce que les ouvriers deviennent des consommateurs : production de '
                      'masse et consommation de masse se soutiennent.')],
                    'Le fordisme est donc plus qu’une technique d’atelier : c’est un modèle '
                    'de croissance, où le partage des gains de productivité alimente la '
                    'demande qui absorbe la production. C’est ce bouclage que l’école de la '
                    'régulation appellera compromis fordiste.',
                    hyp=['Si les gains de productivité ne sont pas partagés, la demande ne '
                         'suit pas la production : le bouclage se défait, et c’est l’une '
                         'des lectures de la crise des années 1970.',
                         'Si la demande se diversifie, la standardisation devient un '
                         'handicap : c’est précisément ce qui ouvre la voie au '
                         'toyotisme.'],
                    pts=['Chaîne de montage, standardisation, hauts salaires.',
                         'Le turnover coûte cher : d’où le five dollars a day.',
                         'Production de masse et consommation de masse se soutiennent.']),
               'LE FORDISME PRODUCTION DE MASSE ET MODELE ECONOMIQUE'),
        C.sous('Le toyotisme',
               notion('Le modèle tayloro-fordiste entraîne des dysfonctionnements qui '
                      'conduisent à produire autrement. Le toyotisme répond par la '
                      'flexibilité et l’ajustement à la demande : production en juste-à-'
                      'temps, stocks minimaux, qualité totale, polyvalence des opérateurs '
                      'et travail en équipes.',
                      dist=('Produire puis vendre, ou vendre puis produire',
                            'Le fordisme produit en grandes séries et cherche ensuite des '
                            'débouchés : c’est un flux poussé. Le toyotisme déclenche la '
                            'production à partir de la commande : c’est un flux tiré. Le '
                            'renversement explique à la fois la réduction des stocks et la '
                            'fragilité aux ruptures d’approvisionnement.'),
                      ex='Dans une chaîne longue, un défaut détecté tard coûte très cher à '
                         'corriger : d’où la qualité intégrée à chaque poste, et la '
                         'possibilité pour l’opérateur d’arrêter la ligne. La polyvalence '
                         'renverse la division horizontale du taylorisme, sans abolir le '
                         'contrôle du temps.',
                      note='L’enrichissement des tâches et la responsabilisation répondent '
                           'aux dysfonctionnements sociaux du taylorisme, mais le cours '
                           'relève que l’intensification du travail peut s’en trouver '
                           'accrue plutôt que réduite.'),
               'Le toyotisme flexibilite et production adaptee',
               schemas=['s4']),
    ))

# ======================================== 5. formes du capitalisme
C.zone('LE CAPITALISME ENTREPRENEURIAL UNE CONFUSION ENTRE PROPRIETE ET POUVOIR')
C.branche(
    'Entrepreneurial, managérial, actionnarial',
    partie(
        'Qui détient le pouvoir dans l’entreprise ? La réponse change trois fois : le '
        'propriétaire-dirigeant, puis les managers, puis les actionnaires. Chaque '
        'basculement a sa cause et ses limites.',
        ['Le capitalisme entrepreneurial confond propriété et pouvoir dans une même '
         'personne.',
         'La critique du mythe de l’entrepreneur en nuance ensuite la figure.',
         'La montée des managers produit la séparation entre propriété et contrôle.',
         'Le retour des actionnaires installe enfin le capitalisme actionnarial.']),
    'LE CAPITALISME ENTREPRENEURIAL UNE CONFUSION ENTRE PROPRIETE ET POUVOIR',
    schemas=['s5'],
    sous=(
        C.sous('Le capitalisme entrepreneurial',
               notion('Dans le capitalisme entrepreneurial, propriété et pouvoir sont '
                      'confondus : l’entrepreneur est à la fois propriétaire et dirigeant. '
                      'Le pouvoir est concentré entre ses mains, et le capitalisme y est '
                      'souvent familial et personnalisé.',
                      dist=('Propriété et pouvoir',
                            'La confusion est la caractéristique définitionnelle de cette '
                            'forme : celui qui décide est celui qui possède, et qui supporte '
                            'la perte. D’où la responsabilité illimitée, qui engage le '
                            'patrimoine personnel du dirigeant.'),
                      ex='La figure est fortement valorisée : charisme, leadership, esprit '
                         'entrepreneurial. Cette valorisation a une fonction '
                         'idéologique — elle légitime le pouvoir par le risque personnel '
                         'assumé — ce que la critique du mythe vient précisément '
                         'discuter.'),
               'LE CAPITALISME ENTREPRENEURIAL UNE CONFUSION ENTRE PROPRIETE ET POUVOIR'),
        C.sous('Le mythe de l’entrepreneur',
               notion('La figure de l’entrepreneur doit être nuancée : le cours parle d’un '
                      'mythe. L’innovation et la réussite entrepreneuriale sont une réalité '
                      'collective et socialement construite, non l’œuvre d’un individu '
                      'isolé.',
                      dist=('Récit individuel et production collective',
                            'Le récit attribue la réussite à des qualités personnelles ; '
                            'l’analyse montre le rôle des financements, des équipes, de la '
                            'recherche publique, des infrastructures et du cadre '
                            'institutionnel. Les deux lectures ne décrivent pas les mêmes '
                            'causes du même succès.'),
                      ex='Les limites du capitalisme entrepreneurial sont également '
                         'pratiques : la taille de l’entreprise est bornée par la fortune '
                         'et les compétences d’une seule personne ou famille, et la '
                         'succession est un moment de fragilité. Ce sont ces limites qui '
                         'ouvrent la voie aux managers.'),
               'UNE FIGURE A NUANCER LE MYTHE DE L ENTREPRENEUR'),
        C.sous('Le capitalisme managérial : Berle, Means et Chandler',
               meca('La montée des managers tient à la professionnalisation de la '
                    'direction : la taille et la complexité des grandes entreprises '
                    'exigent des compétences techniques et organisationnelles que le '
                    'propriétaire ne possède pas. L’enchaînement produit la séparation '
                    'entre propriété et contrôle.',
                    [('Les entreprises grandissent et deviennent techniquement '
                      'complexes.',
                      'Parce que la production de masse exige des investissements lourds '
                      'et une coordination étendue.'),
                     ('Le capital doit être réuni auprès de nombreux actionnaires.',
                      'Parce qu’une fortune familiale ne suffit plus : la propriété se '
                      'disperse.'),
                     ('Des ingénieurs et des gestionnaires professionnels dirigent.',
                      'Parce que la direction devient un métier, exigeant une formation '
                      'spécifique.'),
                     ('La propriété se sépare du contrôle.',
                      'Parce que les actionnaires dispersés ne peuvent plus diriger : le '
                      'pouvoir réel passe aux managers.'),
                     ('Les managers coordonnent par la hiérarchie plutôt que par le '
                      'marché.',
                      'C’est la main visible analysée par Chandler : à l’intérieur de la '
                      'grande entreprise, l’allocation des ressources est administrée.')],
                    'Le capitalisme managérial a donc une logique propre : les managers '
                    'peuvent privilégier la croissance de l’entreprise, sa part de marché '
                    'et sa pérennité plutôt que le profit immédiat des actionnaires. C’est '
                    'cette divergence d’objectifs qui justifiera le retour des '
                    'actionnaires.',
                    hyp=['Si les actionnaires restent concentrés, la séparation ne se '
                         'produit pas : c’est la dispersion de la propriété qui transfère '
                         'le pouvoir.',
                         'Si les managers sont intéressés au résultat, la divergence '
                         'd’objectifs se réduit : c’est précisément ce que tenteront les '
                         'dispositifs de gouvernance.'],
                    pts=['Séparation entre propriété et contrôle.',
                         'La main visible : coordination administrative dans la grande '
                         'entreprise.',
                         'Les managers peuvent préférer la croissance au profit '
                         'immédiat.']),
               'La separation propriete controle fondement du capitalisme managerial',
               schemas=['s5']),
        C.sous('Le retour des actionnaires',
               fait('Le capitalisme actionnarial naît du retour en force des propriétaires '
                    'du capital, à partir des années 1970-1980. La financiarisation en est '
                    'le vecteur : montée en puissance des investisseurs institutionnels, '
                    'développement des marchés financiers, et exigence de rentabilité des '
                    'fonds propres.',
                    'Le changement est à la fois économique et doctrinal. Économiquement, '
                    'des investisseurs institutionnels — fonds de pension, fonds '
                    'd’investissement — concentrent des participations suffisantes pour '
                    'peser sur la direction, ce que les actionnaires dispersés ne '
                    'pouvaient pas faire. Doctrinalement, la primauté de l’actionnaire est '
                    'affirmée. La transformation de la gouvernance consiste alors à '
                    'réaligner les décisions des managers sur l’intérêt des actionnaires : '
                    'rémunération variable, attribution d’actions, conseils '
                    'd’administration renforcés, exigences de transparence.',
                    pts=['Retour des actionnaires à partir des années 1970-1980.',
                         'Financiarisation : investisseurs institutionnels et marchés.',
                         'Objectif : réaligner les managers sur l’intérêt des '
                         'actionnaires.']),
               'Le retour des actionnaires naissance du capitalisme actionnarial'),
    ))

# ======================================== 6. gouvernance et RSE
C.zone('Gouvernance actionnaires RSE et parties prenantes')
C.branche(
    'Gouvernance, actionnaires et parties prenantes',
    partie(
        'La gouvernance d’entreprise répond à un problème précis : encadrer le pouvoir des '
        'managers. Mais la solution actionnariale produit ses propres limites, d’où '
        'l’émergence des parties prenantes et de la RSE.',
        ['La gouvernance d’entreprise vient d’abord : son objet est le contrôle des '
         'dirigeants.',
         'Friedman fournit le fondement doctrinal de la primauté actionnariale.',
         'Les critiques du capitalisme actionnarial en montrent les effets.',
         'Les parties prenantes et la RSE proposent une conception élargie de '
         'l’entreprise.']),
    'La gouvernance d entreprise encadrer le pouvoir des managers',
    schemas=['s6'],
    sous=(
        C.sous('La gouvernance d’entreprise',
               notion('La gouvernance d’entreprise désigne l’ensemble des mécanismes qui '
                      'encadrent le pouvoir des managers : conseil d’administration, '
                      'assemblée des actionnaires, audit, transparence de l’information, '
                      'structure de rémunération.',
                      dist=('Diriger et contrôler',
                            'La direction prend les décisions, la gouvernance en contrôle '
                            'la conformité à l’intérêt des mandants. Le problème est celui '
                            'de la relation d’agence : le mandant — l’actionnaire — ne '
                            'peut pas observer directement l’effort et les choix du '
                            'mandataire — le manager.'),
                      ex='La rémunération variable et l’attribution d’actions sont les '
                         'instruments les plus directs : elles font du manager un '
                         'actionnaire, afin que son intérêt coïncide avec celui qu’il doit '
                         'servir. Le tableau de Nicholas Bloom sur les inégalités de '
                         'revenus dans les entreprises américaines éclaire la conséquence '
                         'de ces dispositifs sur la hiérarchie salariale.'),
               'La gouvernance d entreprise encadrer le pouvoir des managers'),
        C.sous('Friedman et la logique actionnariale',
               auteur('Milton Friedman défend la conception actionnariale : la '
                      'responsabilité sociale de l’entreprise est d’accroître ses profits. '
                      'Son argument n’est pas moral mais institutionnel.',
                      'Le raisonnement tient en trois temps. Le dirigeant est un mandataire : '
                      'il gère l’argent d’autrui, et n’a donc pas le droit d’en disposer '
                      'pour des objectifs que les propriétaires n’ont pas choisis. '
                      'Consacrer les ressources de l’entreprise à des fins sociales '
                      'reviendrait à lever un impôt privé, sans légitimité démocratique. Et '
                      'la poursuite du profit, dans le respect des règles, produit déjà le '
                      'meilleur résultat collectif, par le mécanisme du marché. La fixation '
                      'des objectifs sociaux relève donc de l’État, qui en a la légitimité, '
                      'et non de l’entreprise.',
                      'La position de Friedman est la formulation la plus rigoureuse de la '
                      'primauté actionnariale, parce qu’elle fonde la maximisation du '
                      'profit sur la séparation des rôles et non sur l’égoïsme : c’est ce '
                      'qui en fait un adversaire sérieux pour la RSE.',
                      pts=['La responsabilité de l’entreprise est d’accroître ses '
                           'profits.',
                           'Le dirigeant est un mandataire, non un décideur politique.',
                           'Les objectifs sociaux relèvent de l’État.']),
               'Cette conception est defendue par Milton Friedman'),
        C.sous('Les parties prenantes et la RSE',
               notion('Les critiques du capitalisme actionnarial conduisent à une '
                      'conception élargie de l’entreprise : celle des parties prenantes. '
                      'L’entreprise n’a pas seulement des actionnaires mais des salariés, '
                      'des clients, des fournisseurs, des collectivités et un '
                      'environnement, dont les intérêts doivent être pris en compte. La '
                      'responsabilité sociale de l’entreprise en est la traduction '
                      'opérationnelle.',
                      dist=('Shareholders et stakeholders',
                            'La conception actionnariale identifie un seul mandant, dont '
                            'l’intérêt est mesurable : le profit. La conception élargie '
                            'reconnaît plusieurs mandants aux intérêts partiellement '
                            'contradictoires, ce qui oblige à arbitrer sans critère '
                            'unique — c’est sa force descriptive et sa difficulté '
                            'pratique.'),
                      ex='Les critiques adressées au capitalisme actionnarial portent sur '
                         'le court-termisme, la pression sur les salaires et l’emploi, le '
                         'sous-investissement de long terme et les rachats d’actions '
                         'préférés à l’investissement productif.',
                      note='La gouvernance devient de ce fait hybride : les entreprises '
                           'combinent exigences de rentabilité et engagements '
                           'extra-financiers, ce qui explique le développement des '
                           'obligations de publication étudiées dans le chapitre sur la '
                           'croissance.'),
               'Les limites du capitalisme actionnarial et l emergence des parties prenantes',
               schemas=['s6']),
    ))

# ======================================== 7. capitalisme numérique
C.zone('Les revolutions technologiques transforment profondement le capitalisme')
C.branche(
    'Le capitalisme numérique',
    partie(
        'La révolution numérique repose sur les données et les plateformes. Elle est '
        'porteuse d’opportunités réelles, et de menaces économiques, sociales, politiques '
        'et écologiques que le cours énumère précisément.',
        ['La révolution numérique est d’abord caractérisée : données et plateformes.',
         'Les opportunités économiques viennent ensuite, et elles sont réelles.',
         'Les menaces économiques, sociales et politiques suivent.',
         'Le mythe de la dématérialisation conclut sur la menace écologique.']),
    'Les revolutions technologiques transforment profondement le capitalisme',
    schemas=['s7'],
    sous=(
        C.sous('Données, plateformes et opportunités',
               notion('La révolution numérique est fondée sur les données et les '
                      'plateformes : les données deviennent une ressource productive, et '
                      'les plateformes des intermédiaires qui mettent en relation des '
                      'offreurs et des demandeurs sans produire eux-mêmes.',
                      dist=('Entreprise et plateforme',
                            'L’entreprise classique produit et vend ; la plateforme '
                            'organise la rencontre et prélève une commission. Son actif '
                            'principal n’est pas un appareil productif mais une base '
                            'd’utilisateurs et de données, ce qui explique à la fois sa '
                            'croissance rapide et la force de ses effets de réseau.'),
                      ex='Les opportunités économiques sont réelles : gains de '
                         'productivité, baisse des coûts de transaction, accès élargi aux '
                         'marchés pour les petits producteurs, nouveaux services et '
                         'personnalisation de l’offre.'),
               'Une revolution numerique fondee sur les donnees et les plateformes'),
        C.sous('Les menaces économiques et sociales',
               notion('Les menaces économiques sont la concentration et la concurrence '
                      'imparfaite : les effets de réseau conduisent à des positions '
                      'dominantes difficilement contestables. Les menaces sociales sont '
                      'l’isolement, la précarité et l’économie de l’attention.',
                      dist=('Concentration par l’efficacité et par le verrouillage',
                            'Une plateforme peut dominer parce qu’elle est la plus utile — '
                            'les effets de réseau profitent aux usagers — ou parce qu’elle '
                            'empêche la contestation de sa position. Le droit de la '
                            'concurrence doit distinguer les deux, ce qui est précisément '
                            'difficile.'),
                      ex='Bruno Patino développe l’idée d’une civilisation du poisson '
                         'rouge : l’économie de l’attention capte le temps de cerveau '
                         'disponible, fragmente la concentration et fait du temps passé la '
                         'véritable monnaie des plateformes.',
                      note='Les menaces politiques complètent le tableau : surveillance et '
                           'manipulation, qui mettent en jeu la formation de l’opinion et '
                           'donc le fonctionnement démocratique.'),
               'Les menaces economiques concentration et concurrence imparfaite'),
        C.sous('Le mythe de la dématérialisation',
               fait('La menace écologique est masquée par un mythe : celui de la '
                    'dématérialisation. Le numérique paraît immatériel, alors qu’il repose '
                    'sur des infrastructures physiques lourdes — centres de données, '
                    'réseaux, terminaux, métaux.',
                    'L’argument rejoint exactement celui de Veltz sur la société '
                    'hyper-industrielle : plus l’économie semble immatérielle, plus elle '
                    'dépend d’infrastructures industrielles. Le coût écologique du '
                    'numérique est donc double : l’énergie consommée par les centres de '
                    'données et les réseaux, et les matériaux nécessaires à la fabrication '
                    'des terminaux, dont le renouvellement rapide multiplie les besoins. '
                    'La conséquence analytique est qu’on ne peut pas compter sur le '
                    'numérique pour découpler la croissance de son impact matériel : il '
                    'déplace l’impact plutôt qu’il ne le supprime.',
                    pts=['Infrastructures physiques : centres de données, réseaux, '
                         'terminaux.',
                         'Double coût : énergie et matériaux.',
                         'Le numérique déplace l’impact matériel plus qu’il ne le '
                         'supprime.']),
               'Les menaces ecologiques le mythe de la dematerialisation',
               schemas=['s7']),
        C.sous('Des capitalismes au pluriel',
               notion('Le capitalisme est historique et pluriel : il n’existe pas un '
                      'capitalisme mais des capitalismes, qui diffèrent par leurs '
                      'institutions, leur rapport salarial, leur système financier et le '
                      'rôle de l’État.',
                      dist=('Variétés du capitalisme et étapes du capitalisme',
                            'La pluralité est à la fois synchronique — plusieurs '
                            'capitalismes coexistent aujourd’hui — et diachronique : le '
                            'cours distingue l’âge du commerce, l’âge de l’usine et l’âge '
                            'de la finance. Les deux lectures sont complémentaires.'),
                      ex='Marx et Schumpeter annoncent tous deux une fin du capitalisme, '
                         'mais pour des raisons opposées : Marx par ses contradictions et '
                         'la lutte des classes, Schumpeter par ses réussites, qui '
                         'routinisent l’innovation et érodent ses bases culturelles.',
                      note='La question posée en conclusion est celle des quatre fondements '
                           'classiques du capitalisme — propriété privée, accumulation, '
                           'salariat, régulation marchande — et de leur éventuelle remise '
                           'en cause par les transformations contemporaines.'),
               'Il n existe pas un capitalisme mais des capitalismes'),
    ))

# ======================================== 8. travail et emploi
C.zone('Travail emploi et precarisation')
C.branche(
    'Travail, emploi et précarisation',
    partie(
        'Les révolutions industrielles transforment le travail autant que la production. '
        'Cette partie distingue travail et emploi, suit la salarisation, examine les '
        'résistances au progrès technique, puis la précarisation et le retour de '
        'l’indépendance.',
        ['La distinction entre travail et emploi vient d’abord : elle est décisive.',
         'La salarisation est la grande transformation des sociétés industrielles.',
         'Le ludisme et les résistances au progrès technique éclairent les craintes '
         'actuelles.',
         'La précarisation depuis les années 1970, puis les plateformes, concluent.']),
    'Travail et emploi deux notions differentes mais liees',
    schemas=['s8'],
    sous=(
        C.sous('Travail et emploi',
               notion('Le travail est une activité productive, rémunérée ou non ; l’emploi '
                      'est la forme institutionnelle et juridique sous laquelle cette '
                      'activité est exercée et rémunérée. Les deux notions sont différentes '
                      'mais liées.',
                      dist=('Travail et emploi',
                            'Tout emploi suppose un travail, mais tout travail n’est pas '
                            'un emploi : le travail domestique et le bénévolat sont des '
                            'travaux sans emploi. Inversement, c’est l’emploi qui ouvre '
                            'des droits — protection sociale, retraite, chômage — ce qui '
                            'explique l’enjeu de sa qualification juridique.'),
                      ex='Les grandes formes d’emploi en France se distinguent par le '
                         'statut et la durée : salariat en contrat à durée indéterminée ou '
                         'déterminée, intérim, apprentissage, travail indépendant, et '
                         'désormais activité par plateforme — dont le statut est '
                         'précisément contesté.'),
               'Travail et emploi deux notions differentes mais liees'),
        C.sous('La salarisation',
               fait('La salarisation est une conséquence majeure des révolutions '
                    'industrielles : avant elles, l’activité s’exerçait surtout dans le '
                    'cadre familial, artisanal ou agricole, souvent sans séparation entre '
                    'lieu de vie et lieu de travail.',
                    'Le factory system change cela : il faut venir travailler dans un lieu '
                    'distinct, à des horaires imposés, sous l’autorité d’un employeur, '
                    'contre un salaire. Le salariat devient alors la forme dominante, et '
                    'avec lui se construisent le droit du travail, la représentation '
                    'collective et la protection sociale. Le cours souligne la contrepartie '
                    'de cette montée : le rapport de force entre employeurs et salariés '
                    'devient une variable économique, dont les institutions — contrat de '
                    'travail, prud’hommes, négociation collective — encadrent l’exercice.',
                    pts=['Avant les révolutions industrielles : activité familiale, '
                         'artisanale, agricole.',
                         'Le factory system impose lieu, horaires et subordination.',
                         'Le salariat porte avec lui droit du travail et protection '
                         'sociale.']),
               'La salarisation une consequence majeure des revolutions industrielles'),
        C.sous('Le ludisme et les résistances au progrès technique',
               fait('Le ludisme désigne la peur des machines et du remplacement du travail '
                    'humain, et les destructions de machines qui l’ont accompagnée au début '
                    'de l’industrialisation. Les machines transforment aussi les conditions '
                    'de travail : rythme imposé, pénibilité, perte de contrôle sur le '
                    'geste.',
                    'Le cours mobilise cette référence pour éclairer les craintes '
                    'contemporaines liées à l’intelligence artificielle. L’histoire montre '
                    'deux choses apparemment contradictoires et toutes deux vraies : à long '
                    'terme, le progrès technique n’a pas détruit l’emploi en volume, '
                    'conformément à l’analyse de Sauvy sur le déversement ; mais à court '
                    'terme et pour les travailleurs concernés, la destruction a été réelle, '
                    'et les reconversions coûteuses. Le ludisme n’était donc pas irrationnel '
                    'du point de vue de ceux qui le pratiquaient.',
                    pts=['Ludisme : destruction de machines et peur du remplacement.',
                         'À long terme, l’emploi n’a pas disparu en volume.',
                         'À court terme, la destruction et les reconversions sont '
                         'réelles.']),
               'Le ludisme la peur des machines'),
        C.sous('Précarisation et retour de l’indépendance',
               meca('La précarisation de l’emploi s’accroît depuis les années 1970. Le '
                    'mouvement se double d’un retour du travail indépendant par les '
                    'plateformes numériques, et l’enchaînement articule les deux.',
                    [('Le contrat à durée indéterminée reste la norme de référence.',
                      'Parce qu’il porte les droits les plus étendus : c’est l’étalon '
                      'auquel les autres formes se comparent.'),
                     ('Les formes particulières d’emploi se développent.',
                      'Parce que les entreprises recherchent la flexibilité face à une '
                      'demande variable : contrats courts, intérim, temps partiel.'),
                     ('Le temps partiel peut être choisi ou imposé.',
                      'Parce que le même statut recouvre deux situations opposées : une '
                      'préférence pour le temps libre, ou un sous-emploi contraint.'),
                     ('Les plateformes offrent une activité sans statut salarial.',
                      'Parce que le travailleur y est juridiquement indépendant tout en '
                      'étant économiquement dépendant d’une seule plateforme.'),
                     ('La protection sociale se trouve fragilisée.',
                      'Parce qu’elle a été construite sur le salariat : hors de lui, les '
                      'droits — chômage, retraite, accidents — sont plus faibles.')],
                    'Le résultat est une dualisation du marché du travail : d’un côté des '
                    'emplois stables et protégés, de l’autre des formes flexibles et moins '
                    'couvertes. Les conséquences portent aussi sur les finances publiques, '
                    'puisque le financement de la protection sociale repose largement sur '
                    'les cotisations assises sur les salaires.',
                    hyp=['Si l’indépendance est réellement choisie, la flexibilité est un '
                         'gain pour les deux parties : c’est le cas des indépendants '
                         'qualifiés disposant de plusieurs clients.',
                         'Si la dépendance économique est exclusive, la relation s’apparente '
                         'à un salariat déguisé : c’est l’enjeu des contentieux de '
                         'requalification devant les prud’hommes.'],
                    pts=['Précarisation depuis les années 1970.',
                         'Temps partiel choisi ou imposé.',
                         'Plateformes : indépendance juridique, dépendance '
                         'économique.']),
               'La precarisation de l emploi depuis les annees 1970',
               schemas=['s8']),
    ))

# ======================================== 9. IA
C.zone('Les entreprises investissent massivement dans l IA')
C.branche(
    'L’intelligence artificielle et l’emploi',
    partie(
        'La dernière partie examine ce que l’IA change réellement. Sa thèse centrale est '
        'qu’elle remplace des tâches plutôt que des métiers, mais qu’elle constitue une '
        'rupture historique en automatisant des fonctions cognitives.',
        ['L’investissement massif des entreprises pose le cadre.',
         'La distinction entre tâches et métiers donne l’analyse décisive.',
         'L’automatisation des fonctions cognitives constitue la rupture historique.',
         'Les risques de déclassement, les métiers peu automatisables, puis la taxation '
         'des robots concluent.']),
    'Les entreprises investissent massivement dans l IA',
    schemas=['s9'],
    sous=(
        C.sous('Tâches ou métiers ?',
               notion('L’IA remplace surtout des tâches plutôt que des métiers : un métier '
                      'est un ensemble de tâches, dont certaines sont automatisables et '
                      'd’autres non. L’effet quantitatif sur l’emploi dépend donc de la '
                      'composition des métiers, non de leur intitulé.',
                      dist=('Effet quantitatif et effet qualitatif',
                            'L’effet quantitatif porte sur le nombre d’emplois : il peut '
                            'être faible si les tâches automatisées sont réaffectées. '
                            'L’effet qualitatif porte sur le contenu du travail : il est '
                            'massif, puisque le métier se recompose autour des tâches '
                            'restantes.'),
                      ex='C’est pourquoi les entreprises investissent massivement dans '
                         'l’IA sans que les suppressions d’emplois soient immédiatement '
                         'proportionnelles : le gain porte d’abord sur la productivité des '
                         'tâches, et la recomposition des métiers prend du temps.'),
               'L IA remplace desormais des fonctions cognitives', depuis=3200),
        C.sous('Une rupture historique : les fonctions cognitives',
               meca('L’IA constitue une rupture par rapport aux vagues d’automatisation '
                    'antérieures, parce qu’elle automatise des fonctions cognitives et non '
                    'seulement des gestes. L’enchaînement en explique la portée.',
                    [('Les vagues précédentes automatisaient des tâches manuelles '
                      'répétitives.',
                      'Parce que la machine excelle à répéter un geste défini : c’est le '
                      'domaine du taylorisme et de la robotisation industrielle.'),
                     ('Le travail qualifié paraissait donc protégé.',
                      'Parce qu’il mobilise analyse, rédaction, diagnostic, décision — des '
                      'fonctions cognitives.'),
                     ('L’IA automatise précisément ces fonctions cognitives.',
                      'Parce qu’elle traite du texte, des images et des données, et produit '
                      'des analyses et des documents.'),
                     ('Les travailleurs peu qualifiés peuvent devenir plus performants.',
                      'Parce que l’outil leur fournit une capacité qu’ils n’avaient pas : '
                      'l’écart de performance avec les qualifiés se réduit.'),
                     ('Le risque devient le déclassement des diplômés.',
                      'Parce qu’il peut devenir rentable de remplacer des diplômés par des '
                      'travailleurs moins qualifiés équipés d’IA.')],
                    'La rupture est donc moins dans l’ampleur que dans la direction : les '
                    'vagues précédentes dévalorisaient le travail manuel et valorisaient la '
                    'qualification ; celle-ci peut faire l’inverse. C’est ce qui rend les '
                    'analogies historiques partiellement trompeuses.',
                    hyp=['Si l’IA complète le travail qualifié au lieu de le substituer, '
                         'elle en élève la productivité et la rémunération : tout dépend du '
                         'caractère complémentaire ou substituable.',
                         'Si la demande de services augmente avec la baisse de leur coût, '
                         'l’emploi qualifié peut croître malgré l’automatisation des '
                         'tâches : c’est le mécanisme du déversement appliqué aux '
                         'services.'],
                    pts=['Rupture : automatisation des fonctions cognitives.',
                         'L’IA peut améliorer la performance des moins qualifiés.',
                         'Risque de déclassement et de substitution des diplômés.']),
               'Le risque remplacer les diplomes par des travailleurs moins qualifies',
               schemas=['s9']),
        C.sous('Métiers peu automatisables et réponses publiques',
               notion('Il existe des métiers peu automatisables : ceux qui exigent une '
                      'présence physique dans des environnements variables, une '
                      'relation humaine incompressible, ou une responsabilité que l’on '
                      'n’accepte pas de déléguer à une machine.',
                      dist=('Automatisable techniquement et socialement',
                            'Une tâche peut être techniquement automatisable mais '
                            'socialement non automatisée, parce que l’on exige un '
                            'responsable humain — en médecine, en justice, en éducation. La '
                            'frontière de l’automatisation n’est donc pas seulement '
                            'technique.'),
                      ex='D’où la question posée par le cours : faut-il taxer les robots ? '
                         'L’idée serait de faire contribuer les machines au financement de '
                         'la protection sociale, puisque celle-ci repose sur les '
                         'cotisations assises sur les salaires que l’automatisation réduit.',
                      note='Le rôle de l’État est dès lors double : accompagner les '
                           'transitions — formation, reconversion, protection des '
                           'travailleurs déplacés — et arbitrer sur le financement, entre '
                           'maintien de l’assiette salariale et taxation du capital '
                           'automatisé. Le cours relie enfin ces transformations à Plihon, '
                           'Les capitalismes contemporains (2025).'),
               'Il existe cependant aussi des metiers peut automatisables'),
    ))

# ============================================================== schémas
C.schema('s1', 'Les révolutions industrielles : énergies, technologies, organisations',
         'compare',
         compare(['Première RI', 'Deuxième RI', 'Troisième RI', 'Quatrième RI'],
                 [('Énergie dominante',
                   ['Charbon et vapeur', 'Électricité et pétrole',
                    'Électricité et nucléaire', 'Électricité et données']),
                  ('Secteurs moteurs',
                   ['Textile, sidérurgie, chemin de fer',
                    'Chimie, acier, automobile',
                    'Électronique, informatique, télécommunications',
                    'Numérique, plateformes, intelligence artificielle']),
                  ('Organisation du travail',
                   ['Factory system et concentration spatiale',
                    'Taylorisme puis fordisme',
                    'Toyotisme et flexibilité',
                    'Travail à distance, plateformes, automatisation cognitive']),
                  ('Forme de capitalisme',
                   ['Entrepreneurial', 'Managérial', 'Actionnarial',
                    'Plateformes et financiarisation']),
                  ('Transport dominant',
                   ['Canal puis chemin de fer', 'Automobile et navire à vapeur',
                    'Conteneur et aérien', 'Logistique du dernier kilomètre']),
                  ]),
         'Lisez une colonne de haut en bas : chaque révolution est un système, non une '
         'invention. C’est pourquoi un changement d’énergie entraîne un changement '
         'd’organisation et de gouvernance — et pourquoi la ligne des formes de '
         'capitalisme recoupe exactement la chronologie du chapitre.',
         'Il est pertinent de distinguer plusieurs revolutions industrielles')

C.schema('s2', 'Pourquoi l’Angleterre d’abord ?', 'arbre',
         arbre('L’industrialisation commence en Angleterre : quels facteurs l’expliquent, '
               'et aucun ne suffit-il seul ?',
               [('La révolution agricole',
                 'Hausse des rendements, main-d’œuvre libérée, villes nourries, transition '
                 'démographique amorcée. Mais la relation avec l’industrie est réciproque, '
                 'non univoque.'),
                ('Le charbon et les transports',
                 'Base énergétique accessible, canaux dès 1761, chemin de fer à partir de '
                 '1830. Mais disposer de ressources ne suffit pas.'),
                ('La géographie et le commerce',
                 'Position maritime, réseau fluvial, empire colonial fournissant débouchés '
                 'et matières premières. Facteur favorable, non déterminant.'),
                ('La structure des prix relatifs (Allen)',
                 'Salaires élevés et énergie bon marché rendent la mécanisation '
                 'rationnelle : la même technique n’est rentable que dans cette '
                 'configuration.'),
                ('Les institutions (North, Acemoglu et Robinson)',
                 'Stabilité après 1688, droits de propriété sécurisés, contrats fiables : '
                 'l’investissement de long terme devient possible.'),
                ('La science et les entrepreneurs',
                 'Développement de la science alimentant l’innovation technique, et '
                 'entrepreneurs ambitieux dans un cadre propice.')]),
         'Les six branches sont complémentaires, et c’est la leçon de méthode du '
         'chapitre : aucun facteur ne suffit, et le hasard n’est pas une explication '
         'suffisante. La quatrième est la plus économique, la cinquième la plus générale.',
         'Les facteurs institutionnels et politiques jouent un role central')

C.schema('s3', 'La destruction créatrice et les cycles', 'chaine',
         chaine([
             ('Un entrepreneur introduit une innovation',
              'Il en attend un profit de monopole temporaire : c’est son mobile.'),
             ('Les activités anciennes deviennent obsolètes',
              'Des emplois et des capitaux sont détruits : l’innovation crée en '
              'détruisant.'),
             ('Les imitateurs affluent et l’innovation se diffuse',
              'Une grappe d’innovations se forme : c’est la phase d’expansion.'),
             ('Le profit d’innovation s’érode',
              'La concurrence rétablit les conditions normales : l’expansion s’épuise.'),
             ('La dépression libère les ressources',
              'Elle prépare la grappe suivante : le cycle Kondratiev est lié aux grandes '
              'vagues technologiques.'),
             ('Le succès du capitalisme routinise l’innovation',
              'Troisième rupture de Schumpeter : l’entreprise bureaucratise la fonction '
              'entrepreneuriale et érode ses propres bases.'),
         ]),
         'Les maillons 1 à 5 décrivent un cycle qui se répète ; le maillon 6 décrit une '
         'tendance irréversible. C’est la différence entre les cycles de Schumpeter et sa '
         'prophétie : le capitalisme ne meurt pas de ses crises, mais de ses réussites.',
         'Les cycles economiques Kitchin Juglar et Kondratiev')

C.schema('s4', 'Taylorisme, fordisme, toyotisme', 'compare',
         compare(['Taylorisme', 'Fordisme', 'Toyotisme'],
                 [('Problème traité',
                   ['La flânerie systématique et le savoir ouvrier',
                    'Le turnover et l’étroitesse des débouchés',
                    'Les dysfonctionnements sociaux et la rigidité']),
                  ('Mécanisme central',
                   ['Division verticale et horizontale du travail',
                    'Chaîne de montage et standardisation',
                    'Juste-à-temps et flux tiré par la demande']),
                  ('Rapport au temps',
                   ['Temps prescrit par la direction',
                    'Temps imposé par le convoyeur',
                    'Temps commandé par la commande']),
                  ('Salaires',
                   ['Rémunération au rendement',
                    'Hauts salaires pour fixer la main-d’œuvre',
                    'Polyvalence et implication valorisées']),
                  ('Stocks',
                   ['Non traités', 'Importants, pour alimenter les séries longues',
                    'Minimaux, par principe']),
                  ('Limite',
                   ['Monotonie, perte de sens, conflits',
                    'Rigidité face à une demande diversifiée',
                    'Fragilité aux ruptures d’approvisionnement, intensification du '
                    'travail']),
                  ]),
         'La première ligne lue de gauche à droite donne la dynamique : chaque modèle naît '
         'des limites du précédent. La ligne du rapport au temps est la plus révélatrice : '
         'le contrôle passe de la hiérarchie à la machine, puis au client.',
         'ORGANISATION DU TRAVAIL DU TAYLORISME AU TOYOTISME')

C.schema('s5', 'Qui détient le pouvoir dans l’entreprise ?', 'compare',
         compare(['Capitalisme entrepreneurial', 'Capitalisme managérial',
                  'Capitalisme actionnarial'],
                 [('Détenteur du pouvoir',
                   ['Le propriétaire-dirigeant', 'Les managers professionnels',
                    'Les actionnaires, par la gouvernance']),
                  ('Propriété et contrôle',
                   ['Confondus', 'Séparés', 'Le contrôle est réaligné sur la propriété']),
                  ('Cause du basculement',
                   ['Forme initiale de la grande industrie',
                    'Taille, complexité technique, dispersion du capital',
                    'Financiarisation et investisseurs institutionnels']),
                  ('Objectif privilégié',
                   ['Pérennité du patrimoine familial',
                    'Croissance, part de marché, pérennité',
                    'Rentabilité des fonds propres']),
                  ('Mode de coordination',
                   ['Autorité personnelle',
                    'La main visible : hiérarchie administrative',
                    'Marchés financiers et indicateurs de performance']),
                  ('Limite',
                   ['Taille bornée, succession fragile, mythe de l’entrepreneur',
                    'Divergence d’objectifs avec les propriétaires',
                    'Court-termisme et sous-investissement de long terme']),
                  ]),
         'La deuxième ligne résume toute la séquence : confusion, séparation, réalignement. '
         'La dernière montre que chaque forme engendre le problème que la suivante '
         'prétend résoudre — et que la gouvernance hybride tente aujourd’hui de dépasser.',
         'Transformation de la gouvernance')

C.schema('s6', 'Actionnaires ou parties prenantes ?', 'compare',
         compare(['Conception actionnariale (Friedman)',
                  'Conception élargie (parties prenantes)'],
                 [('Qui l’entreprise doit-elle servir ?',
                   ['Ses actionnaires, propriétaires du capital',
                    'Ses actionnaires, salariés, clients, fournisseurs, collectivités, '
                    'environnement']),
                  ('Argument central',
                   ['Le dirigeant est un mandataire : il gère l’argent d’autrui',
                    'L’entreprise produit des effets externes dont elle est responsable']),
                  ('Qui fixe les objectifs sociaux ?',
                   ['L’État, qui en a la légitimité démocratique',
                    'L’entreprise elle-même, par la RSE et le dialogue avec les parties '
                    'prenantes']),
                  ('Critère de décision',
                   ['Un critère unique et mesurable : le profit',
                    'Plusieurs critères partiellement contradictoires : il faut '
                    'arbitrer']),
                  ('Risque de la position',
                   ['Court-termisme, pression sur l’emploi, sous-investissement',
                    'Objectifs flous, difficulté de contrôle, soupçon de '
                    'greenwashing']),
                  ]),
         'La troisième ligne est le cœur du désaccord : Friedman ne nie pas les objectifs '
         'sociaux, il contexte la légitimité de l’entreprise à les fixer. La gouvernance '
         'contemporaine est devenue hybride précisément parce qu’aucune des deux colonnes '
         'ne s’est imposée seule.',
         'Les limites du capitalisme actionnarial et l emergence des parties prenantes')

C.schema('s7', 'Le capitalisme numérique : opportunités et menaces', 'compare',
         compare(['Opportunités', 'Menaces'],
                 [('Économiques',
                   ['Gains de productivité, baisse des coûts de transaction, accès élargi '
                    'aux marchés',
                    'Concentration et concurrence imparfaite par effets de réseau']),
                  ('Sociales',
                   ['Nouveaux services, personnalisation, flexibilité d’activité',
                    'Isolement, précarité, économie de l’attention (Bruno Patino)']),
                  ('Politiques',
                   ['Accès à l’information et nouveaux espaces d’expression',
                    'Surveillance et manipulation de l’opinion']),
                  ('Écologiques',
                   ['Optimisation des flux et des consommations',
                    'Mythe de la dématérialisation : centres de données, réseaux, métaux']),
                  ('Nature de l’actif stratégique',
                   ['Des données exploitables et une base d’utilisateurs',
                    'Un actif qui verrouille la position dominante']),
                  ]),
         'Les deux colonnes décrivent les mêmes mécanismes : les effets de réseau qui font '
         'l’utilité de la plateforme font aussi sa position dominante. C’est pourquoi la '
         'régulation du numérique est difficile à cibler, comme le droit de la concurrence '
         'du chapitre 5.',
         'Une revolution porteuse d opportunites economiques')

C.schema('s8', 'La dualisation du marché du travail', 'chaine',
         chaine([
             ('Le contrat à durée indéterminée est la norme de référence',
              'Il porte les droits les plus étendus et sert d’étalon aux autres formes.'),
             ('Les entreprises recherchent de la flexibilité',
              'La demande est variable : contrats courts, intérim, temps partiel.'),
             ('Les formes particulières d’emploi se développent',
              'Le temps partiel peut être choisi ou imposé : le même statut recouvre deux '
              'situations.'),
             ('Les plateformes proposent une activité sans statut salarial',
              'Indépendance juridique, mais dépendance économique à une seule '
              'plateforme.'),
             ('La protection sociale est fragilisée',
              'Elle a été construite sur le salariat : hors de lui, chômage, retraite et '
              'accidents sont moins couverts.'),
             ('Le financement public en est affecté',
              'Les cotisations sont assises sur les salaires : l’assiette se réduit.'),
             ('Le marché du travail se dualise',
              'Emplois stables et protégés d’un côté, formes flexibles et peu couvertes de '
              'l’autre.'),
         ]),
         'Le maillon 4 est le point juridique décisif, et c’est lui qui nourrit les '
         'contentieux de requalification devant les prud’hommes. Le maillon 6 relie cette '
         'partie au financement de la protection sociale, et donc à la question de la '
         'taxation des robots.',
         'La precarisation de l emploi depuis les annees 1970')

C.schema('s9', 'Ce que l’IA change, et ce qu’elle ne change pas', 'compare',
         compare(['Vagues d’automatisation antérieures', 'Intelligence artificielle'],
                 [('Ce qui est automatisé',
                   ['Des gestes manuels répétitifs',
                    'Des fonctions cognitives : analyse, rédaction, diagnostic']),
                  ('Qui est exposé',
                   ['Le travail peu qualifié et répétitif',
                    'Le travail qualifié, jusque-là considéré comme protégé']),
                  ('Effet sur la qualification',
                   ['Valorise la qualification et le diplôme',
                    'Peut réduire l’écart : les moins qualifiés deviennent plus '
                    'performants']),
                  ('Unité remplacée',
                   ['Des postes et des emplois entiers',
                    'Des tâches à l’intérieur des métiers']),
                  ('Effet mesuré',
                   ['Quantitatif : suppressions d’emplois identifiables',
                    'Qualitatif d’abord : recomposition du contenu des métiers']),
                  ('Métiers préservés',
                   ['Les métiers cognitifs et relationnels',
                    'Les métiers exigeant présence physique, relation humaine ou '
                    'responsabilité assumée']),
                  ]),
         'La troisième ligne est la rupture : les vagues précédentes valorisaient le '
         'diplôme, celle-ci peut le dévaloriser. La quatrième explique pourquoi les '
         'suppressions d’emplois ne sont pas immédiatement visibles — ce sont des tâches, '
         'non des métiers, qui disparaissent d’abord.',
         'L IA remplace desormais des fonctions cognitives')
