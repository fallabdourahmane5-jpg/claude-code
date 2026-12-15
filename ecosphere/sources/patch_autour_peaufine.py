# -*- coding: utf-8 -*-
"""Peaufinage de la section « Autour d'une notion ».

Applique aux dossiers existants les retouches déclarées dans les modules pf_* :
raisonnement réécrit, corrections ciblées, suppressions de répétitions, ajouts,
liens de chapitre, notions voisines, et la nouvelle rubrique « Ce que les
chapitres récents ajoutent ».

Le moteur de rendu est lui aussi retouché : il affiche la nouvelle rubrique,
l'inclut dans la recherche, et cesse d'affirmer qu'une notion « hors-cours »
ne figure dans aucun chapitre chargé lorsque les chapitres récents en parlent.
"""

import json
import re
import sys

import pf_base
import pf_rep

import pf_15      # noqa: F401
import pf_20a     # noqa: F401
import pf_20b     # noqa: F401
import pf_21      # noqa: F401
import pf_div     # noqa: F401

from pf_base import MAJ, LIBCH, TITCH

SRC = sys.argv[1] if len(sys.argv) > 1 else '../versions/app_v233.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '../versions/app_v234.html'

s = open(SRC, encoding='utf-8').read()

# --------------------------------------------------------------- charge utile
i = s.find('id="eco-autour-notion"')
assert i > 0, 'bloc « Autour d’une notion » introuvable'
j = s.find('var D = ', i)
assert j > 0, 'charge D introuvable'
k = s.find('\n', j)
brut = s[j:k][len('var D = '):].rstrip()
assert brut.endswith(';')
D = json.loads(brut[:-1])
assert json.dumps(D, ensure_ascii=False, separators=(',', ':')) == brut[:-1], \
    'la charge ne se réécrit pas à l’identique'

dos = {x['cle']: x for x in D['dossiers']}
print('dossiers lus : %d (%d ensembles)' % (len(dos), len(D['ensembles'])))

# ------------------------------------------------- contrôle des noms d'auteur
AUTEURS = set(json.load(open('vz_ref.json', encoding='utf-8'))['auteurs'])


def nz(t):
    return ' '.join(str(t).lower().split())[:120]


CHAMPS = (('mec', 't'), ('args', 'a'), ('crit', 't'), ('aut', 'n'),
          ('faits', 'f'), ('diss', 'q'))

bilan = dict(dossiers=0, expl=0, defi=0, court=0, etat=0, fix=0, sup=0,
             ch=0, voisins=0, apports=0, **{c: 0 for c, _ in CHAMPS})
inconnus = []

for cle, up in MAJ.items():
    x = dos.get(cle)
    assert x is not None, 'dossier inconnu : ' + cle
    bilan['dossiers'] += 1

    # --- textes d'ensemble
    for champ in ('expl', 'defi', 'court'):
        if up[champ]:
            x[champ] = up[champ]
            bilan[champ] += 1
    if up['etat']:
        x['etat'] = up['etat']
        bilan['etat'] += 1
    if up['poids'] is not None:
        x['poids'] = up['poids']

    # --- corrections ciblées puis suppressions, sur les index d'origine
    for champ, _ in CHAMPS:
        rempl = up['fix'].get(champ) or {}
        retire = set(up['sup'].get(champ) or [])
        if not rempl and not retire:
            continue
        courant = x.get(champ)
        assert isinstance(courant, list), '%s : champ %s absent' % (cle, champ)
        for idx, item in rempl.items():
            assert 0 <= idx < len(courant), \
                '%s : index %s hors de %s (%d éléments)' % (cle, idx, champ, len(courant))
            courant[idx] = item
            bilan['fix'] += 1
        for idx in retire:
            assert 0 <= idx < len(courant), \
                '%s : suppression %s hors de %s' % (cle, idx, champ)
        if retire:
            x[champ] = [it for n, it in enumerate(courant) if n not in retire]
            bilan['sup'] += len(retire)

    # --- ajouts, sans jamais dupliquer un item déjà présent
    for champ, cle_texte in CHAMPS:
        ajouts = up['add'].get(champ) or []
        if not ajouts:
            continue
        courant = x.get(champ)
        if not isinstance(courant, list):
            courant = []
            x[champ] = courant
        vus = {nz(it.get(cle_texte, '')) for it in courant if isinstance(it, dict)}
        for it in ajouts:
            if nz(it[cle_texte]) in vus:
                continue
            courant.append(dict(it))
            vus.add(nz(it[cle_texte]))
            bilan[champ] += 1

    # --- liens de chapitre
    liens = x.setdefault('liens', {})
    chs = liens.setdefault('ch', [])
    for N in up['ch']:
        if any(str(c.get('k')) == str(N) for c in chs):
            continue
        n = len(up['add'].get('mec') or []) + len(up['add'].get('aut') or [])
        n += len(up['add'].get('faits') or []) + len(up['add'].get('diss') or [])
        n += sum(1 for a in up['apports'] if a['ch'] == str(N))
        assert N in LIBCH, 'libellé de chapitre manquant : ' + N
        chs.append({'k': str(N), 'n': max(1, n), 'lib': LIBCH[N],
                    'titre': TITCH.get(N, '')})
        bilan['ch'] += 1

    # --- notions voisines
    vois = x.setdefault('voisins', [])
    for v in up['voisins']:
        assert v in dos, '%s : voisin inconnu %s' % (cle, v)
        if v != cle and v not in vois:
            vois.append(v)
            bilan['voisins'] += 1

    # --- apports : le repère est résolu en numéro de bloc
    if up['apports']:
        apo = []
        for a in up['apports']:
            b, titre = pf_rep.resoudre(a['ch'], a['rep'])
            apo.append({'ch': a['ch'], 'lib': LIBCH[a['ch']], 'b': b,
                        'sec': titre, 'pas': a['pas'], 'ap': a['ap'],
                        'mob': a['mob']})
            bilan['apports'] += 1
        x['apo'] = apo

    # --- contrôle : aucun auteur hors de la base de l'application
    for a in (x.get('aut') or []):
        if a.get('n') not in AUTEURS:
            inconnus.append('%s → %s' % (cle, a.get('n')))

if inconnus:
    raise SystemExit('auteurs absents de la base de l’application :\n  '
                     + '\n  '.join(sorted(set(inconnus))))

# les chapitres restent classés par poids décroissant
for x in D['dossiers']:
    ch = (x.get('liens') or {}).get('ch')
    if isinstance(ch, list):
        ch.sort(key=lambda c: -int(c.get('n') or 0))

neuf = 'var D = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';'
s = s[:j] + neuf + s[k:]

# ------------------------------------------------------------------ le moteur
deb = s.find('id="eco-autour-notion"')
fin = s.find('</script>', deb)
assert fin > deb
moteur = s[deb:fin]
avant = len(moteur)


def remplacer(vieux, neuf_, combien=1):
    global moteur
    n = moteur.count(vieux)
    assert n == combien, 'motif attendu %d fois, trouvé %d :\n%s' % (combien, n, vieux[:160])
    moteur = moteur.replace(vieux, neuf_)


# (1) la recherche doit atteindre les apports
remplacer(
    "  (x.liens.au || []).forEach(function(a){ b.push(a); });",
    "  (x.liens.au || []).forEach(function(a){ b.push(a); });\n"
    "  (x.apo || []).forEach(function(a){ b.push(a.pas, a.sec, a.ap, a.mob, a.lib); });"
)

# (2) le sommaire
remplacer(
    "    som.push(['an-x-exp','Le raisonnement']);",
    "    som.push(['an-x-exp','Le raisonnement']);\n"
    "    if(x.apo && x.apo.length) som.push(['an-x-apo','Apports des chapitres récents']);"
)

# (2 bis) le sommaire d'un dossier hors-cours dont les cours disent quelque chose
remplacer(
    """  som.push(['an-x-lie','Liens dans ÉcoSphère']);""",
    """  if(x.etat === 'hors-cours'){
    if((x.mec || []).length) som.push(['an-x-mec','Ce que les cours en disent']);
    if((x.args || []).length) som.push(['an-x-arg','Arguments et limites']);
    if((x.aut || []).length) som.push(['an-x-aut','Auteurs cités']);
    if((x.faits || []).length) som.push(['an-x-fai','Faits et chiffres']);
  }
  som.push(['an-x-lie','Liens dans ÉcoSphère']);"""
)

# (2 ter) l'étiquette de la liste ne doit pas nier un chapitre qui parle de la notion
remplacer(
    """            '<span class="an-et ' + x.etat + '">' + ETIQ[x.etat] + '</span></div>';""",
    """            '<span class="an-et ' + x.etat + '">' + etiq(x) + '</span></div>';"""
)
remplacer(
    """var ETIQ = {redige:'dossier complet', 'a-venir':'à venir',
            'hors-cours':'hors des cours chargés', renvoi:'renvoi'};""",
    """var ETIQ = {redige:'dossier complet', 'a-venir':'à venir',
            'hors-cours':'hors des cours chargés', renvoi:'renvoi'};

/* une notion seulement effleurée par les cours n'en est pas absente */
function etiq(x){
  if(x.etat === 'hors-cours' && ((x.mec || []).length + (x.args || []).length +
     (x.aut || []).length + (x.faits || []).length)) return 'abordée ponctuellement';
  return ETIQ[x.etat];
}"""
)

# (3) le rendu de la rubrique, juste après le raisonnement
remplacer(
    """    h += bloc('an-x-exp', 'Le raisonnement en détail', '🧠',
      '<p class="an-p">' + esc(x.expl) + '</p>');""",
    """    h += bloc('an-x-exp', 'Le raisonnement en détail', '🧠',
      '<p class="an-p">' + esc(x.expl) + '</p>');
    if(x.apo && x.apo.length) h += bloc('an-x-apo',
      'Ce que les chapitres récents ajoutent', '🆕', blocApports(x));"""
)

# (4) la fonction de rendu des apports, avant rendreDossier
remplacer(
    "function rendreDossier(cle){",
    """function blocApports(x){
  return '<p class="an-apoi">Chaque encadré renvoie au passage précis du cours : '
    + 'ce qu’il apporte à la notion, et comment s’en servir en dissertation.</p>'
    + x.apo.map(function(a){
    return '<div class="an-apo">' +
      '<div class="an-apoh"><span class="an-apoch">' + esc(a.lib) + '</span>' +
      '<b>' + esc(a.pas) + '</b></div>' +
      '<p class="an-apos">' + esc(a.sec) + '</p>' +
      '<p class="an-apoa"><b>Ce que ce passage apporte —</b> ' + esc(a.ap) + '</p>' +
      '<p class="an-apom"><b>Comment le mobiliser —</b> ' + esc(a.mob) + '</p>' +
      '<div class="an-lk"><button data-cours="' + a.ch + ':' + a.b + '">' +
      '📖 Lire ce passage du cours</button></div></div>';
  }).join('');
}

function rendreDossier(cle){"""
)

# (5) la matière des dossiers hors-cours ne doit plus rester invisible,
#     et l'avertissement ne doit plus nier des chapitres qui en parlent
remplacer(
    """  } else if(x.etat === 'hors-cours'){
    h += '<div class="an-s"><div class="an-att">Cette notion ne figure pas dans les ' +
      'chapitres actuellement chargés dans ÉcoSphère. Aucun dossier n’a donc été ' +
      'rédigé : il le sera dès que le chapitre correspondant sera ajouté, afin de ne ' +
      'produire aucune définition ni aucune attribution d’auteur qui ne soit justifiée ' +
      'par les cours.</div></div>';""",
    """  } else if(x.etat === 'hors-cours'){
    var mat = (x.mec || []).length + (x.args || []).length +
              (x.aut || []).length + (x.faits || []).length;
    if(mat){
      h += '<div class="an-s"><div class="an-att">Cette notion n’a pas encore de ' +
        'dossier complet : les chapitres chargés ne la traitent que de façon ' +
        'ponctuelle. Voici ce qu’ils en disent, et les chapitres où la retrouver. ' +
        'Le dossier sera rédigé lorsqu’un chapitre la développera, afin de ne ' +
        'produire aucune définition ni aucune attribution d’auteur qui ne soit ' +
        'justifiée par les cours.</div></div>';
      if((x.mec || []).length) h += bloc('an-x-mec', 'Ce que les cours en disent', '⚙️',
        x.mec.map(function(m, i){
          return '<div class="an-etape"><div class="an-num">' + (i + 1) + '</div>' +
            '<div><b>' + esc(m.t) + '</b><p>' + esc(m.e) + '</p></div></div>';
        }).join(''));
      if((x.args || []).length) h += bloc('an-x-arg', 'Arguments, conditions et limites', '⚖️',
        x.args.map(function(a){
          return '<div class="an-blo"><p class="an-a">' + esc(a.a) + '</p>' +
            '<div class="an-cond"><span class="an-sl">Conditions de validité</span>' + esc(a.cond) + '</div>' +
            '<div class="an-lim"><span class="an-sl">Limites</span>' + esc(a.lim) + '</div></div>';
        }).join(''));
      if((x.aut || []).length) h += bloc('an-x-aut', 'Les auteurs cités sur cette notion', '👤',
        x.aut.map(function(a){
          return '<div class="an-aut"><div class="n" data-aut="' + esc(a.n) + '">' + esc(a.n) + '</div>' +
            '<p class="i">' + esc(a.i) + '</p><p class="pz">' + esc(a.p) + '</p></div>';
        }).join(''));
      if((x.faits || []).length) h += bloc('an-x-fai', 'Faits, exemples et chiffres', '📊',
        x.faits.map(function(f){
          return '<div class="an-fait"><p class="f">' + esc(f.f) + '</p>' +
            '<p class="pz"><b>Ce que cela montre —</b> ' + esc(f.p) + '</p></div>';
        }).join(''));
    } else {
      h += '<div class="an-s"><div class="an-att">Cette notion ne figure pas dans les ' +
        'chapitres actuellement chargés dans ÉcoSphère. Aucun dossier n’a donc été ' +
        'rédigé : il le sera dès que le chapitre correspondant sera ajouté, afin de ne ' +
        'produire aucune définition ni aucune attribution d’auteur qui ne soit justifiée ' +
        'par les cours.</div></div>';
    }"""
)

# (6) le bouton « Lire ce passage du cours »
remplacer(
    """  var a = t.closest('[data-anc]');""",
    """  var pc = t.closest('[data-cours]');
  if(pc){
    var p = String(pc.getAttribute('data-cours')).split(':');
    var ch = p[0], bl = Number(p[1]);
    try{
      if(typeof window.__ecoOuvrirRenvoi === 'function'){
        window.__ecoOuvrirRenvoi(['ch', ch, bl]);
        return;
      }
    }catch(e){}
    try{
      if(typeof openCh === 'function') openCh(Number(ch) || ch);
      if(typeof showSect === 'function') showSect('cours');
    }catch(e2){}
    return;
  }
  var a = t.closest('[data-anc]');"""
)

s = s[:deb] + moteur + s[fin:]
print('moteur : %d → %d octets' % (avant, len(moteur)))

# ---------------------------------------------------------------------- style
CSS = """
  #pg-autour .an-apoi{font-size:.85rem;color:var(--an-txt2);line-height:1.6;margin:0 0 12px}
  #pg-autour .an-apo{border:1px solid var(--an-bord);border-left:3px solid var(--an-acc);
    border-radius:0 11px 11px 0;padding:12px 15px;margin-bottom:10px;background:#fff}
  #pg-autour .an-apoh{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;margin-bottom:4px}
  #pg-autour .an-apoh b{font-size:.92rem;color:var(--an-txt)}
  #pg-autour .an-apoch{flex:0 0 auto;font-size:.68rem;font-weight:800;text-transform:uppercase;
    letter-spacing:.04em;background:var(--an-acc);color:#fff;border-radius:999px;padding:3px 9px}
  #pg-autour .an-apos{font-size:.79rem;color:var(--an-gris);font-style:italic;margin:0 0 7px}
  #pg-autour .an-apoa,#pg-autour .an-apom{font-size:.88rem;line-height:1.64;
    color:var(--an-txt2);margin:0 0 6px}
  #pg-autour .an-apom{margin-bottom:9px}
  #pg-autour .an-apoa b,#pg-autour .an-apom b{color:var(--an-txt)}
</style>"""

cs = s.rfind('<style', 0, s.find('id="eco-autour-notion"'))
ce = s.find('</style>', cs)
assert cs > 0 and ce > cs, 'feuille de style de la section introuvable'
assert '.an-apo{' not in s[cs:ce], 'style déjà appliqué'
s = s[:ce] + CSS + s[ce + len('</style>'):]

open(DST, 'w', encoding='utf-8').write(s)

print('dossiers retouchés : %d' % bilan['dossiers'])
print('  raisonnements réécrits %d · définitions %d · résumés %d · états %d'
      % (bilan['expl'], bilan['defi'], bilan['court'], bilan['etat']))
print('  items corrigés %d · supprimés %d' % (bilan['fix'], bilan['sup']))
print('  ajouts : mécanismes %d · arguments %d · critiques %d · auteurs %d · '
      'faits %d · pistes %d'
      % (bilan['mec'], bilan['args'], bilan['crit'], bilan['aut'],
         bilan['faits'], bilan['diss']))
print('  liens de chapitre %d · voisins %d · apports %d'
      % (bilan['ch'], bilan['voisins'], bilan['apports']))
print('%s → %s (%.2f Mo)' % (SRC, DST, len(s) / 1048576))
