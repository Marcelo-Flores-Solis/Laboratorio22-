# Paso 8: 

import json


libros = [
    { "id": 1, "titulo": "1984", "autor": "George Orwell", "año": 1949 }
]
id_incremental = 2

def app(environ, start_response):
    global id_incremental
    path = environ.get("PATH_INFO", "")
    metodo = environ.get("REQUEST_METHOD", "")

    # a) Listar libros 
    if path == "/libros" and metodo == "GET":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(libros).encode("utf-8")]

    # b) Registrar un nuevo libro
    elif path == "/libros" and metodo == "POST":
        try:
            length = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(length)
            data = json.loads(body)

            nuevo_libro = {
                "id": id_incremental,
                "titulo": data.get("titulo"),
                "autor": data.get("autor"),
                "año": data.get("año")
            }
            libros.append(nuevo_libro)
            id_incremental += 1

            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(nuevo_libro).encode("utf-8")]
        except Exception:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"Error procesando el JSON"]

    # c) Consultar un libro por ID 
    elif path.startswith("/libros/") and metodo == "GET":
        try:
            libro_id = int(path.split("/")[-1])
            libro = next((l for l in libros if l["id"] == libro_id), None)

            if libro:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(libro).encode("utf-8")]
            else:
                start_response("404 Not Found", [("Content-Type", "text/plain")])
                return [b"Libro no encontrado"]
        except ValueError:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"ID no valido"]


    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no encontrada"]