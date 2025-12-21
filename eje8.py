# Paso 8:

import requests
import json

BASE_URL = "http://localhost:8000/libros"

def ejecutar_pruebas():
    print("--- Listar ---")
    try:
        r_get = requests.get(BASE_URL)
        print(f"Status: {r_get.status_code}")
        print(f"Contenido: {r_get.json()}\n")

        print("--- Registrar ---")
        nuevo = {"titulo": "Re zero", "autor": "Tappei", "año": 1932}
        r_post = requests.post(BASE_URL, json=nuevo)
        print(f"Status: {r_post.status_code}")
        print(f"Creado: {r_post.json()}\n")

        print("--- Consultar ID ---")
        r_id = requests.get(f"{BASE_URL}/2")
        print(f"Status: {r_id.status_code}")
        print(f"Resultado: {r_id.json()}\n")
        
    except requests.exceptions.ConnectionError:
        print("ERROR: No se pudo conectar")

if __name__ == "__main__":
    ejecutar_pruebas()