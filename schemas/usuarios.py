from pydantic import BaseModel
from uuid import UUID

class UsuarioBase(BaseModel):
    usuario: str
    rol: str | None = None

class UsuarioCreate(UsuarioBase):
    password: str

class UsuarioOut(UsuarioBase):
    id: UUID

    class Config:
        from_attributes = True
