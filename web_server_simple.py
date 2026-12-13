from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import os
from logic import SistemAntrean

base_dir = os.path.dirname(os.path.abspath(__file__))
data_file = os.path.join(base_dir, "klinik_data.json")
sistem = SistemAntrean(data_file)

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        # Reload data for freshness
        sistem.load_data()
        
        html = "<html><head><meta charset='UTF-8'></head><body><h1>Antrean Klinik</h1>"
        html += "<table border='1'><tr><th>ID</th><th>Nama</th><th>Kategori</th></tr>"
        for p in sistem.antrean:
            html += f"<tr><td>{p.id_antrean}</td><td>{p.nama}</td><td>{p.kategori}</td></tr>"
        html += "</table><br><a href='/'>Refresh</a></body></html>"
        self.wfile.write(html.encode('utf-8'))

    def log_message(self, format, *args):
        return # Silent

def run_server():
    server = HTTPServer(('127.0.0.1', 8000), SimpleHandler)
    print("Server running at http://127.0.0.1:8000")
    server.serve_forever()

if __name__ == '__main__':
    run_server()
