# Paso 9 

from wsgiref.simple_server import make_server
import json, os, mimetypes
from urllib.parse import unquote

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

equipos = [
    { "id": 1, "nombre": "Real Madrid", "ciudad": "Madrid", "nivelAtaque": 10, "nivelDefensa": 9},
    { "id": 2, "nombre": "Barcelona", "ciudad": "Barcelona", "nivelAtaque": 9, "nivelDefensa": 8},
    { "id": 3, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4}
]
id_incremental = 4

def servir_estatico(path):
    file_path = path.lstrip("/")
    nombre_archivo = file_path.replace("static/", "")
    
    if nombre_archivo == "" or path == "/":
        nombre_archivo = "index.html"
        
    full_path = os.path.join(STATIC_DIR, nombre_archivo)
    
    print(f"Buscando archivo en: {full_path}") 

    if not os.path.isfile(full_path):
        return None, None

    content_type, _ = mimetypes.guess_type(full_path)
    if content_type is None:
        content_type = "application/octet-stream"

    with open(full_path, "rb") as f:
        return f.read(), content_type

def app(environ, start_response):
    global id_incremental
    metodo = environ["REQUEST_METHOD"]
    path = unquote(environ["PATH_INFO"]) 

    # 1. Manejo de archivos estáticos 
    if path == "/" or path.startswith("/static/"):
        contenido, tipo = servir_estatico(path)
        if contenido:
            start_response("200 OK", [("Content-Type", tipo)])
            return [contenido]
        else:
            start_response("404 Not Found", [("Content-Type", "text/plain")])
            return [b"Archivo no encontrado"]

    # 2. API: Listar equipos 
    if path == "/equipos" and metodo == "GET":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(equipos).encode("utf-8")]

    # 3. API: Registrar equipo 
    if path == "/equipos" and metodo == "POST":
        length = int(environ.get("CONTENT_LENGTH", 0))
        body = environ["wsgi.input"].read(length).decode("utf-8")
        data = json.loads(body)
        
        nuevo_equipo = {
            "id": id_incremental,
            "nombre": data.get("nombre"),
            "ciudad": data.get("ciudad"),
            "nivelAtaque": data.get("nivelAtaque"),
            "nivelDefensa": data.get("nivelDefensa")
        }
        equipos.append(nuevo_equipo)
        id_incremental += 1
        
        start_response("201 Created", [("Content-Type", "application/json")])
        return [json.dumps(nuevo_equipo).encode("utf-8")]

    # 4. API: Consultar por ID 
    if path.startswith("/equipos/") and metodo == "GET":
        try:
            e_id = int(path.split("/")[-1])
            equipo = next((e for e in equipos if e["id"] == e_id), None)
            if equipo:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(equipo).encode("utf-8")]
            else:
                start_response("404 Not Found", [("Content-Type", "text/plain")])
                return [b"Equipo no encontrado"] 
        except ValueError:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"ID invalido"]

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no encontrada"]

if __name__ == "__main__":
    server = make_server("localhost", 8000, app)
    print("Servidor de Equipos (Fijo) corriendo en http://localhost:8000")
    server.serve_forever()