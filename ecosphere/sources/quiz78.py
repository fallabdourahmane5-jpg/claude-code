# -*- coding: utf-8 -*-
"""Assemblage de la banque de quiz des chapitres 27 et 28.

Concatène les lots, renumérote les identifiants, répartit la position de la
bonne réponse entre A, B, C et D, vérifie la forme et écrit quiz_2728.json.
"""
import io
import json

import q_base as Q
import don27_quiz_a, don27_quiz_b, don27_quiz_c
import don28_quiz_a, don28_quiz_b, don28_quiz_c

LOTS = {27: [don27_quiz_a.L, don27_quiz_b.L, don27_quiz_c.L],
        28: [don28_quiz_a.L, don28_quiz_b.L, don28_quiz_c.L]}


def assembler(ch):
    Qs = []
    for lot in LOTS[ch]:
        Qs.extend(lot.Q)
    Qs.sort(key=lambda q: (q['sp'], q['b']))
    for i, q in enumerate(Qs, 1):
        q['id'] = 'ch%d-q%03d' % (ch, i)
    Q.equilibrer(Qs, graine=ch)
    return Qs


def main():
    tout = {}
    for ch in (27, 28):
        Qs = assembler(ch)
        # contrôle d'intégrité : la bonne réponse suit son contenu
        for q in Qs:
            if q['type'] == 'qcm':
                assert len(q['opts']) == 4 and len(q['why']) == 3
                assert 0 <= q['ans'] < 4
        pb = Q.verifier(Qs, ch, mini_par_sp=4)
        print('--- chapitre %d' % ch)
        for p in pb:
            print('   !', p)
        Q.bilan(Qs, ch)
        tout[str(ch)] = Qs
    with io.open('quiz_2728.json', 'w', encoding='utf-8') as f:
        f.write(json.dumps(tout, ensure_ascii=False))
    print('quiz_2728.json écrit :',
          sum(len(v) for v in tout.values()), 'questions')


if __name__ == '__main__':
    main()
