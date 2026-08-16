from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).parent

class NutriPlanHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        clean_path = path.split("?", 1)[0]
        if clean_path in ("/", "/home", "/products", "/foodlog") or clean_path.startswith("/meal/"):
            return str(ROOT / "index.html")
        return str(ROOT / clean_path.lstrip("/"))

    def log_message(self, format, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 4173), NutriPlanHandler)
print("NutriPlan server running on http://127.0.0.1:4173")
server.serve_forever()
