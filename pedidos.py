from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import uuid

app = FastAPI(title="Subsistema de Pedidos")

class PedidoRequest(BaseModel):
    usuarioId: int
    bebida: str
    total: float

# URLs de los contratos REST de los demás microservicios
URL_USUARIOS = "http://127.0.0.1:8001/api/usuarios"
URL_INVENTARIO = "http://127.0.0.1:8002/api/inventario/descontar"
URL_PAGOS = "http://127.0.0.1:8003/api/pagos/procesar"
URL_PREPARACION = "http://127.0.0.1:8004/api/preparacion/iniciar"
URL_NOTIFICACIONES = "http://127.0.0.1:8005/api/notificaciones/enviar"

@app.post("/api/pedidos")
def crear_pedido(pedido: PedidoRequest):
    pedido_id = str(uuid.uuid4())[:8] # Genera un ID de pedido único
    print(f"\n[Pedidos] ---> NUEVA ORDEN RECIBIDA. Generando Pedido ID: {pedido_id}")

    try:
        # 1. Validar Usuario (GET)
        resp_usuarios = requests.get(f"{URL_USUARIOS}/{pedido.usuarioId}/validar").json()
        if not resp_usuarios.get("valido"):
            raise Exception("Usuario no válido")
        print(f"[Pedidos] Usuario validado: {resp_usuarios['datos']['nombre']}")

        # 2. Descontar Inventario (POST)
        resp_inv = requests.post(URL_INVENTARIO, json={"insumos": ["cafe", "agua", "vaso"]}).json()
        print(f"[Pedidos] Inventario responde: {resp_inv['mensaje']}")

        # 3. Procesar Pago (POST)
        resp_pagos = requests.post(URL_PAGOS, json={"pedidoId": pedido_id, "total": pedido.total}).json()
        if resp_pagos["mensaje"] != "Pago Aprobado":
            raise Exception("Problema con el pago")
        print(f"[Pedidos] Pagos responde: {resp_pagos['mensaje']}")

        # 4. Iniciar Preparación (POST)
        resp_prep = requests.post(URL_PREPARACION, json={"pedidoId": pedido_id, "bebida": pedido.bebida}).json()
        print(f"[Pedidos] Preparación responde: {resp_prep['estado_final']}")

        # 5. Enviar Notificación (POST)
        mensaje_final = f"Tu {pedido.bebida} está lista para ser recogida."
        resp_notif = requests.post(URL_NOTIFICACIONES, json={"usuarioId": pedido.usuarioId, "mensaje": mensaje_final}).json()
        print(f"[Pedidos] Notificaciones responde: Alerta enviada con éxito.")

        return {
            "pedidoId": pedido_id,
            "estado": "Completado",
            "resumen": "Todos los subsistemas procesaron la orden exitosamente."
        }

    except requests.exceptions.ConnectionError:
        raise HTTPException(status_code=500, detail="Error de conexión con un microservicio interno.")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
