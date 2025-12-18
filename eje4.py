# Paso 4:

import requests

def listar_pokemons():
    # pokeapi
    url = "https://pokeapi.co/api/v2/pokemon"
    
    params = {
        "limit": 10,
        "offset": 0
    }
    
    try:
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            
            pokemons = data.get("results", [])
            
            print("--- Listado de los primeros 10 Pokémon ---")
            for i, pokemon in enumerate(pokemons, 1):
                print(f"{i}. {pokemon['name'].capitalize()}")
        else:
            print(f"Error al conectar con la API: {response.status_code}")
            
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    listar_pokemons()