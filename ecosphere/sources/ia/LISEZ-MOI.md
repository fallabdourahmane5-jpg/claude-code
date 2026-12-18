# Assistant IA d’ÉcoSphère

Un chat qui répond à tes questions en s’appuyant sur tes propres cours — et qui
te montre les passages sur lesquels il s’appuie, d’un clic.

Il fonctionne avec un petit serveur qui tourne sur ton ordinateur. C’est lui
qui détient la clé de l’API et qui parle au modèle : **la clé ne descend jamais
dans le navigateur**, la page ne connaît que l’adresse du serveur.

---

## Démarrer

Une fois, pour installer la bibliothèque :

```bash
python3 -m pip install anthropic
```

Puis, à chaque session de travail :

```bash
export ANTHROPIC_API_KEY=ta-clé        # ou bien : ant auth login
python3 serveur.py
```

Le serveur cherche le fichier HTML d’ÉcoSphère posé à côté de lui. Si tu le
ranges ailleurs, donne-lui le chemin :

```bash
python3 serveur.py /chemin/vers/ecosphere.html
```

Ouvre enfin **http://127.0.0.1:8750/** — et non le fichier HTML directement :
ouvert en `file://`, la page n’a personne à qui parler et le chat te l’explique.

### Options

| Option | Effet |
|---|---|
| `--port 8750` | change le port |
| `--effort medium` | profondeur du raisonnement : `low`, `medium`, `high`, `xhigh`, `max` |
| `--sans-web` | interdit à l’assistant de chercher sur le web |
| `--corpus corpus.json` | autre fichier de corpus |

### Où trouver une clé

Sur **console.anthropic.com**, rubrique API keys. L’autre voie est
`ant auth login`, qui ouvre une page de connexion et enregistre un profil que
la bibliothèque lit toute seule — il n’y a alors pas de clé à manipuler.

---

## Ce que l’assistant sait faire

**Il cherche dans ÉcoSphère avant de répondre.** Le corpus rassemble
20 016 passages tirés des deux années : cours, fiches, résumés, définitions,
Atlas des idées, dossiers « Autour d’une notion », sujets corrigés, fiches
auteurs et chiffres clés. Les passages retenus lui sont remis numérotés ; il
les cite en écrivant `[[3]]`, et le numéro devient un bouton qui ouvre le
passage dans l’application, à l’endroit exact.

**Il comprend les relances.** Avant de chercher, une première passe reformule
ta question en une question autonome : « reprends juste cette étape » devient
une requête sur le point précis de la réponse précédente.

**Il adapte la réponse à la demande** : définition courte, mécanisme expliqué
étape par étape avec le pourquoi de chaque enchaînement, comparaison critère
par critère, recherche d’un auteur, préparation de dissertation (analyse des
termes, chapitres à mobiliser, arguments avec leurs limites).

**Il répond aussi hors programme**, à partir de ses connaissances générales. Il
le signale alors dans la phrase même, et signale ses incertitudes. S’il
consulte le web, les pages consultées s’affichent sous la réponse.

---

## Où se trouve quoi

| Fichier | Rôle |
|---|---|
| `serveur.py` | le serveur : sert l’application, expose `/api/chat` et `/api/sante` |
| `assistant.py` | la préparation de la recherche, les consignes données au modèle |
| `recherche.py` | l’index BM25 sur le corpus |
| `corpus.json` | les 20 016 passages, avec le renvoi qui ouvre chacun d’eux |
| `bati_corpus.py` | reconstruit `corpus.json` depuis les contenus d’ÉcoSphère |
| `essai_modele.py` | une doublure de l’API, pour vérifier la mécanique sans clé |

Les modèles employés : **Claude Opus 5.5** pour la réponse, **Claude Haiku 5.5**
pour la reformulation préalable, qui est courte et bon marché.

---

## Si quelque chose ne marche pas

Le chat affiche l’erreur en clair et propose de réessayer. Les cas courants :

- **« serveur éteint »** — le serveur n’est pas lancé, ou tu as ouvert le
  fichier HTML directement au lieu de `http://127.0.0.1:8750/`.
- **« clé manquante »** — le serveur tourne mais la clé est absente ou refusée.
  Le terminal donne le détail au démarrage.
- **« Trop de requêtes d’affilée »**, **« le modèle est surchargé »** — attends
  quelques secondes, puis **Réessayer**.

Pour vérifier la mécanique sans dépenser un centime, lance la doublure dans un
autre terminal et fais pointer le serveur dessus :

```bash
python3 essai_modele.py --port 8751
ANTHROPIC_BASE_URL=http://127.0.0.1:8751 ANTHROPIC_API_KEY=essai python3 serveur.py
```

Les réponses sont alors fabriquées à partir des seuls passages trouvés : elles
ne valent rien sur le fond, mais elles prouvent que la recherche, les
citations, les liens et le flux fonctionnent.

---

## Reconstruire le corpus

Après l’ajout d’un chapitre ou d’une section à ÉcoSphère :

```bash
python3 bati_corpus.py          # relit les contenus et réécrit corpus.json
```

Le corpus est bâti à partir de `blocs_bruts.json` et des charges extraites de
l’application ; `extraire.py` et `litteral.mjs` servent à les en tirer.
