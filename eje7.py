# Paso 7:

from wsgiref.simple_server import make_server


def app(environ, start_response):
    path = environ.get("PATH_INFO", "/")

    if path == "/":
        status = "200 OK"
        respuesta = [b"Inicio"] 
        
    elif path == "/saludo":
        status = "200 OK"
        respuesta = [b"Hola mundo desde WSGI"]
        
    else:
        status = "404 Not Found"
        respuesta = [b"No encontrado"]

    # deifnimos texto plano
    headers = [("Content-Type", "text/plain; charset=utf-8")]
    
    start_response(status, headers)

    
    return respuesta

if __name__ == "__main__":
    server = make_server("localhost", 8000, app)
    print("Servidor WSGI corriendo en http://localhost:8000")
    print("Rutas disponibles: / y /saludo")
    
    server.serve_forever()