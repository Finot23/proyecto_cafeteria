from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import uuid

app = FastAPI(title="Subsistema de Pedidos (Orquestador)")

class PeticionPedido(BaseModel):
    usuario_id: int
    bebida: str
    total: float
    monto_pagado: float
    insumos_requeridos: list[str]

URL_USUARIOS = "http://127.0.0.1:8001/api/usuarios"
URL_INVENTARIO_DESCONTAR = "http://127.0.0.1:8002/api/inventario/descontar"
URL_INVENTARIO_RESTITUIR = "http://127.0.0.1:8002/api/inventario/restituir"
URL_PAGOS = "http://127.0.0.1:8003/api/pagos/procesar"
URL_PREPARACION = "http://127.0.0.1:8004/api/preparacion/iniciar"
URL_NOTIFICACIONES = "http://127.0.0.1:8005/api/notificaciones/enviar"

# db en memoria para el historial de pedidos
pedidos_db = {}

@app.post("/api/pedidos", status_code=201)
def crear_pedido(pedido: PeticionPedido):
    pedido_id = str(uuid.uuid4())[:8]
    print(f" -- NUEVO PEDIDO INICIADO. ID: {pedido_id} --")
    
    # Registramos el pedido en nuestro diccionacio
    pedidos_db[pedido_id] = {
        "pedido_id": pedido_id,
        "bebida": pedido.bebida,
        "total": pedido.total,
        "estado": "Iniciando proceso..."
    }
    
    # validacion del user
    resp_usuarios = requests.get(f"{URL_USUARIOS}/{pedido.usuario_id}")
    if resp_usuarios.status_code == 404:
        pedidos_db[pedido_id]["estado"] = "Cancelado (Usuario no existe)"
        print(f"PEDIDO CANCELADO PARA ID: {pedido_id} (Usuario no encontrado)\n")
        raise HTTPException(status_code=404, detail={"mensaje": "Error: Cliente no encontrado.", "pedido_id": pedido_id})

    # descontar prod. del invetario
    pedidos_db[pedido_id]["estado"] = "Descontando insumos"
    requests.post(URL_INVENTARIO_DESCONTAR, json={"insumos": pedido.insumos_requeridos})
    
    # procesar pago
    pedidos_db[pedido_id]["estado"] = "Procesando pago"
    resp_pagos = requests.post(URL_PAGOS, json={
        "pedido_id": pedido_id,
        "total": pedido.total,
        "monto_pagado": pedido.monto_pagado
    })
    
    # regresa los ingredientes si hay fallo
    if resp_pagos.status_code == 402:
        requests.post(URL_INVENTARIO_RESTITUIR, json={"insumos": pedido.insumos_requeridos})
        print(f"¡PAGO FALLIDO! Iniciando compensación para pedido {pedido_id}...")
        
        pedidos_db[pedido_id]["estado"] = "Cancelado (Falta de fondos)"
        detalle_error = resp_pagos.json().get("detail")
        print(f"PEDIDO CANCELADO PARA ID: {pedido_id} (Falta de fondos)\n")
        raise HTTPException(status_code=402, detail={"mensaje": detalle_error, "pedido_id": pedido_id})

    # inicia la preparacion
    pedidos_db[pedido_id]["estado"] = "En preparación"
    requests.post(URL_PREPARACION, json={"pedido_id": pedido_id, "bebida": pedido.bebida})
    
    # notificacion al cliente
    pedidos_db[pedido_id]["estado"] = "Notificando"
    mensaje_alerta = f"¡Hola! Tu {pedido.bebida} está lista."
    requests.post(URL_NOTIFICACIONES, json={"usuario_id": pedido.usuario_id, "mensaje": mensaje_alerta})
    
    pedidos_db[pedido_id]["estado"] = "Completado"
    print(f"PEDIDO COMPLETADO EXITOSAMENTE PARA ID: {pedido_id}\n")
    
    return {
        "pedido_id": pedido_id, 
        "estado": "Completado", 
        "mensaje": "Todos los subsistemas procesaron la orden exitosamente."
    }

#Endpoint para consultar el historial de pedidos
@app.get("/api/pedidos/{pedido_id}")
def consultar_pedido(pedido_id: str):
    pedido = pedidos_db.get(pedido_id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado en el historial")
    return pedido