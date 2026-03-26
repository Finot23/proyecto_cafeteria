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
URL_INVENTARIO = "http://127.0.0.1:8002/api/inventario/descontar"
URL_PAGOS = "http://127.0.0.1:8003/api/pagos/procesar"
URL_PREPARACION = "http://127.0.0.1:8004/api/preparacion/iniciar"
URL_NOTIFICACIONES = "http://127.0.0.1:8005/api/notificaciones/enviar"

@app.post("/api/pedidos", status_code=201)
def crear_pedido(pedido: PeticionPedido):
    pedido_id = str(uuid.uuid4())[:8]
    print(f" -- NUEVO PEDIDO INICIADO. ID: {pedido_id} --")
    
    # 1. Validar Usuario (Lanza 404 si falla)
    resp_usuarios = requests.get(f"{URL_USUARIOS}/{pedido.usuario_id}")
    if resp_usuarios.status_code == 404:
        raise HTTPException(status_code=404, detail="Error: Cliente no encontrado. Por favor, regístrese primero.")

    # 2. Descontar Inventario
    requests.post(URL_INVENTARIO, json={"insumos": pedido.insumos_requeridos})
    
    # 3. Procesar Pago (Lanza 402 si el dinero no alcanza)
    resp_pagos = requests.post(URL_PAGOS, json={
        "pedido_id": pedido_id,
        "total": pedido.total,
        "monto_pagado": pedido.monto_pagado
    })
    if resp_pagos.status_code == 402:
        detalle_error = resp_pagos.json().get("detail")
        raise HTTPException(status_code=402, detail=detalle_error)

    # 4. Iniciar Preparación
    requests.post(URL_PREPARACION, json={"pedido_id": pedido_id, "bebida": pedido.bebida})
    
    # 5. Enviar Notificación
    mensaje_alerta = f"¡Hola! Tu {pedido.bebida} está lista."
    requests.post(URL_NOTIFICACIONES, json={"usuario_id": pedido.usuario_id, "mensaje": mensaje_alerta})
    print(f"PEDIDO COMPLETADO EXITOSAMENTE PARA ID: {pedido_id}\n")
    
    return {
        "pedido_id": pedido_id, 
        "estado": "Completado", 
        "mensaje": "Todos los subsistemas procesaron la orden exitosamente."
    }