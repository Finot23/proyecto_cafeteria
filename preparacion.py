from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI(title="Subsistema de Preparación")

class PeticionPreparacion(BaseModel):
    pedido_id: str
    bebida: str

@app.post("/api/preparacion/iniciar")
def iniciar_preparacion(peticion: PeticionPreparacion):
    print(f"Orden {peticion.pedido_id} recibida.")

    time.sleep(2)
    print(f"En preparación: {peticion.bebida}...")
    
    time.sleep(3)
    
    print(f"¡Listo! {peticion.bebida} terminada.")
    return {"estado": "Pedido Terminado", "bebida": peticion.bebida}