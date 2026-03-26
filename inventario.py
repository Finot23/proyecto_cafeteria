from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Subsistema de Inventario")

class PeticionInsumos(BaseModel):
    insumos: list[str]

# dben memoria
inventario_db = {"cafe": 100, "leche": 50, "vasos": 100}

@app.get("/api/inventario")
def listar_inventario():
    return inventario_db

@app.post("/api/inventario/descontar")
def descontar_inventario(peticion: PeticionInsumos):
    print(f"Petición de descuento recibida: {peticion.insumos}")
    for insumo in peticion.insumos:
        if insumo in inventario_db:
            inventario_db[insumo] -= 1
        else:
            inventario_db[insumo] = -1 
    
    print(f"Stock Actualizado. Nuevo inventario: {inventario_db}")
    return {"mensaje": "Stock Actualizado", "inventario_actual": inventario_db}