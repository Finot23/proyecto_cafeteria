from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Subsistema de Pagos")

class PagoRequest(BaseModel):
    pedidoId: str
    total: float

@app.post("/api/pagos/procesar")
def procesar_pago(request: PagoRequest):
    print(f"[Pagos] Procesando cobro de ${request.total} para el pedido {request.pedidoId}")
    return {"mensaje": "Pago Aprobado"}
