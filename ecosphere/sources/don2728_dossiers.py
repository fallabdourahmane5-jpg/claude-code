# -*- coding: utf-8 -*-
"""« Autour d'une notion » : mise a jour des dossiers existants par les
chapitres 7 et 8 de deuxieme annee.

Aucun dossier nouveau n'est cree : seuls les dossiers dont l'analyse mobilise
reellement l'un des deux chapitres sont completes. Pour chacun : les chapitres
a ajouter dans les liens, et les idees que le document de cours justifie.

Format d'une entree :
  'cle-du-dossier': {
     'ch':    [27] ou [28] ou [27, 28],
     'mec':   [(titre, explication), ...],
     'aut':   [(nom, idee, portee), ...],
     'args':  [(argument, condition, limite), ...],
     'faits': [(fait, portee), ...],
     'diss':  [(question, formulation), ...],
  }
"""

MAJ = {}


def d(cle, ch, mec=None, aut=None, args=None, faits=None, diss=None):
    MAJ[cle] = {
        'ch': ch,
        'mec': [{'t': t, 'e': e} for (t, e) in (mec or [])],
        'aut': [{'n': n, 'i': i, 'p': p} for (n, i, p) in (aut or [])],
        'args': [{'a': a, 'cond': c, 'lim': l} for (a, c, l) in (args or [])],
        'faits': [{'f': f, 'p': p} for (f, p) in (faits or [])],
        'diss': [{'q': q, 'f': f} for (q, f) in (diss or [])],
    }


# ======================================================= ensemble 3 : développement
d('n3-cercle-vicieux', [28],
  mec=[("Du cercle vicieux de la pauvreté à l’épargne extérieure",
        "Une épargne intérieure trop faible limite l’investissement, donc la production future, donc l’épargne disponible : la pauvreté s’auto-entretient. L’accès aux capitaux internationaux permet de rompre cette boucle, puisqu’un pays peut investir plus qu’il n’épargne et couvrir l’écart par le reste du monde — mais il contracte alors une dette dont la devise et la maturité commandent le risque.")],
  faits=[("Dans les années 1960, la Corée du Sud dispose d’une épargne domestique inférieure à 10 % du PIB et emprunte chaque année l’équivalent d’environ 10 % de son PIB à l’extérieur ; sa croissance rapide fait ensuite diminuer son ratio d’endettement.",
          "La démonstration est double : l’épargne extérieure peut financer le décollage, et l’endettement n’est pas un piège en soi dès lors que les fonds financent un investissement productif.")])

d('n3-consensus', [28],
  mec=[("Du Consensus de Washington à la réhabilitation des contrôles de capitaux",
        "Les recommandations réunies sous ce nom ont orienté les programmes vers la libéralisation des mouvements de capitaux, jugés favorables à l’allocation de l’épargne. Les travaux récents ont rouvert le dossier : les contrôles ciblés y retrouvent le statut d’instrument prudentiel, non celui d’un archaïsme.")],
  aut=[("John Williamson",
        "Le Consensus de Washington désigne un ensemble de recommandations élaborées en 1989 à propos de l’Amérique latine, puis l’orientation des programmes de libéralisation de cette période.",
        "Le cours insiste sur la distinction : le terme désigne d’abord une liste de recommandations, et seulement ensuite une doctrine attribuée aux institutions internationales."),
       ("Gita Gopinath",
        "En 2019, elle soutient que des contrôles ciblés sur les flux de capitaux peuvent servir d’instrument prudentiel lorsque des financements étrangers trop faciles encouragent l’endettement.",
        "L’argument n’est pas protectionniste mais préventif : il porte sur l’accumulation de dettes courtes et en devises, non sur l’ouverture elle-même.")])

d('n3-ajustement', [28],
  mec=[("Trois problèmes, trois réponses — et le risque de les confondre",
        "Un manque temporaire de devises appelle une liquidité de court terme ; une dette insoutenable appelle une restructuration ; une fragilité persistante appelle des réformes de structure. Prêter à un débiteur insolvable ne fait que reporter le problème, puisque la solvabilité dépend du coût du nouveau financement et du traitement de la dette existante.")],
  args=[("Le rythme de l’ajustement détermine ses effets autant que son contenu : en pleine récession, une hausse rapide des impôts ou une baisse des dépenses comprime la demande et aggrave la contraction.",
         "Il faut que l’économie soit effectivement en récession et que la demande intérieure pèse dans l’activité.",
         "Le cours rappelle que les réformes demandées — base fiscale, supervision bancaire, transparence des comptes, filet de protection sociale — peuvent être justifiées sur le fond : c’est le calibrage qui est contesté par Krugman et Stiglitz à propos de 1997-1998.")])

d('n3-dependance', [28],
  mec=[("Deux dépendances distinctes : la devise et les créanciers",
        "La dépendance monétaire joue lorsque la dette est libellée en devise étrangère : une baisse de la monnaie nationale augmente mécaniquement le coût du remboursement. La dépendance envers les créanciers joue par la conditionnalité et par le moment du refinancement. Les deux peuvent se cumuler, mais elles ne se confondent pas : la résidence des créanciers et la devise de la dette sont deux questions séparées.")],
  faits=[("Le Sri Lanka suspend en avril 2022 les paiements sur une partie de sa dette extérieure, les seuls intérêts absorbant plus de 70 % de ses recettes publiques ; en Afrique subsaharienne, le service de la dette atteint environ 20 % des dépenses publiques dans près de la moitié des pays.",
          "La contrainte n’est pas abstraite : elle évince les dépenses publiques ordinaires, ce qui prive l’État de tout arbitrage budgétaire.")])

# ======================================================= ensemble 4 : environnement
d('n4-transition', [28],
  mec=[("Un problème d’allocation avant d’être un problème de volume",
        "Les coûts de la transition sont immédiats et ses bénéfices différés, ce qui écarte des projets pourtant rentables à long terme. Le volume d’épargne mondial n’est pas la contrainte première : ce sont l’horizon des investisseurs, le décalage entre les besoins d’investissement et les ressources mobilisées, et des externalités telles qu’une partie des bénéfices revient à la collectivité sans être rémunérée par le marché.")],
  args=[("Les dispositifs publics corrigent l’allocation sans remplacer le marché : le financement public raisonne à horizon long et prend en compte les retombées collectives, le prêt bonifié accorde un taux préférentiel à une activité que l’on veut favoriser, et l’obligation verte affecte les fonds levés à des projets présentant un bénéfice environnemental.",
         "Il faut que les critères de ce qui est « vert » soient crédibles : la Banque de France souligne l’importance de critères transparents et de la traçabilité des fonds.",
         "Aucun de ces instruments ne crée d’épargne : ils déplacent le risque vers la collectivité, ce qui suppose d’assumer le coût budgétaire correspondant.")])

# ======================================================= ensemble 6 : défaillances
d('n6-alea-moral', [28],
  mec=[("L’aléa moral des établissements systémiques",
        "La concentration bancaire fait apparaître des établissements dont la défaillance menacerait le système entier, par leur taille, leurs interconnexions ou l’irremplaçabilité de leurs services. La protection implicite qui en découle modifie leur comportement : un agent qui ne supporte qu’une partie des conséquences de ses décisions prend davantage de risques.")],
  faits=[("La crise de la dette mexicaine de 1982, sous la présidence de Paul Volcker à la Réserve fédérale, illustre l’enchaînement : des créances concentrées sur quelques grandes banques rendent leur sauvetage difficilement évitable.",
          "L’aléa moral n’est donc pas une hypothèse théorique : il se déduit de la structure même de l’exposition des créanciers.")])

# ======================================================= ensemble 8 : entreprise
d('n8-valeur-actionnariale', [28],
  mec=[("Piloter l’entreprise par une anticipation",
        "La valeur actionnariale désigne une gestion orientée vers la valeur créée pour les actionnaires, mesurée par le cours de l’action et les dividendes. Or la valeur d’un actif financier dépend des revenus futurs attendus : gouverner par le cours revient donc à piloter l’entreprise par une anticipation, sensible à toute révision et amplifiée par le crédit.")],
  aut=[("Pierre-Noël Giraud",
        "La valeur d’un actif financier est fondée sur les revenus futurs attendus : un changement d’anticipations la modifie rapidement, et le crédit amplifie cette variation.",
        "L’argument relie la gouvernance à l’instabilité : le critère retenu pour décider est lui-même une grandeur volatile.")])

d('n8-financiarisation', [28],
  mec=[("Le déplacement de l’horizon plutôt que du volume",
        "Le décloisonnement a fait coexister financement direct et financement intermédié, et un même placement peut combiner une obligation, une devise et un dérivé. Ce qui change pour l’entreprise n’est pas le volume disponible mais le profil de ses apporteurs : la stabilité d’un financement dépend de l’horizon et de la stratégie de l’investisseur, non du montant apporté.")],
  faits=[("Les ETF indiciels dépassent 15 000 milliards de dollars d’actifs en 2025 ; on recense environ 30 000 hedge funds fin 2022, dont plus de 65 % aux États-Unis, pour plus de 5 000 milliards de dollars d’actifs fin 2024.",
          "La composition des détenteurs s’est modifiée au profit d’acteurs dont l’horizon est plus court, ce qui pèse sur les décisions d’investissement des entreprises financées.")])

d('n8-capitalisme-actionnarial', [28],
  aut=[("Henri Bourguinat",
        "Trois stades se succèdent : économie internationale d’endettement, où les grandes banques prêtent au-delà des frontières ; économie internationale de marchés financiers, où entreprises et États émettent des titres ; économie internationale de spéculation, où les opérateurs prennent position sur les prix futurs.",
        "La périodisation donne une colonne vertébrale historique à la notion : le capitalisme actionnarial correspond au passage du deuxième au troisième stade."),
       ("Dominique Plihon",
        "Son analyse de 2025 porte sur la place prise par les acteurs financiers dans les décisions productives.",
        "Elle prolonge Bourguinat en déplaçant la question de la forme des financements vers le pouvoir de ceux qui les apportent.")])

# ======================================================= ensemble 11 : monnaie
d('n11-fonctions-monnaie', [27],
  mec=[("Les trois fonctions à l’échelle internationale",
        "Une monnaie internationale remplit les trois fonctions monétaires hors de son espace d’émission : unité de compte, en servant à facturer les échanges ; intermédiaire des échanges, en servant de véhicule entre deux monnaies tierces ; réserve de valeur, en étant détenue par les banques centrales et les investisseurs. Une monnaie peut remplir l’une sans les autres : seul le dollar les cumule aujourd’hui.")],
  faits=[("Le dollar intervient dans environ 88 % des transactions du marché des changes, chaque opération comptant deux monnaies.",
          "Le chiffre mesure la fonction de véhicule : passer d’une monnaie tierce à une autre coûte souvent moins cher en deux étapes via le dollar qu’en une seule.")])

d('n11-confiance', [27],
  mec=[("La confiance comme condition d’une monnaie internationale",
        "Aucune règle n’oblige un acteur privé à utiliser une monnaie plutôt qu’une autre : la domination d’une monnaie repose sur des usages et sur la confiance dans la valeur future de l’actif de réserve. Aglietta et Coudert en dégagent les quatre conditions essentielles : la pleine convertibilité, la taille et la puissance de l’économie émettrice, la profondeur et la liquidité de ses marchés financiers, et la confiance économique, institutionnelle et politique. Chacune peut être entamée.")],
  args=[("La confiance accordée à une monnaie internationale est auto-entretenue par les externalités de réseau : plus une monnaie est utilisée, plus son usage est avantageux, ce qui rend son remplacement coûteux même lorsque ses fondamentaux se dégradent.",
         "Il faut que l’usage soit effectivement répandu sur les trois fonctions, et non sur une seule.",
         "Cette inertie protège l’émetteur à court terme, mais elle n’est pas une garantie : la livre sterling a perdu son rang au cours du XXe siècle.")])

d('n11-independance-bc', [27],
  mec=[("L’indépendance comme support de l’actif de réserve",
        "La valeur d’un actif de réserve dépend de l’anticipation que l’émetteur ne le dépréciera pas pour alléger sa dette. L’indépendance de la banque centrale est donc un argument monétaire international et pas seulement interne : une mise en cause de cette indépendance affecte directement la demande mondiale d’actifs libellés dans cette monnaie.")])

d('n11-preteur-dernier-ressort', [27, 28],
  mec=[("Un prêteur en dernier ressort international de fait",
        "Aucune institution n’exerce formellement cette fonction à l’échelle mondiale. Elle est assurée de fait par l’émetteur de la monnaie clé : lors de la crise de 2008-2009, les lignes de swap de la Réserve fédérale ont fourni des dollars à d’autres banques centrales. Le dispositif est efficace mais discrétionnaire et sélectif : il dépend d’une décision, non d’un droit.")],
  faits=[("Le filet de sécurité financier international comporte quatre niveaux : réserves nationales, swaps et prêts bilatéraux, accords régionaux comme le Mécanisme européen de stabilité, prêts du FMI et allocations de droits de tirage spéciaux.",
          "L’empilement de ces niveaux explique que la réponse à une crise dépende autant de l’accès à un swap que de la qualité du dossier présenté au FMI.")])

# ======================================================= ensemble 12 : financement
d('n12-besoin-capacite', [28],
  mec=[("Du besoin de financement au solde courant",
        "Dans le cadre simplifié, CC = S − I : un déficit courant signifie que l’investissement national excède l’épargne nationale. La décomposition X − M = (S − I) + (T − G) montre que le solde de la nation est la somme de celui des agents privés et de celui des administrations publiques — d’où la possibilité d’un déficit public coexistant avec un excédent courant.")],
  faits=[("La Chine, l’Allemagne et le Danemark ont connu selon les périodes un déficit public et un excédent courant simultanés.",
          "Le fait invalide l’erreur de raisonnement la plus fréquente, qui consiste à déduire le solde extérieur du solde budgétaire.")])

d('n12-autofinancement', [28],
  mec=[("La limite de l’autofinancement comme origine du besoin de financement",
        "L’autofinancement est le financement d’un investissement par les ressources dégagées et conservées : il suppose une épargne préalable. Sa limite est explicite : un projet peut être rentable et rester hors de portée si l’entreprise manque de ressources internes — ce qui rend le crédit et les marchés nécessaires, et non seulement commodes.")])

d('n12-financement-direct-indirect', [28],
  mec=[("Deux circuits que le décloisonnement a rapprochés",
        "Le financement direct met en relation l’émetteur et l’investisseur, sur le marché primaire pour les titres nouveaux et sur le marché secondaire pour les titres existants. Le financement intermédié passe par une banque qui collecte des dépôts et accorde des crédits, exerçant la transformation de maturité. L’opposition héritée des années 1980 a cédé devant la coexistence et la combinaison des deux circuits.")],
  args=[("Un même placement peut associer une obligation, une devise et un dérivé : la frontière entre les deux circuits est devenue analytique plutôt qu’institutionnelle.",
         "Il faut raisonner sur les fonctions exercées — transformation de maturité, de liquidité, levier — et non sur le statut de l’intervenant.",
         "Le constat a une portée réglementaire : réguler par statut, comme le font les règles de Bâle, laisse hors champ des activités équivalentes exercées ailleurs.")])

d('n12-intermediation', [28],
  mec=[("L’intermédiation financière non bancaire",
        "La notion recouvre les activités de collecte, de placement et d’octroi de financements exercées par des acteurs extérieurs au système bancaire traditionnel : assureurs et fonds de pension, fonds monétaires et obligataires, fonds cotés, hedge funds, fonds de capital-risque et immobiliers, organismes de titrisation. Elle est associée à l’ancienne appellation de shadow banking.")],
  faits=[("En 2024, cette intermédiation représente 256 800 milliards de dollars sur 503 700 milliards d’actifs financiers, soit environ 51 % du total au sens large, les seuls « autres intermédiaires financiers » comptant pour 169 400 milliards.",
          "Une majorité des actifs financiers mondiaux est donc portée par des acteurs que les règles de Bâle ne visent pas, ce qui déplace la question du risque systémique.")])

d('n12-desintermediation', [28],
  mec=[("Un déplacement plutôt qu’un retrait",
        "La part des banques dans le financement a reculé, mais les fonctions bancaires n’ont pas disparu : elles sont exercées ailleurs. Transformation de maturité, transformation de liquidité et effet de levier se retrouvent chez les intermédiaires non bancaires, et c’est précisément cette continuité fonctionnelle qui rend le risque difficile à suivre.")],
  args=[("La désintermédiation n’a pas réduit l’exposition des banques : une opération réalisée hors du système bancaire expose malgré tout les banques qui prêtent au fonds, détiennent ses titres ou lui vendent des dérivés.",
         "Il faut reconstituer les expositions croisées, ce que le cours identifie comme la première difficulté de la régulation.",
         "Le cours cite un ordre de grandeur indicatif d’environ 20 % pour les expositions bancaires considérées : l’interconnexion est réelle sans être totale.")])

d('n12-actions-obligations', [28],
  mec=[("Le choix du titre comme choix de risque",
        "Une obligation donne droit à des paiements contractuels, une action à une part du résultat : le premier titre expose au défaut, le second à la variation de la valeur anticipée. Pour l’émetteur, la différence porte sur la contrainte de remboursement ; pour le détenteur, sur le rang en cas de difficulté.")],
  faits=[("Entre 2000 et 2024, la dette intérieure des États émergents prend davantage de place par rapport à leur dette extérieure.",
          "Le déplacement réduit le risque de change — une dépréciation n’augmente pas mécaniquement le montant dû — mais sa portée dépend de la profondeur du marché intérieur et de l’exposition des banques à leur État.")])

d('n12-marches-financiers', [28],
  mec=[("Cinq fonctions, dont la liquidité",
        "Les marchés financent les émetteurs, fournissent de l’information par les prix, organisent la liquidité en permettant de vendre un titre sans attendre son échéance, permettent la diversification, et transfèrent le risque par les dérivés. La liquidité est celle qui abaisse le coût du financement : un investisseur accepte un rendement moindre s’il peut sortir.")],
  faits=[("Les États-Unis représentent environ la moitié de la capitalisation boursière mondiale en 2025, avec une capitalisation supérieure à 200 % du PIB contre moins de 100 % en Europe.",
          "La profondeur des marchés est elle-même un déterminant de l’allocation : l’épargne mondiale se dirige vers les places où elle peut ressortir.")])

d('n12-allocation-epargne', [28],
  mec=[("Le paradoxe de Lucas",
        "Les rendements marginaux décroissants veulent que le capital soit plus productif là où il est rare : il devrait donc circuler des pays riches vers les pays pauvres. Robert Lucas constate en 1990 que les flux observés sont très inférieurs à cette prédiction. Les explications renvoient au risque institutionnel, à la qualité du capital humain et aux infrastructures, que le rendement attendu ne compense pas.")],
  aut=[("Robert Lucas",
        "En 1990, il met en évidence l’écart entre les flux de capitaux prédits par le raisonnement néoclassique et ceux que l’on observe vers les pays pauvres.",
        "Le résultat sépare deux propriétés souvent confondues : un marché peut refléter l’information disponible sans pour autant orienter l’épargne vers les projets socialement les plus utiles.")],
  diss=[("Sujet du type « La finance favorise-t-elle la croissance ? »",
         "La réponse exige de distinguer efficience informationnelle et optimalité de l’allocation : le prix dit l’information disponible, non l’utilité sociale du projet. Le paradoxe de Lucas et les difficultés propres au financement de l’innovation fournissent les deux contre-exemples décisifs.")])

d('n12-diversification', [28],
  mec=[("Diversifier, c’est combiner des risques imparfaitement corrélés",
        "La diversification consiste à combiner des actifs dont les rendements ne varient pas ensemble, afin de réduire l’exposition à une entreprise, un secteur ou un pays. Elle ne supprime pas le risque de marché : lorsque les corrélations augmentent dans une crise, la protection qu’elle offre s’affaiblit au moment où elle serait la plus utile.")],
  faits=[("Les ETF indiciels permettent cette diversification à faible coût et dépassent 15 000 milliards de dollars d’actifs en 2025.",
          "L’instrument a démocratisé la diversification, mais il concentre aussi les flux sur les mêmes indices, donc sur les mêmes titres.")])

d('n12-efficience', [28],
  mec=[("Efficience informationnelle, et non optimalité",
        "Au sens d’Eugene Fama, un marché est efficient sur le plan informationnel lorsque les prix reflètent l’information disponible, de sorte qu’il est difficile d’obtenir un rendement supérieur en exploitant cette information. La propriété porte sur l’information, pas sur l’utilité sociale : un marché efficient peut parfaitement orienter l’épargne vers les actifs les plus liquides plutôt que vers les projets les plus productifs.")],
  aut=[("Eugene Fama",
        "Les prix reflètent l’information disponible : il est difficile d’obtenir un rendement supérieur en exploitant cette information.",
        "La formulation est négative — difficile de battre le marché — et c’est ce qui en fait une propriété testable, distincte de toute affirmation sur l’allocation optimale."),
       ("Pierre-Noël Giraud",
        "Dans Le Commerce des promesses, la valeur d’un actif financier dépend des revenus futurs attendus : lorsque les anticipations changent, cette valeur peut se modifier rapidement.",
        "L’efficience informationnelle n’est donc pas contredite par l’instabilité : le prix intègre bien l’information disponible, mais l’objet évalué est une anticipation, et le crédit amplifie la variation lorsqu’il finance des positions plus importantes que les fonds propres.")])

d('n12-speculation', [28],
  mec=[("Le levier comme amplificateur",
        "La spéculation consiste à prendre position sur le prix futur d’un actif. Ce qui en fait un enjeu de stabilité n’est pas l’intention mais l’instrument : l’emprunt et certains produits dérivés permettent une exposition supérieure au capital engagé, de sorte que les pertes sont amplifiées autant que les gains. La vente à découvert et les dérivés élargissent encore l’éventail des positions possibles.")],
  aut=[("Henri Bourguinat",
        "Le troisième stade qu’il distingue est celui d’une économie internationale de spéculation, où les opérateurs prennent position sur les prix futurs, parfois en s’endettant.",
        "Le stade n’est pas un jugement moral mais une description : il se reconnaît au poids du levier, des dérivés et des retournements de flux de portefeuille.")])

d('n12-bulles', [28],
  mec=[("La bulle spéculative et la spéculation à crédit",
        "Le cours définit la bulle spéculative par son mécanisme : les anticipations de profits futurs peuvent devenir excessivement optimistes et pousser le cours à des niveaux difficiles à justifier. Le crédit en est l’accélérateur : une anticipation de gains conduit à emprunter pour prendre une position plus importante que les fonds propres disponibles, ce qui amplifie la hausse puis la chute.")],
  aut=[("Pierre-Noël Giraud",
        "Dans Le Commerce des promesses, la valeur d’un actif financier dépend des revenus futurs attendus ; lorsque les anticipations changent, elle se modifie rapidement, et le crédit amplifie cette variation.",
        "La bulle n’exige donc aucune irrationalité : elle découle de la nature de l’objet évalué, une promesse de revenus futurs, et du levier qui finance les positions.")],
  faits=[("Après les accords du Plaza de 1985, l’appréciation du yen conduit le Japon à baisser ses taux pour soutenir l’activité : l’expansion du crédit alimente une bulle immobilière et boursière, qui éclate au début des années 1990. Aux États-Unis, l’éclatement de la bulle Internet à partir de 2000 est suivi de nouvelles entrées de capitaux, de conditions de financement favorables et d’une montée de l’endettement privé et du crédit immobilier, jusqu’à la crise des subprimes puis à celle de 2008.",
          "Les deux épisodes montrent la même séquence : une politique monétaire accommodante ou des entrées de capitaux abondantes financent la position, et c’est le crédit — non l’erreur d’un investisseur isolé — qui donne à la bulle son ampleur.")])

d('n12-financiarisation', [28],
  mec=[("La procyclicité du crédit",
        "L’accélérateur financier rend la finance procyclique : en expansion, les prêteurs desserrent leurs conditions ; au retournement, ils les durcissent au moment où le besoin est le plus grand. Un comportement procyclique accentue les phases du cycle, à l’inverse d’une politique contracyclique qui cherche à les limiter — la procyclicité résulte donc d’un cadre réglementaire, non d’une fatalité.")],
  faits=[("Dans les économies émergentes, les intermédiaires financiers non bancaires réalisent environ 80 % des entrées de capitaux de portefeuille dans le périmètre considéré.",
          "La composition des flux explique la rapidité des retournements contemporains : le poids des investisseurs de long terme a reculé au profit d’acteurs dont l’horizon est plus court.")])

d('n12-finance-croissance', [28],
  mec=[("Pourquoi l’innovation est difficile à financer",
        "Quatre caractéristiques se cumulent : des montants élevés, qui créent un décalage entre les besoins d’investissement et les ressources mobilisées ; des délais longs, les innovations radicales demandant parfois plusieurs années avant de dégager un rendement ; le peu de revenus établis et de garanties dont disposent les start-up ; et des externalités, une partie des bénéfices revenant à la collectivité sans être rémunérée par le marché. Le rendement privé est donc inférieur au rendement social, et des projets socialement rentables restent sans financement privé.")],
  args=[("Le crédit n’est pas seulement un transfert d’épargne : il donne à l’entrepreneur les moyens d’introduire de nouvelles combinaisons productives, ce qui fait agir la monnaie sur la production.",
         "Il faut que les banques acceptent de prêter sur un projet sans historique de revenus, ce qui est précisément la difficulté.",
         "La thèse s’oppose à la neutralité monétaire du raisonnement classique : elle est empiriquement nécessaire, puisqu’une jeune entreprise sans revenus ni garanties ne peut autofinancer son projet.")],
  diss=[("Sujet du type « Pourquoi l’innovation est-elle difficile à financer ? »",
         "Le plan le plus solide part des quatre caractéristiques du projet innovant, montre ensuite que le marché y répond partiellement par le capital-risque et la diversification, puis conclut sur les deux financements complémentaires que le cours désigne — le financement public, à horizon long et attentif aux retombées collectives, et le capital-risque, par prise de participation dans de jeunes entreprises — auxquels s’ajoute le prêt bonifié.")])

d('n12-regulation-financiere', [28],
  mec=[("Trois difficultés propres à la régulation financière",
        "Localiser les risques d’abord, car une perte se diffuse bien au-delà des emprunteurs initiaux, comme l’a montré la crise des subprimes. Réguler des produits techniques et transfrontaliers ensuite, car les expositions sont difficiles à reconstituer et les autorités se disputent les spécialistes avec les firmes. Suivre le déplacement de l’activité enfin, car un compartiment bien surveillé perd son objet si les opérations migrent ailleurs.")],
  args=[("Une supervision par activité serait plus robuste qu’une supervision par statut, puisqu’elle suivrait les fonctions — transformation de maturité, transformation de liquidité, levier — là où elles sont exercées.",
         "Il faut une capacité de collecte d’information couvrant plusieurs juridictions, ce que le cours identifie comme la contrainte pratique majeure.",
         "Le renforcement des banques après 2008 n’a donc pas réduit le risque systémique : il a déplacé l’exposition vers un périmètre que les règles de Bâle ne visent pas.")])

# ======================================================= ensemble 13 : crises
d('n13-instabilite-financiere', [28],
  mec=[("Quatre formes de crises, et leurs seuils",
        "Un krach boursier ou obligataire est une chute rapide du prix des titres, une baisse de l’ordre de 20 % servant de repère. Une crise bancaire relève de la liquidité si les retraits ne peuvent être honorés, de la solvabilité si les pertes absorbent les fonds propres. Une crise de change est une dépréciation brutale, le seuil statistique retenu étant une baisse annuelle supérieure à 15 %. Une crise de dette souveraine est un défaut ou une restructuration.")],
  aut=[("Carmen Reinhart et Kenneth Rogoff",
        "Dans This Time Is Different (2009), ils rapprochent la mobilité internationale des capitaux et la fréquence des crises bancaires : les phases de forte mobilité, avant 1914 et depuis les années 1980, coïncident avec les épisodes les plus nombreux.",
        "Le titre est ironique : l’idée que « cette fois, c’est différent » conduit les agents à sous-estimer des fragilités déjà observées.")])

d('n13-cycle-credit', [28],
  mec=[("L’accélérateur financier",
        "Le crédit amplifie le cycle par la valeur des garanties : la hausse du prix des actifs augmente la capacité d’emprunt, qui soutient la demande d’actifs, qui en relève le prix. Le mécanisme joue symétriquement à la baisse, et il explique pourquoi les conditions de financement se durcissent précisément au moment où le besoin est le plus grand.")],
  args=[("La procyclicité n’est pas une loi naturelle mais un comportement, que le cadre prudentiel peut atténuer.",
         "Il faut que les exigences imposées aux prêteurs soient elles-mêmes contracycliques, c’est-à-dire resserrées en expansion.",
         "La difficulté est que la montée du levier signale une vulnérabilité sans dater le retournement : la règle doit donc se déclencher sur un stock, non sur une prévision.")])

d('n13-crise-bancaire', [28],
  mec=[("Liquidité et solvabilité : deux problèmes, deux réponses",
        "Une banque est illiquide lorsqu’elle ne peut honorer des retraits malgré des actifs suffisants, insolvable lorsque ses pertes absorbent ses fonds propres. Le prêteur en dernier ressort traite le premier cas ; seule une recapitalisation ou une résolution traite le second. Confondre les deux conduit à prêter à un établissement condamné.")],
  faits=[("La crise jumelle associe crise bancaire et crise de change, chacune aggravant l’autre : la Thaïlande de 1997-1998 en est le cas type, les dettes courtes en devises des banques et des entreprises transformant la dépréciation en crise de solvabilité.",
          "L’enchaînement montre que la devise des engagements bancaires est une variable prudentielle autant que monétaire.")])

d('n13-panique-bancaire', [28],
  mec=[("La transformation de liquidité comme source du retrait massif",
        "Promettre une liquidité quotidienne sur des actifs qui n’en ont pas crée une vulnérabilité au retrait massif : chacun a intérêt à sortir le premier. Le mécanisme ne se limite pas aux banques — il se retrouve dans les fonds qui offrent un remboursement à vue sur des actifs peu liquides, et c’est l’une des raisons pour lesquelles la régulation par statut est insuffisante.")])

d('n13-risque-systemique', [28],
  mec=[("Trois mécanismes amplificateurs, et l’interconnexion",
        "La transformation de maturité oblige à vendre dans l’urgence en cas de retrait ; la transformation de liquidité crée une vulnérabilité au retrait massif ; l’effet de levier amplifie les pertes autant que les gains. Ces trois mécanismes ont aggravé la crise de 2008. Mais une perte ne devient systémique que par ses liens : elle atteint les créanciers et les contreparties du porteur initial.")],
  args=[("Le risque systémique tient à la combinaison du levier, du financement à court terme et des interconnexions, non à l’un de ces éléments pris isolément.",
         "Il faut pouvoir reconstituer les expositions croisées entre banques et intermédiaires non bancaires.",
         "La conséquence est que la finance de l’ombre n’est pas le principal risque systémique mais son principal véhicule : le risque est dans une architecture, pas dans un secteur.")])

d('n13-contagion-financiere', [28],
  mec=[("Du segment initial à l’ensemble du système",
        "La crise des subprimes a montré qu’un problème né sur un segment du crédit immobilier se diffuse bien au-delà des emprunteurs initiaux, par les créanciers, les contreparties et la titrisation. C’est pourquoi localiser les risques constitue la première difficulté de la régulation : l’exposition finale n’est pas celle qu’indique l’origine de l’opération.")],
  faits=[("Une opération réalisée hors du système bancaire traditionnel expose malgré tout les banques qui prêtent au fonds, détiennent ses titres ou lui vendent des dérivés, le cours citant un ordre de grandeur indicatif d’environ 20 % pour les expositions bancaires considérées.",
          "Le chiffre donne sa mesure à l’interconnexion : elle est suffisante pour transmettre un choc, sans faire des banques le porteur principal du risque.")])

d('n13-alea-moral-sauvetages', [28],
  mec=[("Le filet de sécurité et son coût incitatif",
        "La protection apportée par les swaps, les prêts bilatéraux, les accords régionaux et le FMI réduit le coût des crises, mais elle modifie les comportements en amont : un agent qui ne supporte qu’une partie des conséquences de ses décisions prend davantage de risques. La conditionnalité attachée aux prêts est la contrepartie explicite de cette assurance.")],
  args=[("Un nouveau prêt ne restaure pas la solvabilité : il permet de faire face à une échéance immédiate, mais la solvabilité dépend du coût du nouveau financement et du traitement de la dette existante.",
         "Il faut distinguer au préalable un manque temporaire de devises d’une dette véritablement insoutenable.",
         "Si la dette est déjà insoutenable, le prêt reporte le problème au lieu de le résoudre — et il transfère le risque au prêteur public.")])

d('n13-regulation-macroprudentielle', [28],
  mec=[("Agir sur les entrées plutôt que sur les sorties",
        "Trois instruments encadrent les flux les plus volatils : la réserve obligatoire non rémunérée, qui immobilise une fraction des capitaux entrants et réduit le rendement des placements courts ; la taxation de certains flux entrants, qui renchérit les placements de portefeuille ; les plafonds macroprudentiels sur les dettes en devises et les exigences de liquidité. Leur logique est temporelle : encadrer les entrées limite le stock à refinancer, freiner les sorties ne fait que gagner du temps.")],
  faits=[("Le Chili et la Colombie ont pratiqué la réserve obligatoire non rémunérée sur les capitaux entrants ; le Brésil a taxé certains flux entrants, notamment à partir de 2009.",
          "Ces expériences donnent un contenu empirique à un instrument longtemps disqualifié, et c’est sur elles que s’appuient Rey en 2015 et Gopinath en 2019.")])

d('n13-surendettement', [28],
  mec=[("L’effet boule de neige",
        "À solde primaire nul, si le taux d’intérêt effectif sur la dette dépasse durablement le taux de croissance, le ratio d’endettement augmente de lui-même : la dynamique est arithmétique avant d’être politique. Elle explique qu’un pays puisse voir son ratio se dégrader sans aucune dépense nouvelle, par le seul effet d’une remontée des taux ou d’un ralentissement.")],
  faits=[("On recense environ 250 défauts souverains au XXe siècle, pour une perte moyenne de l’ordre de 40 % des créanciers ; sur 131 défauts depuis 1900, la production par habitant reste inférieure d’environ 17 % à sa trajectoire estimée dix ans après.",
          "Le défaut n’est donc pas une sortie de la contrainte : son coût se compte en décennies, d’où l’expression de décennie perdue.")])

# ======================================================= ensemble 15 : État
d('n15-dette-publique', [28],
  mec=[("Résidence des créanciers et devise de la dette : deux questions distinctes",
        "Un État peut emprunter auprès d’un non-résident dans sa propre monnaie : la dette grecque détenue à l’étranger était libellée en euros. C’est seulement lorsque la dette est libellée en devise étrangère qu’une baisse de la monnaie nationale augmente le coût du remboursement. Confondre les deux questions conduit à surestimer la contrainte dans un cas et à la sous-estimer dans l’autre.")],
  faits=[("La dette publique française est détenue à 55 % par des non-résidents, contre environ 30 % en moyenne de référence, 25 % aux États-Unis et 13 % au Japon.",
          "Le Japon montre qu’une dette très élevée mais intérieure et libellée en monnaie nationale laisse à l’État l’essentiel de ses arbitrages.")])

d('n15-soutenabilite-dette', [28],
  mec=[("Deux justifications de l’emprunt, et un cas problématique",
        "Un choc exceptionnel — récession, crise sanitaire, catastrophe, conflit — réduit les recettes et augmente les dépenses : l’effet de ciseaux justifie un déficit temporaire. Une dépense dont les bénéfices s’étendent aux générations futures justifie de répartir le coût par l’emprunt. En revanche un déficit permanent finançant des dépenses courantes sans recettes durables pose une question de soutenabilité, puisque le principe budgétaire veut qu’une dépense pérenne appelle une recette pérenne.")],
  faits=[("La notation financière traduit cette appréciation : BBB− est le dernier échelon de la catégorie investment grade, et le passage en catégorie spéculative renchérit mécaniquement le refinancement.",
          "Le seuil a un effet mécanique, car certains investisseurs institutionnels ne peuvent détenir que des titres de la première catégorie.")])

d('n15-contrainte-exterieure', [27, 28],
  mec=[("Du trilemme au dilemme",
        "Le triangle d’incompatibilité oppose stabilité du change, mobilité des capitaux et autonomie monétaire : deux objectifs au plus. Hélène Rey montre en 2015 que la mobilité des capitaux réduit en pratique ce trilemme à un dilemme, puisque même en changes flottants l’autonomie monétaire est entamée par les effets externes de la politique monétaire américaine.")],
  aut=[("Hélène Rey",
        "La mobilité internationale des capitaux transmet le cycle financier de l’émetteur de la monnaie clé aux autres économies : le choix du régime de change ne suffit pas à préserver l’autonomie monétaire.",
        "La conséquence pratique est que les contrôles de capitaux redeviennent un instrument de politique économique, et non un archaïsme.")])

# ======================================================= ensemble 17 : mondialisation
d('n17-mobilite-capital', [27, 28],
  mec=[("Le sudden stop",
        "Un sudden stop est une chute brutale des entrées de capitaux étrangers, qui peut s’accompagner d’une fuite des fonds déjà placés. En changes fixes, il impose de vendre des réserves puis de dévaluer ; en changes flottants, la dépréciation renchérit en monnaie nationale les dettes libellées en devises, dégrade les bilans et peut provoquer de nouvelles sorties.")],
  faits=[("Le dollar représente environ 60 % des prêts internationaux : le risque est maximal lorsque le débiteur gagne ses revenus en monnaie nationale et rembourse en devise.",
          "C’est ce décalage de devise, et non la mobilité des capitaux en elle-même, qui transforme un retournement de flux en crise de solvabilité.")])

d('n17-premiere-mondialisation', [27],
  mec=[("L’étalon-or comme régime de la première mondialisation",
        "De 1879 à 1914, les grandes monnaies sont définies par un poids d’or et convertibles, ce qui fixe les parités entre elles. Le mécanisme d’ajustement est automatique dans le principe : un déficit extérieur provoque une sortie d’or, donc une contraction monétaire, donc une baisse des prix qui rétablit la compétitivité. La contrepartie est l’absence d’autonomie monétaire.")],
  faits=[("La parité liait par exemple la livre sterling et le franc par un rapport fixe, les monnaies étant définies par un poids d’or et convertibles à ce taux.",
          "La fixité des parités n’était donc pas un accord politique mais la conséquence arithmétique de deux définitions métalliques.")])

d('n17-fragmentation-geoeconomique', [27, 28],
  mec=[("Fragmentation monétaire et fragmentation des créanciers",
        "Deux fragmentations se superposent. Monétaire d’abord : les externalités de réseau rendent le remplacement d’une monnaie dominante coûteux, de sorte qu’un système multipolaire supposerait plusieurs monnaies réunissant les quatre conditions d’Aglietta et Coudert — convertibilité, taille de l’économie émettrice, profondeur et liquidité des marchés, confiance économique, institutionnelle et politique. Des créanciers ensuite : la coordination des restructurations se complique lorsque les prêteurs ne partagent plus un cadre commun de négociation.")],
  faits=[("Selon Horn et al. (2023), la Chine a fourni plus de 170 milliards de dollars de liquidités d’urgence liées aux swaps entre 2000 et 2021, auxquels s’ajoutent environ 70 milliards de prêts de sauvetage ; ses créances publiques sur les émergents atteignent environ 350 milliards de dollars vers 2017 et dépassent celles des membres du Club de Paris à partir du milieu des années 2010.",
          "La fragmentation ne supprime pas la contrainte de financement : elle en change le titulaire, et avec lui les conditions attachées au prêt.")])

# ======================================================= ensemble 19 : souveraineté
d('n19-souverainete-economique', [28],
  mec=[("Ce qui réduit réellement la souveraineté d’un État endetté",
        "Trois éléments se conjuguent : une dette libellée en devise étrangère, des échéances rapprochées, et des créanciers dont les conditions s’imposent au moment du refinancement. La reconquête passe donc moins par la réduction du stock que par le changement de structure : développer un marché obligataire intérieur, allonger les maturités, diversifier les créanciers.")],
  args=[("Le financement en monnaie nationale est le levier le plus solide, puisqu’une dépréciation n’augmente pas mécaniquement le montant dû et que les paiements dépendent moins des réserves de devises.",
         "Il faut un marché obligataire intérieur suffisamment profond, et des banques capables de supporter leur exposition à l’État.",
         "Le coût des emprunts, leur maturité et la concentration des titres chez certains créanciers restent déterminants : l’emprunt intérieur déplace le risque plus qu’il ne l’annule.")])

# ======================================================= ensemble 20 : changes
d('n20-balance-paiements', [28],
  mec=[("Du flux au stock : la position extérieure nette",
        "La balance des paiements enregistre des flux sur une période ; la position extérieure nette mesure un stock à une date donnée, soit les avoirs des résidents à l’étranger moins les engagements envers les non-résidents. Elle ne se réduit pas au cumul des soldes courants, car la valorisation la modifie : une hausse du prix des titres ou un mouvement de change change la valeur des actifs détenus.")])

d('n20-solde-courant', [28],
  mec=[("Trois questions pour juger un solde courant",
        "D’où vient le solde : faible compétitivité, dépendance aux importations difficilement substituables, revenus du capital versés à l’étranger, ou investissement productif supérieur à l’épargne disponible. Que financent les capitaux : investissement productif, surinvestissement, ou consommation à crédit. La situation est-elle soutenable : devise et maturité de la dette, stabilité des créanciers, revenus futurs attendus.")],
  faits=[("Le FMI estime une norme de solde courant à partir des fondamentaux — démographie, niveau de développement, caractéristiques de l’épargne et de l’investissement — puis la compare au solde observé corrigé des effets conjoncturels : la France et la zone euro apparaissent globalement conformes, l’Allemagne, la Chine, le Japon et la Corée plus forts que leurs fondamentaux, les États-Unis et le Royaume-Uni plus faibles.",
          "La méthode interdit de lire un diagnostic dans le signe du solde : c’est l’écart à la norme, et non le solde lui-même, qui est informatif.")],
  diss=[("Sujet du type « À quelles conditions un déficit courant devient-il insoutenable ? »",
         "Le plan le plus sûr suit les trois questions du cours : origine du solde, usage des capitaux, conditions de financement. Le même déficit est soutenable pour un pays endetté dans sa propre monnaie et destructeur pour une économie émergente endettée en dollars — ce n’est donc pas le déficit qui fait la crise, mais sa structure.")])

d('n20-position-exterieure-nette', [28],
  mec=[("L’effet de valorisation",
        "La position extérieure nette évolue sous deux effets : les soldes courants successifs, et la valorisation des actifs et passifs. Un pays dont les engagements sont surtout obligataires et les avoirs surtout en actions ou en investissements directs peut ainsi améliorer sa position sans excédent courant, par le seul écart de rendement.")],
  faits=[("La France passe d’environ − 27 % du PIB en 2024 à − 30 % en 2025 ; les États-Unis atteignent environ − 90 %, tout en bénéficiant d’un privilège de rendement évalué par Kenneth Rogoff entre 0,5 et 1 % du PIB.",
          "Le cas américain montre qu’une position très négative n’implique pas un transfert net de revenus vers l’étranger : la composition des avoirs compte autant que leur montant.")])

d('n20-epargne-investissement-ouverte', [28],
  mec=[("CC = S − I, et les soldes sectoriels",
        "Dans le cadre simplifié, le solde courant est l’écart entre épargne et investissement nationaux. La décomposition X − M = (S − I) + (T − G) ajoute que ce solde est la somme de celui des agents privés et de celui des administrations publiques : un excédent courant peut donc coexister avec un déficit public, et inversement.")],
  args=[("Investir plus qu’on n’épargne est une décision, pas une faute : la Corée du Sud des années 1960 a financé son développement par l’épargne extérieure avec une épargne domestique inférieure à 10 % du PIB.",
         "Il faut que les capitaux financent un investissement productif, dont les revenus futurs permettront le remboursement.",
         "Une consommation durablement financée à crédit soutient la demande présente mais comprime les dépenses futures si les revenus n’augmentent pas — l’avertissement est formulé par Atif Mian.")])

d('n20-capacite-besoin-financement', [28],
  mec=[("Un besoin couvert parce que des créanciers l’acceptent",
        "Un besoin de financement n’est satisfait que si des créanciers acceptent de fournir des ressources, ce qui dépend du rendement attendu, du risque perçu et de la confiance. La question pertinente n’est donc pas l’existence du besoin mais la nature de ceux qui le financent : le profil de l’investisseur, son horizon et sa stratégie déterminent la stabilité du financement.")],
  faits=[("À l’échelle mondiale, les excédents courants ont pour contrepartie les déficits, sous réserve des écarts statistiques.",
          "L’identité interdit de réclamer un excédent général : un pays ne peut se désendetter vis-à-vis du reste du monde que si un autre accepte la position symétrique.")])

d('n20-changes-fixes-flottants', [27],
  mec=[("Quatre régimes successifs, quatre arbitrages",
        "L’étalon-or de 1879 à 1914 privilégie la stabilité et la mobilité au prix de l’autonomie. L’entre-deux-guerres combine tentatives de restauration et dépréciations compétitives. Bretton Woods organise des parités fixes mais ajustables avec contrôle des capitaux, préservant une autonomie monétaire. Le flottement généralisé depuis 1973, consacré par les accords de la Jamaïque de janvier 1976, rend les parités variables.")],
  faits=[("Les accords de la Jamaïque de janvier 1976 entérinent le flottement et suppriment le rôle officiel de l’or dans le système monétaire international.",
          "Le flottement n’a donc pas été choisi comme un idéal théorique : il a été constaté puis légalisé après l’effondrement du régime précédent.")])

d('n20-triangle-incompatibilite', [27],
  mec=[("Lire l’histoire monétaire comme une suite d’arbitrages",
        "Chaque régime renonce à un sommet du triangle : l’étalon-or sacrifie l’autonomie monétaire, Bretton Woods sacrifie la mobilité des capitaux par le contrôle des changes, le flottement sacrifie la stabilité du change. L’outil donne à l’histoire du système monétaire international une cohérence analytique, et il explique pourquoi aucun régime ne peut être jugé supérieur dans l’absolu.")],
  args=[("Le trilemme se réduit en pratique à un dilemme dès lors que les capitaux circulent librement : même un régime flottant subit la transmission du cycle financier de l’émetteur de la monnaie clé.",
         "Il faut que l’économie concernée soit effectivement intégrée aux marchés de capitaux internationaux.",
         "L’argument d’Hélène Rey ne supprime pas le triangle : il montre que le sommet de l’autonomie monétaire n’est jamais pleinement atteint, ce qui réhabilite les contrôles de capitaux comme instrument prudentiel.")])

d('n20-crise-change', [28],
  mec=[("Trois générations, trois points de départ",
        "Première génération, Krugman 1979 : une parité fixe devient incompatible avec la politique économique ou les déséquilibres, les réserves s’épuisent et la dévaluation devient inévitable. Deuxième génération, Obstfeld 1994 : les marchés anticipent que les autorités préféreront l’activité à la parité, et la défense devient trop coûteuse. Troisième génération, Krugman 1998 : banques et entreprises accumulent des dettes courtes en devises pour financer des actifs incertains.")],
  faits=[("Mexique 1994-1995, avec un recul de 30,9 % de la formation brute de capital ; livre sterling en septembre 1992 ; Thaïlande 1997-1998 en crise jumelle. Le seuil statistique retenu pour qualifier une crise de change est une dépréciation annuelle supérieure à 15 %.",
          "Les trois épisodes montrent que le déclencheur varie mais que la vulnérabilité préexiste toujours : c’est ce qui rend la prévention plus efficace que le traitement.")],
  diss=[("Sujet du type « Comment prévenir les crises de change plutôt que les guérir ? »",
         "La démonstration tient en une comparaison d’instruments : encadrer les entrées limite l’accumulation de dettes courtes et en devises, freiner les sorties pendant la crise ne fait que gagner du temps sur une dette déjà contractée. L’obstacle est doctrinal autant que technique, d’où l’importance de Rey 2015 et de Gopinath 2019.")])

d('n20-desequilibres-mondiaux', [27, 28],
  mec=[("Déséquilibres compatibles et déséquilibres excessifs",
        "Le FMI distingue explicitement les deux en estimant une norme de solde courant à partir des fondamentaux, puis en comparant le solde observé corrigé des effets conjoncturels. Un déséquilibre n’est pas un écart à zéro mais un écart à cette norme, ce qui déplace la question de la mesure vers celle de l’explication.")],
  faits=[("Les États-Unis affichent un déficit courant d’environ 4 % du PIB en 2025 contre 2 % en 2019, et la Chine un excédent de même ampleur.",
          "La symétrie rappelle que les deux soldes se répondent : le privilège qui permet aux États-Unis de financer leur déficit est aussi ce qui alimente la demande mondiale d’actifs sûrs libellés en dollars.")])

# ======================================================= ensemble 21 : gouvernance mondiale
d('n21-systeme-monetaire-international', [27],
  mec=[("Ce qu’un système monétaire international doit organiser",
        "Trois questions se posent à tout système : comment les parités sont déterminées, comment les déséquilibres extérieurs sont ajustés, et d’où vient la liquidité internationale. Les régimes successifs — étalon-or, entre-deux-guerres, Bretton Woods, flottement — se distinguent par leurs réponses à ces trois questions, et non par un degré plus ou moins grand de libéralisme.")],
  faits=[("Le système se structure en quatre périodes : l’étalon-or de 1879 à 1914, les désordres de l’entre-deux-guerres, Bretton Woods de 1944 à 1973, et le flottement depuis les accords de la Jamaïque de janvier 1976.",
          "La périodisation est l’ossature du chapitre : chaque rupture s’explique par l’impossibilité de tenir simultanément les trois réponses du régime précédent.")],
  diss=[("Sujet du type « L’histoire du système monétaire international n’est-elle qu’une suite d’arbitrages ? »",
         "Le triangle d’incompatibilité fournit le fil : chaque régime renonce à un sommet. Mais la réponse ne peut être purement technique, car les arbitrages sont aussi des rapports de force — Bretton Woods consacre le plan White contre le plan Keynes, et le flottement est d’abord subi avant d’être légalisé.")])

d('n21-etalon-or', [27],
  mec=[("Un ajustement automatique dans le principe, encadré en pratique",
        "Les monnaies étant définies par un poids d’or et convertibles, les parités sont fixes. Un déficit extérieur provoque une sortie d’or, donc une contraction monétaire, donc une baisse des prix qui rétablit la compétitivité : c’est le mécanisme dit des flux d’or et des prix. Mais les banques centrales ont pu neutraliser partiellement ces effets, et la Banque d’Angleterre a joué un rôle central dans le fonctionnement effectif du système.")],
  args=[("Le système n’était pas aussi automatique que son principe le suggère : les autorités monétaires disposaient d’une marge pour stériliser les mouvements d’or.",
         "Il faut distinguer le modèle théorique de son fonctionnement effectif entre 1879 et 1914.",
         "La discipline avait un coût réel : l’ajustement passait par la contraction de l’activité et des prix, donc par le chômage, ce qui le rendait politiquement intenable après l’extension du suffrage.")])

d('n21-bretton-woods', [27],
  mec=[("Parités fixes mais ajustables, et contrôle des capitaux",
        "Le régime adopté en 1944 définit les monnaies par rapport au dollar, lui-même convertible en or à 35 dollars l’once. Les parités sont fixes mais ajustables en cas de déséquilibre fondamental, et la mobilité des capitaux est restreinte : c’est ce qui préserve une autonomie monétaire nationale, conformément au sommet du triangle auquel le régime ne renonce pas.")],
  aut=[("John Maynard Keynes",
        "Son plan proposait une chambre de compensation internationale et une unité de compte supranationale, le bancor, avec un ajustement symétrique pesant aussi sur les pays excédentaires.",
        "Le plan retenu fut celui de Harry White : la différence n’est pas technique mais politique, puisque l’asymétrie de l’ajustement avantage le créancier."),
       ("Robert Triffin",
        "Le dilemme qu’il formule rend le régime instable par construction : fournir au monde la liquidité dont il a besoin suppose des engagements extérieurs américains croissants, qui finissent par excéder le stock d’or et par miner la confiance dans la convertibilité.",
        "La prédiction s’est vérifiée : la suspension de la convertibilité en 1971 puis le flottement résultent de cette contradiction, non d’une faute de gestion.")])

d('n21-monnaie-internationale', [27],
  mec=[("Quatre conditions, et les externalités de réseau",
        "Aglietta et Coudert en dégagent quatre conditions essentielles : la pleine convertibilité, la taille et la puissance de l’économie émettrice, la profondeur et la liquidité de ses marchés financiers, et la confiance économique, institutionnelle et politique. Les externalités de réseau font ensuite le reste : plus une monnaie est utilisée, plus son usage est avantageux, ce qui rend son remplacement coûteux et explique une inertie que les seuls fondamentaux ne suffisent pas à expliquer.")],
  args=[("Un projet de monnaie supranationale — du bancor de Keynes aux droits de tirage spéciaux — répond à une objection réelle : aucune monnaie nationale ne peut servir de monnaie mondiale sans exposer son émetteur au dilemme de Triffin.",
         "Il faudrait que les États acceptent de transférer à une institution le pouvoir d’émettre et d’allouer cette liquidité.",
         "Les droits de tirage spéciaux restent un actif de réserve complémentaire : ils ne circulent pas entre agents privés, ce qui les empêche de remplir les trois fonctions monétaires.")])

d('n21-hegemonie-dollar', [27],
  mec=[("Le nouveau dilemme de Triffin",
        "Le dilemme classique portait sur la quantité d’or face aux engagements extérieurs américains ; sa version contemporaine porte sur la qualité de l’actif de réserve. Fournir au monde les actifs sûrs qu’il demande suppose un endettement américain croissant, dont l’accumulation finit par peser sur la confiance accordée à ces mêmes actifs. La contradiction est interne à la fonction, non imputable à une politique.")],
  faits=[("Le dollar intervient dans environ 88 % des transactions du marché des changes et représente environ 60 % des prêts internationaux ; les États-Unis représentent environ la moitié de la capitalisation boursière mondiale en 2025.",
          "La domination est donc disproportionnée au regard du poids économique relatif des États-Unis : elle s’explique par la profondeur des marchés et par les externalités de réseau, non par une obligation institutionnelle.")],
  diss=[("Sujet du type « Pourquoi aucune monnaie ne conteste-t-elle le dollar ? »",
         "La réponse combine trois facteurs : les externalités de réseau rendent le remplacement coûteux, la profondeur des marchés américains attire l’épargne mondiale, et aucun concurrent ne réunit simultanément les quatre conditions requises. Les menaces sont donc internes — qualité de l’actif de réserve, indépendance de la banque centrale, crédibilité du rôle d’assureur.")])

d('n21-fmi', [27, 28],
  mec=[("Trois fonctions, et la conditionnalité",
        "Le Fonds surveille les politiques économiques, prête des devises en cas de difficulté de paiements extérieurs, et alloue des droits de tirage spéciaux. La conditionnalité est le prix de cette assurance : les réformes demandées portent typiquement sur la base fiscale et le recouvrement, la supervision bancaire, la transparence des comptes, les règles sectorielles et un filet de protection sociale.")],
  args=[("La contestation porte moins sur le contenu des réformes que sur le rythme de l’ajustement : en pleine récession, une hausse rapide des impôts ou une baisse des dépenses comprime la demande.",
         "Il faut que l’économie soit effectivement en contraction et que la demande intérieure pèse dans l’activité.",
         "Le reproche a été formulé par Krugman et Stiglitz à propos des programmes de 1997-1998 ; il ne vaut pas contre l’existence du prêteur, mais contre son calibrage.")])

d('n21-cooperation-internationale', [27],
  mec=[("Une coopération réelle mais discrétionnaire",
        "L’histoire monétaire alterne phases de concertation et phases de concurrence. Les conférences de Gênes en 1922 et de Londres en 1933 échouent faute d’accord sur la répartition de l’ajustement ; les accords du Plaza en septembre 1985 puis du Louvre en février 1987 réussissent parce que les intérêts convergent momentanément ; les lignes de swap de la Réserve fédérale en 2008-2009 fonctionnent sans mandat formel.")],
  args=[("La coopération monétaire fonctionne lorsqu’un acteur dominant y trouve son intérêt, et se défait lorsque les intérêts divergent : elle est donc réversible par construction.",
         "Il faut que le coût de l’ajustement soit perçu comme partagé, ce qui suppose généralement qu’il pèse déjà sur l’acteur dominant.",
         "D’où l’intérêt des dispositifs permanents — lignes de liquidité préqualifiées, allocations de droits de tirage spéciaux — qui ne dépendent pas d’une négociation menée dans l’urgence.")])

d('n21-coordination-politiques', [27],
  mec=[("Les taux de change sont des prix relatifs",
        "Tous les pays ne peuvent pas déprécier simultanément les uns par rapport aux autres : une guerre des monnaies neutralise mutuellement les gains recherchés. La coordination n’est donc pas un supplément d’âme mais la condition pour que les instruments de change conservent un effet, ce qui explique l’alternance historique entre dépréciations compétitives et accords de stabilisation.")],
  faits=[("Les accords du Plaza de septembre 1985 organisent une baisse concertée du dollar ; ceux du Louvre de février 1987 cherchent à stabiliser les cours une fois la dépréciation jugée excessive.",
          "La séquence montre que la coordination est réactive : elle corrige un mouvement devenu problématique plutôt qu’elle ne le prévient.")])

d('n21-biens-publics-mondiaux', [28],
  mec=[("La stabilité financière comme bien public mondial",
        "Elle présente les deux caractéristiques requises : la non-excluabilité, puisque l’interconnexion fait qu’une perte née sur un segment du crédit atteint des créanciers du monde entier ; et la non-rivalité, puisque la protection d’un pays n’en prive aucun autre. Elle souffre donc du défaut propre à tous les biens publics, le passager clandestin.")],
  args=[("Le paradoxe est que les instruments les plus efficaces sont nationaux — réserves de change, réserve obligatoire non rémunérée, plafonds sur les engagements en devises — alors que le bien à produire est collectif.",
         "Il faut que chaque État accepte de renoncer à des entrées de capitaux immédiatement favorables.",
         "Les trois modes de production observés sont tous incomplets : hégémonique et discrétionnaire par les swaps, coopératif et réversible par le G20, institutionnel et contesté par le FMI.")])

d('n21-uem', [27],
  mec=[("L’union monétaire comme réponse au trilemme",
        "Le Système monétaire européen de 1979 cherche à tenir simultanément des parités stables et une mobilité croissante des capitaux ; les crises de 1992-1993 montrent la difficulté. La monnaie unique supprime la question en éliminant les parités internes : c’est une sortie du triangle par suppression d’un de ses termes, au prix de l’abandon de l’autonomie monétaire nationale.")])

# ======================================================= ensemble 26 : grands débats
d('n26-epargne-investissement', [28],
  mec=[("La causalité se renverse selon l’échelle et le degré d’ouverture",
        "À l’échelle de l’entreprise, l’antériorité de l’épargne est une évidence comptable : l’autofinancement suppose des ressources conservées. À l’échelle macroéconomique en économie fermée, le crédit peut financer la dépense sans épargne préalable, et l’épargne apparaît comme un résultat. En économie ouverte, la contrainte se rouvre : CC = S − I, de sorte qu’investir plus qu’on n’épargne suppose d’emprunter au reste du monde.")],
  args=[("L’épargne extérieure se substitue à l’épargne nationale, ce qui déplace la contrainte sans la supprimer : elle devient une contrainte de devise, de maturité et de créanciers.",
         "Il faut que les capitaux financent un investissement productif dont les revenus permettront le remboursement.",
         "La Corée du Sud des années 1960 l’illustre favorablement ; les crises de troisième génération montrent le cas inverse, où des dettes courtes en devises financent des actifs incertains.")])

d('n26-autoregulation-instabilite', [28],
  mec=[("Un marché efficient peut être instable",
        "Les deux propriétés ne s’excluent pas. Les prix peuvent intégrer l’information disponible — efficience informationnelle au sens de Fama — tout en variant brutalement, parce que ce qu’ils évaluent est une anticipation de revenus futurs et que le crédit amplifie la variation lorsqu’il finance des positions supérieures aux fonds propres. L’autorégulation par les prix et l’instabilité ont donc la même origine.")],
  aut=[("Pierre-Noël Giraud",
        "La valeur d’un actif financier dépend des revenus futurs attendus : un changement d’anticipations la modifie rapidement, et le crédit amplifie cette variation.",
        "L’argument fonde l’instabilité sur la nature de l’objet évalué, et non sur l’irrationalité des agents : il est donc compatible avec l’hypothèse d’efficience.")])

d('n26-court-long-terme', [28],
  mec=[("L’horizon de l’investisseur comme variable d’analyse",
        "La stabilité d’un financement dépend du profil du créancier, de son horizon et de sa stratégie, non du montant apporté. Les investisseurs de long terme — assureurs, fonds de pension, fonds souverains patrimoniaux — supportent des rendements différés que d’autres n’acceptent pas ; les flux de portefeuille se retournent rapidement. C’est pourquoi l’innovation et la transition écologique, dont les bénéfices sont différés, sont structurellement défavorisées.")],
  faits=[("Dans les économies émergentes, les intermédiaires financiers non bancaires réalisent environ 80 % des entrées de capitaux de portefeuille dans le périmètre considéré.",
          "La composition des flux a donc déplacé l’horizon moyen du financement, ce qui pèse sur les projets dont les résultats sont lointains.")])

# ======================================================= ensemble 27 : transversaux
d('n27-crise', [28],
  mec=[("Vulnérabilité et déclencheur",
        "Les crises financières se répètent parce que leur vulnérabilité s’accumule pendant l’expansion : montée du levier, du crédit, de l’endettement extérieur. Le déclencheur varie — parité intenable, anticipation d’un arbitrage politique, dettes courtes en devises — mais la fragilité préexiste toujours. C’est cette régularité qui rend la prévention possible, et qui interdit de conclure à la fatalité.")],
  faits=[("Reinhart et Rogoff rapprochent la mobilité internationale des capitaux et la fréquence des crises bancaires : les phases de forte mobilité, avant 1914 et depuis les années 1980, coïncident avec les épisodes les plus nombreux.",
          "La corrélation ne vaut pas condamnation de l’ouverture : elle désigne la variable à encadrer, à savoir la structure des engagements accumulés.")])

d('n27-confiance', [27],
  mec=[("La confiance comme actif stratégique",
        "La domination d’une monnaie internationale ne repose sur aucune obligation juridique : elle tient à des usages et à la confiance dans la valeur future de l’actif de réserve. Aglietta et Coudert en dégagent les quatre conditions essentielles : la pleine convertibilité, la taille et la puissance de l’économie émettrice, la profondeur et la liquidité de ses marchés financiers, et la confiance économique, institutionnelle et politique. Chacune est un point de vulnérabilité, puisque sa mise en cause affecte directement la demande mondiale d’actifs libellés dans cette monnaie.")])

d('n27-cooperation', [27],
  mec=[("Coopération monétaire : ce qui la rend possible",
        "Les épisodes réussis — Plaza 1985, Louvre 1987, swaps de la Réserve fédérale en 2008-2009 — ont en commun que l’ajustement pesait déjà sur l’acteur dominant. Les échecs — Gênes 1922, Londres 1933 — butent sur la répartition du coût de l’ajustement. La coopération est donc moins une question de volonté que de convergence d’intérêts, ce qui explique sa réversibilité.")])

d('n27-dependance', [28],
  mec=[("Dépendance monétaire et dépendance envers les créanciers",
        "La première joue par la devise de la dette : emprunter dans une monnaie que l’on n’émet pas transforme toute dépréciation en alourdissement du remboursement. La seconde joue par la conditionnalité et par le moment du refinancement. Elles se cumulent souvent, mais les instruments qui les réduisent diffèrent : marché obligataire intérieur pour l’une, diversification des créanciers pour l’autre.")],
  faits=[("Le dollar représente environ 60 % des prêts internationaux, tandis que la Chine est devenue un créancier public majeur, ses créances sur les émergents dépassant celles des membres du Club de Paris à partir du milieu des années 2010.",
          "Diversifier les créanciers ne supprime donc pas la dépendance : chaque prêteur attache ses propres clauses, et certaines sont moins explicites que d’autres.")])

d('n27-regulation', [28],
  mec=[("Réguler par statut ou par activité",
        "Les règles de Bâle visent les banques ; les intermédiaires non bancaires relèvent de cadres différents selon leurs activités et leur juridiction. Or les fonctions sont les mêmes — transformation de maturité, transformation de liquidité, levier. Réguler par statut déplace donc le risque au lieu de le réduire, ce que le cours identifie comme la troisième difficulté de la régulation financière.")],
  args=[("Le renforcement des banques après 2008 a été réel, mais l’activité s’est déplacée : l’intermédiation non bancaire porte environ 51 % des actifs financiers mondiaux en 2024.",
         "Il faut comparer les périmètres à fonctions équivalentes, et non les statuts juridiques.",
         "La conclusion n’est pas qu’il faut moins réguler les banques, mais qu’une supervision par statut est inadaptée à un système décloisonné où un même placement combine une obligation, une devise et un dérivé.")])

d('n27-souverainete', [28],
  mec=[("Trois conditions de la perte de souveraineté",
        "Une dette libellée en devise étrangère, des échéances rapprochées, et des créanciers dont les conditions s’imposent au moment du refinancement. Un État peut emprunter massivement à l’étranger dans sa propre monnaie et conserver ses arbitrages ; il peut emprunter modestement en devises et les perdre. La structure de la dette compte donc davantage que son niveau.")],
  faits=[("La dette publique française est détenue à 55 % par des non-résidents mais libellée en euros, contre 13 % de détention étrangère au Japon ; au Sri Lanka, les intérêts absorbaient plus de 70 % des recettes publiques en 2022.",
          "La comparaison isole la variable décisive : ce n’est pas la part des non-résidents, mais la devise et le poids du service de la dette.")])
