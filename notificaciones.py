from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Subsistema de Notificaciones")

class PeticionNotificacion(BaseModel):
    usuario_id: int
    mensaje: str

@app.post("/api/notificaciones/enviar")
def enviar_notificacion(peticion: PeticionNotificacion):
    print(f"Notificando al usuario con ID: {peticion.usuario_id}...")
    print(f"Mensaje enviado: '{peticion.mensaje}'")
    return {"enviado": True, "alerta_emitida": peticion.mensaje}