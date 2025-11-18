# auth/routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.usuarios import Usuario
from core.security import verify_password
from auth.jwt_handler import create_access_token
from sqlalchemy import func

router = APIRouter(prefix="/auth", tags=["Autenticación"])

class LoginRequest(BaseModel):
    usuario: str
    password: str

MAX_BCRYPT_BYTES = 72  # Bcrypt solo acepta hasta 72 bytes

@router.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    try:
        usuario = request.usuario.strip()
        password = request.password.strip()

        # Buscar usuario ignorando mayúsculas y espacios
        user = db.query(Usuario).filter(
            func.lower(func.trim(Usuario.usuario)) == usuario.lower()
        ).first()

        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        # Normalizar hash (por si quedó \r\n o espacios)
        hash_limpio = user.password_hash.strip()

        # Convertir contraseña a bytes UTF-8 y truncar a 72 bytes
        password_bytes = password.encode('utf-8')[:MAX_BCRYPT_BYTES]

        # Verificar contraseña (decodificamos ignorando caracteres incompletos)
        password_a_verificar = password_bytes.decode('utf-8', errors='ignore')
        if not verify_password(password_a_verificar, hash_limpio):
            raise HTTPException(status_code=401, detail="Contraseña incorrecta")

        # Crear token JWT seguro
        token = create_access_token({
            "id": str(user.id),
            "usuario": user.usuario.strip(),
            "rol": user.rol.strip() if user.rol else None
        })

        return {
            "access_token": token,
            "token_type": "bearer",
            "usuario": user.usuario.strip(),
            "rol": user.rol
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
