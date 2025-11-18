from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from controllers.usuarios_controller import crear_usuario, listar_usuarios, obtener_usuario
from schemas.usuarios import UsuarioCreate, UsuarioOut

router = APIRouter()

@router.post("/usuarios", response_model=UsuarioOut)
def crear(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    return crear_usuario(db, usuario)

@router.get("/usuarios", response_model=list[UsuarioOut])
def listar(db: Session = Depends(get_db)):
    return listar_usuarios(db)

@router.get("/usuarios/{usuario_id}", response_model=UsuarioOut)
def obtener(usuario_id: str, db: Session = Depends(get_db)):
    usuario = obtener_usuario(db, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario
