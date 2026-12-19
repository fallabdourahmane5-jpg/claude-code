# Assistant ÉcoSphère — version hors ligne

Un seul fichier HTML. Pas de clé, pas de serveur, pas d'abonnement, pas de
réseau. On ouvre le fichier, on va dans l'onglet **💬 Assistant IA**, on pose
sa question.

---

## Ce qu'il est, et ce qu'il n'est pas

**Ce n'est pas un modèle de langage.** Il ne rédige pas de phrases nouvelles,
il ne reformule pas librement, il n'a aucune connaissance générale. Appeler
cela « une IA générative » serait faux.

**Ce n'est pas non plus un moteur de recherche.** Un moteur rend une liste de
résultats ; celui-ci lit la question, décide de la *forme* que la réponse doit
prendre, va chercher les éléments qui conviennent, les ordonne, et explique
les liens entre eux.

Le nom juste serait : **un tuteur à base de règles adossé au contenu
d'ÉcoSphère**. Il sait neuf façons de répondre et choisit la bonne.

| La question demande | Ce qu'il compose |
|---|---|
| une définition | le terme défini, une reformulation, les chapitres où la notion retravaille, les notions voisines |
| un mécanisme | le déclencheur, le déroulé numéroté étape par étape, **le motif de chaque passage d'une étape à la suivante**, ce qui l'enraye, ce qu'il entraîne ensuite |
| une comparaison | les scénarios côte à côte issus d'une même visualisation, ou un tableau critère par critère, et pourquoi le résultat diffère |
| un auteur | sa thèse, ses idées dans l'Atlas, comment le mobiliser |
| une dissertation | le corrigé s'il existe ; sinon l'échafaudage : termes à analyser, tension, chapitres, arguments, références, attentes du correcteur |
| des exercices | des questions tirées de la banque de l'application, réponse masquée |
| une révision | résumé du chapitre, définitions, chiffres, auteurs, sujets |
| un chiffre, un exemple | les repères des cours, avec leur date |
| une relance | la reprise du point exact de la réponse précédente |

---

## Pourquoi pas un vrai modèle dans le navigateur

Étudié, puis écarté. Quatre obstacles, dont deux rédhibitoires :

1. **Les poids ne peuvent pas arriver.** Un modèle même minuscule pèse
   300 Mo à 1 Go. Les télécharger suppose un serveur extérieur — exclu. Les
   embarquer dans le fichier le rendrait impossible à ouvrir. Et depuis un
   fichier ouvert en local, Safari refuse de lire un fichier voisin.
2. **La qualité serait nuisible.** Seuls les modèles de 0,5 à 1 milliard de
   paramètres tiennent dans les limites d'un iPad. À cette taille, en
   français, sur un programme d'ESH, ils inventent des auteurs, des dates et
   des citations. C'est exactement le risque qu'il fallait écarter.
3. WebGPU existe bien dans Safari depuis iPadOS 26, mais le moteur Metal
   plafonne la taille d'un tampon (256 Mo sur iPhone, environ 993 Mo au mieux
   sur iPad Pro) et l'onglet est tué au-delà d'une certaine empreinte.
4. Un modèle en WebAssembly sur le processeur tiendrait peut-être, à quelques
   mots par seconde, pour une qualité inférieure à ce que fait la solution
   retenue.

---

## Ce que ça coûte au fichier : presque rien

La base de connaissances n'est **pas recopiée** dans le fichier : elle est
reconstruite dans la page, à la première ouverture de l'onglet, à partir de ce
que l'application contient déjà.

| | |
|---|---|
| Poids ajouté au fichier | **≈ 190 Ko** (dont 150 Ko de code) |
| Unités indexées | ≈ 19 600, plus ≈ 550 par chapitre déplié |
| Construction de l'index | ≈ 0,6 s, une fois par session |
| Réponse | 0,1 à 0,8 s |
| Mémoire ajoutée | ≈ 40 Mo |

Conséquence utile : quand un chapitre est ajouté à ÉcoSphère, **l'assistant le
connaît sans rien reconstruire**.

---

## Le texte des cours, déplié à la demande

Le corps des chapitres n'existe qu'une fois affiché. L'assistant le
reconstitue sans rien montrer : il sauvegarde la section, neutralise
l'affichage, demande le chapitre, lit, puis remet tout en place. La page
visible ne bouge pas, la position de lecture non plus. Seuls les chapitres que
la question concerne sont dépliés, et une seule fois par session.

---

## Fichiers

| Fichier | Rôle |
|---|---|
| `ia2_noyau.js` | base de connaissances, index BM25, moisson des cours |
| `ia2_analyse.js` | lecture de la question : intention, entités, chapitres, relances |
| `ia2_redaction.js` | composition des réponses, une forme par intention |
| `ia2_moteur.js` | enchaînement analyse → recherche → moisson → composition |
| `ia2_front.js` | interface du chat, boutons, historique |
| `ia2_front.css` | feuille de style, accrochée à la palette de l'application |
| `patch_ia2.py` | pose la couche sur l'application |

Reconstruire :

```bash
python3 patch_ia2.py ../../versions/app_v234.html ../../versions/app_v236.html
```

La couche se pose sur **app_v234.html**, c'est-à-dire sur la version
antérieure à l'assistant en ligne : les deux ne cohabitent pas.

---

## Limites, sans détour

- **Hors programme : aucune réponse.** Il le dit et nomme les mots qu'il n'a
  trouvés nulle part dans les cours.
- **Pas de rédaction.** Pour une dissertation il donne l'ossature et la
  matière, pas le texte.
- **Pas de calcul ni de raisonnement nouveau.** Il ne déduit rien qui ne soit
  déjà écrit quelque part dans les cours.
- **Une question formulée très loin du vocabulaire du cours** peut échouer. Un
  lexique rattrape les tournures courantes (« la planche à billets », « SMI »,
  « dévaluer »), mais il n'est pas exhaustif.
- **La forme choisie peut ne pas être la bonne.** Reformuler la question
  change le résultat.
- Les conversations sont enregistrées dans le navigateur de l'appareil
  (`localStorage`), et n'en sortent jamais.

## Ce qui reste du côté réseau

L'application charge ses polices depuis Google Fonts. C'est antérieur à
l'assistant et sans effet sur lui : hors ligne, les polices système prennent
le relais. Ces deux lignes peuvent être retirées si l'autonomie doit être
totale.
