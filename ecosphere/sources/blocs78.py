# -*- coding: utf-8 -*-
"""Énumération des blocs d'un cours, à l'identique de dump_blocs.mjs.

Sélecteur : h2, h3, h4, h5, p, li, .db, table, blockquote.
Un .db est traité comme un bloc unique : ses enfants et les tables qu'il
contiendrait sont ignorés. Le fil d'Ariane p = [h2, h3, h4] accompagne chaque
bloc, comme dans l'application.
"""
import html.parser
import json
import re

SEL = {'h2', 'h3', 'h4', 'h5', 'p', 'li', 'table', 'blockquote'}


class Blocs(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.pile = []          # balises ouvertes : (tag, classes)
        self.h2 = self.h3 = self.h4 = ''
        self.courant = None     # bloc en cours de collecte
        self.prof_db = 0        # profondeur d'imbrication dans un .db
        self.db = None

    # ------------------------------------------------------------- utilitaires
    def dans_db(self):
        return self.db is not None

    def ajouter(self, txt):
        if self.db is not None:
            self.db['buf'].append(txt)
            if self.db['zone']:
                self.db[self.db['zone']].append(txt)
        elif self.courant is not None:
            self.courant['buf'].append(txt)

    # ------------------------------------------------------------- événements
    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get('class', '').split()
        self.pile.append((tag, cls))

        if self.db is not None:
            self.prof_db += 1
            if tag == 'div' and 'dt' in cls:
                self.db['zone'] = 'dt'
            elif tag == 'div' and 'dd' in cls:
                self.db['zone'] = 'dd'
            return

        if tag == 'div' and 'db' in cls:
            self.fermer()
            self.db = {'buf': [], 'dt': [], 'dd': [], 'zone': None}
            self.prof_db = 0
            return

        if tag in SEL:
            self.fermer()
            self.courant = {'g': tag, 'buf': []}

    def handle_endtag(self, tag):
        if self.pile:
            self.pile.pop()
        if self.db is not None:
            if self.prof_db == 0 and tag == 'div':
                dt = norm(''.join(self.db['dt']))
                dd = norm(''.join(self.db['dd']))
                x = (dt + ' : ' + dd).strip() if (dt or dd) else norm(''.join(self.db['buf']))
                self.out.append({'g': 'db', 'x': x, 'dt': dt, 'dd': dd,
                                 'p': [self.h2, self.h3, self.h4]})
                self.db = None
                return
            if self.db['zone'] and tag == 'div':
                self.db['zone'] = None
            self.prof_db -= 1
            return
        if self.courant is not None and tag == self.courant['g']:
            self.fermer()

    def handle_data(self, data):
        self.ajouter(data)

    # --------------------------------------------------------------- clôture
    def fermer(self):
        if self.courant is None:
            return
        g = self.courant['g']
        x = norm(''.join(self.courant['buf']))
        if g == 'h2':
            self.h2, self.h3, self.h4 = x, '', ''
        elif g == 'h3':
            self.h3, self.h4 = x, ''
        elif g in ('h4', 'h5'):
            self.h4 = x
        self.out.append({'g': g, 'x': x, 'dt': '', 'dd': '',
                         'p': [self.h2, self.h3, self.h4]})
        self.courant = None


def norm(s):
    return re.sub(r'\s+', ' ', s or '').strip()


def enumerer(cours_html):
    """Les <li> sont imbriqués dans des <ul> : on les voit bien, et les
    <table> remontent avant leurs <tr>/<td>, comme dans le DOM."""
    p = Blocs()
    p.feed(cours_html)
    p.fermer()
    return p.out


if __name__ == '__main__':
    import io
    import sys
    r = {}
    for cle, chemin in (('27', 'cours_ch27.html'), ('28', 'cours_ch28.html')):
        r[cle] = enumerer(io.open(chemin, encoding='utf-8').read())
        par = {}
        for b in r[cle]:
            par[b['g']] = par.get(b['g'], 0) + 1
        print('ch', cle, len(r[cle]), 'blocs', par)
    io.open('blocs_2728.json', 'w', encoding='utf-8').write(
        json.dumps(r, ensure_ascii=False))
