from fastapi import FastAPI

app = FastAPI(title="Subsistema de Usuarios")

@app.get("/api/usuarios/{usuario_id}/validar")
def validar_usuario(usuario_id: int):
    print(f"[Usuarios] Validando cliente con ID: {usuario_id}")
    # Simulamos que el usuario siempre existe y es válido
    return {
        "valido": True, 
        "datos": {"id": usuario_id, "nombre": "Cliente Frecuente"}
    }
