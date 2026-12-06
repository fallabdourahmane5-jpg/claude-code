# -*- coding: utf-8 -*-
import io, json, sys
B = json.load(io.open('blocs_2728.json', encoding='utf-8'))
import don78_sp
ch = sys.argv[1]
for cle in sys.argv[2:]:
    s = [x for x in don78_sp.SP[ch] if x['cle'] == cle][0]
    print('===== %s  [%d,%d)  %s' % (cle, s['a'], s['b'], s['lib']))
    for i in range(s['a'], s['b']):
        b = B[ch][i]
        t = b['x'] if b['g'] != 'db' else (b['dt'] + ' :: ' + b['dd'])
        print('%4d %-5s %s' % (i, b['g'], t))
