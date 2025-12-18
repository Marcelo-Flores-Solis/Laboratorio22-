# // Paso 3: Realizar una peticion a get

import requests 
def ejercicio_3():
    url = "https://httpbin.org/get"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:

            data = response.json()
            
            print(f"IP (Origin): {data.get('origin')}")
            print(f"Headers: {data.get('headers')}")
            print(f"Args: {data.get('args')}")
        else:
            print(f"Error en la peticion: {response.status_code}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    ejercicio_3()