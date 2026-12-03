"""Serve the demonstrator locally without browser caching.

    python3 demonstrator/serve.py          # then open http://localhost:8000/demonstrator/

Same as `python3 -m http.server`, but browsers always load the latest CSS and
JavaScript, so your changes show up on a normal reload.
"""
import functools
import http.server
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # repository root, like GitHub Pages


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    handler = functools.partial(NoCacheHandler, directory=str(ROOT))
    print(f'Serving on http://localhost:{port}/demonstrator/  (Ctrl+C to stop)')
    http.server.ThreadingHTTPServer(('', port), handler).serve_forever()
