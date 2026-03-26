from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Subsistema de Usuarios")

class Usuario(BaseModel):
    id: int
    nombre: str

# db en memoria
usuarios_db: List[Usuario] = []

@app.post("/api/usuarios", response_model=Usuario, status_code=201)
def crear_usuario(usuario: Usuario):
    for u in usuarios_db:
        if u.id == usuario.id:
            print(f"Error: El ID {usuario.id} ya existe.")
            raise HTTPException(status_code=400, detail="El ID de usuario ya existe")
    usuarios_db.append(usuario)
    print(f"Usuario {usuario.nombre} registrado con éxito.")
    return usuario

@app.get("/api/usuarios/{usuario_id}", response_model=Usuario)
def obtener_usuario(usuario_id: int):
    for u in usuarios_db:
        if u.id == usuario_id:
            print(f"Cliente encontrado: {u.nombre}")
            return u
    print(f"Error ID: {usuario_id} NO encontrado.")
    raise HTTPException(status_code=404, detail="Usuario no encontrado")