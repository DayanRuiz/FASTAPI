# auth/dependencies.py
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from core.config import settings

security = HTTPBearer()

ROLE_PERMISSIONS = {
    "administrador": ["view", "edit"],
    "transporte": ["view", "edit"],
    "almacen": ["view", "edit"],
    "vista": ["view"]
}

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")


def require_permission(permission: str):
    def wrapper(user = Depends(get_current_user)):
        rol = user.get("rol")

        if rol not in ROLE_PERMISSIONS:
            raise HTTPException(status_code=403, detail="Rol no válido")

        if permission not in ROLE_PERMISSIONS[rol]:
            raise HTTPException(status_code=403, detail="No tienes permiso para realizar esta acción")

        return user

    return wrapper

