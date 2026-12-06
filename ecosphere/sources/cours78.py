# -*- coding: utf-8 -*-
"""Conversion en cours HTML des documents des chapitres 7 et 8 de deuxième année.

Les deux .docx ne portent aucun style de titre : la hiérarchie est reconstruite
à partir du contenu, comme pour les chapitres 5 et 6.

  * les lignes en capitales sont les grandes parties (h2) ;
  * les lignes sans ponctuation finale, assez courtes et non précédées d'un
    deux-points, sont les sous-parties (h3) ou les rubriques (h4) ;
  * les lignes « 👉 » prolongent la ligne précédente terminée par deux points :
    une seule devient une incise, plusieurs deviennent une liste ;
  * les enchaînements « A → B → C » écrits sur plusieurs lignes sont réunis
    dans un seul encadré ;
  * les tableaux du document sont restitués en <table class="dt"> ;
  * les repères de montage (📌 EMPLACEMENT DE L'IMAGE…) sont retirés : la
    partie Cours ne reprend que le texte, conformément à la demande. Les
    paragraphes « Lecture : » sont conservés, car ils décrivent les documents.
"""
import html
import re

# rubriques repérées par leur libellé
LABELS = {
    'idée', 'idée générale', 'idée clé', 'idée importante', 'idée essentielle',
    'idée fondamentale', 'idée à retenir', 'idée fondamentale à retenir',
    'mécanisme', 'mécanisme complet', 'mécanisme général', 'mécanisme théorique',
    'mécanisme historique', 'exemple', 'exemples', 'rappel', 'conclusion',
    'problématique', 'cl', 'le principe', 'principe', 'principe central',
    'lecture', 'définition', 'transition', 'pourquoi ?', 'pourquoi',
    'attention', 'attention méthodologique', 'autre exemple',
    'exemple historique', 'exemple majeur', 'exemple français',
    'exemple simplifié', 'exemple chiffré', 'exemple fictif', 'exemple concret',
    'premier cas', 'deuxième cas', 'troisième cas', 'quatrième cas',
    'cas 1', 'cas 2', 'phrase parfaite', 'nuance', 'nuance importante',
    'nuance essentielle', 'nuance historique importante',
    'précision', 'précision importante', 'précision historique importante',
    'précision juridique', 'précision sur la thaïlande',
    'remarque', 'à retenir', 'conséquence', 'conséquence économique',
    'conséquences', 'objectif', 'objectif fondamental', 'bilan',
    'limite', 'limites', 'limite fondamentale', 'résultat', 'enjeu',
    'calcul', 'comparaison', 'chiffre clé', 'chiffres clés', 'chiffre essentiel',
    'chiffre absolument essentiel', 'chiffres cités', 'autre chiffre',
    'date essentielle', 'paradoxe', 'spirale', 'synthèse', 'contradiction',
    'avantage', 'avantages', 'avantage attendu', 'avantage majeur',
    'les avantages', 'point essentiel', 'point de vigilance',
    'distinction', 'distinction importante', 'distinction fondamentale',
    'opposition fondamentale', 'application', 'application macroéconomique',
    'situation initiale', 'parité officielle', 'deux possibilités',
    'chaîne causale', 'repère', 'repères', 'repères historiques',
    'premier mécanisme', 'deuxième mécanisme', 'troisième mécanisme',
    'premier obstacle', 'deuxième obstacle', 'troisième obstacle',
    'premier risque', 'deuxième risque', 'troisième risque',
    'première fonction', 'deuxième fonction', 'troisième fonction',
    'quatrième fonction', 'première étape', 'deuxième étape',
    'troisième étape', 'quatrième étape', 'cinquième étape',
    'première possibilité', 'deuxième possibilité', 'thèse de kindleberger',
    'problème central', 'le modèle', 'deux formes', 'deux limites',
    'trois explications', 'trois enseignements', 'deux analyses',
    'pistes de rééquilibrage', 'pourquoi coordonner ?', 'limite institutionnelle',
    'débat', 'illustration', 'ordres de grandeur', 'ordre de grandeur',
    'ordre de grandeur indicatif', 'données du graphique', 'hypothèse de financement',
    'les atouts du yuan', 'les atouts de l’euro', 'le retour de l’or',
    'deux approches réglementaires', 'logique privée', 'logique publique',
    'les coûts', 'coûts', 'avantage —', 'signification économique',
    'principe budgétaire', 'discipline budgétaire attendue',
    'discipline monétaire attendue', 'raisonnement néoclassique',
    'lecture favorable', 'lecture préoccupante', 'trois facteurs',
    'deux types de stratégies', 'deux évolutions', 'évolution des flux financiers après 2008',
    'pourquoi cette situation est-elle problématique ?', 'pourquoi cet échec ?',
    'scénario de fragilisation', 'mécanisme habituel', 'les quatre conditions',
    'chronologie', 'chronologie générale à maîtriser', 'chronologie essentielle',
    'chronologie de l’effondrement', 'la diversification',
}

RE_MONTAGE = re.compile(r'^(⸻|📌|IMAGE|Insérer ici|EMPLACEMENT)')
RE_PUCE = re.compile(r'^(?:👉|✅|•)\s*')
RE_FORMULE = re.compile(r'[↑↓→↔⬇≈≥≤×÷]')
RE_REF = re.compile(r'(?:,|»|\)|\d)\s*\(?(?:1[6-9]|20)\d\d\)?\s*[.:]?$')
RE_NUM = re.compile(r'^(?:[A-Z]\.\s+|\d+\s*[-–.)]\s+)')
ROM = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def esc(s):
    return html.escape(s, quote=False)


def mots(t):
    return len([w for w in re.split(r'\s+', t) if w])


def lettre(n):
    return ROM[n] if n < 26 else ROM[n // 26 - 1] + ROM[n % 26]


def est_formule(t):
    if RE_FORMULE.search(t):
        return True
    return ('=' in t and len(t) < 80 and not re.search(r'[.?!;]$', t)
            and mots(t) < 22)


def lire(path):
    """Renvoie la liste des blocs : ('h2'|'h3'|'txt'|'tab', contenu)."""
    out = []
    tab = None
    for brut in open(path, encoding='utf-8'):
        t = brut.rstrip('\n').strip()
        if not t:
            continue
        if t == '[TABLEAU]':
            tab = []
            continue
        if t == '[/TABLEAU]':
            if tab:
                out.append(('tab', tab))
            tab = None
            continue
        if tab is not None:
            tab.append([c.strip().lstrip('# ').strip()
                        for c in t.lstrip('# ').split('|')])
            continue
        if t.startswith('### '):
            out.append(('h2', t[4:].strip()))
        elif t.startswith('## '):
            out.append(('h3', t[3:].strip()))
        else:
            out.append(('txt', t))
    return out


def ouvre_mecanisme(B, i):
    for j in range(i + 1, min(i + 3, len(B))):
        k, v = B[j]
        if k != 'txt':
            return False
        if v.strip():
            return v.startswith('→') or v.startswith('⬇')
    return False


def classe_txt(B, i, t):
    """Nature d'une ligne de texte : h4, mec0, mec, formule, pb ou None."""
    b = t.lower().strip().rstrip('.').rstrip(' :').rstrip(' ?').strip()
    if b in LABELS or any(b.startswith(x + ' —') or b.startswith(x + ' :')
                          for x in ('exemple', 'exemples', 'repère', 'limite',
                                    'mécanisme', 'précision', 'attention',
                                    'avantage', 'illustration', 'prolongement',
                                    'application', 'distinction', 'rappel',
                                    'objectif', 'idée', 'scénario')):
        return 'h4'
    if t.startswith('→') or t.startswith('⬇'):
        return 'mec'
    if re.match(r'^(Scénario \d|Première génération|Deuxième génération|'
                r'Troisième génération|Étape \d|Phase \d|Cas \d)\b', t):
        return 'h4'
    if t.endswith('?') and len(t) > 95:
        return 'pb'
    if re.search(r'[.;,»!?]$', t) or t.endswith(':'):
        return None
    if est_formule(t):
        return 'formule' if len(t) < 260 else None
    if ouvre_mecanisme(B, i):
        return 'mec0'
    if not re.match(r'^[A-ZÀÂÉÈÊÎÔÛÇ«“1-9]', t):
        return None
    if mots(t) < 3 or len(t) < 16 or len(t) > 130:
        return None
    return 'h4'


def construire(path, css, titre, chapeau):
    B = lire(path)
    out = ['<div class="nb %s">' % css]
    out.append('  <h2>%s</h2>' % esc(titre))
    out.append('  <p>%s</p>' % esc(chapeau))
    puces, mec = [], []
    nlettre = 0
    saut = -1

    def vider():
        if puces:
            out.append('  <ul>' + ''.join('<li>' + esc(x) + '</li>'
                                          for x in puces) + '</ul>')
            del puces[:]

    def vider_mec():
        if mec:
            out.append('  <p class="formula">' + esc(' '.join(mec)) + '</p>')
            del mec[:]

    def vider_tout():
        vider_mec()
        vider()

    for i, (kind, val) in enumerate(B):
        if i <= saut:
            continue

        if kind == 'tab':
            vider_tout()
            lignes = [l for l in val if any(c for c in l)]
            if not lignes:
                continue
            ent, corps = lignes[0], lignes[1:]
            th = ''.join('<th>' + esc(x) + '</th>' for x in ent)
            tr = ''.join('<tr>' + ''.join('<td>' + esc(c) + '</td>' for c in l)
                         + '</tr>' for l in corps)
            out.append('  <div class="table-wrap"><table class="dt"><tr>' + th
                       + '</tr>' + tr + '</table></div>')
            continue

        if kind == 'h2':
            # le titre du document : la page porte déjà le sien
            if re.match(r'^CHAPITRE\s*\d+\s*:', val.strip()):
                continue
            vider_tout()
            nlettre = 0
            out.append('  <h2>' + esc(val.strip()) + '</h2>')
            continue

        if kind == 'h3':
            vider_tout()
            t = RE_NUM.sub('', val).strip()
            out.append('  <h3>' + lettre(nlettre) + '. ' + esc(t) + '</h3>')
            nlettre += 1
            continue

        t = val
        if RE_MONTAGE.match(t):
            continue

        # ligne « … : » suivie de lignes « 👉 »
        if t.endswith(':') and i + 1 < len(B):
            suite, j = [], i + 1
            while j < len(B) and B[j][0] == 'txt':
                u = B[j][1]
                if not u.startswith('👉'):
                    break
                suite.append(RE_PUCE.sub('', u).strip())
                j += 1
            if len(suite) == 1 and not est_formule(suite[0]):
                corps = suite[0]
                if corps:
                    t = (t[:-1].rstrip() + ' ' + corps if corps[:1].islower()
                         else t + ' ' + corps)
                    saut = j - 1
            elif len(suite) >= 2:
                vider_mec()
                out.append('  <p>' + esc(t) + '</p>')
                puces.extend(suite)
                vider()
                saut = j - 1
                continue

        # le titre du document : la page porte déjà le sien
        if re.match(r'^CHAPITRE\s*\d+\s*:', t):
            continue

        c = classe_txt(B, i, t)

        # ligne « … : » suivie d'une énumération de lignes courtes
        if c is None and t.endswith(':') and i + 1 < len(B):
            suite, j = [], i + 1
            while j < len(B) and B[j][0] == 'txt':
                u = B[j][1]
                if (not u or u.startswith('→') or u.startswith('⬇')
                        or len(u) >= 160 or u.endswith(':')
                        or RE_MONTAGE.match(u)
                        or classe_txt(B, j, u) in ('h4', 'pb')):
                    break
                suite.append(RE_PUCE.sub('', u).strip())
                j += 1
            if len(suite) >= 2:
                vider_mec()
                out.append('  <p>' + esc(t) + '</p>')
                puces.extend(x for x in suite if x)
                vider()
                saut = j - 1
                continue

        if c == 'mec0':
            vider()
            mec.append(t)
            continue
        if c == 'mec':
            vider()
            if mec:
                mec.append(t)
            else:
                if out and out[-1].startswith('  <p>'):
                    mec.append(out.pop()[5:-4])
                mec.append(t)
            continue
        vider_mec()

        if c == 'pb':
            vider()
            out.append('  <h4>Problématique</h4>')
            out.append('  <p>' + esc(t) + '</p>')
            continue
        if c == 'formule':
            vider()
            out.append('  <p class="formula">' + esc(t) + '</p>')
            continue
        if c == 'h4':
            vider()
            lib = RE_NUM.sub('', t).strip()
            base = lib.lower().rstrip('.').strip()
            if base == 'cl':
                lib = 'Idée clé'
            elif base == 'phrase parfaite':
                lib = 'Phrase à retenir'
            lib = lib.rstrip(':').rstrip()
            out.append('  <h4>' + esc(lib) + '</h4>')
            continue

        if t.startswith('Lecture :') or t.startswith('Lecture du'):
            vider()
            lab, _, reste = t.partition(':')
            out.append('  <div class="db"><div class="dt">' + esc(lab.strip())
                       + '</div><div class="dd">' + esc(reste.strip())
                       + '</div></div>')
            continue
        if t.startswith('👉') or t.startswith('✅'):
            t = RE_PUCE.sub('', t).strip()
            if not t:
                continue
        if ouvre_mecanisme(B, i) and not puces:
            vider()
            mec.append(t)
            continue
        if est_formule(t) and len(t) < 260:
            vider()
            out.append('  <p class="formula">' + esc(t) + '</p>')
            continue
        if (RE_REF.search(t) and mots(t) >= 3 and len(t) < 240
                and re.search(r'[«»,]|\bdans\b', t)):
            vider()
            out.append('  <div class="db"><div class="dt">Référence</div>'
                       '<div class="dd">' + esc(t) + '</div></div>')
            continue
        if (t.endswith(';')
                or (len(t) < 115 and not re.search(r'[.?!:]$', t) and mots(t) >= 2)
                or (puces and len(t) < 115 and t[:1].islower() and t.endswith('.'))):
            puces.append(t)
            continue
        vider()
        out.append('  <p>' + esc(t) + '</p>')

    vider_tout()
    out.append('</div>')
    return '\n'.join(out)
