from typing import Dict
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Subsistema de Inventario")

class PeticionInsumos(BaseModel):
    insumos: list[str]

class PeticionAbastecer(BaseModel):
    insumos_nuevos: Dict[str, int]

# diccionario que simula el inv
inventario_db = {"cafe": 100, "leche": 50, "vasos": 100}

@app.get("/api/inventario")
def listar_inventario():
    return inventario_db

# Endpoint para descontar del inventario cuando se prepara una bebida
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

#endpoint para restituir al inventario cuando se cancela una bebida o sucede algun error
@app.post("/api/inventario/restituir")
def restituir_inventario(peticion: PeticionInsumos):
    print(f"Petición de restitución de productos: {peticion.insumos}")
    for insumo in peticion.insumos:
        if insumo in inventario_db:
            inventario_db[insumo] += 1
        else:
            inventario_db[insumo] = 1 
    
    print(f"Stock Restituido. Nuevo inventario: {inventario_db}")
    return {"mensaje": "Stock Restituido", "inventario_actual": inventario_db}


#endpoint para darle mas stock al iventario
@app.post("/api/inventario/abastecer")
def abastecer_inventario(peticion: PeticionAbastecer):
    print(f"Petición de abastecimiento recibida: {peticion.insumos_nuevos}")
    for insumo, cantidad in peticion.insumos_nuevos.items():
        if insumo in inventario_db:
            inventario_db[insumo] += cantidad
        else:
            inventario_db[insumo] = cantidad
            
    print(f"Stock reabastecido. Nuevo inventario: {inventario_db}")
    return {"mensaje": "Stock Abastecido", "inventario_actual": inventario_db}