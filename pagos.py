from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Subsistema de Pagos")

class PeticionPago(BaseModel):
    pedido_id: str
    total: float
    monto_pagado: float

@app.post("/api/pagos/procesar")
def procesar_pago(peticion: PeticionPago):
    print(f"Procesando pago del Pedido {peticion.pedido_id}...")
    print(f"Total a pagar: ${peticion.total} | Recibido: ${peticion.monto_pagado}")
    
    if peticion.monto_pagado < peticion.total:
        print(f"PAGO RECHAZADO: Fondos insuficientes.")
        raise HTTPException(
            status_code=402, 
            detail=f"Fondos insuficientes. El pedido cuesta ${peticion.total}, pero solo se pagó ${peticion.monto_pagado}"
        )
    
    cambio = peticion.monto_pagado - peticion.total
    print(f"PAGO ACEPTADO. Cambio a devolver: ${cambio}")
    return {"mensaje": "Pago Aprobado", "cambio": cambio}