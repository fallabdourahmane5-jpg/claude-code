# -*- coding: utf-8 -*-
"""Extraction des charges utiles de l'application."""
import json, re, sys

APP = sys.argv[1] if len(sys.argv) > 1 else '../../versions/app_v234.html'
S = open(APP, encoding='utf-8').read()


def script(idd):
    i = S.find('<script id="%s"' % idd)
    if i < 0:
        raise SystemExit('script introuvable : ' + idd)
    e = S.find('</script>', i)
    return S[i:e]


def litteral(src, nom, depuis=0):
    """Renvoie le littéral JSON affecté à `nom`, par appariement d'accolades."""
    m = re.search(r'(?:var|const|let)\s+%s\s*=\s*([\[{])' % re.escape(nom), src[depuis:])
    if not m:
        raise SystemExit('variable introuvable : ' + nom)
    d = depuis + m.start(1)
    ouvre, ferme = src[d], (']' if src[d] == '[' else '}')
    prof, i, chaine, ech = 0, d, False, False
    while i < len(src):
        c = src[i]
        if chaine:
            if ech: ech = False
            elif c == '\\': ech = True
            elif c == '"': chaine = False
        else:
            if c == '"': chaine = True
            elif c == ouvre: prof += 1
            elif c == ferme:
                prof -= 1
                if prof == 0:
                    return json.loads(src[d:i + 1])
        i += 1
    raise SystemExit('littéral non terminé : ' + nom)


if __name__ == '__main__':
    for idd, nom in [('eco-recherche-v218', 'D'), ('eco-autour-notion', 'D'),
                     ('eco-atlas-idees', 'DATA'), ('eco-resumes', 'D'),
                     ('eco-flashcards-v227', 'F'),
                     ('v142-subjects-premium-engine', 'SUBJECTS_BANK_PREMIUM'),
                     ('eco-sujets-v198', 'D'), ('eco-maj-sujets', 'NEW9'),
                     ('eco-maj-sujets-2', 'NEW'), ('eco-auteurs-v196', 'D')]:
        try:
            o = litteral(script(idd), nom)
            t = type(o).__name__
            n = len(o)
            ap = (list(o)[:3] if isinstance(o, dict)
                  else json.dumps(o[0], ensure_ascii=False)[:160] if o else '')
            print('%-30s %-22s %-5s %6d  %s' % (idd, nom, t, n, ap))
        except SystemExit as e:
            print('%-30s %-22s ERREUR %s' % (idd, nom, e))
