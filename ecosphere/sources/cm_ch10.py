# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 10."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('10',
          'Sociologie des organisations et du travail',
          'Le chapitre part d’une question : les organisations sont-elles rationnelles ? '
          'Weber dit oui, Mayo ajoute le facteur humain, Bronner et Morel montrent les '
          'limites de la rationalité, Crozier y découvre du pouvoir. Il se termine sur le '
          'travail : facteur d’intégration, mais fragilisé.',
          'Organisations et travail')

# ======================================== 1. Weber
C.zone()
C.branche(
    'Weber : la bureaucratie comme organisation rationnelle',
    partie(
        'Weber fournit le cadre de tout le chapitre : une sociologie compréhensive, quatre '
        'types d’action, une thèse sur la rationalisation des sociétés modernes, et un '
        'idéal-type — la bureaucratie — dont il voit lui-même les dangers.',
        ['L’opposition avec Durkheim pose la méthode : individualisme contre holisme '
         'méthodologique.',
         'Les quatre déterminants de l’action donnent l’outil d’analyse.',
         'La rationalisation et le désenchantement décrivent la trajectoire des sociétés '
         'modernes.',
         'La bureaucratie en est l’aboutissement organisationnel, et la cage d’acier son '
         'revers.']),
    'Max Weber la bureaucratie comme organisation rationnelle',
    schemas=['s1'],
    sous=(
        C.sous('Durkheim et Weber : deux méthodes',
               auteur('Durkheim et Weber font de la sociologie deux choses différentes. '
                      'Durkheim pratique le holisme méthodologique : la société précède et '
                      'détermine les individus, et les faits sociaux doivent être expliqués '
                      'par d’autres faits sociaux. Weber pratique l’individualisme '
                      'méthodologique : il faut comprendre le sens que les individus '
                      'donnent à leurs actions.',
                      'La différence porte sur l’objet comme sur la démarche. La méthode de '
                      'Durkheim est explicative : elle cherche les causes sociales, '
                      'traite les faits sociaux comme des choses, et privilégie les '
                      'régularités statistiques. La démarche de Weber est compréhensive : '
                      'elle reconstitue les motifs, les significations et les intentions, '
                      'puis agrège ces actions individuelles pour rendre compte des '
                      'phénomènes collectifs. Les deux approches ont leurs limites, et le '
                      'cours les nomme : Durkheim risque de faire disparaître l’acteur '
                      'derrière la structure ; Weber risque de sous-estimer les '
                      'contraintes qui pèsent sur les individus avant qu’ils ne '
                      'choisissent.',
                      'Les deux sont donc complémentaires plutôt que concurrentes, et cette '
                      'complémentarité commande la lecture du chapitre : Weber et Crozier '
                      'partent des acteurs, Durkheim part de la société, et le travail est '
                      'analysé par les deux voies.',
                      pts=['Durkheim : holisme méthodologique, démarche explicative.',
                           'Weber : individualisme méthodologique, démarche '
                           'compréhensive.',
                           'Limites symétriques : l’acteur effacé, ou les contraintes '
                           'sous-estimées.']),
               'Durkheim contre Weber holisme et individualisme methodologique'),
        C.sous('Les quatre déterminants de l’action',
               notion('Weber distingue quatre types d’action, selon ce qui les détermine. '
                      'L’action rationnelle en finalité choisit les moyens les plus '
                      'efficaces pour atteindre un but. L’action rationnelle en valeur obéit '
                      'à une conviction, indépendamment des conséquences. Le comportement '
                      'traditionnel reproduit l’habitude. Le comportement affectuel répond à '
                      'une émotion.',
                      dist=('Rationalité en finalité et rationalité en valeur',
                            'La première calcule : elle compare les moyens au regard du but '
                            'et des coûts. La seconde ne calcule pas : agir conformément à '
                            'la valeur est en soi la fin, et l’échec n’invalide pas '
                            'l’action. Les deux sont rationnelles, mais au sens différent '
                            'du mot.'),
                      ex='L’intérêt de la typologie est analytique, non descriptif : une '
                         'action réelle combine généralement plusieurs déterminants, et le '
                         'modèle sert à démêler ce qui, dans un comportement, relève du '
                         'calcul, de la conviction, de l’habitude ou de l’émotion.',
                      note='C’est un idéal-type, c’est-à-dire une construction '
                           'intellectuelle qui accentue volontairement certains traits pour '
                           'rendre le réel intelligible : l’idéal-type n’existe nulle part '
                           'à l’état pur, et ce n’est pas un défaut mais sa fonction.'),
               'Weber les quatre determinants de l action'),
        C.sous('La rationalisation et le désenchantement',
               meca('La thèse centrale de Weber est que les sociétés modernes connaissent '
                    'une rationalisation : l’action rationnelle en finalité gagne du '
                    'terrain sur les trois autres déterminants, dans tous les domaines de '
                    'la vie sociale.',
                    [('Le calcul s’étend d’abord à l’activité économique.',
                      'Parce que la comptabilité, la monnaie et le marché permettent de '
                      'comparer les moyens et de mesurer les résultats.'),
                     ('Il s’étend ensuite au droit, à l’administration, à la science.',
                      'Parce que la rationalisation ne concerne pas seulement l’économie : '
                      'règles écrites, procédures, méthodes éprouvées se généralisent.'),
                     ('Les explications magiques et religieuses reculent.',
                      'Parce que la science prétend rendre compte du monde sans recours au '
                      'surnaturel : c’est le désenchantement du monde.'),
                     ('Les fins elles-mêmes cessent d’être données par la tradition.',
                      'Parce que la rationalisation porte sur les moyens : elle ne dit pas '
                      'ce qu’il faut vouloir, d’où un vide de sens que Weber constate.')],
                    'Le désenchantement du monde est donc le revers de la rationalisation : '
                    'le monde devient calculable et perd sa signification intrinsèque. '
                    'Weber relie ce mouvement au développement du capitalisme, qui exige '
                    'précisément le calcul, la prévisibilité et la discipline — et qui '
                    'trouve dans la bureaucratie sa forme organisationnelle.',
                    hyp=['Si les fins sont fixées par une conviction forte, la '
                         'rationalisation des moyens sert cette conviction : c’est le '
                         'raisonnement de Weber sur l’éthique protestante.',
                         'Si aucune valeur ne fixe les fins, la rationalité en finalité '
                         'devient une mécanique sans direction : c’est le pessimisme de la '
                         'cage d’acier.'],
                    pts=['L’action rationnelle en finalité s’étend à tous les domaines.',
                         'Désenchantement : le monde devient calculable et perd son '
                         'sens.',
                         'La rationalisation porte sur les moyens, non sur les fins.']),
               'Weber la rationalisation des societes modernes'),
        C.sous('La bureaucratie et ses dangers',
               notion('La bureaucratie, chez Weber, n’a aucun sens péjoratif : c’est un '
                      'idéal-type d’organisation rationnelle. Ses caractéristiques sont '
                      'précises : règles écrites et impersonnelles, hiérarchie des '
                      'fonctions, compétence définie par le poste, recrutement sur '
                      'qualification, rémunération fixe, carrière, séparation du '
                      'patrimoine personnel et des moyens de l’organisation.',
                      dist=('Bureaucratie wébérienne et bureaucratie au sens courant',
                            'Le cours met explicitement en garde sur le sens du mot. Chez '
                            'Weber, la bureaucratie est efficace : elle est rationnelle '
                            'parce qu’elle rend l’action prévisible, impersonnelle et '
                            'contrôlable. Au sens courant, le mot désigne la lenteur et '
                            'l’absurdité des procédures — ce que Crozier analysera.'),
                      ex='Elle est rationnelle pour quatre raisons : elle traite les cas '
                         'selon des règles et non selon les personnes, elle est prévisible, '
                         'elle permet la division du travail administratif, et elle survit '
                         'au départ de ses membres. C’est pourquoi l’entreprise moderne en '
                         'adopte la forme.',
                      note='Weber voit lui-même les dangers : l’enfermement dans les '
                           'procédures, la perte de sens et la domination des règles sur '
                           'les finalités. C’est l’image de la cage d’acier — une '
                           'organisation si rationnelle qu’elle devient une prison pour '
                           'ceux qui y vivent.'),
               'La bureaucratie selon Weber',
               schemas=['s1']),
        C.sous('Les trois types de domination',
               notion('Weber distingue trois types de domination, selon la source de la '
                      'légitimité obéie. La domination traditionnelle repose sur la coutume '
                      'et l’ancienneté. La domination charismatique repose sur les qualités '
                      'exceptionnelles attribuées à une personne. La domination '
                      'légale-rationnelle repose sur des règles établies et impersonnelles.',
                      dist=('Domination charismatique et légale-rationnelle',
                            'Dans la première, on obéit à un homme ; dans la seconde, à une '
                            'fonction. La différence est décisive pour la stabilité : le '
                            'charisme ne se transmet pas, tandis qu’une règle survit à son '
                            'titulaire — c’est l’avantage de la bureaucratie.'),
                      ex='La domination légale-rationnelle est celle de la bureaucratie, et '
                         'elle accompagne la rationalisation : les sociétés modernes '
                         'obéissent de moins en moins à des personnes et de plus en plus à '
                         'des procédures.',
                      note='Weber défend par ailleurs la neutralité axiologique : le '
                           'sociologue doit décrire et comprendre sans porter de jugement de '
                           'valeur, ce qui ne signifie pas qu’il n’a pas de convictions, '
                           'mais qu’il les met hors du travail scientifique.'),
               'Weber les trois types de domination'),
    ))

# ======================================== 2. Mayo
C.zone('Elton Mayo et l experience de la Western Electric Company')
C.branche(
    'Mayo : le facteur humain',
    partie(
        'Mayo part d’une expérience destinée à mesurer l’effet de l’éclairage sur la '
        'productivité, et obtient un résultat paradoxal qui le conduit à découvrir le '
        'facteur humain. Son analyse fonde l’école des relations humaines.',
        ['L’expérience sur l’éclairage donne un résultat paradoxal, qui invalide '
         'l’hypothèse de départ.',
         'L’expérience de la Test Room le confirme sur d’autres variables.',
         'L’explication de Mayo invoque les relations humaines et le sens du travail.',
         'La critique de Taylor et les limites de l’expérience concluent.']),
    'Elton Mayo et l experience de la Western Electric Company',
    schemas=['s2'],
    sous=(
        C.sous('L’expérience sur l’éclairage',
               fait('À la Western Electric Company, l’expérience de départ est simple : on '
                    'fait varier l’éclairage dans l’atelier pour mesurer son effet sur la '
                    'productivité. Le résultat est paradoxal : la productivité augmente '
                    'quand on augmente l’éclairage, mais elle augmente aussi quand on le '
                    'diminue.',
                    'Le paradoxe est décisif parce qu’il invalide l’hypothèse de départ. Si '
                    'la productivité monte dans les deux sens, ce n’est pas l’éclairage qui '
                    'agit : c’est quelque chose que l’expérience elle-même a introduit. '
                    'L’expérience suivante, celle de la Test Room, confirme le résultat en '
                    'faisant varier d’autres conditions matérielles — pauses, horaires, '
                    'rémunération — et en obtenant à nouveau des hausses de productivité '
                    'quelle que soit la direction du changement. Les entretiens menés '
                    'ensuite confirment l’importance du facteur humain.',
                    pts=['La productivité monte quand l’éclairage monte, et quand il '
                         'baisse.',
                         'La Test Room confirme : le résultat ne dépend pas de la variable '
                         'testée.',
                         'Les entretiens établissent l’importance du facteur humain.']),
               'Premiere experience l eclairage'),
        C.sous('L’explication par les relations humaines',
               auteur('Elton Mayo explique le paradoxe par le facteur humain : ce qui a '
                      'changé n’est pas l’éclairage mais la situation sociale des '
                      'ouvrières — elles sont observées, écoutées, constituées en groupe, '
                      'et le travail prend un sens nouveau.',
                      'Deux éléments sont mis en avant. L’importance de l’écoute : être '
                      'consulté et pris en considération modifie l’engagement dans le '
                      'travail, indépendamment des conditions matérielles. Et l’importance '
                      'du sens donné au travail : le groupe constitué autour de '
                      'l’expérience donne aux ouvrières un statut, une reconnaissance et '
                      'une cohésion qui n’existaient pas avant. D’où la thèse générale : '
                      'l’entreprise est un système social, et pas seulement un système '
                      'technique. Les relations informelles, les normes de groupe et les '
                      'sentiments d’appartenance y déterminent la productivité autant que '
                      'l’organisation prescrite.',
                      'La portée est directement critique à l’égard de Taylor. La vision '
                      'taylorienne est mécaniste : l’ouvrier réagit au salaire et aux '
                      'conditions physiques, et la productivité s’obtient par la '
                      'prescription des gestes. Mayo ajoute que l’ouvrier appartient à un '
                      'groupe, et que ce groupe a ses propres normes — lesquelles peuvent '
                      'freiner ou soutenir la production.',
                      pts=['Le facteur humain : être observé, écouté, constitué en '
                           'groupe.',
                           'L’entreprise est un système social, non seulement technique.',
                           'Critique de la conception mécaniste du travail chez Taylor.']),
               'L explication de Mayo l importance des relations humaines',
               schemas=['s2']),
        C.sous('L’effet Hawthorne et les critiques',
               notion('L’effet Hawthorne désigne précisément le problème méthodologique '
                      'découvert : le fait d’être observé modifie le comportement de ceux '
                      'que l’on observe. L’expérience mesure donc en partie son propre '
                      'effet.',
                      dist=('Résultat et artefact',
                            'Un résultat est un effet de la variable testée ; un artefact '
                            'est un effet du dispositif de mesure. L’effet Hawthorne est le '
                            'cas d’école de la confusion des deux, et il vaut pour toute '
                            'enquête de terrain en sciences sociales.'),
                      ex='Quatre critiques sont adressées aux expériences de Mayo : l’effet '
                         'Hawthorne lui-même, qui brouille l’interprétation ; la faiblesse '
                         'des échantillons expérimentaux ; le caractère très particulier de '
                         'la situation étudiée ; et une prise en compte insuffisante de '
                         'l’environnement social extérieur à l’atelier.',
                      note='Ces critiques ne réfutent pas la découverte du facteur humain : '
                           'elles montrent que la démonstration était moins solide que la '
                           'thèse, ce qui est précisément ce qu’une lecture critique doit '
                           'savoir distinguer.'),
               'L effet Hawthorne'),
    ))

# ======================================== 3. Bronner
C.zone('Gerald Bronner marche cognitif medias et rationalite')
C.branche(
    'Bronner : le marché cognitif',
    partie(
        'Bronner déplace la question de la rationalité vers l’information : les croyances '
        's’échangent sur un marché cognitif, où les nouveaux médias révèlent des '
        'tendances mentales anciennes.',
        ['Le marché cognitif pose le cadre : un marché de l’information.',
         'Les invariants mentaux expliquent ce que nous préférons consommer.',
         'Les médias et les algorithmes exploitent ces préférences.',
         'L’insularité cognitive, la loi de Brandolini et la démocratie des crédules '
         'concluent, avant les solutions.']),
    'Gerald Bronner marche cognitif medias et rationalite',
    schemas=['s3'],
    sous=(
        C.sous('Le marché cognitif',
               notion('Le marché cognitif est le marché de l’information et des croyances : '
                      'des offreurs proposent des représentations du monde, et des '
                      'demandeurs les adoptent ou les rejettent. Comme tout marché, il '
                      'connaît une offre, une demande et une concurrence.',
                      dist=('Marché cognitif régulé et dérégulé',
                            'Avant les nouveaux médias, l’offre était filtrée par un petit '
                            'nombre d’intermédiaires — éditeurs, journalistes, '
                            'institutions savantes. La dérégulation du marché cognitif '
                            'supprime ces filtres : chacun peut offrir une croyance, et la '
                            'sélection se fait par la demande.'),
                      ex='La thèse d’Apocalypse cognitive est que les nouveaux médias ne '
                         'créent pas de nouvelles tendances humaines : ils révèlent des '
                         'tendances anciennes, en supprimant les obstacles qui les '
                         'contenaient. Ce que nous consommons révèle donc nos préférences '
                         'réelles.'),
               'Le marche cognitif un marche de l information'),
        C.sous('Les invariants mentaux',
               notion('Bronner appelle invariants mentaux des tendances cognitives stables '
                      'de l’esprit humain. Il en retient quatre : l’attirance pour certains '
                      'contenus — sexe, peur, conflit, nouveauté — le goût pour la '
                      'visibilité sociale, l’avarice cognitive, et la préférence pour les '
                      'plaisirs à court terme.',
                      dist=('Avarice cognitive et bêtise',
                            'L’avarice cognitive n’est pas un manque d’intelligence : c’est '
                            'une économie d’effort. Penser coûte, et nous préférons donc '
                            'les explications simples, les récits bien formés et les '
                            'raccourcis — ce qui rejoint exactement le système 1 de '
                            'Kahneman.'),
                      ex='Ces invariants expliquent la structure de l’offre médiatique : si '
                         'l’attention se porte spontanément vers le conflit et '
                         'l’émotion, un marché concurrentiel de l’attention produira du '
                         'conflit et de l’émotion. Ce n’est pas un complot, c’est une '
                         'réponse à la demande.'),
               'Les invariants mentaux'),
        C.sous('Les médias, les algorithmes et l’insularité',
               meca('Les médias exploitent notre attention, et les algorithmes y ajoutent '
                    'une sélection automatique. L’enchaînement conduit à l’insularité '
                    'cognitive et à la circulation des fausses informations.',
                    [('Le modèle économique des médias repose sur la publicité.',
                      'Parce que la recette dépend de l’attention captée : le temps passé '
                      'est la véritable monnaie.'),
                     ('Les algorithmes sélectionnent les contenus les plus engageants.',
                      'Parce qu’ils optimisent le temps passé : ils donnent donc ce que '
                      'les invariants mentaux font préférer.'),
                     ('Chacun se retrouve exposé à ce qui confirme ses préférences.',
                      'Parce que la sélection est personnalisée : c’est l’insularité '
                      'cognitive, ou la chambre d’écho.'),
                     ('Les fausses informations circulent plus vite que les vraies.',
                      'Parce qu’elles sont conçues pour l’engagement : plus surprenantes, '
                      'plus simples, plus émotionnelles.'),
                     ('La correction coûte beaucoup plus que l’affirmation.',
                      'C’est la loi de Brandolini : réfuter demande un effort '
                      'incomparablement supérieur à celui d’affirmer.')],
                    'Le résultat est ce que Bronner appelle une démocratie des crédules : '
                    'non pas une société de sots, mais une société où la dérégulation du '
                    'marché cognitif permet aux croyances les plus séduisantes de '
                    'l’emporter sur les mieux établies. S’y ajoutent deux mécanismes : les '
                    'premières informations persistent, et l’effet de réitération fait '
                    'qu’une affirmation répétée paraît plus vraie.',
                    hyp=['Si le coût de la vérification baisse, l’asymétrie de Brandolini '
                         'se réduit : c’est l’enjeu de l’éducation aux médias.',
                         'Si les algorithmes optimisaient autre chose que le temps passé, '
                         'la sélection changerait : le mécanisme dépend de l’objectif '
                         'assigné.'],
                    pts=['L’éditorialisation du monde par les algorithmes.',
                         'Insularité cognitive et chambres d’écho.',
                         'Loi de Brandolini : réfuter coûte plus que d’affirmer.'],
                    note='Les solutions de Bronner sont cohérentes avec son diagnostic : '
                         'ne pas confondre savoirs et opinions, accepter la complexité et '
                         'l’incertitude, faire preuve d’esprit critique, croiser les '
                         'informations, et sortir de l’effet tunnel et du biais de '
                         'confirmation.'),
               'Les medias exploitent notre attention',
               schemas=['s3']),
    ))

# ======================================== 4. Morel
C.zone('Christian Morel pourquoi les organisations prennent elles des decisions absurdes')
C.branche(
    'Morel : les décisions absurdes',
    partie(
        'Morel pose une question précise : comment des organisations composées de '
        'personnes compétentes prennent-elles des décisions absurdes ? Sa réponse tient en '
        'trois causes, et il propose des métarègles pour y remédier.',
        ['L’accident de Challenger fournit le cas d’étude le plus net.',
         'Les causes individuelles tiennent au poids de la hiérarchie.',
         'Les causes collectives tiennent au conformisme et à la pensée de groupe.',
         'Les métarègles concluent : cinq solutions pour éviter l’absurde.']),
    'Christian Morel pourquoi les organisations prennent elles des decisions absurdes',
    schemas=['s4'],
    sous=(
        C.sous('L’accident de Challenger',
               fait('L’accident de la navette Challenger sert de cas d’étude : le lancement '
                    'a eu lieu malgré des réserves techniques connues, et la navette a '
                    'explosé. La décision était pourtant contestable, et contestée, avant '
                    'd’être prise.',
                    'La force du cas tient à ce qu’aucune des explications faciles ne '
                    'fonctionne. Les ingénieurs n’étaient pas incompétents : ils avaient '
                    'identifié le risque. Les dirigeants n’étaient pas mal intentionnés : '
                    'ils ne voulaient pas détruire la navette. L’information n’était pas '
                    'absente : elle avait circulé. L’absurdité ne vient donc ni de '
                    'l’ignorance, ni de la malveillance, ni de l’incompétence, mais du '
                    'fonctionnement même du processus de décision collective — c’est '
                    'précisément ce qui en fait un objet sociologique.',
                    pts=['Le risque était identifié et signalé avant le lancement.',
                         'Ni incompétence, ni malveillance, ni absence d’information.',
                         'L’absurdité vient du processus de décision lui-même.']),
               'L accident de la navette Challenger'),
        C.sous('Le poids de la hiérarchie',
               notion('La première famille de causes est individuelle, et tient au rapport '
                      'à l’autorité. Morel en distingue trois formes : la crainte de '
                      'contester l’autorité, la crainte d’insister, et l’autocensure liée '
                      'au sentiment d’incompétence.',
                      dist=('Ne pas savoir et ne pas dire',
                            'Le problème n’est pas que l’information manque, c’est qu’elle '
                            'ne remonte pas. Celui qui sait se tait, parce que contester '
                            'coûte, parce qu’insister après un premier refus coûte '
                            'davantage, et parce qu’il doute de sa propre légitimité face '
                            'à un supérieur.'),
                      ex='La crainte d’insister est la plus insidieuse : objecter une fois '
                         'est acceptable, répéter l’objection passe pour de l’obstination. '
                         'Or c’est précisément la répétition qui aurait été nécessaire, '
                         'puisque la première objection n’avait pas été entendue.'),
               'Du point de vue des individus le poids de la hierarchie'),
        C.sous('Conformisme et pensée de groupe',
               meca('La deuxième famille de causes est collective : la dynamique de groupe '
                    'produit des décisions que personne n’aurait prises seul. Deux '
                    'mécanismes sont mobilisés, établis expérimentalement.',
                    [('Le conformisme fait céder l’individu à l’avis du groupe.',
                      'Parce que le paradigme de Solomon Asch montre qu’une majorité '
                      'unanime conduit des personnes à nier ce qu’elles voient.'),
                     ('Le biais de confirmation oriente la recherche d’information.',
                      'Parce que le groupe cherche ce qui confirme l’hypothèse retenue et '
                      'néglige ce qui la contredit.'),
                     ('La pensée de groupe installe l’illusion de l’unanimité.',
                      'Parce que, selon le groupthink d’Irving Janis, chacun tait son doute '
                      'en croyant être le seul à l’éprouver.'),
                     ('La décision devient collectivement irréversible.',
                      'Parce que personne n’exprime le désaccord que beaucoup éprouvent : '
                      'le silence est pris pour un accord.')],
                    'Une décision absurde est donc, selon la formule du cours, une œuvre '
                    'collective : elle ne résulte pas d’une faute individuelle mais de '
                    'l’articulation du poids hiérarchique et de la dynamique de groupe. '
                    'C’est ce qui explique qu’elle se reproduise dans des organisations '
                    'différentes et compétentes.',
                    hyp=['Si une seule personne exprime publiquement un désaccord, le '
                         'conformisme s’effondre : les expériences d’Asch montrent qu’un '
                         'allié suffit à libérer la parole.',
                         'Si le groupe désigne explicitement un contradicteur, l’illusion '
                         'de l’unanimité ne peut pas s’installer.'],
                    pts=['Asch : le conformisme fait nier l’évidence.',
                         'Janis : le groupthink et l’illusion de l’unanimité.',
                         'Une décision absurde est une œuvre collective.']),
               'La dynamique de groupe',
               schemas=['s4']),
        C.sous('Les métarègles',
               notion('Morel propose cinq métarègles, c’est-à-dire des règles sur la façon '
                      'de décider. La hiérarchie restreinte impliquée, qui limite les '
                      'niveaux et engage les décideurs dans le risque. Le débat '
                      'contradictoire organisé. La décision par consensus. L’absence de '
                      'punition systématique des erreurs. Et les check-lists.',
                      dist=('Règle et métarègle',
                            'Une règle dit quoi faire ; une métarègle dit comment décider '
                            'de ce qu’il faut faire. Les métarègles ne portent donc pas sur '
                            'le contenu technique mais sur le processus : c’est leur '
                            'portée générale.'),
                      ex='Ne pas punir systématiquement les erreurs est la plus '
                         'contre-intuitive et la plus efficace : si l’erreur est '
                         'sanctionnée, elle est dissimulée, et l’organisation n’apprend '
                         'rien. C’est le principe du retour d’expérience dans '
                         'l’aéronautique.',
                      note='Le lien avec Kahneman est direct : là où Kahneman décrit les '
                           'biais individuels du système 1, Morel montre que les groupes '
                           'ont leurs biais propres — et la question se pose alors de savoir '
                           'si les groupes sont plus rationnels que les individus. La '
                           'réponse du cours est qu’ils ne le sont pas automatiquement : '
                           'ils le deviennent s’ils se dotent de métarègles.'),
               'Les metaregles comment eviter les decisions absurdes'),
    ))

# ======================================== 5. Crozier
C.zone('Michel Crozier bureaucratie pouvoir et analyse strategique')
C.branche(
    'Crozier : pouvoir et analyse stratégique',
    partie(
        'Crozier retourne Weber : la bureaucratie n’est pas parfaitement rationnelle, et '
        'le pouvoir n’est pas seulement en haut. Son enquête sur le monopole industriel '
        'montre que la maîtrise d’une zone d’incertitude donne du pouvoir, où que l’on se '
        'trouve.',
        ['Le cercle vicieux bureaucratique s’oppose à la rationalité wébérienne.',
         'La distinction entre monde formel et monde informel fournit l’outil.',
         'L’enquête sur la SEITA montre le pouvoir des ouvriers d’entretien.',
         'La zone d’incertitude et les quatre sources de pouvoir concluent l’analyse '
         'stratégique.']),
    'Michel Crozier bureaucratie pouvoir et analyse strategique',
    schemas=['s5'],
    sous=(
        C.sous('Le cercle vicieux bureaucratique',
               meca('Crozier, avec Erhard Friedberg dans L’Acteur et le système (1977), '
                    'conteste la rationalité parfaite de la bureaucratie wébérienne : les '
                    'règles destinées à assurer l’efficacité produisent les '
                    'dysfonctionnements qu’elles devaient éviter. Le cercle vicieux '
                    's’enchaîne ainsi.',
                    [('Des règles impersonnelles sont établies pour garantir '
                      'l’équité et la prévisibilité.',
                      'Parce que c’est la définition même de la bureaucratie rationnelle '
                      'chez Weber.'),
                     ('Les règles ne peuvent pas prévoir tous les cas.',
                      'Parce que la réalité est plus variée qu’un règlement : des '
                      'situations imprévues apparaissent nécessairement.'),
                     ('Les agents s’abritent derrière la règle plutôt que de décider.',
                      'Parce que suivre la règle protège, tandis qu’interpréter expose à '
                      'la sanction.'),
                     ('Les dysfonctionnements apparaissent et sont constatés.',
                      'Parce que les cas non prévus sont mal traités : lenteur, absurdités, '
                      'usagers insatisfaits.'),
                     ('La réponse hiérarchique consiste à ajouter des règles.',
                      'Parce que le diagnostic implicite est qu’il manquait une règle : le '
                      'cercle se referme et s’aggrave.')],
                    'La bureaucratie est donc un système qui s’auto-entretient : chaque '
                    'tentative de correction renforce la cause du problème. Crozier '
                    'n’oppose pas une organisation irrationnelle à l’idéal-type de Weber ; '
                    'il montre que la rationalité des règles produit des comportements '
                    'rationnels qui, agrégés, deviennent collectivement inefficaces.',
                    hyp=['Si les agents disposent d’une marge d’interprétation reconnue et '
                         'protégée, le cercle s’interrompt : c’est l’enjeu de la '
                         'subsidiarité.',
                         'Si les dysfonctionnements sont attribués à l’excès de règles et '
                         'non à leur manque, la réponse change de sens : tout dépend du '
                         'diagnostic.'],
                    pts=['L’Acteur et le système (1977), avec Erhard Friedberg.',
                         'Les règles produisent les dysfonctionnements qu’elles devaient '
                         'éviter.',
                         'Chaque correction par la règle aggrave le problème.']),
               'Le cercle vicieux bureaucratique'),
        C.sous('Monde formel et monde informel',
               notion('Crozier distingue le monde formel — l’organigramme, les règles '
                      'écrites, les fonctions officielles — et le monde informel — les '
                      'relations réelles, les arrangements, les rapports de force effectifs. '
                      'Le second ne se déduit pas du premier.',
                      dist=('Organigramme et pouvoir réel',
                            'L’organigramme dit qui a autorité ; le monde informel dit qui '
                            'a du pouvoir. Les deux ne coïncident pas, et c’est précisément '
                            'l’écart qui intéresse le sociologue : il révèle les ressources '
                            'que les acteurs mobilisent réellement.'),
                      ex='La conséquence méthodologique est forte : analyser une '
                         'organisation par ses documents officiels ne dit presque rien de '
                         'son fonctionnement. Il faut enquêter sur le terrain, observer les '
                         'pratiques et écouter les acteurs — ce que Crozier fait à la '
                         'SEITA.'),
               'Monde formel et monde informel'),
        C.sous('L’enquête sur le monopole industriel',
               fait('Crozier enquête sur le monopole industriel, en l’occurrence la SEITA. '
                    'L’organisation officielle des ateliers est strictement réglée : les '
                    'ouvriers de production exécutent des tâches définies, les chefs '
                    'd’atelier encadrent, et tout est prévu — sauf la panne.',
                    'Le résultat de l’enquête est que les ouvriers d’entretien détiennent '
                    'un pouvoir considérable, bien qu’ils soient au bas de l’organigramme. '
                    'La raison est précise : la panne des machines est le seul événement '
                    'imprévisible, et eux seuls savent la réparer. Leur compétence est donc '
                    'stratégique au sens littéral — elle porte sur le point où '
                    'l’organisation est vulnérable. La conséquence se lit dans les '
                    'relations sociales : les ouvriers de production et les chefs d’atelier '
                    'dépendent d’eux, les ménagent, et le rapport de force ne correspond '
                    'pas à la hiérarchie officielle.',
                    pts=['Terrain : le monopole industriel, la SEITA.',
                         'La panne est le seul événement imprévisible de l’atelier.',
                         'Les ouvriers d’entretien détiennent un pouvoir sans position '
                         'hiérarchique.']),
               'L enquete du monopole industriel le cas de la SEITA'),
        C.sous('La zone d’incertitude et les sources de pouvoir',
               auteur('Crozier en tire sa définition du pouvoir : il naît de la maîtrise '
                      'd’une zone d’incertitude. L’incertitude est à la fois une contrainte '
                      'pour l’organisation et une ressource pour celui qui la contrôle.',
                      'Quatre sources de pouvoir en découlent, et le cours les énumère. La '
                      'maîtrise d’une compétence que les autres n’ont pas — le cas des '
                      'ouvriers d’entretien. La maîtrise des relations dans '
                      'l’organisation, c’est-à-dire la position d’intermédiaire entre des '
                      'groupes qui ne communiquent pas directement. La maîtrise de la '
                      'communication et de l’information : celui qui filtre '
                      'l’information décide en partie de ce que les autres savent. Et la '
                      'maîtrise des règles de l’organisation : connaître les procédures '
                      'permet de les invoquer ou de les contourner. Le pouvoir n’est donc '
                      'pas uniquement en haut, et il est plus diffus que chez Marx, où il '
                      'découle de la propriété des moyens de production.',
                      'L’analyse stratégique en découle : l’individu n’est pas passif dans '
                      'l’organisation, il poursuit ses objectifs avec les ressources dont '
                      'il dispose, dans les limites d’une rationalité limitée au sens de '
                      'Simon. Être dans une organisation, c’est devoir coopérer — mais la '
                      'coopération peut être conflictuelle, et le conflit est la conséquence '
                      'normale de l’interdépendance, non un dysfonctionnement.',
                      pts=['Le pouvoir naît de la maîtrise d’une zone d’incertitude.',
                           'Quatre sources : compétence, relations, information, règles.',
                           'Le pouvoir est plus diffus que chez Marx.'],
                      note='Deux conséquences générales. Les organisations changent '
                           'difficilement, parce que tout changement menace des positions '
                           'de pouvoir acquises. Et contre Taylor, Crozier montre qu’on ne '
                           'peut pas prescrire le travail de l’extérieur : les acteurs '
                           'conservent toujours une marge de manœuvre, et c’est par elle '
                           'que le système réel se construit.'),
               'La zone d incertitude',
               schemas=['s5']),
    ))

# ======================================== 6. Durkheim
C.zone('Un travail integrateur l analyse d Emile Durkheim')
C.branche(
    'Durkheim : le travail intègre et régule',
    partie(
        'Durkheim aborde le travail par la question de la cohésion sociale : la société '
        'doit intégrer et réguler les individus, et le travail y contribue de plusieurs '
        'façons. La division du travail transforme la forme de la solidarité sans la faire '
        'disparaître.',
        ['L’intégration et la régulation sont les deux fonctions sociales à distinguer.',
         'Leurs défauts — anomie et égoïsme — en précisent le contenu.',
         'Le travail et le groupe professionnel apparaissent comme des remèdes.',
         'La division du travail conclut : de la solidarité mécanique à la solidarité '
         'organique.']),
    'Durkheim la societe integre et regule les individus',
    schemas=['s6'],
    sous=(
        C.sous('Intégration, régulation et leurs défauts',
               notion('Durkheim distingue deux fonctions de la société. La régulation '
                      'consiste à encadrer et limiter les désirs par des normes. '
                      'L’intégration consiste à rattacher les individus à des groupes et à '
                      'leur donner des raisons de vivre ensemble. À chacune correspond un '
                      'défaut.',
                      dist=('Anomie et égoïsme',
                            'L’anomie est un défaut de régulation : les normes manquent ou '
                            'sont contradictoires, et les désirs deviennent illimités — '
                            'c’est la passion de l’infini, source de souffrance puisque '
                            'rien ne peut la satisfaire. L’égoïsme est un défaut '
                            'd’intégration : l’individu est détaché des groupes, et rien ne '
                            'le relie à autrui.'),
                      ex='Les deux défauts ne se soignent pas par les mêmes moyens : '
                         'l’anomie appelle des normes, l’égoïsme appelle des '
                         'appartenances. Confondre les deux conduit à proposer des règles '
                         'là où il faudrait du lien, ou l’inverse.',
                      note='La socialisation est le point de départ : c’est par elle que '
                           'les normes et les appartenances sont intériorisées, et elle '
                           'explique que la contrainte sociale soit vécue comme '
                           'naturelle.'),
               'Durkheim la societe integre et regule les individus'),
        C.sous('Le travail et le groupe professionnel',
               notion('Le travail est pour Durkheim un facteur d’intégration, et le groupe '
                      'professionnel un remède aux deux défauts. Le cours énumère cinq '
                      'raisons : le travail crée des relations, rattache à un groupe, '
                      'produit de la complémentarité, produit de l’interdépendance, et peut '
                      'fournir des normes.',
                      dist=('Travail intégrateur et travail régulateur',
                            'Les trois premières raisons relèvent de l’intégration : le '
                            'travail relie. La cinquième relève de la régulation : le '
                            'milieu professionnel fixe des normes de conduite. Le travail '
                            'agit donc sur les deux fonctions à la fois, ce qui explique '
                            'l’importance que Durkheim lui accorde.'),
                      ex='L’inquiétude de Durkheim porte sur la fragilisation des groupes '
                         'traditionnels — famille élargie, village, paroisse, corporation — '
                         'qui assuraient autrefois l’intégration. Le groupe professionnel '
                         'apparaît alors comme la solution moderne : il lutte contre '
                         'l’égoïsme en rattachant, et contre l’anomie en normant.'),
               'Le travail comme facteur d integration'),
        C.sous('De la solidarité mécanique à la solidarité organique',
               meca('La thèse centrale de Durkheim sur la division du travail est que la '
                      'solidarité ne disparaît pas : elle change de forme. L’enchaînement '
                      'décrit ce passage.',
                    [('Dans les sociétés peu différenciées, les individus se ressemblent.',
                      'Parce que chacun accomplit des tâches semblables : la division du '
                      'travail est faible.'),
                     ('La cohésion repose sur cette ressemblance.',
                      'Parce que la conscience collective est forte et uniforme : c’est la '
                      'solidarité mécanique.'),
                     ('La division du travail s’approfondit avec le développement.',
                      'Parce que la spécialisation élève la productivité et que les '
                      'sociétés se densifient.'),
                     ('Les individus deviennent différents et complémentaires.',
                      'Parce que chacun ne sait plus faire qu’une partie de ce qui est '
                      'nécessaire : l’interdépendance devient objective.'),
                     ('La cohésion repose désormais sur cette complémentarité.',
                      'Parce qu’on a besoin des autres précisément parce qu’ils sont '
                      'différents : c’est la solidarité organique.')],
                    'La conscience individuelle gagne du terrain dans la solidarité '
                    'organique : les individus se différencient, et l’autonomie personnelle '
                    'augmente. Mais la cohésion n’en est pas affaiblie, elle est fondée '
                    'autrement — sur le besoin mutuel plutôt que sur la similitude. C’est '
                    'la réponse de Durkheim à ceux qui voyaient dans la modernité une '
                    'dissolution du lien social.',
                    hyp=['Si la division du travail n’est pas accompagnée de règles — '
                         'contrats, droit du travail, conventions — elle produit de '
                         'l’anomie au lieu de la solidarité organique.',
                         'Si la spécialisation est subie et non choisie, l’interdépendance '
                         'est vécue comme une contrainte et non comme un lien.'],
                    pts=['Solidarité mécanique : la cohésion par la ressemblance.',
                         'Solidarité organique : la cohésion par la complémentarité.',
                         'La conscience individuelle s’affirme dans la seconde.']),
               'La division du travail selon Durkheim',
               schemas=['s6']),
    ))

# ======================================== 7. travail et précarisation
C.zone('Le travail facteur d identite mais aussi source de precarisation')
C.branche(
    'Le travail : identité et précarisation',
    partie(
        'Le travail intègre, mais cette intégration se fragilise. Cette partie suit la '
        'transformation de l’économie française, la construction puis l’effritement de la '
        'société salariale, et les inégalités qui traversent le travail.',
        ['La tertiarisation et la salarisation transforment l’économie française.',
         'La protection des salariés se construit, puis la flexibilité la détricote.',
         'Castel analyse l’effritement de la condition salariale et la désaffiliation.',
         'Les inégalités dans le travail et la mesure du chômage concluent.']),
    'De la societe industrielle a la societe tertiarisee',
    schemas=['s7'],
    sous=(
        C.sous('Tertiarisation, salarisation et protection',
               fait('L’économie française connaît une transformation profonde : passage '
                    'd’une société industrielle à une société tertiarisée, et développement '
                    'de la salarisation. La protection des salariés se construit '
                    'progressivement, par grandes étapes législatives et conventionnelles.',
                    'La construction de la protection suit le développement du salariat : '
                    'c’est parce que le travail devient subordonné et dépendant d’un '
                    'employeur que des droits doivent le protéger — durée du travail, '
                    'congés payés, salaire minimum, représentation collective, assurance '
                    'chômage, retraite. Le salariat n’est donc pas seulement une forme '
                    'juridique : c’est un statut qui donne accès à la protection sociale et '
                    'une position sociale reconnue. C’est précisément ce que la flexibilité '
                    'de l’emploi vient fragiliser, en multipliant les formes d’emploi qui '
                    'n’offrent pas les mêmes droits.',
                    pts=['Passage d’une société industrielle à une société tertiarisée.',
                         'La salarisation accompagne la construction des protections.',
                         'Le salariat est un statut, pas seulement un contrat.']),
               'De la societe industrielle a la societe tertiarisee'),
        C.sous('De la flexibilité à la précarisation',
               meca('La flexibilité de l’emploi répond à un besoin réel des entreprises, '
                    'mais son extension produit la précarisation. L’enchaînement montre où '
                    'se situe le basculement.',
                    [('Les entreprises font face à une demande variable.',
                      'Parce que la concurrence, les cycles et la saisonnalité imposent '
                      'd’ajuster les effectifs.'),
                     ('Elles recourent à des formes d’emploi flexibles.',
                      'Parce que contrats courts, intérim et temps partiel permettent cet '
                      'ajustement.'),
                     ('Ces formes offrent moins de droits et moins de continuité.',
                      'Parce que l’accès à la protection sociale, au crédit et au logement '
                      'dépend de la stabilité de l’emploi.'),
                     ('Des inégalités de statut apparaissent entre travailleurs.',
                      'Parce que des personnes effectuant le même travail n’ont pas la même '
                      'sécurité : la précarité devient une position, non une étape.'),
                     ('La pauvreté laborieuse devient possible.',
                      'Parce qu’on peut travailler et rester pauvre : temps partiel '
                      'contraint, discontinuité des contrats, bas salaires.')],
                    'Le basculement est au maillon 4 : la flexibilité devient précarisation '
                    'quand elle cesse d’être transitoire et devient la condition durable '
                    'd’une partie des travailleurs. Le cours illustre la pauvreté laborieuse '
                    'par des exemples concrets, dont le permis de conduire comme ressource '
                    'essentielle pour accéder à l’emploi, et le lien entre pauvreté et '
                    'isolement.',
                    hyp=['Si la flexibilité est compensée par une sécurité du parcours — '
                         'formation, accompagnement, droits portables — la précarisation est '
                         'évitée : c’est la logique de la flexisécurité.',
                         'Si la précarité est concentrée sur certaines catégories — jeunes, '
                         'femmes, peu qualifiés — elle devient une inégalité de statut '
                         'durable.'],
                    pts=['La flexibilité répond à une demande variable.',
                         'Elle devient précarisation quand elle est durable.',
                         'Pauvreté laborieuse : travailler et rester pauvre.']),
               'De la flexibilite a la precarisation'),
        C.sous('Castel : l’effritement de la condition salariale',
               auteur('Robert Castel analyse l’effritement de la condition salariale. Son '
                      'point de départ est la société salariale : un modèle dans lequel '
                      'l’emploi stable donne accès à la protection, à la reconnaissance et '
                      'à une place dans la société.',
                      'Le raisonnement tient à ce que le salariat a changé de sens. Au '
                      'XIXᵉ siècle, être salarié était une condition misérable, synonyme de '
                      'dépendance et d’insécurité : la question sociale était celle de '
                      'cette misère. Au XXᵉ siècle, le salariat devient au contraire le '
                      'support des protections : il procure la sécurité. L’effritement '
                      'désigne le mouvement inverse — le salariat cesse d’être un support '
                      'fiable, par la montée du chômage et de la précarité. Castel nomme '
                      'désaffiliation le processus par lequel un individu perd '
                      'successivement ses appuis : l’emploi d’abord, puis les ressources, '
                      'puis les liens sociaux. Le chômage est ainsi une rupture sociale '
                      'autant qu’économique.',
                      'La notion de désaffiliation est plus précise que celle d’exclusion : '
                      'elle désigne un processus et non un état, ce qui permet d’identifier '
                      'les étapes auxquelles une intervention est encore possible.',
                      pts=['La société salariale : l’emploi comme support de protection.',
                           'La question sociale change de sens entre le XIXᵉ et le '
                           'XXᵉ siècle.',
                           'Désaffiliation : un processus par étapes, non un état.']),
               'Robert Castel l effritement de la condition salariale'),
        C.sous('Les inégalités dans le travail',
               fait('Le cours recense quatre familles d’inégalités dans le travail : les '
                    'inégalités de statut, les inégalités de temps de travail, les '
                    'inégalités de salaire, et les inégalités entre femmes et hommes. Le '
                    'temps partiel concerne 26,6 % des femmes contre 9,2 % des hommes.',
                    'Les quatre familles se renforcent, et c’est ce qui en fait un système '
                    'plutôt qu’une liste. Le temps partiel contraint réduit le salaire, '
                    'donc les droits à la retraite ; les statuts précaires limitent '
                    'l’accès à la formation, donc la progression salariale ; et les écarts '
                    'de salaire entre femmes et hommes combinent des effets de temps de '
                    'travail, de secteur, de niveau hiérarchique et une part proprement '
                    'discriminatoire, que le cours distingue soigneusement : une fois '
                    'neutralisés les effets observables, un écart résiduel subsiste, et '
                    'c’est lui qui mesure la discrimination.',
                    pts=['Quatre familles : statut, temps de travail, salaire, '
                         'femmes-hommes.',
                         'Temps partiel : 26,6 % des femmes, 9,2 % des hommes.',
                         'La discrimination est l’écart qui subsiste après neutralisation '
                         'des autres facteurs.']),
               'Les differentes inegalites dans le travail'),
        C.sous('Mesurer le chômage',
               notion('Le chômage se mesure de deux façons, qui ne donnent pas les mêmes '
                      'chiffres. La définition du Bureau international du travail exige '
                      'trois conditions cumulatives : être sans emploi, être disponible, et '
                      'rechercher activement un emploi. France Travail compte les inscrits, '
                      'répartis en catégories A, B, C, D et E.',
                      dist=('Chômage au sens du BIT et inscription administrative',
                            'Le BIT mesure une situation économique à partir d’une '
                            'enquête ; France Travail enregistre une démarche '
                            'administrative. Un chômeur au sens du BIT peut ne pas être '
                            'inscrit, et un inscrit en catégorie B ou C — qui a travaillé '
                            'quelques heures — n’est pas chômeur au sens du BIT.'),
                      ex='Le halo du chômage désigne les personnes qui souhaitent '
                         'travailler mais ne remplissent pas les trois critères : elles ne '
                         'sont ni chômeurs ni véritablement inactifs. La frontière entre '
                         'actifs et inactifs est donc en partie conventionnelle, ce qui '
                         'fait du chômage une construction sociale au sens sociologique du '
                         'terme.',
                      note='Les jeunes sont davantage touchés : 18,7 % de chômage chez les '
                           '15-24 ans contre 7,4 % chez les 15-74 ans. Le cours relève par '
                           'ailleurs la grande démission après le Covid et la recherche '
                           'd’un travail qui a du sens, qui montrent que le rapport au '
                           'travail lui-même se modifie.'),
               'La mesure du chomage par le BIT',
               schemas=['s7']),
    ))

# ======================================== 8. syndicats
C.zone('Les syndicats organiser collectivement les travailleurs')
C.branche(
    'Les syndicats et l’avenir du travail intégrateur',
    partie(
        'Les syndicats organisent collectivement les travailleurs et institutionnalisent '
        'les conflits. Leur crise a trois causes, et elle pose la question finale du '
        'chapitre : le travail intègre-t-il encore ?',
        ['Les organisations syndicales et le taux de syndicalisation posent le constat.',
         'L’institutionnalisation des conflits en montre la fonction.',
         'Les trois causes de la crise du syndicalisme expliquent l’affaiblissement.',
         'La conclusion du chapitre répond : le travail intègre encore, mais moins '
         'automatiquement.']),
    'Les syndicats organiser collectivement les travailleurs',
    schemas=['s8'],
    sous=(
        C.sous('Syndicalisation et institutionnalisation des conflits',
               fait('Le taux de syndicalisation français est faible au regard des autres '
                    'pays développés, et pourtant les syndicats jouent un rôle important : '
                    'ce paradoxe apparent s’explique par l’institutionnalisation des '
                    'conflits.',
                    'Le mécanisme est le suivant : la représentativité syndicale ne dépend '
                    'pas du nombre d’adhérents mais des résultats aux élections '
                    'professionnelles, et les accords négociés s’appliquent à tous les '
                    'salariés couverts, adhérents ou non. Le syndicat agit donc pour '
                    'l’ensemble, ce qui explique à la fois son poids et la faiblesse de '
                    'l’adhésion — puisque le bénéfice est obtenu sans cotiser, on retrouve '
                    'exactement le passager clandestin d’Olson. '
                    'L’institutionnalisation du conflit est la fonction essentielle : en '
                    'organisant la négociation, la grève encadrée et les instances de '
                    'représentation, elle transforme un affrontement potentiellement '
                    'destructeur en procédure réglée.',
                    pts=['La représentativité vient des élections, non des adhésions.',
                         'Les accords s’appliquent à tous : le passager clandestin '
                         'd’Olson.',
                         'Institutionnaliser le conflit, c’est le rendre réglé et '
                         'prévisible.']),
               'Le taux de syndicalisation'),
        C.sous('Les trois causes de la crise du syndicalisme',
               notion('Le cours identifie trois causes de la crise du syndicalisme. La '
                      'désindustrialisation, qui réduit les bastions historiques. La montée '
                      'de l’individualisme, qui affaiblit l’adhésion collective. Et la '
                      'mondialisation, qui déplace le rapport de force hors du cadre '
                      'national.',
                      dist=('Crise de l’adhésion et crise de la fonction',
                            'La baisse des adhésions n’implique pas la disparition du rôle '
                            'syndical, puisque la représentativité ne dépend pas d’elle. La '
                            'crise porte davantage sur la capacité à mobiliser et à peser : '
                            'c’est une crise du rapport de force plus qu’une crise '
                            'institutionnelle.'),
                      ex='La désindustrialisation est la cause la plus directe : le '
                         'syndicalisme s’était construit dans la grande usine, où la '
                         'concentration des salariés, l’homogénéité des conditions et la '
                         'stabilité de l’emploi favorisaient l’organisation collective. Les '
                         'services dispersés et les statuts hétérogènes rendent cette '
                         'organisation plus difficile.',
                      note='La mondialisation et l’ubérisation rendent le monde du travail '
                           'plus complexe : la menace de délocalisation modifie le rapport '
                           'de force, et les travailleurs de plateformes n’entrent pas dans '
                           'les cadres de la représentation salariale.'),
               'Les trois grandes causes de la crise du syndicalisme'),
        C.sous('Le travail intègre-t-il encore ?',
               notion('La conclusion du chapitre est nuancée : le travail continue '
                      'd’intégrer, mais son pouvoir intégrateur est devenu moins '
                      'automatique. Les deux propositions doivent être tenues ensemble.',
                      dist=('Intégration par le travail et intégration par l’emploi',
                            'Le travail intègre par son contenu : relations, '
                            'reconnaissance, utilité, identité professionnelle. L’emploi '
                            'intègre par son statut : droits, sécurité, place sociale. La '
                            'précarisation affaiblit le second sans supprimer le premier, '
                            'ce qui explique que l’on puisse travailler et se sentir '
                            'exclu.'),
                      ex='Les cinq enseignements généraux du chapitre convergent : la '
                         'rationalité existe mais elle est limitée ; il faut distinguer '
                         'monde formel et monde informel ; les individus disposent de '
                         'marges de manœuvre ; l’entreprise possède des enjeux sociaux ; et '
                         'elle est un lieu de pouvoir.',
                      note='Le chapitre se conclut aussi sur la sociologie elle-même : une '
                           'ambition scientifique, des méthodes rigoureuses — enquête, '
                           'entretien, observation, statistique — et plusieurs courants '
                           'concurrents, dont la coexistence est la marque d’une discipline '
                           'vivante et non d’une faiblesse.'),
               'Le travail reste integrateur mais cette integration est fragilisee',
               schemas=['s8']),
    ))

# ============================================================== schémas
C.schema('s1', 'Weber : de l’action individuelle à la bureaucratie', 'chaine',
         chaine([
             ('On part du sens que les individus donnent à leurs actions',
              'Individualisme méthodologique et démarche compréhensive, contre le holisme '
              'de Durkheim.'),
             ('Quatre déterminants de l’action sont distingués',
              'Rationalité en finalité, rationalité en valeur, tradition, affect.'),
             ('La rationalité en finalité gagne du terrain dans les sociétés modernes',
              'C’est la rationalisation : elle s’étend à l’économie, au droit, à '
              'l’administration, à la science.'),
             ('Les explications magiques et religieuses reculent',
              'C’est le désenchantement du monde : il devient calculable et perd son sens '
              'intrinsèque.'),
             ('La domination légale-rationnelle s’impose',
              'On obéit à des règles impersonnelles, non à des personnes : la règle survit '
              'à son titulaire.'),
             ('La bureaucratie en est la forme organisationnelle',
              'Règles écrites, hiérarchie, compétence du poste, carrière, séparation des '
              'patrimoines.'),
             ('Mais la rationalité des moyens ne dit rien des fins',
              'C’est la cage d’acier : une organisation si rationnelle qu’elle enferme '
              'ceux qui y vivent.'),
         ]),
         'La chaîne va du micro au macro, ce qui est exactement la démarche de Weber. Le '
         'maillon 7 est le plus important : le pessimisme wébérien ne vient pas d’un échec '
         'de la rationalisation mais de sa réussite — elle perfectionne les moyens et '
         'laisse les fins vides.',
         'Weber la rationalisation des societes modernes')

C.schema('s2', 'Taylor et Mayo : deux conceptions du travailleur', 'compare',
         compare(['Taylor', 'Mayo'],
                 [('Nature du travailleur',
                   ['Un exécutant qui réagit au salaire et aux conditions physiques',
                    'Un membre d’un groupe, sensible à la reconnaissance et au sens']),
                  ('Levier de la productivité',
                   ['Prescrire le geste, mesurer, rémunérer au rendement',
                    'Écouter, impliquer, donner un statut et une cohésion de groupe']),
                  ('Place du groupe',
                   ['Ignorée, voire combattue comme source de flânerie',
                    'Centrale : les normes de groupe déterminent la production']),
                  ('Nature de l’entreprise',
                   ['Un système technique à optimiser',
                    'Un système social autant que technique']),
                  ('Résultat des expériences',
                   ['Gains de productivité réels, mais dysfonctionnements sociaux',
                    'Productivité en hausse quelles que soient les conditions '
                    'matérielles']),
                  ('Limite relevée',
                   ['Monotonie, perte de sens, absentéisme, conflits',
                    'Effet Hawthorne, échantillons faibles, situation particulière']),
                  ]),
         'La cinquième ligne contient tout le renversement : Mayo observe une hausse de '
         'productivité quelle que soit la direction du changement matériel, ce qui prouve '
         'que la variable testée n’était pas la bonne. La sixième rappelle que la '
         'démonstration était plus faible que la thèse.',
         'Mayo contre Taylor une critique de la conception mecaniste')

C.schema('s3', 'Le marché cognitif dérégulé', 'chaine',
         chaine([
             ('L’information et les croyances s’échangent sur un marché',
              'Des offreurs proposent des représentations du monde, des demandeurs les '
              'adoptent ou les rejettent.'),
             ('Les intermédiaires qui filtraient l’offre disparaissent',
              'Éditeurs, journalistes et institutions savantes ne sont plus les seuls '
              'offreurs : le marché se dérégule.'),
             ('La sélection se fait désormais par la demande',
              'Or la demande suit les invariants mentaux : attirance pour le conflit et '
              'l’émotion, avarice cognitive, plaisirs immédiats.'),
             ('Les algorithmes optimisent le temps passé',
              'Ils donnent donc ce que les invariants font préférer : c’est '
              'l’éditorialisation du monde.'),
             ('Chacun se retrouve dans une chambre d’écho',
              'Insularité cognitive : on est exposé à ce qui confirme ce que l’on croit '
              'déjà.'),
             ('Les fausses informations circulent plus vite que les vraies',
              'Elles sont plus surprenantes, plus simples, plus émotionnelles — donc plus '
              'engageantes.'),
             ('Les réfuter coûte bien plus que de les affirmer',
              'Loi de Brandolini : d’où la démocratie des crédules.'),
         ]),
         'Le maillon 3 est le point décisif : la dérégulation ne crée pas de nouvelles '
         'tendances humaines, elle lève les obstacles qui les contenaient. Le maillon 7 '
         'explique pourquoi la réfutation perd structurellement la course, et pourquoi les '
         'solutions de Bronner portent sur la demande — l’esprit critique — plus que sur '
         'l’offre.',
         'Les medias exploitent notre attention')

C.schema('s4', 'Comment une organisation compétente décide absurdement', 'arbre',
         arbre('Des personnes compétentes, informées et bien intentionnées prennent une '
               'décision absurde : par quels mécanismes ?',
               [('La crainte de contester l’autorité',
                 'Celui qui sait se tait, parce qu’objecter à un supérieur a un coût '
                 'personnel immédiat et un bénéfice incertain.'),
                ('La crainte d’insister',
                 'Objecter une fois est acceptable, répéter passe pour de l’obstination. '
                 'Or c’est la répétition qui aurait été nécessaire.'),
                ('L’autocensure par sentiment d’incompétence',
                 'On doute de sa propre légitimité à contredire, surtout face à un '
                 'spécialiste ou à un supérieur.'),
                ('Le conformisme (paradigme d’Asch)',
                 'Une majorité unanime conduit des individus à nier ce qu’ils voient : la '
                 'pression du groupe l’emporte sur l’évidence.'),
                ('La pensée de groupe (groupthink de Janis)',
                 'Chacun tait son doute en croyant être le seul à l’éprouver : c’est '
                 'l’illusion de l’unanimité, et le silence est pris pour un accord.'),
                ('Le biais de confirmation collectif',
                 'Le groupe cherche ce qui confirme l’hypothèse retenue et néglige ce qui '
                 'la contredit.')]),
         'Les trois premières branches sont individuelles, les trois dernières '
         'collectives, et c’est leur combinaison qui produit l’absurde : une décision '
         'absurde est une œuvre collective. Les métarègles de Morel attaquent précisément '
         'chacune de ces branches.',
         'Les trois grandes causes des decisions absurdes')

C.schema('s5', 'Weber et Crozier : deux lectures de la bureaucratie', 'compare',
         compare(['Weber', 'Crozier'],
                 [('Statut de la bureaucratie',
                   ['Un idéal-type d’organisation rationnelle',
                    'Un système réel, traversé de dysfonctionnements']),
                  ('Les règles',
                   ['Garantissent l’équité, la prévisibilité, l’impersonnalité',
                    'Ne peuvent pas tout prévoir, et deviennent un abri pour les '
                    'agents']),
                  ('Où est le pouvoir',
                   ['Dans la hiérarchie des fonctions',
                    'Partout où une zone d’incertitude est maîtrisée']),
                  ('Place de l’acteur',
                   ['Il occupe une fonction définie par la règle',
                    'Il poursuit ses objectifs avec les ressources dont il dispose']),
                  ('Ce qui explique le fonctionnement réel',
                   ['Le monde formel : organigramme et procédures',
                    'Le monde informel : relations réelles et rapports de force']),
                  ('Enquête mobilisée',
                   ['Analyse historique et comparative des formes de domination',
                    'Enquête de terrain sur le monopole industriel, la SEITA']),
                  ]),
         'La troisième ligne est le renversement décisif : les ouvriers d’entretien de la '
         'SEITA sont au bas de l’organigramme et détiennent un pouvoir réel, parce qu’eux '
         'seuls maîtrisent la panne. Crozier ne réfute pas Weber, il montre ce que '
         'l’idéal-type laisse hors champ.',
         'Crozier contre Weber la bureaucratie n est pas parfaitement rationnelle')

C.schema('s6', 'Les deux solidarités de Durkheim', 'compare',
         compare(['Solidarité mécanique', 'Solidarité organique'],
                 [('Type de société',
                   ['Peu différenciée, division du travail faible',
                    'Différenciée, division du travail poussée']),
                  ('Fondement de la cohésion',
                   ['La ressemblance entre les individus',
                    'La complémentarité et l’interdépendance']),
                  ('Conscience collective',
                   ['Forte et uniforme : elle absorbe les consciences individuelles',
                    'Plus faible et plus abstraite : la conscience individuelle s’affirme']),
                  ('Place de l’individu',
                   ['Interchangeable : chacun fait à peu près la même chose',
                    'Irremplaçable dans sa spécialité, donc dépendant des autres']),
                  ('Type de droit dominant',
                   ['Répressif : il sanctionne l’atteinte aux croyances communes',
                    'Restitutif : il rétablit les obligations entre parties']),
                  ('Risque propre',
                   ['L’étouffement de l’individualité',
                    'L’anomie si la division du travail n’est pas encadrée par des '
                    'règles']),
                  ]),
         'La deuxième ligne contient la thèse : la solidarité ne disparaît pas avec la '
         'modernité, elle change de fondement. La dernière donne la condition : la '
         'solidarité organique n’est pas automatique, elle exige des règles — contrats, '
         'droit du travail, conventions.',
         'La division du travail selon Durkheim')

C.schema('s7', 'Mesurer le chômage : deux définitions, une zone grise', 'compare',
         compare(['Chômage au sens du BIT', 'Inscrits à France Travail',
                  'Halo du chômage'],
                 [('Nature de la mesure',
                   ['Une situation économique, mesurée par enquête',
                    'Une démarche administrative, mesurée par inscription',
                    'Une situation intermédiaire, mesurée par enquête']),
                  ('Critères',
                   ['Sans emploi, disponible, en recherche active — les trois '
                    'cumulativement',
                    'Catégories A, B, C selon l’activité réduite ; D et E selon la '
                    'situation',
                    'Souhaite travailler sans remplir les trois critères du BIT']),
                  ('Statut dans la population',
                   ['Actif : le chômage appartient à la population active',
                    'Variable selon la catégorie',
                    'Classé inactif, bien que souhaitant un emploi']),
                  ('Usage',
                   ['Comparaisons internationales et suivi conjoncturel',
                    'Gestion de l’accompagnement et des droits',
                    'Mesurer le sous-emploi non capté par le taux de chômage']),
                  ('Ce qu’elle révèle',
                   ['Un indicateur homogène mais restrictif',
                    'Le périmètre de l’action publique',
                    'Que la frontière actif-inactif est en partie conventionnelle']),
                  ]),
         'La dernière ligne de la troisième colonne est l’essentiel : le halo montre que le '
         'chômage est une construction sociale au sens sociologique — non qu’il est '
         'irréel, mais que sa délimitation résulte de conventions. D’où l’écart habituel '
         'entre les deux premières colonnes.',
         'La mesure du chomage par le BIT')

C.schema('s8', 'Le travail intègre-t-il encore ?', 'arbre',
         arbre('Le travail a longtemps intégré : qu’est-ce qui subsiste, et qu’est-ce qui '
               's’est affaibli ?',
               [('Ce qui subsiste : l’intégration par le contenu',
                 'Le travail crée des relations, rattache à un groupe, produit de la '
                 'complémentarité et de l’interdépendance — les cinq raisons de '
                 'Durkheim.'),
                ('Ce qui s’affaiblit : l’intégration par le statut',
                 'La précarisation réduit l’accès aux droits, à la sécurité et à la '
                 'reconnaissance sociale qu’apportait l’emploi stable.'),
                ('Le processus à surveiller : la désaffiliation',
                 'Castel : perte de l’emploi, puis des ressources, puis des liens '
                 'sociaux. C’est un processus par étapes, donc interruptible.'),
                ('L’institution affaiblie : le syndicalisme',
                 'Désindustrialisation, individualisme, mondialisation : la capacité à '
                 'peser dans le rapport de force se réduit.'),
                ('La demande nouvelle : le sens du travail',
                 'La grande démission après le Covid et la recherche d’un travail qui a du '
                 'sens montrent que le rapport au travail se transforme.')]),
         'Les deux premières branches doivent être tenues ensemble, et c’est la conclusion '
         'du chapitre : le travail continue d’intégrer, mais son pouvoir intégrateur est '
         'moins automatique. C’est ce qui permet de travailler et de se sentir exclu.',
         'Le travail reste integrateur mais cette integration est fragilisee')
