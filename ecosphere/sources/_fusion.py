# -*- coding: utf-8 -*-
import io, re

def lire(p): return io.open(p, encoding='utf-8').read()
def ecrire(p, s): io.open(p, 'w', encoding='utf-8').write(s)

def bloc(s, front):
    i = s.find("c('" + front)
    if i < 0: return None, None
    j = s.find("\n\nc(", i)
    if j < 0: j = len(s)
    return i, j

def supprimer(path, front):
    s = lire(path); i, j = bloc(s, front)
    if i is None: print('MANQUE', path, front[:55]); return
    s = s[:i].rstrip('\n') + "\n\n" + s[j:].lstrip('\n')
    ecrire(path, re.sub(r"\n{3,}", "\n\n", s))
    print('  supprimée :', path, '·', front[:60])

def aussi(path, front, chs):
    s = lire(path); i, j = bloc(s, front)
    if i is None: print('MANQUE', path, front[:55]); return
    b = s[i:j]
    if 'aussi=' in b:
        b = re.sub(r"aussi=\[[^\]]*\]", "aussi=[%s]" % ','.join("'%s'" % c for c in chs), b)
    else:
        k = b.rfind(')')
        b = b[:k] + ", aussi=[%s]" % ','.join("'%s'" % c for c in chs) + b[k:]
    ecrire(path, s[:i] + b + s[j:])
    print('  rattachée :', path, '·', front[:50], '→', chs)

print('— doublons internes')
supprimer('fc_ch07.py', 'Que désigne le service de la dette ?')
supprimer('fc_ch08.py', 'Qui sont les parties prenantes de l’entreprise ?')
supprimer('fc_ch08.py', 'Qu’est-ce que la responsabilité sociale des entreprises ?')
supprimer('fc_ch08.py', 'Pourquoi le numérique favorise-t-il les positions oligopolistiques ?')
supprimer('fc_ch06.py', 'Comment calcule-t-on la productivité globale des facteurs ?')
supprimer('fc_ch25.py', 'Quel résultat l’exemple des 100 millions consacrés aux lycées illustre-t-il ?')

print('— doublons entre chapitres')
supprimer('fc_ch02.py', 'Quels sont les trois objectifs du triangle d’incompatibilité de Mundell ?')
aussi('fc_ch25.py', 'Quels trois objectifs le triangle des incompatibilités de Mundell met-il en concurrence ?', ['2'])

supprimer('fc_ch26.py', 'Qu’énonce la formule attribuée à Helmut Schmidt ?')
aussi('fc_ch01.py', 'Quelle formule le chancelier Helmut Schmidt a-t-il donnée', ['26'])

supprimer('fc_ch08.py', 'Quelles trois dynamiques Henri Bourguinat identifie-t-il dans la financiarisation ?')
supprimer('fc_ch25.py', 'Quels sont les trois D de la globalisation financière selon Henri Bourguinat ?')
aussi('fc_ch02.py', 'Que désigne la règle des 3D formulée par Henri Bourguinat en 1987 ?', ['8','25'])

supprimer('fc_ch08.py', 'Quelle part des actifs occupés sont indépendants en France, et quelle part salariés ?')
aussi('fc_ch10.py', 'Quelle part des personnes en emploi est salariée en France en 2025 ?', ['8'])

supprimer('fc_ch06.py', 'Quelle différence sépare un revenu d’un patrimoine ?')
aussi('fc_ch01.py', 'Quelle différence sépare la richesse comme flux de la richesse comme stock ?', ['6'])
