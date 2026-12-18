#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serveur de l'assistant IA d'ÉcoSphère.

Il sert l'application et expose l'unique point d'entrée dont le chat a besoin.
La clé de l'API reste ici : le navigateur ne la voit jamais, il ne parle qu'à
ce serveur, qui tourne sur la machine de l'élève.

    export ANTHROPIC_API_KEY=...          # ou : ant auth login
    python3 serveur.py ecosphere.html

Puis ouvrir http://127.0.0.1:8750/ dans un navigateur.
"""

import argparse
import json
import mimetypes
import os
import socketserver
import sys
import threading
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import assistant                                              # noqa: E402
import recherche                                              # noqa: E402

ETAT = {'index': None, 'client': None, 'app': None, 'web': True,
        'effort': 'medium', 'pret': False, 'erreur': None}
VERROU = threading.Lock()


def journal(*a):
    print('[assistant]', *a, flush=True)


# ------------------------------------------------------------------ démarrage

def demarrer(chemin_app, chemin_corpus, web, effort):
    ETAT['app'] = chemin_app
    ETAT['web'] = web
    ETAT['effort'] = effort
    journal('lecture du corpus…')
    ETAT['index'] = recherche.charger(chemin_corpus)
    journal('corpus : %d passages, %d termes indexés'
            % (ETAT['index'].n, len(ETAT['index'].post)))
    try:
        from anthropic import Anthropic
    except ImportError:
        ETAT['erreur'] = ("Le paquet « anthropic » n’est pas installé. "
                          "Lance : python3 -m pip install anthropic")
        journal(ETAT['erreur'])
        return
    try:
        ETAT['client'] = Anthropic()
    except Exception as e:                                    # noqa: BLE001
        ETAT['erreur'] = ("Aucune clé d’API n’a été trouvée (%s). Définis "
                          "ANTHROPIC_API_KEY, ou connecte-toi avec « ant auth login »."
                          % e)
        journal(ETAT['erreur'])
        return
    # la clé n'est vérifiée qu'à la première requête : mieux vaut s'en assurer
    # tout de suite que laisser l'élève découvrir le problème en posant sa question
    try:
        ETAT['client'].models.list(limit=1)
        ETAT['pret'] = True
        journal('clé d’API acceptée')
    except Exception as e:                                    # noqa: BLE001
        ETAT['erreur'] = lisible(str(e))
        journal('clé d’API refusée : %s' % e)


# ----------------------------------------------------------------- flux de chat

def sse(bloc):
    return ('data: %s\n\n' % json.dumps(bloc, ensure_ascii=False)).encode('utf-8')


def conduire(corps, ecrire):
    """Déroule une question : préparation, recherche, puis réponse en flux."""
    messages = [m for m in (corps.get('messages') or [])
                if m.get('role') in ('user', 'assistant') and m.get('content')]
    if not messages or messages[-1]['role'] != 'user':
        ecrire(sse({'t': 'erreur', 'message': 'Aucune question à traiter.'}))
        return
    contexte = corps.get('contexte') or None
    index, client = ETAT['index'], ETAT['client']

    ecrire(sse({'t': 'etape', 'quoi': 'recherche'}))
    prep = assistant.preparer(client, messages, contexte, journal)
    prec = [str(c) for c in (corps.get('chapitres_precedents') or []) if c]
    sources = []
    if not prep.get('hors_programme'):
        sources = assistant.rassembler(index, prep, contexte,
                                       chapitres_precedents=prec)
    elif contexte:
        sources = assistant.rassembler(index, prep, contexte, maxi=6,
                                       chapitres_precedents=prec)

    ecrire(sse({'t': 'sources', 'sources': [
        {'n': n, 'titre': p['titre'], 'fam': p['fam'],
         'lib': p['lib'], 'ch': p['ch'], 'renvoi': p['renvoi'],
         'extrait': p['texte'][:260]}
        for n, p in enumerate(sources, 1)]}))
    ecrire(sse({'t': 'etape', 'quoi': 'redaction'}))

    params = assistant.repondre(client, messages, sources, index, contexte, prep,
                                web=ETAT['web'], effort=ETAT['effort'])
    flux(client, params, ecrire, len(sources))


def flux(client, params, ecrire, n_sources, deja_sans_web=False):
    """Ouvre le flux du modèle et relaie ses morceaux de texte."""
    liens, tampon = [], ['']
    try:
        with client.beta.messages.stream(**params) as s:
            for ev in s:
                t = getattr(ev, 'type', '')
                if t == 'content_block_delta':
                    d = ev.delta
                    if getattr(d, 'type', '') == 'text_delta' and d.text:
                        tampon[0] += d.text
                        ecrire(sse({'t': 'texte', 'texte': d.text}))
                    elif getattr(d, 'type', '') == 'thinking_delta':
                        ecrire(sse({'t': 'etape', 'quoi': 'reflexion'}))
                elif t == 'content_block_start':
                    b = getattr(ev, 'content_block', None)
                    if getattr(b, 'type', '') == 'server_tool_use':
                        ecrire(sse({'t': 'etape', 'quoi': 'web'}))
            final = s.get_final_message()
    except Exception as e:                                    # noqa: BLE001
        msg = str(e)
        if (not deja_sans_web) and 'tools' in params and (
                'web_search' in msg or 'tool' in msg.lower()):
            journal('recherche web refusée par l’API — nouvelle tentative sans elle')
            p2 = dict(params)
            p2.pop('tools', None)
            ETAT['web'] = False
            ecrire(sse({'t': 'info', 'message': 'Recherche web indisponible : '
                                                'réponse établie sur les seuls cours.'}))
            return flux(client, p2, ecrire, n_sources, True)
        journal('erreur du modèle : %s' % msg)
        traceback.print_exc()
        ecrire(sse({'t': 'erreur', 'message': lisible(msg)}))
        return

    if getattr(final, 'stop_reason', '') == 'refusal':
        ecrire(sse({'t': 'erreur',
                    'message': 'Le modèle a décliné cette demande. Reformule-la, '
                               'ou pose-la autrement.'}))
        return

    for b in final.content:
        if getattr(b, 'type', '') == 'web_search_tool_result':
            c = getattr(b, 'content', None)
            if isinstance(c, list):
                for r in c:
                    u, ti = getattr(r, 'url', None), getattr(r, 'title', '')
                    if u:
                        liens.append({'url': u, 'titre': ti or u})
    if liens:
        ecrire(sse({'t': 'web', 'liens': liens}))

    u = getattr(final, 'usage', None)
    ecrire(sse({'t': 'fin', 'arret': getattr(final, 'stop_reason', ''),
                'jetons': {'entree': getattr(u, 'input_tokens', 0),
                           'sortie': getattr(u, 'output_tokens', 0),
                           'cache': getattr(u, 'cache_read_input_tokens', 0)} if u else {}}))


def lisible(msg):
    m = msg.lower()
    if 'authentication' in m or '401' in m or 'api key' in m or 'x-api-key' in m:
        return ("Le serveur n’a pas de clé d’API valide. Définis ANTHROPIC_API_KEY "
                "puis relance-le.")
    if 'rate' in m and 'limit' in m or '429' in m:
        return "Trop de requêtes d’affilée. Attends quelques secondes et réessaie."
    if 'overloaded' in m or '529' in m:
        return "Le modèle est surchargé en ce moment. Réessaie dans un instant."
    if 'credit' in m or 'billing' in m or 'quota' in m:
        return "Le crédit du compte Anthropic est épuisé ou la facturation est bloquée."
    if 'connection' in m or 'timeout' in m or 'timed out' in m:
        return "La connexion au modèle a échoué. Vérifie ton accès au réseau et réessaie."
    return "La réponse a échoué : %s" % msg[:300]


# --------------------------------------------------------------------- serveur

class Service(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    server_version = 'EcoSphere'

    def log_message(self, fmt, *a):
        pass

    # -- utilitaires
    def _envoyer(self, code, corps, ctype='application/json; charset=utf-8'):
        if isinstance(corps, (dict, list)):
            corps = json.dumps(corps, ensure_ascii=False).encode('utf-8')
        elif isinstance(corps, str):
            corps = corps.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(corps)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        try:
            self.wfile.write(corps)
        except (BrokenPipeError, ConnectionResetError):
            pass

    # -- GET
    def do_GET(self):
        chemin = self.path.split('?')[0]
        if chemin in ('/', '/index.html'):
            return self._fichier(ETAT['app'], 'text/html; charset=utf-8')
        if chemin == '/api/sante':
            return self._envoyer(200, {
                'pret': ETAT['pret'],
                'erreur': ETAT['erreur'],
                'modele': assistant.MODELE,
                'web': ETAT['web'],
                'passages': ETAT['index'].n if ETAT['index'] else 0,
            })
        voisin = os.path.join(os.path.dirname(os.path.abspath(ETAT['app'])),
                              os.path.basename(chemin))
        if chemin.count('/') == 1 and os.path.isfile(voisin):
            return self._fichier(voisin, mimetypes.guess_type(voisin)[0] or
                                 'application/octet-stream')
        self._envoyer(404, {'erreur': 'introuvable'})

    def _fichier(self, chemin, ctype):
        try:
            with open(chemin, 'rb') as f:
                d = f.read()
        except OSError as e:
            return self._envoyer(500, {'erreur': str(e)})
        self.send_response(200)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(d)))
        self.end_headers()
        try:
            self.wfile.write(d)
        except (BrokenPipeError, ConnectionResetError):
            pass

    # -- POST
    def do_POST(self):
        if self.path.split('?')[0] != '/api/chat':
            return self._envoyer(404, {'erreur': 'introuvable'})
        try:
            n = int(self.headers.get('Content-Length') or 0)
            corps = json.loads(self.rfile.read(n) or b'{}')
        except Exception:                                     # noqa: BLE001
            return self._envoyer(400, {'erreur': 'requête illisible'})

        if not ETAT['pret']:
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Connection', 'close')
            self.end_headers()
            self.wfile.write(sse({'t': 'erreur', 'message':
                                  ETAT['erreur'] or 'Serveur non prêt.'}))
            self.wfile.write(b'data: [FIN]\n\n')
            return

        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Accel-Buffering', 'no')
        self.send_header('Connection', 'close')
        self.end_headers()

        def ecrire(d):
            try:
                self.wfile.write(d)
                self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                raise

        try:
            conduire(corps, ecrire)
        except (BrokenPipeError, ConnectionResetError):
            journal('client parti en cours de réponse')
            return
        except Exception as e:                                # noqa: BLE001
            traceback.print_exc()
            try:
                ecrire(sse({'t': 'erreur', 'message': lisible(str(e))}))
            except Exception:                                 # noqa: BLE001
                return
        try:
            ecrire(b'data: [FIN]\n\n')
        except Exception:                                     # noqa: BLE001
            pass


class Serveur(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def trouver_app():
    """Cherche le fichier de l'application à côté du serveur, puis au-dessus."""
    import glob
    for dossier in (ICI, os.path.dirname(ICI),
                    os.path.join(ICI, '..', '..', 'livraisons')):
        trouves = sorted(glob.glob(os.path.join(dossier, 'ecosphere*.html')) +
                         glob.glob(os.path.join(dossier, 'app_v*.html')))
        if trouves:
            return os.path.abspath(trouves[-1])
    return None


def principal():
    ap = argparse.ArgumentParser(description="Serveur de l'assistant IA d'ÉcoSphère")
    ap.add_argument('app', nargs='?', default=None,
                    help="fichier HTML de l'application ; trouvé tout seul s'il "
                         "est posé à côté du serveur")
    ap.add_argument('--corpus', default=os.path.join(ICI, 'corpus.json'))
    ap.add_argument('--port', type=int, default=8750)
    ap.add_argument('--hote', default='127.0.0.1')
    ap.add_argument('--effort', default='medium',
                    choices=['low', 'medium', 'high', 'xhigh', 'max'])
    ap.add_argument('--sans-web', action='store_true',
                    help="n'autorise pas l'assistant à chercher sur le web")
    a = ap.parse_args()

    app = os.path.abspath(a.app) if a.app else trouver_app()
    if not app or not os.path.isfile(app):
        sys.exit('Application introuvable. Pose le fichier HTML d’ÉcoSphère à côté '
                 'de ce script, ou indique son chemin :\n'
                 '    python3 serveur.py /chemin/vers/ecosphere.html')
    corpus = os.path.abspath(a.corpus)
    if not os.path.isfile(corpus):
        sys.exit('corpus introuvable : %s\n'
                 '(il se construit avec : python3 bati_corpus.py)' % corpus)

    demarrer(app, corpus, not a.sans_web, a.effort)
    srv = Serveur((a.hote, a.port), Service)
    journal('application : %s' % app)
    journal('modèle : %s (effort %s)%s'
            % (assistant.MODELE, a.effort,
               '' if ETAT['web'] else ' — sans recherche web'))
    if not ETAT['pret']:
        journal('ATTENTION : %s' % ETAT['erreur'])
    journal('prêt sur http://%s:%d/' % (a.hote, a.port))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        journal('arrêt')


if __name__ == '__main__':
    principal()
