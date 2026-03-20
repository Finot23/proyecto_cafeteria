from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Subsistema de Notificaciones")

class NotificacionRequest(BaseModel):
    usuarioId: int
    mensaje: str

@app.post("/api/notificaciones/enviar")
def enviar_notificacion(request: NotificacionRequest):
    print(f"[Notificaciones] Enviando alerta al usuario {request.usuarioId}: {request.mensaje}")
    return {"enviado": True, "alerta_emitida": request.mensaje}
