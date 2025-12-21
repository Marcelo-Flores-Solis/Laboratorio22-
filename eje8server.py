# Paso 8:


from wsgiref.simple_server import make_server
from eje8app import app  
if __name__ == "__main__":
    puerto = 8000
    server = make_server("localhost", puerto, app)
    print(f"Servidor WSGI de Libros corriendo en http://localhost:{puerto}")
    server.serve_forever()