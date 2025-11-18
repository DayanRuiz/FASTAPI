from pydantic import BaseModel
from typing import Optional
from uuid import UUID

class TransportistaBase(BaseModel):
    nombre: str
    telefono: Optional[str] = None
    placa: Optional[str] = None

class TransportistaCreate(TransportistaBase):
    pass

class TransportistaOut(TransportistaBase):
    id: UUID

    class Config:
        orm_mode = True
