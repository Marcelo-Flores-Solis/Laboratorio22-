# Paso 6:

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os

class SumaHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        
        if self.path == "/":
            base_dir = os.path.dirname(os.path.abspath(__file__))
            try:
                with open(os.path.join(base_dir, "eje6.html"), "rb") as f:
                    self.send_response(200)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    self.wfile.write(f.read())
            except FileNotFoundError:
                self.send_error(404, "Archivo eje6.html no encontrado")

    def do_POST(self):
        # Leer y procesar la suma 
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        try:
            data = json.loads(post_data)
            a = data.get("a", 0)
            b = data.get("b", 0)
            
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            
            respuesta = {"resultado": a + b} 
            self.wfile.write(json.dumps(respuesta).encode())
        except:
            self.send_error(400, "Error en los datos")

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), SumaHandler)
    print("Servidor listo en http://localhost:8000")
    server.serve_forever()