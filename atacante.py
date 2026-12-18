import requests

url = "http://127.0.0.1:5000/verificar"
diccionario = ["123456", "admin", "stark123", "jarvis", "avengers"]

for clave in diccionario:
    respuesta = requests.post(url, json={"clave": clave})
    datos = respuesta.json()
    
    # Esta línea te muestra el mensaje exacto que devuelve tu escudo
    print(f"Clave '{clave}' -> {datos.get('mensaje')}")
    
    if datos["acceso"] == True:
        print(f"¡BINGO! Puerta vulnerada. La clave es: {clave}")
        break