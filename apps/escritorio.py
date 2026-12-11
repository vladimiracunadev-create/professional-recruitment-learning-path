"""Aplicación de escritorio: sirve el portal incluido en este equipo y lo abre en el navegador.

No usa internet ni guarda datos. La opción --check cuenta las clases empaquetadas y termina.
"""
import functools
import http.server
import re
import sys
import threading
import webbrowser
from pathlib import Path

# PyInstaller descomprime los datos en _MEIPASS; desde el repositorio se usa site/.
SITE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1])) / "site"
CLASSES = 449


def count_classes():
    return sum(bool(re.fullmatch(r"B\d\d-C\d\d\.html", p.name)) for p in SITE.glob("01-learning-path/*/*.html"))


class Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".svg": "image/svg+xml", ".css": "text/css"}

    def log_message(self, *args):
        pass


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    found = count_classes()
    if "--check" in sys.argv:
        ok = found >= CLASSES and (SITE / "09-interview-simulator" / "web" / "datos.js").stat().st_size > 10000
        print(f"clases incluidas: {found} · {'correcto' if ok else 'INCOMPLETO'}")
        sys.exit(0 if ok else 1)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
    address = f"http://127.0.0.1:{server.server_address[1]}/index.html"
    print(f"Ruta de aprendizaje: {found} clases.\nAbierta en {address}\nCierra esta ventana para salir.", flush=True)
    if "--sin-navegador" not in sys.argv:
        threading.Timer(0.3, webbrowser.open, [address]).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
