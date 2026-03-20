from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Subsistema de Inventario")

class InsumosRequest(BaseModel):
    insumos: list[str]

@app.post("/api/inventario/descontar")
def descontar_inventario(request: InsumosRequest):
    print(f"[Inventario] Verificando y descontando: {request.insumos}")
    # Simulamos validación exitosa del stock
    return {"mensaje": "Stock Actualizado"}
