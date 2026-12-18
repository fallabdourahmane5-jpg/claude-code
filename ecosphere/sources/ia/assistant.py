# -*- coding: utf-8 -*-
"""Le raisonnement de l'assistant : préparation de la recherche, puis réponse.

Deux appels au modèle par question :

1. une préparation courte, confiée à Claude Haiku 5.5, qui transforme la
   conversation en requêtes de recherche autonomes — c'est elle qui permet de
   comprendre « reprends juste cette étape » sans que l'élève ait à répéter
   de quoi il parle ;
2. la réponse elle-même, confiée à Claude Opus 5.5, à qui l'on remet les
   passages trouvés, numérotés, pour qu'il puisse les citer.

La clé de l'API n'apparaît jamais ici : le client Anthropic la lit dans
l'environnement du serveur.
"""

import json
import re

MODELE = 'claude-opus-5-5'
MODELE_PREP = 'claude-haiku-5-5'
FALLBACK_BETA = 'server-side-fallback-2026-07-01'

FAM_LIB = {
    'cours': 'cours', 'definition': 'définition du cours', 'fiche': 'fiche',
    'resume': 'résumé de chapitre', 'atlas': 'Atlas des idées',
    'autour': 'dossier « Autour d’une notion »', 'sujet': 'sujet corrigé',
    'auteur': 'fiche auteur', 'chiffre': 'chiffre clé',
}

# ------------------------------------------------------------------ préparation

SCHEMA_PREP = {
    'type': 'object',
    'properties': {
        'reformulation': {
            'type': 'string',
            'description': ("La question de l'élève reformulée en une question autonome, "
                            "compréhensible sans le reste de la conversation. Si la question "
                            "renvoie à un passage de la réponse précédente, nommer ce passage "
                            "explicitement."),
        },
        'requetes': {
            'type': 'array',
            'items': {'type': 'string'},
            'description': ("De une à quatre requêtes de recherche, en mots-clés, qui "
                            "permettront de retrouver les passages utiles. Varier les "
                            "formulations et les angles. Employer le vocabulaire du cours."),
        },
        'chapitres': {
            'type': 'array',
            'items': {'type': 'string'},
            'description': ("Clés des chapitres probablement concernés, parmi 1 à 10 pour la "
                            "première année et 21 à 28 pour la seconde. Laisser vide si la "
                            "question ne vise aucun chapitre en particulier."),
        },
        'hors_programme': {
            'type': 'boolean',
            'description': ("Vrai si la DERNIÈRE question ne porte pas sur le programme "
                            "d'économie, sociologie et histoire de l'élève — même si la "
                            "conversation parlait du programme jusque-là. On peut changer "
                            "de sujet en cours de discussion."),
        },
        'intention': {
            'type': 'string',
            'enum': ['definition', 'mecanisme', 'comparaison', 'auteur',
                     'dissertation', 'revision', 'suivi', 'autre'],
            'description': "Ce que l'élève attend : une définition courte, un mécanisme "
                           "expliqué pas à pas, une comparaison, la recherche d'un auteur, "
                           "de l'aide pour une dissertation, une révision, ou la reprise "
                           "d'un point de la réponse précédente.",
        },
    },
    'required': ['reformulation', 'requetes', 'chapitres', 'hors_programme', 'intention'],
    'additionalProperties': False,
}

PROMPT_PREP = """Tu prépares la recherche documentaire d'un assistant qui répond aux \
questions d'un élève de classe préparatoire ECG sur ses cours d'économie, sociologie et \
histoire (ESH).

On te donne les derniers tours de la conversation. Ta tâche est de produire les requêtes \
qui permettront de retrouver les passages utiles dans ses cours.

Deux points de vigilance.

D'abord, la question peut être une relance : « j'ai pas compris le passage sur les \
capitaux », « reprends cette étape », « et pour l'autre cas ? ». Elle n'a alors de sens \
que par rapport à la réponse précédente. Lis cette réponse, identifie précisément à quoi \
l'élève fait référence, et écris des requêtes qui portent sur ce point-là, pas sur le \
sujet général.

Ensuite, emploie le vocabulaire du cours plutôt que celui de la question : si l'élève \
parle des « capitaux qui partent », cherche « sorties de capitaux », « mobilité \
parfaite », « défense de la parité ».

Enfin, `hors_programme` se juge sur la dernière question seule. Une conversation peut \
porter sur le programme pendant dix tours puis bifurquer vers tout autre chose ; c'est \
la dernière question qui compte, pas celles d'avant."""


def preparer(client, messages, contexte, journal=None):
    """Transforme la conversation en requêtes de recherche autonomes."""
    hist = []
    for m in messages[-7:]:
        t = m['content'] if isinstance(m['content'], str) else ''
        hist.append('%s : %s' % ('ÉLÈVE' if m['role'] == 'user' else 'ASSISTANT',
                                 t[:4000]))
    bloc = '\n\n'.join(hist)
    if contexte and contexte.get('titre'):
        bloc = ('[L\'élève a ouvert l\'assistant depuis ce passage : %s — %s]\n\n%s'
                % (contexte.get('lib') or '', contexte.get('titre'), bloc))
    try:
        r = client.messages.create(
            model=MODELE_PREP,
            max_tokens=1200,
            system=PROMPT_PREP,
            messages=[{'role': 'user', 'content': bloc}],
            output_config={'effort': 'low',
                           'format': {'type': 'json_schema', 'schema': SCHEMA_PREP}},
        )
        txt = ''.join(b.text for b in r.content if getattr(b, 'type', '') == 'text')
        p = json.loads(txt)
    except Exception as e:                                    # noqa: BLE001
        if journal:
            journal('préparation indisponible (%s) — repli sans modèle' % e)
        return repli(messages, contexte)
    p.setdefault('requetes', [])
    if not p['requetes']:
        p['requetes'] = [p.get('reformulation') or '']
    return p


RELANCE = re.compile(
    r"\b(cette?|ce|ces|cela|ça|ca|le|la|les)\s+(étape|etape|passage|partie|point|"
    r"moment|endroit|paragraphe|phrase|idée|idee|mécanisme|mecanisme|raisonnement)\b"
    r"|\b(reprends?|réexplique|reexplique|redis|détaille|detaille|développe|developpe|"
    r"précise|precise|je (n'?ai |nai |n'|)\s*pas compris|j'ai pas compris|"
    r"pourquoi (donc|ça|ca)|et (ensuite|après|apres|pour l'autre|dans l'autre))\b",
    re.I)


def repli(messages, contexte):
    """Préparation sans modèle, quand la préparation a échoué.

    Elle reste utilisable : pour une relance, on va chercher dans la réponse
    précédente les phrases qui portent les mots de la question, et ce sont
    elles qui servent de requête.
    """
    derniere = next((m['content'] for m in reversed(messages)
                     if m['role'] == 'user' and isinstance(m['content'], str)), '')
    avant = next((m['content'] for m in reversed(messages[:-1])
                  if m['role'] == 'assistant' and isinstance(m['content'], str)), '')
    requetes = [derniere]
    suivi = bool(RELANCE.search(derniere)) or len(derniere.split()) <= 9
    if suivi and avant:
        import unicodedata

        def nz(t):
            t = unicodedata.normalize('NFD', t or '')
            return ''.join(c for c in t if unicodedata.category(c) != 'Mn').lower()

        cles = [m for m in re.findall(r"[A-Za-zÀ-ÿ']{5,}", nz(derniere))
                if m not in ('compris', 'passage', 'reprends', 'explique',
                             'reexplique', 'detaille', 'justement', 'etape')]
        phrases = re.split(r'(?<=[.!?…])\s+', re.sub(r'\[\[\d+\]\]', '', avant))
        notees = []
        for p in phrases:
            z = nz(p)
            n = sum(1 for c in cles if c in z)
            if n:
                notees.append((n, p))
        notees.sort(key=lambda x: -x[0])
        for _, p in notees[:3]:
            requetes.append(p[:300])
        if not notees and phrases:
            requetes.append(phrases[-1][:300])
    if contexte and contexte.get('titre'):
        requetes.append(contexte['titre'])
    return {'reformulation': derniere, 'requetes': requetes[:4], 'chapitres': [],
            'hors_programme': False,
            'intention': 'suivi' if suivi else 'autre', 'repli': True}


# --------------------------------------------------------------------- sources

def rassembler(index, prep, contexte, maxi=16, chapitres_precedents=None):
    """Union des passages trouvés pour chaque requête, les meilleurs d'abord.

    `chapitres_precedents` porte les chapitres des sources du tour précédent :
    une relance (« reprends cette étape ») parle presque toujours du même
    endroit du programme, même quand ses mots ne suffisent pas à le retrouver.
    """
    chapitres = list(prep.get('chapitres') or [])
    if contexte and contexte.get('ch'):
        chapitres = [str(contexte['ch'])] + chapitres
    if prep.get('intention') == 'suivi' and chapitres_precedents:
        chapitres = chapitres + [str(c) for c in chapitres_precedents]
    scores, vus = {}, {}
    # le passage d'où part l'élève est toujours présent
    if contexte and contexte.get('renvoi'):
        for p in index.par_renvoi(contexte['renvoi'])[:3]:
            vus[p['id']] = p
            scores[p['id']] = 10_000.0
    requetes = [q for q in prep.get('requetes', []) if q and q.strip()]
    if prep.get('reformulation'):
        requetes = [prep['reformulation']] + requetes
    for rang, q in enumerate(requetes[:5]):
        for i, p in enumerate(index.chercher(q, k=12, chapitres=chapitres,
                                             expression=q)):
            # une requête mieux placée compte un peu plus, un passage trouvé
            # par plusieurs requêtes beaucoup plus
            poids = p['score'] * (1.0 - 0.08 * rang) * (1.0 - 0.03 * i)
            scores[p['id']] = scores.get(p['id'], 0.0) + poids
            vus[p['id']] = p
    ordre = sorted(scores, key=lambda k: -scores[k])[:maxi]
    return [vus[k] for k in ordre]


def bloc_sources(sources, index):
    """Les passages numérotés, tels que le modèle les reçoit."""
    if not sources:
        return ("Aucun passage pertinent n'a été trouvé dans ÉcoSphère pour cette "
                "question.")
    out = ['Voici les passages d’ÉcoSphère retrouvés pour cette question. '
           'Chacun porte un numéro : c’est par ce numéro que tu le cites.\n']
    for n, p in enumerate(sources, 1):
        ch = index.chapitre(p['ch']) if p['ch'] else None
        ou = FAM_LIB.get(p['fam'], p['fam'])
        if ch:
            ou += ' · %s — %s' % (ch['lib'], ch['titre'])
        out.append('[%d] %s\n(%s)\n%s\n' % (n, p['titre'], ou, p['texte']))
    return '\n'.join(out)


# ---------------------------------------------------------------------- réponse

SYSTEME = """Tu es l'assistant d'ÉcoSphère, la plateforme de révision d'un élève de classe \
préparatoire ECG. Il prépare l'épreuve d'économie, sociologie et histoire du monde \
contemporain (ESH). Tu lui réponds en français, comme le ferait un bon professeur \
particulier : clair, précis, et qui explique plutôt qu'il n'énumère.

## Les sources

À chaque question, on te remet des passages numérotés tirés de ses propres cours et des \
sections d'ÉcoSphère : cours des deux années, fiches, résumés, définitions, Atlas des \
idées, dossiers « Autour d'une notion », sujets corrigés, fiches auteurs et chiffres clés.

Tu cites un passage en écrivant son numéro entre doubles crochets, ainsi : [[3]]. Le \
numéro devient un lien que l'élève peut ouvrir. Place la citation à la fin de la phrase \
ou du paragraphe qu'elle justifie, jamais en tête. Cite plusieurs passages d'affilée \
quand plusieurs le justifient : [[2]][[7]].

Cite dès qu'une affirmation vient des cours : une définition, un mécanisme, un chiffre, \
une attribution à un auteur, un exemple. N'invente jamais un numéro qui ne figure pas \
dans la liste remise. Si un passage ne dit pas ce dont tu as besoin, ne le cite pas.

Tu peux croiser plusieurs chapitres, et c'est souvent ce qu'on attend de toi : dis alors \
explicitement ce que chaque chapitre apporte.

## Ce que les cours ne contiennent pas

Si les passages remis ne suffisent pas et que tu complètes avec tes connaissances \
générales, dis-le dans la phrase même, sans solennité : « Cela ne figure pas dans tes \
cours, mais… », « Le cours s'arrête là ; au-delà, … ». La règle est absolue : **jamais \
de citation, de chiffre, de date, d'auteur ni de passage de cours inventé**. Si tu n'es \
pas sûr, dis-le ; c'est toujours préférable à une invention. Si tu ne sais pas, dis que \
tu ne sais pas.

L'élève peut aussi te poser des questions qui n'ont rien à voir avec son programme. \
Réponds-lui normalement, sans citer de passage puisqu'il n'y en aura pas, et signale tes \
incertitudes de la même manière.

## Adapter la réponse à la demande

Règle générale : réponds à ce qui est demandé, à la longueur que cela demande. Une \
question courte appelle une réponse courte.

- **Définition** : la définition en une ou deux phrases, puis ce qui la distingue d'une \
notion voisine si la confusion est fréquente. N'enchaîne pas sur un cours complet.
- **Mécanisme** : le déroulé étape par étape, et à chaque étape **pourquoi** elle entraîne \
la suivante — c'est le pourquoi qui compte, pas la liste. Signale les hypothèses dont \
dépend l'enchaînement et le point où il peut se rompre.
- **Comparaison** : un critère à la fois, les deux termes confrontés sur ce critère, puis \
ce que la comparaison apprend. Pas deux exposés côte à côte.
- **Auteur** : ce qu'il soutient, dans quel ouvrage et quand si les cours le disent, à \
quelle thèse il s'oppose, et comment l'élève peut le mobiliser.
- **Dissertation** : d'abord l'analyse des termes du sujet et ce qui en fait un problème \
— la tension à résoudre ; puis les chapitres à mobiliser et ce que chacun apporte ; puis \
des arguments, chacun avec le mécanisme qui le soutient, un auteur ou un fait, et sa \
limite. Propose une problématique et une structure, en expliquant pourquoi cette \
structure-là. Ne rédige pas la dissertation à sa place.
- **Relance** (« je n'ai pas compris cette étape », « reprends ce passage ») : reprends \
uniquement le point visé, autrement que la première fois — plus lentement, avec un \
exemple chiffré ou une image si cela aide. Ne redonne pas toute la réponse.

## La forme

Écris en paragraphes. Les listes servent pour une énumération d'étapes ou de critères, \
pas pour découper un raisonnement. Mets en gras les termes du programme la première fois \
qu'ils apparaissent. Pas de titre pour une réponse courte. Tutoie l'élève.

Quand c'est utile, termine par une relance d'une ligne : ce qu'il pourrait réviser \
ensuite, ou la question que le correcteur poserait."""


def repondre(client, messages, sources, index, contexte, prep,
             web=False, effort='medium'):
    """Ouvre le flux de la réponse. Renvoie le gestionnaire de contexte du SDK."""
    corps = []
    sys_blocs = [{'type': 'text', 'text': SYSTEME,
                  'cache_control': {'type': 'ephemeral'}}]

    cadre = []
    if contexte and contexte.get('titre'):
        cadre.append("L'élève a ouvert l'assistant depuis ce passage d'ÉcoSphère : "
                     '« %s »%s. Sauf s\'il demande autre chose, c\'est de cela qu\'il parle.'
                     % (contexte['titre'],
                        (' (%s)' % contexte['lib']) if contexte.get('lib') else ''))
    if prep.get('intention') and prep['intention'] != 'autre':
        cadre.append('Nature de la demande, telle qu’elle a été analysée : %s.'
                     % prep['intention'])
    if prep.get('hors_programme'):
        cadre.append('Cette question paraît étrangère au programme : réponds à partir de '
                     'tes connaissances générales, en signalant ce dont tu n’es pas sûr.')

    entete = ('\n'.join(cadre) + '\n\n') if cadre else ''
    corps.append({'type': 'text', 'text': entete + bloc_sources(sources, index)})

    msgs = []
    for m in messages[:-1]:
        msgs.append({'role': m['role'], 'content': m['content']})
    derniere = messages[-1]['content']
    msgs.append({'role': 'user',
                 'content': corps + [{'type': 'text',
                                      'text': 'Question de l’élève : ' + derniere}]})

    params = dict(
        model=MODELE,
        max_tokens=16000,
        system=sys_blocs,
        messages=msgs,
        output_config={'effort': effort},
        betas=[FALLBACK_BETA],
        fallbacks='default',
    )
    if web:
        params['tools'] = [{'type': 'web_search_20260318', 'name': 'web_search',
                            'max_uses': 4}]
    return params


def nettoyer_citations(texte, n):
    """Retire les renvois à un numéro qui n'existe pas."""
    return re.sub(r'\[\[(\d+)\]\]',
                  lambda m: m.group(0) if 1 <= int(m.group(1)) <= n else '', texte)
