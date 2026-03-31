import requests

URL_PEDIDOS = "http://127.0.0.1:8000"
URL_USUARIOS = "http://127.0.0.1:8001"
URL_INVENTARIO = "http://127.0.0.1:8002"

def crear_cliente():
    usuario = {"id": 10, "nombre": "Adan Perez"}
    resp = requests.post(f"{URL_USUARIOS}/api/usuarios", json=usuario)
    print("CREAR USUARIO:", resp.status_code, resp.json())

def ver_inventario():
    resp = requests.get(f"{URL_INVENTARIO}/api/inventario")
    print("INVENTARIO ACTUAL:", resp.status_code, resp.json())

def enviar_pedido_exitoso():
    pedido = {
        "usuario_id": 10,
        "bebida": "Cafe Americano",
        "total": 60.0,
        "monto_pagado": 100.0,
        "insumos_requeridos": ["cafe", "leche", "vasos"]
    }
    resp = requests.post(f"{URL_PEDIDOS}/api/pedidos", json=pedido)
    print("PEDIDO EXITOSO:", resp.status_code, resp.json())
    
    if resp.status_code == 201:
        return resp.json().get("pedido_id")
    return None

def consultar_historial_pedido(pedido_id):
    if not pedido_id:
        return
    resp = requests.get(f"{URL_PEDIDOS}/api/pedidos/{pedido_id}")
    print(f"HISTORIAL DEL PEDIDO {pedido_id}:", resp.status_code, resp.json())

def abastecer_tienda():
    # para probar el agregar al invenario
    insumos_nuevos = {"insumos_nuevos": {"cafe": 50, "leche": 20}}
    resp = requests.post(f"{URL_INVENTARIO}/api/inventario/abastecer", json=insumos_nuevos)
    print("ABASTECIENDO INVENTARIO:", resp.status_code, resp.json())

def main():
    print("---- 1. Registro de cliente ----")
    crear_cliente()

    print("\n---- 2. Consultando inventario inicial ----")
    ver_inventario()

    print("\n---- 3. Pedido Correcto ----")
    id_exitoso = enviar_pedido_exitoso()

    print("\n---- 4. Para consultar el estado de los pedidos en el historial ----")
    consultar_historial_pedido(id_exitoso)

    print("\n---- 5. Abasteciendo inventario----")
    abastecer_tienda()

    print("\n---- 6. Consultando el inventario final ----")
    ver_inventario()

if __name__ == "__main__":
    main()



# # pedido prueba para que falle 
# def enviar_pedido_fallido():
#     pedido = {
#         "usuario_id": 10,
#         "bebida": "Frappé",
#         "total": 80.0,
#         "monto_pagado": 50.0, 
#         "insumos_requeridos": ["cafe", "leche", "vasos"]
#     }
#     resp = requests.post(f"{URL_PEDIDOS}/api/pedidos", json=pedido)
#     print("PEDIDO FALLIDO:", resp.status_code, resp.json())
#     
#     if resp.status_code == 402:
#         return resp.json()["detail"].get("pedido_id")
#     return None


#   print("\n---- Intentando Pedido con Dinero Insuficiente ----")
#   id_fallido = enviar_pedido_fallido()
#   consultar_historial_pedido(id_fallido)
