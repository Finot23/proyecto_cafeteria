from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI(title="Subsistema de Preparación")

class PreparacionRequest(BaseModel):
    pedidoId: str
    bebida: str

@app.post("/api/preparacion/iniciar")
def iniciar_preparacion(request: PreparacionRequest):
    print(f"[Preparación] Orden recibida. Estado: En Preparación ({request.bebida})...")
    time.sleep(2) # Simulamos el tiempo que tarda el barista
    print(f"[Preparación] Bebida lista. Estado: Pedido Terminado.")
    return {
        "estado_inicial": "En Preparación",
        "estado_final": "Pedido Terminado"
    }
