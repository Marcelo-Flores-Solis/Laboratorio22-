# Paso 5: 

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os

class MiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, "eje5.html")

        if self.path == "/":
            try:
                with open(file_path, "rb") as f:
                    content = f.read()
                
                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(content)
            except FileNotFoundError:
                self.send_error(404, f"Archivo no encontrado en: {file_path}")

        elif self.path == "/saludo":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            data = {"msg": "Hola"}
            self.wfile.write(json.dumps(data).encode())
        
        else:
            self.send_error(404, "Ruta no encontrada")

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), MiHandler)
    print("Servidor corriendo en http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
        server.server_close()