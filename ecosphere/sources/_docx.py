# -*- coding: utf-8 -*-
"""Extrait le texte d'un .docx en conservant les niveaux de titre."""
import re, sys, zipfile
from xml.etree import ElementTree as ET

NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

def texte(p):
    out = []
    for n in p.iter():
        if n.tag == W + 't':
            out.append(n.text or '')
        elif n.tag == W + 'tab':
            out.append('\t')
        elif n.tag == W + 'br':
            out.append('\n')
    return ''.join(out)

def style(p):
    pr = p.find(W + 'pPr')
    if pr is None:
        return ''
    s = pr.find(W + 'pStyle')
    return s.get(W + 'val') if s is not None else ''

def gras(p):
    """vrai si tout le texte du paragraphe est en gras"""
    runs = [r for r in p.findall(W + 'r') if (texte(r) or '').strip()]
    if not runs:
        return False
    for r in runs:
        pr = r.find(W + 'rPr')
        if pr is None or pr.find(W + 'b') is None:
            return False
    return True

def main(path):
    z = zipfile.ZipFile(path)
    doc = ET.fromstring(z.read('word/document.xml'))
    body = doc.find(W + 'body')
    for el in body:
        if el.tag == W + 'p':
            t = texte(el).strip()
            if not t:
                continue
            st = style(el)
            m = re.match(r'(?:Heading|Titre)(\d)', st)
            if m:
                print('#' * int(m.group(1)) + ' ' + t)
            elif gras(el):
                print('** ' + t)
            else:
                print(t)
        elif el.tag == W + 'tbl':
            print('[TABLEAU]')
            for tr in el.findall(W + 'tr'):
                cells = [texte(tc).strip().replace('\n', ' ')
                         for tc in tr.findall(W + 'tc')]
                print(' | '.join(cells))
            print('[/TABLEAU]')

main(sys.argv[1])
