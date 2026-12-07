# -*- coding: utf-8 -*-
"""Carte interactive — première année, chapitre 1."""

from cm_base import (Carte, notion, meca, auteur, fait, partie,
                     chaine, compare, flux, frise, arbre)

C = Carte('1',
          'Circuit économique, revenus et rôle de l’État',
          'Le chapitre part du cadre — un capitalisme en crise — puis installe les outils '
          'de la comptabilité nationale pour suivre un circuit : la production crée des '
          'revenus, les revenus permettent la consommation et l’investissement, l’État '
          'redistribue et s’endette, et le PIB prétend résumer le tout.',
          'Circuit économique et revenus')

# ======================================== 1. capitalisme
C.zone()
C.branche(
    'Le capitalisme et sa polycrise',
    partie(
        'Le cadre général précède les outils : avant de mesurer l’activité économique, le '
        'chapitre caractérise le régime dans lequel elle se déroule. Un capitalisme '
        'd’abord libéral, devenu interventionniste, et aujourd’hui décrit comme traversé '
        'par plusieurs crises simultanées.',
        ['On part des fondements du capitalisme, qui définissent le régime.',
         'La polycrise décrite par Plihon vient ensuite : elle explique pourquoi le '
         'régime est dit en crise.',
         'Le capitalisme de finitude d’Orain ajoute une lecture spatiale de ces crises.',
         'L’opposition entre capitalisme libéral et interventionniste conclut : elle '
         'prépare toute la partie consacrée à l’État.']),
    'Capitalisme Regime economique',
    schemas=['s1'],
    sous=(
        C.sous('Les fondements du capitalisme',
               notion('Le capitalisme est un régime économique dans lequel des individus '
                      'possèdent des capitaux et des moyens de production. Il repose sur '
                      'quatre éléments : l’accumulation du capital, c’est-à-dire le '
                      'passage de l’investissement au profit ; la propriété privée ; le '
                      'salariat ; et la régulation marchande.',
                      dist=('Accumulation du capital et simple possession',
                            'Posséder un capital ne suffit pas : le capitalisme suppose '
                            'que ce capital soit réinvesti pour engendrer du profit, '
                            'lequel sera réinvesti à son tour. C’est le mouvement qui '
                            'définit le régime, non le stock.'),
                      ex='Les deux éléments principaux sont l’accumulation du capital et '
                         'la propriété privée : sans propriété privée des moyens de '
                         'production, l’investissement ne débouche pas sur un profit '
                         'privé.'),
               'fondements du capitalisme'),
        C.sous('La polycrise selon Plihon',
               fait('Dominique Plihon parle de polycrise dans Les capitalismes '
                    'contemporains. Il en donne quatre caractéristiques : une crise '
                    'économique et sociale, dont la crise de 2007-2008 et les inégalités '
                    'de revenus ; le réchauffement climatique ; une crise démocratique, '
                    'avec la perte de confiance envers les institutions, l’abstention et '
                    'le recul de l’adhésion aux syndicats et aux partis ; une crise '
                    'géopolitique, avec la montée des pays émergents et l’affaiblissement '
                    'des économies du centre.',
                    'Le terme sert à refuser l’idée d’une crise unique et conjoncturelle : '
                    'les quatre dimensions se renforcent, ce qui interdit de traiter le '
                    'climat sans le social ou le géopolitique sans l’économique. Le PIB '
                    'français recule de 7 % en 2020, et de 3,5 % dans le monde : le '
                    'chiffre sert de point d’entrée empirique au diagnostic.',
                    pts=['Quatre dimensions : économique et sociale, climatique, '
                         'démocratique, géopolitique.',
                         'PIB : − 7 % en France et − 3,5 % dans le monde en 2020.',
                         'Effondrement de l’ordre international bâti à partir de 1945.']),
               'Polycrise'),
        C.sous('Le capitalisme de finitude selon Orain',
               fait('Arnaud Orain situe le capitalisme à une nouvelle étape, qu’il '
                    'caractérise par trois traits : la privatisation des mers, entre la '
                    'fin du XVIᵉ siècle et 1815 ; la remise en cause de la concurrence par '
                    'les monopoles et les oligopoles ; et la constitution d’empires '
                    'privés, des entreprises aussi puissantes que des nations, disposant '
                    'de leurs propres réseaux de satellites, de clouds et de '
                    'plateformes.',
                    'L’analyse sert d’argument contre l’idée d’un capitalisme mondialisé '
                    'et pleinement concurrentiel. La concurrence, censée faire vivre le '
                    'capitalisme libéral, disparaît au profit de positions dominantes, et '
                    'le pouvoir n’appartient plus seulement aux États. Depuis le Covid, '
                    'les échanges se régionalisent et les chaînes d’approvisionnement se '
                    'diversifient : la fragmentation du processus de production n’est plus '
                    'le moteur principal.',
                    pts=['Trois traits : privatisation des mers, monopoles, empires '
                         'privés.',
                         'La concurrence disparaît au profit de monopoles ou oligopoles.',
                         'Régionalisation des échanges depuis le Covid.']),
               'Orain', depuis=14),
        C.sous('Capitalisme libéral ou interventionniste',
               notion('Les formes du capitalisme ont évolué dans le temps. Le capitalisme '
                      'libéral est celui dans lequel l’État n’intervient pas. Le '
                      'capitalisme interventionniste est celui à travers lequel l’État '
                      'intervient auprès des ménages et dans l’activité économique.',
                      dist=('Intervenir et produire',
                            'Un État interventionniste n’a pas besoin de produire '
                            'lui-même : il peut soutenir la demande globale par des '
                            'investissements publics, sans se substituer aux entreprises. '
                            'L’intervention porte sur le niveau d’activité, pas '
                            'nécessairement sur la propriété.'),
                      ex='Roosevelt en 1933 met en œuvre une politique budgétaire de '
                         'soutien à la demande globale : des investissements publics '
                         'destinés à produire des retombées supérieures à la somme '
                         'initialement engagée.',
                      note='Cette distinction ouvre la problématique du chapitre : les '
                           'acteurs de l’économie sont-ils complémentaires ou '
                           'concurrents, et les économistes partagent-ils le même point '
                           'de vue sur l’investissement, la consommation et la '
                           'répartition des revenus ?'),
               'Capitalisme liberal'),
    ))

# ======================================== 2. comptabilité nationale
C.zone('II Des agents economiques au sein d un circuit')
C.branche(
    'La comptabilité nationale et le circuit',
    partie(
        'Pour raisonner au niveau macroéconomique, il faut d’abord un cadre comptable. '
        'Cette partie installe la comptabilité nationale, ses six secteurs '
        'institutionnels, puis le circuit qui relie production, revenus, redistribution, '
        'dépenses et financement.',
        ['La comptabilité nationale vient d’abord : elle fournit le cadre et la méthode '
         'd’agrégation.',
         'Les six secteurs institutionnels donnent ensuite les acteurs du circuit.',
         'Le circuit lui-même enchaîne alors ces acteurs par des flux.',
         'Les agents concrets — ménages, entreprises, APU — concluent en précisant les '
         'définitions statistiques employées.']),
    'comptabilite nationale',
    schemas=['s1'],
    sous=(
        C.sous('Qu’est-ce que la comptabilité nationale ?',
               notion('La comptabilité nationale est un regroupement d’analyses '
                      'statistiques qui fournit une représentation de l’activité '
                      'économique en présentant les actions réalisées par les acteurs '
                      'économiques. Elle a donc une approche macroéconomique, et élabore '
                      'des tableaux de données dans un cadre comptable.',
                      dist=('Approche microéconomique et approche macroéconomique',
                            'La comptabilité nationale n’observe pas les comportements '
                            'individuels : elle agrège des données microéconomiques pour '
                            'construire des grandeurs globales. Ragnar Frisch est le '
                            'premier à saisir des données pour mettre en place une '
                            'approche macroéconomique.'),
                      ex='Son origine est fiscale : au XVIIᵉ siècle, le roi voulait savoir '
                         'quelle fiscalité mettre en œuvre, en mesurant le patrimoine des '
                         'individus afin de savoir sur qui prélever.',
                      note='L’économie nationale désigne l’ensemble des unités '
                           'résidentes — ménages, entreprises, associations — sur un '
                           'territoire économique.'),
               'comptabilite nationale'),
        C.sous('Les six secteurs institutionnels',
               notion('La comptabilité nationale retient six secteurs institutionnels : '
                      'les sociétés non financières ; les sociétés financières, qui '
                      'financent ou gèrent les moyens de financement ; les '
                      'administrations publiques, qui produisent des services non '
                      'marchands et redistribuent ; les ménages, qui consomment ; les '
                      'institutions sans but lucratif au service des ménages ; et le '
                      'reste du monde.',
                      dist=('Entreprise individuelle et société',
                            'Les entreprises individuelles sont comptées avec les '
                            'ménages, parce qu’elles n’ont pas de statut juridique propre '
                            'et ne sont donc pas dissociables du ménage qui les possède. '
                            'Le classement suit le critère juridique, non la taille.'),
                      ex='Le reste du monde n’est pas un secteur comme les autres : il '
                         'sert à retracer les relations économiques entre le territoire '
                         'national et l’extérieur.'),
               '6 secteurs institutionnels'),
        C.sous('Le circuit économique',
               meca('Le circuit décrit comment les flux se bouclent entre les agents. '
                    'Chaque étape alimente la suivante, de sorte que la dépense de l’un '
                    'devient le revenu de l’autre.',
                    [('Les entreprises produisent des biens et services.',
                      'Parce que la production est vendue à l’intérieur du pays — '
                      'consommation, investissement — ou à l’extérieur sous forme '
                      'd’exportations.'),
                     ('En contrepartie, elles versent des revenus : salaires, profits, '
                      'loyers, intérêts.',
                      'Parce que les ménages et les autres agents ont participé à la '
                      'production, par leur travail ou par leur capital.'),
                     ('Une partie de ces revenus est redistribuée par l’État.',
                      'Parce que l’État collecte impôts et cotisations, puis verse '
                      'allocations, subventions et services publics : la répartition des '
                      'revenus disponibles est modifiée.'),
                     ('Les revenus disponibles financent la consommation et '
                      'l’investissement.',
                      'Parce que ces dépenses alimentent à nouveau la production : le '
                      'cycle se referme.'),
                     ('Lorsque les revenus ne suffisent pas, il faut un financement.',
                      'Parce que les agents en excédent d’épargne financent ceux qui ont '
                      'un besoin de capitaux : c’est la capacité ou le besoin de '
                      'financement.')],
                    'Le circuit tient donc par cinq enchaînements : la production crée des '
                    'revenus, les revenus permettent la consommation et l’investissement, '
                    'la redistribution ajuste la répartition, le financement équilibre '
                    'capacités et besoins, et le tout fonctionne en interaction avec le '
                    'reste du monde.',
                    hyp=['Si les revenus distribués ne sont pas dépensés dans le pays, une '
                         'partie du flux fuit vers le reste du monde par les '
                         'importations : le bouclage se fait alors à l’extérieur.',
                         'Si les agents en capacité de financement ne prêtent pas à ceux '
                         'qui en ont besoin, la dépense n’a pas lieu : le circuit se '
                         'contracte, ce qui justifie l’étude du financement de '
                         'l’économie.'],
                    pts=['Cinq moments : production, revenus, redistribution, dépenses, '
                         'financement.',
                         'Capacité ou besoin de financement : l’épargne des uns finance '
                         'les autres.']),
               'circuit economique',
               schemas=['s1']),
        C.sous('Ménages, entreprises et administrations publiques',
               notion('Les définitions statistiques sont plus étroites que le sens commun. '
                      'Un ménage, selon l’INSEE, est l’ensemble des personnes, apparentées '
                      'ou non, vivant dans un même logement avec un budget commun. Une '
                      'entreprise est une unité économique dont la fonction principale est '
                      'de produire des biens et services. Les APU produisent des services '
                      'non marchands.',
                      dist=('Ménage et population hors ménage',
                            'La population hors ménage regroupe les individus en '
                            'habitation mobile, les personnes sans domicile et les '
                            'personnes détenues. Les statistiques de revenu et de '
                            'pauvreté portant sur les ménages, cette population en est de '
                            'fait exclue.'),
                      ex='Trois critères différencient les entreprises : la nature du '
                         'capital, c’est-à-dire qui possède l’entreprise ; le secteur '
                         'd’activité ; le statut juridique. Quand l’État vend une '
                         'entreprise il privatise, quand il récupère la totalité des parts '
                         'il nationalise.'),
               'Qui sont les agents economiques'),
        C.sous('Défaillances d’entreprises et micro-entrepreneurs',
               fait('Plus d’un million d’entreprises sont créées en 2024, mais beaucoup '
                    'ferment : une entreprise en difficulté dépose son bilan, et si elle '
                    'ne peut pas être rachetée, elle est mise en liquidation judiciaire. '
                    'Les défaillances passent de 51 462 en 2019 à 36 535 en 2020 et 27 562 '
                    'en 2021, puis remontent à 56 719 en 2023 et 67 000 en 2025, contre '
                    '59 000 en moyenne sur 2010-2019.',
                    'Le creux de 2020-2021 et le rebond qui suit s’expliquent par le '
                    'soutien public pendant le Covid : les travailleurs placés en chômage '
                    'partiel étaient rémunérés et les entreprises aidées, de sorte que '
                    'celles qui devaient faire faillite ont été maintenues. Le statut '
                    'd’auto-entrepreneur, créé en 2009 et renommé micro-entrepreneur en '
                    '2015, illustre une autre tension : 90 % des micro-entrepreneurs '
                    'réalisent un chiffre d’affaires inférieur au seuil pour rester '
                    'exonérés de TVA.',
                    pts=['Défaillances : 36 535 en 2020, 67 000 en 2025.',
                         'Le soutien public pendant le Covid a reporté les faillites.',
                         'Les micro-entrepreneurs cotisent moins, donc sont moins '
                         'protégés : retraite, chômage, allocations.']),
               'defaillances'),
    ))

# ======================================== 3. production et investissement
C.zone('III Les entreprises la production et l investissement')
C.branche(
    'Production, profit et investissement',
    partie(
        'Cette partie suit la valeur ajoutée à l’intérieur de l’entreprise, puis demande '
        'ce qui décide de l’investissement. La réponse est l’objet d’un désaccord '
        'théorique : l’investissement dépend-il de la demande ou du profit ?',
        ['Les indicateurs de l’entreprise viennent d’abord : taux de marge et taux '
         'd’autofinancement montrent où va la valeur ajoutée.',
         'La définition de l’investissement permet ensuite de le distinguer de la '
         'consommation intermédiaire et du placement.',
         'Les déterminants de l’investissement sont alors examinés.',
         'Le multiplicateur et l’accélérateur concluent en reliant l’investissement à la '
         'demande, dans les deux sens.']),
    'III Les entreprises la production et l investissement',
    schemas=['s2'],
    sous=(
        C.sous('Taux de marge et taux d’autofinancement',
               notion('Le taux de marge, égal à l’excédent brut d’exploitation rapporté à '
                      'la valeur ajoutée, indique la part de la valeur ajoutée qui reste à '
                      'l’entreprise après avoir payé les salariés, les cotisations et les '
                      'impôts de production. Le taux d’autofinancement, égal à l’épargne '
                      'brute rapportée à la FBCF, mesure la capacité de l’entreprise à '
                      'financer ses investissements elle-même.',
                      dist=('Taux de marge et taux d’autofinancement',
                            'Le premier dit combien l’entreprise conserve de la valeur '
                            'ajoutée ; le second dit si ce qu’elle conserve suffit à '
                            'couvrir ses investissements. Un taux d’autofinancement '
                            'supérieur à 100 signifie qu’elle peut financer son '
                            'investissement sans emprunter.'),
                      ex='Avec un taux de marge de 40 %, l’EBE est élevé : il sert à payer '
                         'les intérêts aux créanciers, l’impôt sur les sociétés, les '
                         'dividendes, et laisse une épargne brute qui finance '
                         'l’investissement. Avec 15 %, l’essentiel de la valeur ajoutée a '
                         'déjà été distribué : l’entreprise doit emprunter.',
                      note='D’où la question posée par le cours : faut-il un taux de marge '
                           'élevé, et à qui doit revenir le profit ?'),
               'Tx de marge'),
        C.sous('Investissement, consommation intermédiaire et placement',
               notion('L’investissement est l’achat de matériel de production pour une '
                      'durée de plus d’un an ; en deçà, il s’agit d’une consommation '
                      'intermédiaire, c’est-à-dire de biens transformés ou entièrement '
                      'consommés au cours du processus de production. '
                      'L’investissement matériel, mesuré par la FBCF, correspond à l’achat '
                      'de capital fixe ; l’investissement immatériel à l’achat d’actifs '
                      'incorporels comme les brevets, les licences ou la publicité.',
                      dist=('Investissement et placement',
                            'Le placement est l’achat d’un actif financier — action, '
                            'obligation — qui augmente le patrimoine financier de '
                            'l’entreprise ; l’investissement est un achat qui augmente '
                            'physiquement son stock de capital. Une entreprise qui '
                            'n’investit pas place.'),
                      ex='Une obligation est un titre de créance : en l’achetant, on prête '
                         'à une entreprise, un État ou une institution, qui s’engage à '
                         'verser des coupons puis à rembourser le capital à l’échéance. '
                         'Celui qui prête est créancier.'),
               'Investissement Achat de materiel'),
        C.sous('Qu’est-ce qui pousse à investir ?',
               notion('Trois raisons déterminent l’investissement, le profit étant un '
                      'préalable et une condition. La demande, dont l’indicateur est le '
                      'PIB : on investit surtout si la demande est forte. La rentabilité : '
                      'l’entreprise compare le rendement attendu au coût initial, en '
                      'tenant compte du risque. Les conditions de financement : niveau '
                      'd’épargne disponible, accès au crédit, taux d’intérêt.',
                      dist=('Demande attendue et demande constatée',
                            'Ce qui compte est la demande anticipée : carnet de commandes, '
                            'commandes futures, perspectives d’exportation. Si la demande '
                            'est faible, investir risquerait de créer des capacités de '
                            'production inutilisées.'),
                      ex='Le désaccord théorique porte sur la hiérarchie de ces raisons. '
                         'Dans les années 1940, la majorité des économistes font dépendre '
                         'l’investissement de la demande ; après le choc pétrolier de '
                         '1973, ceux qui raisonnent par l’offre placent le profit au cœur '
                         'de l’investissement.'),
               'Qu est ce qui pousse les agents economiques a investir'),
        C.sous('Multiplicateur, accélérateur et oscillateur',
               auteur('Keynes fait dépendre l’économie de la demande : le principe du '
                      'multiplicateur relie une variation de l’investissement à une '
                      'variation du revenu. Aftalion et Clark formulent le principe '
                      'inverse, l’accélérateur : une variation de la demande entraîne une '
                      'variation plus que proportionnelle de l’investissement.',
                      'Le raisonnement de l’accélérateur part du fait que les capacités de '
                      'production sont indivisibles : pour répondre à une hausse de la '
                      'demande, l’entreprise doit acquérir un équipement entier, ce qui '
                      'rend la hausse de l’investissement plus forte que celle de la '
                      'demande. Le multiplicateur fonctionne en sens inverse : avec une '
                      'propension à consommer de 0,8, une hausse de l’investissement '
                      'engendre une hausse du revenu de cinq fois son montant en économie '
                      'fermée, et de deux fois et demie en économie ouverte, les '
                      'importations constituant une fuite. L’oscillateur de Samuelson '
                      '(1939) combine les deux : la variation de l’investissement fait '
                      'varier le revenu, qui fait varier la demande, qui fait à nouveau '
                      'varier l’investissement.',
                      'L’investissement est à la fois un élément de la demande et un '
                      'élément de l’offre : c’est pourquoi il occupe une place centrale '
                      'dans l’analyse de la conjoncture, et c’est ce double statut qui '
                      'fonde l’oscillateur de Samuelson.',
                      pts=['Multiplicateur : Δ investissement → Δ revenu.',
                           'Accélérateur (Aftalion, Clark) : Δ demande → Δ '
                           'investissement.',
                           'Oscillateur de Samuelson (1939) : les deux se combinent.',
                           'Propension à consommer c = 0,8 : les ménages consomment 80 % '
                           'de leur revenu.']),
               'multiplicateur',
               schemas=['s2']),
    ))

# ======================================== 4. revenus et niveau de vie
C.zone('Revenu dispo Brut')
C.branche(
    'Du revenu au niveau de vie',
    partie(
        'Cette partie construit une chaîne de mesure : du revenu primaire au revenu '
        'disponible, puis au pouvoir d’achat, puis au niveau de vie par unité de '
        'consommation, et enfin au seuil de pauvreté. Chaque maillon corrige le '
        'précédent d’un biais précis.',
        ['Le revenu primaire et le revenu disponible brut viennent d’abord : ils '
         'distinguent ce qui est gagné de ce qui reste.',
         'Le pouvoir d’achat corrige ensuite l’effet des prix, ce qui conduit à l’étude '
         'de l’inflation.',
         'Le niveau de vie par unité de consommation corrige la taille du ménage.',
         'La pauvreté monétaire conclut, puisqu’elle se définit par rapport au revenu '
         'médian ainsi mesuré.']),
    'Revenu dispo Brut',
    schemas=['s3'],
    sous=(
        C.sous('Revenu primaire et revenu disponible brut',
               notion('Le revenu disponible brut est égal au revenu primaire, augmenté des '
                      'revenus secondaires et diminué des prélèvements obligatoires. Les '
                      'revenus primaires comprennent les salaires, les revenus du capital '
                      '— intérêts, dividendes, loyers perçus — et les autres revenus du '
                      'travail, comme ceux du travail indépendant. Les revenus secondaires '
                      'ou revenus de transfert sont distribués par l’État.',
                      dist=('Salaire net, salaire brut et salaire super-brut',
                            'Le salaire net est le salaire brut diminué des cotisations '
                            'salariales ; le salaire brut est le salaire super-brut, coût '
                            'total pour l’employeur, diminué des cotisations patronales. '
                            'La même rémunération s’énonce donc à trois niveaux selon le '
                            'point de vue adopté.'),
                      ex='Le revenu primaire le plus connu est le SMIC : une entreprise ne '
                         'peut pas rémunérer en dessous. Plus les salaires sont bas, plus '
                         'les cotisations sont faibles, ce qui allège le coût du travail, '
                         'mais peut inciter les employeurs à maintenir les rémunérations '
                         'au bas de l’échelle.',
                      note='Les revenus mixtes rémunèrent à la fois le travail et le '
                           'capital : c’est le cas des revenus d’un indépendant.'),
               'Revenu dispo Brut'),
        C.sous('Pouvoir d’achat, valeur et volume',
               notion('Le pouvoir d’achat est la quantité de biens et de services qu’un '
                      'revenu permet d’acquérir : on le calcule en divisant le revenu '
                      'nominal par l’indice des prix. Les grandeurs économiques peuvent '
                      'être exprimées en valeur courante, aux prix de l’année en cours, ou '
                      'en volume, à prix constants, en fixant une année de référence : on '
                      'déflate.',
                      dist=('Revenu nominal et revenu réel',
                            'Le revenu nominal est le montant perçu ; le revenu réel est '
                            'ce qu’il permet d’acheter. Si le salaire augmente de 2 % et '
                            'les prix de 3 %, le revenu nominal monte mais le pouvoir '
                            'd’achat baisse : seul le second énoncé est économiquement '
                            'significatif.'),
                      ex='Avec un revenu nominal de 1 000 € et un indice des prix de 110, '
                         'le revenu réel est de 1 000 / 110 × 100, soit 909 €.',
                      note='Les calculs d’évolution — taux de croissance, coefficient '
                           'multiplicateur, indice — s’appliquent aux revenus des ménages '
                           'comme à toute autre grandeur.'),
               'Pouvoir d achat'),
        C.sous('L’inflation et ses effets sur l’épargne',
               meca('L’inflation est l’augmentation du niveau général des prix, mesurée '
                    'par l’indice des prix à la consommation à partir d’un panier fixe de '
                    'biens, actualisé chaque année et appuyé sur le relevé de quelque '
                    '200 000 prix. Sa cause est que la demande augmente plus vite que '
                    'l’offre. Ses effets sur l’épargne sont ambivalents.',
                    [('Les prix montent : la valeur réelle du patrimoine monétaire '
                      'diminue.',
                      'Parce qu’une somme donnée permet d’acheter moins de biens '
                      'qu’auparavant.'),
                     ('Les ménages peuvent réagir en épargnant davantage.',
                      'Parce qu’ils cherchent à conserver la valeur de leur patrimoine : '
                      'c’est l’effet d’encaisse réelle, ou effet Pigou, qui réduit les '
                      'dépenses.'),
                     ('Ils peuvent au contraire réagir en consommant davantage.',
                      'Parce qu’il est préférable d’acheter avant que les prix ne montent '
                      'encore : c’est la fuite devant la monnaie.'),
                     ('En France, la vérification empirique favorise la première '
                      'réaction.',
                      'Parce que l’effet d’encaisse réelle y a été constaté plus '
                      'fréquemment que la fuite devant la monnaie.')],
                    'L’inflation agit donc sur la demande dans deux directions opposées, '
                    'et l’effet net est une question empirique, non théorique. C’est '
                    'pourquoi le cours tranche par l’observation : en France, l’effet '
                    'Pigou domine.',
                    hyp=['Si l’inflation est perçue comme durable, la fuite devant la '
                         'monnaie l’emporte : les agents anticipent une perte de valeur '
                         'continue.',
                         'Si elle est perçue comme passagère, l’effet d’encaisse réelle '
                         'domine : les agents reconstituent leur patrimoine en attendant '
                         'le retour à la normale.'],
                    note='Une inflation à deux chiffres est une hyperinflation ; une '
                         'baisse de l’inflation est une désinflation ; une baisse des prix '
                         'est une déflation. L’inflation sous-jacente exclut les éléments '
                         'volatils, énergie et alimentation, pour isoler la tendance.'),
               'inflation'),
        C.sous('Niveau de vie et unités de consommation',
               notion('Le niveau de vie rapporte le revenu disponible du ménage à sa '
                      'taille et à sa composition, au moyen des unités de consommation. '
                      'Cette correction permet de comparer les ménages entre eux, '
                      'puisqu’un couple avec trois enfants n’a pas les mêmes besoins '
                      'qu’une personne seule à revenu identique.',
                      dist=('Revenu disponible et niveau de vie',
                            'Le revenu disponible est une somme perçue par le ménage ; le '
                            'niveau de vie est ce revenu divisé par le nombre d’unités de '
                            'consommation. Comparer des revenus disponibles sans cette '
                            'division revient à traiter un ménage de cinq personnes comme '
                            'une personne seule.'),
                      ex='C’est en niveau de vie, et non en revenu, que l’INSEE mesure les '
                         'écarts : en 2023, après redistribution, l’écart est de quatre '
                         'fois, et 53 % des ménages sont bénéficiaires nets.'),
               'Unites de Consommation'),
        C.sous('La pauvreté monétaire : médiane et seuils',
               fait('Le revenu médian est le revenu tel que la moitié des ménages gagnent '
                    'plus et la moitié moins : il s’élève à 2 150 € en 2023. Le seuil de '
                    'pauvreté se calcule par rapport à lui, à 50 % — soit 1 073 €, et '
                    '5,4 millions de personnes pauvres — ou à 60 % selon la norme '
                    'européenne, soit 1 288 €. Le taux de pauvreté désigne la part de la '
                    'population sous ce seuil.',
                    'Le caractère relatif du seuil a une conséquence contre-intuitive que '
                    'le cours souligne : quand une population s’enrichit, le seuil de '
                    'pauvreté augmente mécaniquement, mais le nombre de pauvres ne diminue '
                    'pas forcément — si l’enrichissement ne touche que les plus aisés, le '
                    'seuil monte et le nombre de personnes situées en dessous peut '
                    'croître. Le seuil de richesse se définit symétriquement, à deux fois '
                    'le revenu médian.',
                    pts=['Revenu médian : 2 150 € en 2023.',
                         'Seuil à 50 % : 1 073 € et 5,4 millions de personnes.',
                         'Les 1 % les plus riches : 7 512 € par mois ; les 0,01 % : '
                         '70 000 €.',
                         'Le RSA assure un revenu minimum aux personnes sans emploi de '
                         'plus de 25 ans.'],
                    note='La mesure est donc relative, non absolue : elle dit une position '
                         'dans la distribution, pas un niveau de privation.'),
               'Revenu median',
               schemas=['s3']),
    ))

# ======================================== 5. consommation
C.zone('E La consommation Approche macro')
C.branche(
    'Les quatre théories de la consommation',
    partie(
        'La consommation est l’objet d’une énigme : Keynes prévoyait que la part du revenu '
        'consommée baisse quand le revenu augmente, et les observations d’après 1945 ne le '
        'confirment pas. Trois auteurs tentent successivement de résoudre cette '
        'contradiction.',
        ['Les notions de comptabilité nationale et la loi d’Engel viennent d’abord : '
         'elles décrivent la consommation avant de l’expliquer.',
         'Keynes pose ensuite la thèse du revenu courant, et l’énigme qu’elle laisse.',
         'Friedman, Duesenberry et Modigliani proposent alors trois réponses '
         'différentes : le revenu permanent, le revenu relatif, le cycle de vie.',
         'La comparaison des quatre modèles conclut : elles ne s’excluent pas, elles '
         'ajoutent chacune une variable que Keynes laissait de côté.']),
    'E La consommation Approche macro',
    schemas=['s4'],
    sous=(
        C.sous('Consommation finale, effective et loi d’Engel',
               notion('La consommation finale concerne les ménages et les administrations '
                      'publiques : c’est l’utilisation de biens et services à leur stade '
                      'final en vue de satisfaire directement les besoins. La '
                      'consommation effective est ce que les individus ont consommé quel '
                      'qu’en soit le financement. Selon Engel, la part des dépenses '
                      'alimentaires diminue lorsque le revenu augmente.',
                      dist=('Consommation finale et consommation effective',
                            'La consommation finale se lit du côté de celui qui paie ; la '
                            'consommation effective du côté de celui qui consomme. Les '
                            'services individualisables financés par les APU — santé, '
                            'éducation — figurent dans la consommation effective des '
                            'ménages sans être dans leur consommation finale.'),
                      ex='Le coefficient budgétaire est la part des dépenses consacrées à '
                         'un bien dans le total des dépenses de consommation : c’est lui '
                         'qui permet de vérifier la loi d’Engel, et de constater que la '
                         'structure de consommation change quand un pays s’enrichit.',
                      note='Les dépenses pré-engagées — logement, chauffage, assurances — '
                           'représentent 30 % du revenu disponible et tendent à '
                           'augmenter.'),
               'loi d Engel'),
        C.sous('Keynes : la consommation dépend du revenu courant',
               auteur('Pour Keynes, la consommation dépend du revenu courant, c’est-à-dire '
                      'du revenu disponible aujourd’hui, et non d’un revenu anticipé. '
                      'C’est la thèse de la Théorie générale de l’emploi, de l’intérêt et '
                      'de la monnaie (1936).',
                      'Keynes énonce la loi psychologique fondamentale : la consommation '
                      'augmente avec le revenu, mais à un rythme plus faible. Il en tire '
                      'deux grandeurs. La propension moyenne à consommer, C/Y, est '
                      'décroissante : plus le revenu augmente, plus la part consacrée à la '
                      'consommation diminue, et plus on épargne. La propension marginale à '
                      'consommer, ΔC/ΔY, est comprise entre 0 et 1 : d’un supplément de '
                      'revenu de 100, on ne consomme qu’une partie. L’épargne est donc un '
                      'résidu : la part du revenu qui n’est pas consommée. Cette '
                      'décroissance de la propension moyenne justifie l’intervention de '
                      'l’État pour maintenir l’équilibre économique.',
                      'La loi psychologique fondamentale sert à justifier l’intervention '
                      'publique : si la part consommée du revenu décroît quand le revenu '
                      's’élève, la demande globale ne suit pas spontanément la croissance '
                      'de la production, et l’État doit la soutenir.',
                      pts=['Théorie générale (1936) : la consommation dépend du revenu '
                           'courant.',
                           'Propension moyenne C/Y : décroissante.',
                           'Propension marginale ΔC/ΔY : comprise entre 0 et 1.'],
                      note='Les observations postérieures à 1945 montrent que C/Y reste '
                           'assez stable à long terme : c’est l’énigme que les trois '
                           'auteurs suivants cherchent à résoudre. Pour les keynésiens, le '
                           'taux d’intérêt est le prix de la renonciation à la liquidité ; '
                           'pour les classiques et Friedman, le prix de la renonciation à '
                           'la consommation.'),
               'Keynes la consommation depend du revenu courant',
               schemas=['s4']),
        C.sous('Friedman : le revenu permanent',
               auteur('Milton Friedman distingue, dans le revenu courant, un revenu '
                      'permanent — la partie stable, anticipée et durable — et un revenu '
                      'transitoire. La consommation dépend principalement du premier, et '
                      'non du revenu courant.',
                      'Friedman cherche explicitement à remettre en cause la justification '
                      'keynésienne de l’intervention publique. Son raisonnement est le '
                      'suivant : les ménages cherchent à lisser leur consommation dans le '
                      'temps, c’est-à-dire à maintenir un niveau de vie relativement '
                      'stable. Le revenu permanent est lié à la valeur actualisée des '
                      'revenus futurs anticipés : actualiser consiste à donner la valeur '
                      'actuelle d’une somme future compte tenu du taux d’intérêt, de sorte '
                      'qu’un capital rapportant 1 000 € dans un an au taux de 10 % vaut '
                      '909 € aujourd’hui. La consommation dépend donc de l’ensemble des '
                      'revenus anticipés. Cela explique pourquoi la consommation est plus '
                      'stable que le revenu : les ménages réagissent peu aux fluctuations '
                      'temporaires.',
                      'Si la consommation dépend du revenu permanent, une relance '
                      'temporaire du revenu n’a presque pas d’effet sur la consommation : '
                      'les ménages la traitent comme un revenu transitoire et l’épargnent. '
                      'C’est l’argument de Friedman contre la politique budgétaire de '
                      'soutien à la demande.',
                      pts=['Revenu permanent et revenu transitoire.',
                           'Valeur actualisée : K₁/(1 + r).',
                           'Les ménages lissent leur consommation dans le temps.']),
               'revenu permanent'),
        C.sous('Duesenberry : démonstration et cliquet',
               auteur('James Duesenberry publie en 1949 Income, Saving and the Theory of '
                      'Consumer Behavior. Il fait dépendre la consommation non seulement '
                      'du revenu, mais aussi de la position sociale des individus et de '
                      'leurs revenus passés, par deux effets : l’effet de démonstration et '
                      'l’effet de cliquet.',
                      'L’effet de démonstration part de l’idée que les individus comparent '
                      'leur niveau de vie à celui des autres et cherchent à imiter le mode '
                      'de consommation des groupes plus aisés : la consommation dépend du '
                      'revenu relatif, et non seulement du revenu absolu. Elle reste donc '
                      'élevée même quand les revenus stagnent, par un effet de boule de '
                      'neige. L’effet de cliquet part du constat que les ménages n’aiment '
                      'pas réduire leur niveau de consommation : habitués à un certain '
                      'train de vie, ils désépargnent ou s’endettent plutôt que de baisser '
                      'leurs dépenses. La consommation dépend alors du revenu le plus élevé '
                      'atteint dans le passé, et devient rigide à la baisse.',
                      'Pour Duesenberry, la consommation est influencée par les autres, par '
                      'l’effet de démonstration, et par le passé, par l’effet de cliquet : '
                      'elle ne s’ajuste donc pas mécaniquement aux variations du revenu '
                      'courant, ce qui contribue à la stabilité de la demande globale.',
                      pts=['Income, Saving and the Theory of Consumer Behavior (1949).',
                           'Effet de démonstration : la consommation dépend du revenu '
                           'relatif.',
                           'Effet de cliquet : la consommation est rigide à la baisse.']),
               'Duesenberry'),
        C.sous('Modigliani : le cycle de vie',
               auteur('Franco Modigliani introduit, à côté du revenu courant, le '
                      'patrimoine et l’âge comme variables explicatives de la '
                      'consommation : celle-ci doit être considérée dans le cadre du cycle '
                      'de vie de l’individu. Ses travaux s’étendent des années 1950 aux '
                      'années 1970.',
                      'Le point de départ est que le revenu est réparti de façon inégale '
                      'sur la durée de la vie. Jeunes, les salariés ont des revenus '
                      'faibles : la consommation dépasse le revenu et ils s’endettent, '
                      'leur patrimoine étant négatif. Pendant la vie active, le revenu '
                      'dépasse la consommation et ils épargnent, afin de ne pas voir leur '
                      'consommation baisser à la retraite. Retraités, ils désépargnent '
                      'pour maintenir leur niveau de vie. La consommation dépend donc du '
                      'revenu courant, mais aussi de la richesse et de l’âge. Modigliani '
                      'procède par micro-fondation : il étudie un individu type, puis '
                      'agrège ces comportements pour reconstituer le taux d’épargne global '
                      'et la formation du capital — là où Keynes refusait de relier '
                      'directement le comportement individuel à l’équilibre global.',
                      'Le modèle du cycle de vie est un pont entre Keynes et Friedman : il '
                      'complète Keynes en intégrant la richesse et l’âge, et rejoint '
                      'Friedman par la vision d’un individu rationnel qui lisse sa '
                      'consommation, en y ajoutant la dimension de l’âge, absente chez '
                      'Friedman. Modigliani appartient à l’école de la synthèse.',
                      pts=['Trois phases : endettement, épargne, désépargne.',
                           'Variables ajoutées : patrimoine et âge.',
                           'École de la synthèse : articulation du micro et du macro.'],
                      note='Trois critiques : le modèle suppose une retraite par '
                           'capitalisation, alors que l’Europe fonctionne par répartition ; '
                           'Piketty montre que la période décrite est une exception '
                           'historique et que l’héritage a retrouvé une place centrale ; '
                           'et l’accès au crédit des jeunes n’est pas garanti, notamment '
                           'lors des blocages du crédit bancaire.'),
               'MODIGLIANI',
               schemas=['s4']),
    ))

# ======================================== 6. État
C.zone('IV L etat ses fonctions et son financement')
C.branche(
    'L’État : fonctions, fiscalité et dette',
    partie(
        'Cette partie suit l’État dans trois temps : ce qu’il fait, comment il le '
        'finance, et ce qui arrive lorsque les recettes ne suffisent plus. Chaque temps '
        'bute sur une contrainte — le carré magique, le consentement à l’impôt, la charge '
        'de la dette.',
        ['Les fonctions de l’État viennent d’abord : Musgrave les énumère, Kaldor montre '
         'qu’elles ne peuvent être poursuivies simultanément.',
         'Les politiques publiques précisent ensuite les instruments.',
         'La crise de l’État-providence et la résistance à l’impôt expliquent pourquoi le '
         'financement devient problématique.',
         'La fiscalité, puis la dette publique concluent, en reliant la contrainte de '
         'financement aux solutions envisagées.']),
    'IV L etat ses fonctions et son financement',
    schemas=['s5', 's6'],
    sous=(
        C.sous('Musgrave : les trois fonctions de l’État',
               auteur('Richard Musgrave, dans sa Théorie des finances publiques (1959), '
                      'distingue trois fonctions de l’État-providence : l’allocation des '
                      'ressources, la stabilisation ou régulation, et la redistribution.',
                      'La fonction d’allocation répond au fait que certains biens ne sont '
                      'pas produits spontanément par le marché : l’État les fournit ou en '
                      'organise la production. La fonction de stabilisation répond aux '
                      'fluctuations de l’activité : l’État soutient ou freine la demande '
                      'selon la conjoncture. La fonction de redistribution répond à la '
                      'répartition primaire des revenus : l’État la corrige par les '
                      'prélèvements et les transferts. Les trois fonctions se heurtent '
                      'toutefois au carré magique de Kaldor, qui réunit croissance, plein '
                      'emploi, stabilité des prix et équilibre extérieur : atteindre les '
                      'quatre objectifs simultanément est impossible, ce qui impose des '
                      'arbitrages.',
                      'La typologie de Musgrave sert de plan tout fait pour une question '
                      'sur le rôle de l’État, à condition de l’articuler au carré magique '
                      'de Kaldor : les fonctions disent ce que l’État doit faire, le carré '
                      'magique dit pourquoi il ne peut pas tout faire en même temps.',
                      pts=['Théorie des finances publiques (1959) : allocation, '
                           'stabilisation, redistribution.',
                           'Carré magique de Kaldor : quatre objectifs incompatibles '
                           'simultanément.',
                           'Solde extérieur équilibré : balance des transactions courantes '
                           'rapportée au PIB.']),
               'Musgrave'),
        C.sous('Politiques conjoncturelles et structurelles',
               notion('Les politiques conjoncturelles agissent à court terme, par le '
                      'budget des administrations publiques — politique budgétaire — ou '
                      'par la création de monnaie — politique monétaire. Les politiques '
                      'structurelles agissent à long terme : politique de la concurrence, '
                      'politique fiscale, politique industrielle. L’articulation de la '
                      'politique budgétaire et de la politique monétaire s’appelle le '
                      'policy mix.',
                      dist=('Politique de relance et politique d’austérité',
                            'La relance augmente les dépenses publiques ou baisse les '
                            'prélèvements pour soutenir la demande ; l’austérité réduit '
                            'les dépenses, souvent avec des taux d’intérêt plus élevés, ce '
                            'qui réduit la demande. Les deux agissent sur le même levier, '
                            'en sens contraire.'),
                      ex='En récession, les dépenses des APU augmentent — plus '
                         'd’allocations chômage, plus de prestations sociales — tandis que '
                         'les recettes diminuent, la TVA et les cotisations rentrant moins '
                         'dans les caisses : c’est l’effet de ciseau, qui joue avant toute '
                         'décision politique.',
                      note='L’État peut y ajouter des mesures volontaristes : le plan '
                           'Biden de construction et de rénovation d’infrastructures en '
                           'est un exemple. Quand les dépenses publiques dépassent les '
                           'recettes, le déficit doit être financé par de la dette, donc '
                           'par l’émission d’obligations.'),
               'Politique d austerite'),
        C.sous('La crise de l’État-providence',
               auteur('Pierre Rosanvallon publie en 1981 La crise de l’État-providence. Il '
                      'y distingue trois crises simultanées : un problème de financement, '
                      'une crise d’efficacité et une crise de légitimité.',
                      'Le problème de financement vient de ce que les dépenses sociales '
                      'croissent plus vite que les recettes. La crise d’efficacité vient '
                      'de ce que la dépense ne produit pas les résultats attendus. La '
                      'crise de légitimité vient de ce que les contribuables, soumis à une '
                      'fiscalité élevée, se demandent à quoi sert de travailler si une '
                      'grande part de leur salaire part en impôts. La courbe de Laffer '
                      'prolonge ce raisonnement — trop d’impôt tue l’impôt — mais elle est '
                      'contestée : certains économistes lui reprochent de ne pas reposer '
                      'sur des faits empiriques, et des études montrent qu’à moyen terme '
                      'une hausse du taux d’imposition n’a pas l’effet annoncé, les agents '
                      'ne modifiant pas immédiatement leur comportement.',
                      'La crise de l’État-providence n’est donc pas seulement budgétaire : '
                      'elle est aussi une crise du consentement. C’est ce qui relie '
                      'Rosanvallon à l’étude de la fiscalité et aux travaux de Spire sur '
                      'la résistance à l’impôt.',
                      pts=['La crise de l’État-providence (1981) : financement, '
                           'efficacité, légitimité.',
                           'Courbe de Laffer : trop d’impôt tue l’impôt — thèse '
                           'contestée.']),
               'Rosanvallon'),
        C.sous('Qu’est-ce qu’un impôt juste ?',
               notion('Il existe deux grandes catégories d’impôts. L’impôt direct est payé '
                      'par le contribuable sur ses revenus ou son patrimoine ; l’impôt '
                      'indirect est perçu à l’occasion d’une transaction, le plus souvent '
                      'sous forme de TVA. Un impôt progressif est un impôt dont le taux '
                      'augmente avec le revenu ; un impôt dégressif, dont le taux diminue '
                      'quand le revenu augmente.',
                      dist=('Impôt progressif et impôt dégressif',
                            'L’impôt sur le revenu, dont le taux s’accroît par tranche, '
                            'est progressif et réduit les inégalités. La TVA pèse '
                            'proportionnellement plus sur les revenus faibles : elle est '
                            'dégressive dans ses effets, et c’est pourquoi le cours refuse '
                            'de la tenir pour un impôt juste.'),
                      ex='Le quotient familial — revenu imposable divisé par le nombre de '
                         'parts — rend l’impôt à la fois progressif, puisque plus on gagne '
                         'plus on paie, et équitable, puisqu’il tient compte de la taille '
                         'du ménage. Avec 40 000 € et quatre parts, le quotient est de '
                         '10 000 €.',
                      note='La France compte 483 taxes et impôts et 474 niches fiscales. '
                           'Une niche fiscale est un avantage fiscal réduisant l’impôt '
                           'sous conditions : le pacte Dutreil, qui exonère une grande '
                           'part des droits de succession sur une entreprise familiale, en '
                           'est un exemple. La fiscalité est aussi un levier '
                           'd’orientation : la TVA est de 5,5 % sur un soda acheté en '
                           'magasin et de 10 % s’il est consommé au restaurant.'),
               'Impot progressif'),
        C.sous('Spire : la résistance à l’impôt',
               auteur('Alexis Spire publie en 2018 Résistances à l’impôt, attachement à '
                      'l’État. Son idée principale est que les citoyens peuvent critiquer '
                      'ou contourner l’impôt tout en restant attachés à l’État et à ses '
                      'services publics.',
                      'Le raisonnement tient à un écart de perception. D’un côté, les '
                      'agents sont très sensibles au prélèvement : une hausse de l’impôt '
                      'sur le revenu réduit le salaire net, donc le revenu disponible, donc '
                      'la consommation ; une hausse des cotisations augmente le coût du '
                      'travail, ce qui peut se répercuter sur les prix et la '
                      'compétitivité. De l’autre, ils ignorent le coût de ce qu’ils '
                      'reçoivent : les exonérations fiscales représentaient 90 milliards '
                      'd’euros en 2017, et la valeur des services publics reçus est '
                      'rarement rapportée au revenu. Or, du point de vue de Spire, une '
                      'exonération et une aide représentent l’une comme l’autre une perte '
                      'pour l’État. Le consentement à l’impôt dépend alors de trois '
                      'perceptions : la justice du système, la visibilité des '
                      'contreparties, et l’efficacité de la dépense publique.',
                      'La notion de niveau de vie élargi, qui ajoute au revenu disponible '
                      'la valeur des services publics reçus, permet de formuler le '
                      'paradoxe : les inégalités réelles sont moins fortes que celles du '
                      'revenu monétaire, mais comme cet apport reste invisible, il ne nourrit '
                      'pas le consentement à l’impôt.',
                      pts=['Résistances à l’impôt, attachement à l’État (2018).',
                           'Exonérations fiscales : 90 milliards d’euros en 2017.',
                           'Après redistribution : écart de niveau de vie divisé par '
                           'quatre, 53 % de bénéficiaires nets.']),
               'Spire'),
        C.sous('La dette publique et la charge de la dette',
               meca('Les administrations publiques peuvent se financer par l’emprunt. La '
                    'dette publique est la somme de tous les emprunts réalisés par les '
                    'APU : un stock accumulé, d’environ 3 400 milliards d’euros en France, '
                    'soit à peu près 114 % du PIB. L’enchaînement qui la rend '
                    'problématique est le suivant.',
                    [('Les recettes publiques sont inférieures aux dépenses : il y a '
                      'déficit public.',
                      'Parce que le déficit public est le solde négatif entre recettes et '
                      'dépenses des APU sur une année.'),
                     ('Le déficit est financé par l’emprunt, donc par l’émission '
                      'd’obligations.',
                      'Parce qu’il faut bien couvrir la différence : la dette publique '
                      'sert à financer le déficit public.'),
                     ('L’emprunt doit être remboursé avec des intérêts : c’est le service '
                      'de la dette.',
                      'Parce que les créanciers exigent une rémunération, qui constitue la '
                      'charge de la dette et pèse sur le budget.'),
                     ('La charge augmente fortement avec la hausse des taux d’intérêt.',
                      'Parce que la dette se renouvelle en permanence — on roule la '
                      'dette — et chaque refinancement se fait au taux du moment : la '
                      'charge passe de 36,4 milliards en 2021 à 58 milliards en 2024.'),
                     ('Réduire la charge supposerait d’augmenter les impôts, ce que les '
                      'contribuables refusent.',
                      'Parce que la résistance à l’impôt limite la hausse des recettes : '
                      'le cours parle d’impasse.')],
                    'La dette publique est donc nécessaire pour financer l’action publique '
                    'et soutenir l’économie en période de crise, mais elle doit rester '
                    'soutenable, c’est-à-dire remboursable sans compromettre l’avenir '
                    'économique. Les traités européens encadrent d’ailleurs cet équilibre : '
                    'le Pacte de stabilité et de croissance fixe un déficit inférieur ou '
                    'égal à 3 % du PIB et une dette inférieure ou égale à 60 %.',
                    hyp=['Si le taux de croissance dépasse le taux d’intérêt, la dette '
                         'rapportée au PIB diminue sans effort budgétaire : la croissance '
                         'est la première des solutions examinées par le cours.',
                         'Si la note du pays se dégrade, les investisseurs exigent un '
                         'rendement plus élevé : la charge de la dette augmente, ce qui '
                         'aggrave le déficit qui l’avait créée.'],
                    pts=['Dette : environ 3 400 milliards d’euros, soit 114 % du PIB.',
                         'Charge de la dette : 39 milliards en 2019, 58 en 2024, 62 à 67 '
                         'en 2025.',
                         'Pacte de stabilité : déficit ≤ 3 % du PIB, dette ≤ 60 %.'],
                    note='La dette intérieure est détenue par des créanciers du pays, la '
                         'dette extérieure par des créanciers étrangers, qui peuvent '
                         'vendre leurs titres : le pays dépend alors des marchés '
                         'financiers. Le déficit budgétaire ne concerne que les '
                         'administrations publiques centrales, le déficit public tous '
                         'les APU.'),
               'dette publique',
               schemas=['s5', 's6']),
    ))

# ======================================== 7. PIB
C.zone('La mesure de la richesse nationale')
C.branche(
    'Mesurer la richesse : le PIB et ses limites',
    partie(
        'Le chapitre se clôt sur l’instrument de synthèse. Le PIB fournit une mesure de '
        'la richesse créée, à condition de distinguer valeur et volume, effectif et '
        'potentiel. Mais il laisse de côté des pans entiers de l’activité, ce que la '
        'comptabilité nationale tente désormais de corriger.',
        ['Les distinctions de mesure viennent d’abord : sans elles, aucune comparaison '
         'dans le temps n’est valide.',
         'Les limites du PIB suivent : travail domestique, économie non observée, '
         'externalités.',
         'Les tableaux de synthèse concluent : le TES et les trois approches du PIB '
         'montrent comment la comptabilité nationale boucle le circuit étudié au début du '
         'chapitre.']),
    'La mesure de la richesse nationale',
    schemas=['s7'],
    sous=(
        C.sous('Valeur et volume, effectif et potentiel',
               notion('La richesse se mesure comme un flux de revenu, à distinguer du '
                      'patrimoine, qui est un stock. Deux mises au point sont nécessaires : '
                      'le PIB en valeur est calculé aux prix courants, le PIB en volume à '
                      'prix constants, déflaté de l’inflation ; le PIB effectif est celui '
                      'que calcule la comptabilité nationale, le PIB potentiel celui que '
                      'l’économie pourrait atteindre en utilisant pleinement ses '
                      'capacités.',
                      dist=('PIB effectif et PIB potentiel',
                            'L’écart entre les deux est l’output gap. Lorsque la '
                            'croissance effective dépasse la croissance potentielle, '
                            'l’output gap est positif et signale une tension '
                            'inflationniste, les entreprises pouvant augmenter leurs prix '
                            'faute de capacités disponibles.'),
                      ex='Les opérations autorisées diffèrent selon la grandeur : sur les '
                         'taux de croissance on additionne et on soustrait, sur les '
                         'niveaux de PIB on multiplie et on divise.',
                      note='À côté du PIB, le RNB ajoute les revenus du capital et du '
                           'travail reçus du reste du monde et retire ceux qui y sont '
                           'versés : les deux grandeurs ne mesurent donc pas la même '
                           'chose.'),
               'PIB effectif'),
        C.sous('Les limites du PIB',
               fait('Le PIB ne compte pas tout. Le travail domestique représente en France '
                    'plus d’heures que le travail rémunéré, sans entrer dans le PIB. '
                    'L’économie non observée — activités dissimulées, évaluées à '
                    '37 milliards d’euros — est mal mesurée. Les externalités négatives ne '
                    'sont pas déduites : le produit intérieur net diminué du coût des '
                    'émissions de gaz à effet de serre serait inférieur d’environ 4 %.',
                    'Ces limites ne condamnent pas l’indicateur, elles en délimitent '
                    'l’usage : le PIB est utile pour la production marchande et incomplet '
                    'pour le bien-être. La comptabilité nationale cherche d’ailleurs à les '
                    'réduire : depuis 2014 elle s’efforce de mesurer l’économie domestique '
                    'sans l’intégrer, et depuis novembre 2024 l’INSEE publie les comptes de '
                    'la nation augmentée, qui intègrent une redistribution élargie.',
                    pts=['Travail domestique : plus d’heures que le travail rémunéré.',
                         'Activité dissimulée évaluée à 37 milliards d’euros.',
                         'Produit net corrigé des émissions : environ 4 % de moins.'],
                    note='L’INSEE évalue certains secteurs illicites sans considération de '
                         'moralité ni de légalité, afin de mieux approcher le PIB : '
                         'l’indicateur cherche l’exhaustivité économique, non '
                         'l’approbation.'),
               'travail domestique',
               schemas=['s7']),
        C.sous('Le TES et les trois approches du PIB',
               notion('Le tableau entrées-sorties relie les entrées et les sorties de '
                      'chaque secteur productif : chaque ligne représente la production '
                      'd’un secteur, chaque colonne la consommation d’un secteur, et le '
                      'total des entrées égale le total des sorties. L’INSEE établit les '
                      'comptes de la nation à partir de cinq grandes branches : '
                      'agriculture, industrie, construction, services principalement '
                      'marchands, services principalement non marchands.',
                      dist=('Les trois approches du PIB',
                            'Le PIB se mesure par l’offre, et l’on obtient la richesse '
                            'créée ; par la demande, et l’on obtient l’utilisation finale '
                            'de la production ; par les revenus, et l’on obtient la '
                            'distribution de cette richesse. Les trois donnent le même '
                            'total : c’est le bouclage comptable du circuit.'),
                      ex='Le TES permet de lire les interdépendances : si la construction '
                         'baisse, elle entraîne une baisse dans les matériaux, le '
                         'transport et les services financiers. Il mesure aussi la part '
                         'des importations utilisées dans la production française, donc la '
                         'dépendance du pays à l’étranger.'),
               'TES', depuis=733),
    ))

# ============================================================== schémas
C.schema('s1', 'Le circuit économique : qui verse quoi à qui', 'flux',
         flux([('Le flux principal : de la production aux revenus, et retour',
                [('Entreprises', 'production vendue', 'Ménages'),
                 ('Ménages', 'travail et capital', 'Entreprises'),
                 ('Entreprises', 'salaires, profits, loyers, intérêts', 'Ménages'),
                 ('Ménages', 'consommation finale', 'Entreprises')]),
               ('Le détour par l’État : prélever puis redistribuer',
                [('Ménages', 'impôts et cotisations', 'APU'),
                 ('Entreprises', 'impôts de production', 'APU'),
                 ('APU', 'prestations et subventions', 'Ménages'),
                 ('APU', 'services non marchands', 'Ménages')]),
               ('Le bouclage financier et extérieur',
                [('Ménages', 'épargne déposée', 'Sociétés financières'),
                 ('Sociétés financières', 'crédits et titres', 'Entreprises'),
                 ('Entreprises', 'exportations', 'Reste du monde'),
                 ('Reste du monde', 'importations', 'Ménages')])]),
         'Les trois parcours se superposent dans la même économie. Le premier fait tenir '
         'le circuit, le second le corrige par la redistribution, le troisième l’ouvre : '
         'l’épargne des uns finance l’investissement des autres, et une partie de la '
         'dépense fuit vers le reste du monde par les importations.',
         'circuit economique')

C.schema('s2', 'Multiplicateur et accélérateur : les deux sens du lien', 'chaine',
         chaine([
             ('L’investissement augmente, pour une raison quelconque',
              'Point de départ : une commande publique, une innovation, une baisse des '
              'taux.'),
             ('Le revenu augmente d’un montant plus grand que l’investissement',
              'Multiplicateur : avec une propension à consommer de 0,8, la hausse du '
              'revenu vaut cinq fois celle de l’investissement en économie fermée.'),
             ('Une partie du revenu nouveau est consommée',
              'Les ménages consomment 80 % de leur revenu : la dépense des uns devient le '
              'revenu des autres.'),
             ('La demande adressée aux entreprises augmente',
              'La consommation supplémentaire se traduit en commandes.'),
             ('L’investissement augmente plus que proportionnellement',
              'Accélérateur d’Aftalion et Clark : il faut acquérir un équipement entier '
              'pour répondre à une hausse même modeste de la demande.'),
             ('Le mouvement s’auto-entretient, puis se retourne',
              'Oscillateur de Samuelson (1939) : les deux principes combinés engendrent '
              'des fluctuations, car l’accélérateur joue aussi à la baisse.'),
         ]),
         'Lisez la chaîne comme un circuit fermé : les maillons 2 et 5 sont les deux '
         'principes, les maillons 3 et 4 le canal qui les relie. En économie ouverte, le '
         'multiplicateur tombe de 5 à 2,5, les importations constituant une fuite.',
         'Oscillateur de Samuelson')

C.schema('s3', 'Du revenu primaire au seuil de pauvreté', 'chaine',
         chaine([
             ('Revenu primaire : salaires, revenus du capital, revenus mixtes',
              'Ce que le ménage tire de sa participation à la production.'),
             ('Revenu disponible brut : + revenus secondaires − prélèvements',
              'On ajoute les transferts versés par l’État et l’on retire impôts et '
              'cotisations.'),
             ('Pouvoir d’achat : revenu nominal divisé par l’indice des prix',
              'On neutralise l’effet des prix, sans quoi une hausse nominale peut cacher '
              'une perte réelle.'),
             ('Niveau de vie : revenu disponible divisé par les unités de consommation',
              'On neutralise la taille et la composition du ménage, pour comparer des '
              'situations comparables.'),
             ('Revenu médian : le niveau de vie qui partage la population en deux',
              '2 150 € en 2023 : la moitié des ménages est au-dessus, la moitié en '
              'dessous.'),
             ('Seuil de pauvreté : 50 % ou 60 % du revenu médian',
              '1 073 € au seuil de 50 %, soit 5,4 millions de personnes ; 1 288 € au '
              'seuil européen de 60 %.'),
         ]),
         'Chaque maillon corrige un biais du précédent : les transferts, les prix, la '
         'composition du ménage. La conséquence est dans le dernier : le seuil étant '
         'relatif, un enrichissement qui ne touche que le haut de la distribution relève '
         'le seuil et peut augmenter le nombre de personnes situées en dessous.',
         'Revenu median')

C.schema('s4', 'Les quatre théories de la consommation', 'compare',
         compare(['Keynes', 'Friedman', 'Duesenberry', 'Modigliani'],
                 [('La consommation dépend de',
                   ['Le revenu courant', 'Le revenu permanent anticipé',
                    'Le revenu relatif et le revenu passé',
                    'Le revenu, le patrimoine et l’âge']),
                  ('Énigme résolue',
                   ['Aucune : il pose la loi psychologique fondamentale',
                    'La consommation est plus stable que le revenu',
                    'La propension moyenne reste stable dans le temps',
                    'La consommation varie selon la place dans le cycle de vie']),
                  ('Mécanisme central',
                   ['Propension moyenne décroissante',
                    'Lissage sur la valeur actualisée des revenus futurs',
                    'Effet de démonstration et effet de cliquet',
                    'Endettement, puis épargne, puis désépargne']),
                  ('Conséquence pour la politique économique',
                   ['Justifie le soutien public de la demande',
                    'Une relance temporaire est largement épargnée',
                    'La demande globale est stabilisée par le cliquet',
                    'Le taux d’épargne dépend de la structure par âge']),
                  ('Limite relevée par le cours',
                   ['C/Y reste stable après 1945',
                    'Suppose des anticipations fiables sur toute la vie',
                    'Difficile à mesurer : le revenu relatif est subjectif',
                    'Suppose la capitalisation, l’absence d’héritage, l’accès au crédit']),
                  ]),
         'Lisez la première ligne de gauche à droite : chaque auteur ajoute une variable '
         'que Keynes laissait de côté — le futur, les autres, le temps de la vie. La '
         'dernière ligne est l’antithèse d’une dissertation sur la consommation.',
         'Duesenberry')

C.schema('s5', 'L’effet de ciseau et la spirale de la dette', 'chaine',
         chaine([
             ('L’activité ralentit : la conjoncture se dégrade',
              'Point de départ : récession, crise, choc extérieur.'),
             ('Les dépenses publiques augmentent d’elles-mêmes',
              'Plus d’allocations chômage, plus de prestations sociales : les '
              'stabilisateurs jouent sans décision politique.'),
             ('Les recettes publiques diminuent d’elles-mêmes',
              'La consommation ralentit donc la TVA rentre moins, et les cotisations '
              'baissent avec l’emploi.'),
             ('Le déficit public se creuse : c’est l’effet de ciseau',
              'Les deux mouvements se combinent, dépenses en hausse et recettes en '
              'baisse.'),
             ('Le déficit est financé par l’émission d’obligations',
              'La dette publique sert à financer le déficit public, année après année.'),
             ('La charge de la dette augmente avec les taux',
              'La dette se roule en permanence : de 36,4 milliards en 2021 à 58 '
              'milliards en 2024.'),
             ('La hausse des impôts bute sur le refus des contribuables',
              'La résistance à l’impôt limite les recettes : le cours parle '
              'd’impasse.'),
         ]),
         'Les maillons 2 et 3 sont automatiques, les maillons 5 à 7 sont le piège. La '
         'leçon utile est que le déficit n’est pas seulement une décision : une partie se '
         'creuse mécaniquement quand l’activité ralentit.',
         'effet de ciseau')

C.schema('s6', 'Comment réduire une dette publique ?', 'arbre',
         arbre('Un État veut réduire sa dette publique : quelles voies s’offrent à lui, '
               'et à quel prix ?',
               [('Annuler la dette',
                 'Solution extrême, rarement appliquée : elle soulage le budget mais fait '
                 'perdre la confiance des créanciers et des investisseurs, avec un risque '
                 'd’isolement financier.'),
                ('Laisser agir l’inflation',
                 'L’inflation diminue la valeur réelle de la dette, puisque les prix '
                 'montent et que le montant dû reste nominalement fixe ; mais une '
                 'inflation trop forte déstabilise l’économie.'),
                ('Recourir au rachat de titres par la banque centrale',
                 'Le quantitative easing fait baisser les taux et soutient la liquidité, '
                 'ce qui facilite le refinancement ; mais il peut créer de nouveaux '
                 'déséquilibres.'),
                ('Lever un impôt exceptionnel',
                 'Une contribution ponctuelle augmente les recettes sans engagement '
                 'durable ; mais elle se heurte au consentement à l’impôt et à la '
                 'résistance des contribuables.'),
                ('Compter sur la croissance',
                 'Une croissance forte augmente les recettes fiscales et réduit le poids '
                 'de la dette rapportée au PIB : c’est la voie la moins coûteuse, mais '
                 'elle ne se décrète pas.')]),
         'Les quatre premières branches ont un coût immédiat identifiable ; la cinquième '
         'n’en a pas, mais ne se décide pas. C’est la structure la plus sûre pour traiter '
         'un sujet du type « la dette publique est-elle soutenable ? ».',
         'Les solutions a l endettement public')

C.schema('s7', 'Ce que le PIB compte, et ce qu’il laisse de côté', 'compare',
         compare(['Compté dans le PIB', 'Laissé de côté'],
                 [('Production',
                   ['Production marchande et services non marchands',
                    'Travail domestique : plus d’heures que le travail rémunéré']),
                  ('Activités non déclarées',
                   ['Estimations de l’économie souterraine intégrées par l’INSEE',
                    'Activité dissimulée mal mesurée, évaluée à 37 milliards d’euros']),
                  ('Coûts environnementaux',
                   ['Aucune déduction dans le PIB',
                    'Externalités négatives : environ 4 % de moins si l’on déduit les '
                    'émissions']),
                  ('Bien-être',
                   ['Approché seulement par le PIB par habitant',
                    'Niveau de vie élargi et services publics reçus']),
                  ('Correctifs en cours',
                   ['Comptes de la nation augmentée depuis novembre 2024',
                    'Mesure de l’économie domestique tentée depuis 2014, sans '
                    'intégration']),
                  ]),
         'La colonne de droite ne disqualifie pas le PIB : elle dit à quelles questions il '
         'ne répond pas. La dernière ligne est la plus utile en dissertation, parce '
         'qu’elle montre que la comptabilité nationale a elle-même entrepris de combler '
         'ces manques.',
         'Les limites du PIB')
