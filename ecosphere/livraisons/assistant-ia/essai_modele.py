#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Doublure locale de l'API, pour les essais sans clé.

Elle parle le protocole de l'API Anthropic — mêmes routes, même flux
d'événements — mais ne contient aucun modèle : elle renvoie une réponse
fabriquée à partir des passages que le serveur lui a réellement transmis.

Elle sert à vérifier la mécanique de bout en bout : recherche, numérotation
des sources, flux, rendu des citations, liens vers les passages, erreurs et
réessai. Elle ne dit rien de la qualité des réponses du vrai modèle.

    python3 essai_modele.py --port 8751
    ANTHROPIC_BASE_URL=http://127.0.0.1:8751 ANTHROPIC_API_KEY=essai \\
        python3 serveur.py app.html
"""

import argparse
import json
import re
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

JOURNAL = []


def ev(t, **kw):
    d = dict(type=t, **kw)
    return ('event: %s\ndata: %s\n\n' % (t, json.dumps(d))).encode('utf-8')


def reponse_fabriquee(corps):
    """Compose une réponse à partir des sources reçues, avec des citations."""
    msgs = corps.get('messages') or []
    dernier = msgs[-1]['content'] if msgs else ''
    sources_txt = ''
    question = ''
    if isinstance(dernier, list):
        for b in dernier:
            t = b.get('text', '')
            if t.startswith('Question de l’élève :'):
                question = t.split(':', 1)[1].strip()
            else:
                sources_txt += t
    else:
        question = str(dernier)

    nums = [int(n) for n in re.findall(r'^\[(\d+)\]', sources_txt, re.M)]
    titres = dict(zip(nums, re.findall(r'^\[\d+\]\s*(.+)$', sources_txt, re.M)))
    hors = 'étrangère au programme' in sources_txt
    relance = 'suivi' in sources_txt

    if hors or not nums:
        return ("Cela ne figure pas dans tes cours d’ESH, je réponds donc de mémoire. "
                "%s\n\nJe ne suis pas certain du détail ; vérifie si le point compte.\n"
                % (question[:120] or 'Voici ce que je peux en dire.'))

    p = []
    if relance:
        p.append("Je reprends uniquement ce point, plus lentement.\n")
    p.append("**Réponse d’essai** — construite à partir des passages que le serveur a "
             "retrouvés dans ÉcoSphère.\n")
    for n in nums[:5]:
        p.append("- %s [[%d]]" % (titres.get(n, 'passage %d' % n)[:120], n))
    p.append("\nL’enchaînement tient parce que chaque étape conditionne la suivante "
             "[[%d]], et il se rompt dès que l’hypothèse tombe [[%d]].\n"
             % (nums[0], nums[min(1, len(nums) - 1)]))
    p.append("\nCe point ne figure pas dans tes cours, mais il éclaire le reste : "
             "c’est une remarque de culture générale, à prendre comme telle.")
    p.append("\n\n[[%d]] est le passage à relire en premier." % nums[0])
    return '\n'.join(p)


class Service(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith('/v1/models'):
            return self._json(200, {'data': [{'id': 'claude-opus-5-5',
                                              'display_name': 'Opus 5.5'}],
                                    'has_more': False})
        self._json(404, {'error': 'introuvable'})

    def _json(self, code, d):
        b = json.dumps(d).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_POST(self):
        n = int(self.headers.get('Content-Length') or 0)
        corps = json.loads(self.rfile.read(n) or b'{}')
        JOURNAL.append({'modele': corps.get('model'), 'corps': corps})

        # ---- la préparation : réponse structurée, comme le ferait Haiku
        if not corps.get('stream'):
            texte = self._preparation(corps)
            return self._json(200, {
                'id': 'msg_essai', 'type': 'message', 'role': 'assistant',
                'model': corps.get('model'), 'stop_reason': 'end_turn',
                'content': [{'type': 'text', 'text': texte}],
                'usage': {'input_tokens': 100, 'output_tokens': 40},
            })

        # ---- la réponse : même flux d'événements que l'API
        txt = reponse_fabriquee(corps)
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Connection', 'close')
        self.end_headers()
        w = self.wfile
        w.write(ev('message_start', message={
            'id': 'msg_essai', 'type': 'message', 'role': 'assistant',
            'model': corps.get('model'), 'content': [], 'stop_reason': None,
            'stop_sequence': None,
            'usage': {'input_tokens': 2000, 'output_tokens': 0,
                      'cache_read_input_tokens': 0, 'cache_creation_input_tokens': 0}}))
        w.write(ev('content_block_start', index=0,
                   content_block={'type': 'text', 'text': ''}))
        for i in range(0, len(txt), 28):
            w.write(ev('content_block_delta', index=0,
                       delta={'type': 'text_delta', 'text': txt[i:i + 28]}))
            w.flush()
            time.sleep(0.004)
        w.write(ev('content_block_stop', index=0))
        w.write(ev('message_delta', delta={'stop_reason': 'end_turn',
                                           'stop_sequence': None},
                   usage={'output_tokens': len(txt) // 4}))
        w.write(ev('message_stop'))
        w.flush()

    def _preparation(self, corps):
        """Reproduit la sortie structurée de l'étape de préparation."""
        m = corps.get('messages') or [{}]
        bloc = m[0].get('content') or ''
        if isinstance(bloc, list):
            bloc = ' '.join(b.get('text', '') for b in bloc)
        der = bloc.rsplit('ÉLÈVE :', 1)[-1].strip()
        avant = ''
        if 'ASSISTANT :' in bloc:
            avant = bloc.rsplit('ASSISTANT :', 1)[-1].split('ÉLÈVE :')[0]
        # le hors-programme se juge sur la dernière question seule
        hors = not re.search(
            r'économi|economi|chang|dette|capita|monnaie|keynes|march|inflation|'
            r'croissance|budget|social|entreprise|dollar|relance|mondialis|'
            r'chapitre|cours|dissert|compris|reprends|étape|etape|passage',
            der, re.I)
        suivi = bool(re.search(r'compris|reprends|cette étape|ce passage|réexplique',
                               der, re.I))
        req = [der]
        if suivi and avant:
            mots = re.findall(r"[A-Za-zÀ-ÿ']{5,}", der)
            for ph in re.split(r'(?<=[.!?])\s+', avant):
                if any(w.lower() in ph.lower() for w in mots):
                    req.append(ph[:200])
        ch = re.findall(r'chapitre\s+(\d+)', bloc, re.I)
        return json.dumps({
            'reformulation': der[:400],
            'requetes': req[:4] or [der],
            'chapitres': ch[:3],
            'hors_programme': hors,
            'intention': 'suivi' if suivi else ('autre' if hors else 'mecanisme'),
        }, ensure_ascii=False)


class Serveur(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=8751)
    a = ap.parse_args()
    print('[doublure] en écoute sur http://127.0.0.1:%d (aucun modèle réel)' % a.port,
          flush=True)
    Serveur(('127.0.0.1', a.port), Service).serve_forever()
