import requests

URL_PEDIDOS = "http://127.0.0.1:8000"
URL_USUARIOS = "http://127.0.0.1:8001"
URL_INVENTARIO = "http://127.0.0.1:8002"

def crear_cliente():
    usuario = {"id": 10, "nombre": "Juan Perez"}
    resp = requests.post(f"{URL_USUARIOS}/api/usuarios", json=usuario)
    print("CREAR USUARIO:", resp.status_code, resp.json())

def ver_inventario():
    resp = requests.get(f"{URL_INVENTARIO}/api/inventario")
    print("INVENTARIO ACTUAL:", resp.status_code, resp.json())

def enviar_pedido_fallido():
    # El pedido cuesta 80, pero paga con 50
    pedido = {
        "usuario_id": 10,
        "bebida": "Frappé",
        "total": 80.0,
        "monto_pagado": 50.0, 
        "insumos_requeridos": ["cafe", "leche", "vasos"]
    }
    resp = requests.post(f"{URL_PEDIDOS}/api/pedidos", json=pedido)
    print("PEDIDO FALLIDO (Falta de fondos):", resp.status_code, resp.json())

def enviar_pedido_exitoso():
    # El pedido cuesta 60 y paga con 100
    pedido = {
        "usuario_id": 10,
        "bebida": "Capuccino",
        "total": 60.0,
        "monto_pagado": 100.0,
        "insumos_requeridos": ["cafe", "leche", "vasos"]
    }
    resp = requests.post(f"{URL_PEDIDOS}/api/pedidos", json=pedido)
    print("PEDIDO EXITOSO:", resp.status_code, resp.json())

def main():
    print("---- 1. Registrando Cliente ----")
    crear_cliente()

    print("\n---- 2. Consultando Inventario Inicial ----")
    ver_inventario()

    print("\n---- 3. Intentando Pedido con Dinero Insuficiente ----")
    enviar_pedido_fallido()

    print("\n---- 4. Realizando Pedido Correcto ----")
    enviar_pedido_exitoso()

    print("\n---- 5. Consultando Inventario Final ----")
    ver_inventario()

if __name__ == "__main__":
    main()