from sqlalchemy.orm import Session
from models.usuarios import Usuario
from schemas.usuarios import UsuarioCreate
from core.security import hash_password

def crear_usuario(db: Session, usuario_data: UsuarioCreate):
    usuario = Usuario(
        usuario=usuario_data.usuario,
        password_hash=hash_password(usuario_data.password),
        rol=usuario_data.rol
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario

def listar_usuarios(db: Session):
    return db.query(Usuario).all()

def obtener_usuario(db: Session, usuario_id: str):
    return db.query(Usuario).filter(Usuario.id == usuario_id).first()
