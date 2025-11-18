# auth/routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.usuarios import Usuario
from core.security import verify_password
from auth.jwt_handler import create_access_token

router = APIRouter(prefix="/auth", tags=["Autenticación"])

# Modelo para recibir JSON
class LoginRequest(BaseModel):
    usuario: str
    password: str

@router.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    try:
        usuario = request.usuario
        password = request.password

        user = db.query(Usuario).filter(Usuario.usuario == usuario).first()
        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        if not verify_password(password, user.password_hash):
            raise HTTPException(status_code=401, detail="Contraseña incorrecta")

        token = create_access_token({"id": user.id, "usuario": user.usuario, "rol": user.rol})
        return {"access_token": token, "token_type": "bearer", "usuario": user.usuario, "rol": user.rol}

    except Exception as e:
        print("Error en login:", e)
        raise HTTPException(status_code=500, detail=str(e))
