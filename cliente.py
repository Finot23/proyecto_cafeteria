import requests
import json

def ejecutar_demostracion():
    print("=== INICIANDO CLIENTE PROGRAMÁTICO (DEMOSTRACIÓN DE ARQUITECTURA) ===\n")
    
    url = "http://127.0.0.1:8000/api/pedidos"
    payload = {
        "usuarioId": 105,
        "bebida": "Latte Macchiato",
        "total": 75.50
    }
    
    print(f"Enviando petición POST al Orquestador (Pedidos)...")
    print(f"Datos: {payload}\n")
    
    try:
        respuesta = requests.post(url, json=payload)
        print("=== RESPUESTA FINAL RECIBIDA EN EL CLIENTE ===")
        print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))
    except Exception as e:
        print(f"Error al conectar con el servidor: {e}")

if __name__ == "__main__":
    ejecutar_demostracion()
