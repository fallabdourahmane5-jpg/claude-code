# -*- coding: utf-8 -*-
"""Montage des cours HTML des chapitres 7 et 8 de deuxième année.

Les textes structurés ch7_s.txt et ch8_s.txt sont convertis par cours78 au
vocabulaire HTML de l'application : titres h2/h3/h4, paragraphes, listes,
boîtes de formule, encadrés de définition et tableaux.
"""
import io

import cours78

PAGES = [
 ('27', 'ch7_s.txt', 'ch27-premium-course',
  'Deuxième année, chapitre 7 — L’évolution du système monétaire '
  'international depuis le XIXe siècle',
  'Comment les grandes puissances ont-elles organisé, depuis le XIXe siècle, '
  'la convertibilité des monnaies, l’ajustement des balances des paiements et '
  'la fourniture de liquidités internationales, et pourquoi chacun de ces '
  'systèmes est-il entré en crise ?'),
 ('28', 'ch8_s.txt', 'ch28-premium-course',
  'Deuxième année, chapitre 8 — Constitution et fonctionnement du marché '
  'mondial des capitaux',
  'Comment est-on passé de systèmes financiers nationaux encadrés par les '
  'États à un marché mondial des capitaux, et pourquoi cette ouverture a-t-elle '
  'créé de nouvelles formes d’instabilité ?'),
]

if __name__ == '__main__':
    for cle, src, css, titre, chapeau in PAGES:
        html = cours78.construire(src, css, titre, chapeau)
        io.open('cours_ch%s.html' % cle, 'w', encoding='utf-8').write(html)
        par = {}
        for tag in ('h2', 'h3', 'h4', 'p class="formula"', 'p>', 'li>',
                    'table', 'div class="db"'):
            par[tag] = html.count('<' + tag)
        print('cours_ch%s.html %d signes · %s'
              % (cle, len(html), ' · '.join('%s %d' % kv for kv in par.items())))
