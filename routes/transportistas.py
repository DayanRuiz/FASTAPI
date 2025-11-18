from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from controllers.transportistas_controller import *
from schemas.transportistas import TransportistaCreate, TransportistaOut
from auth.dependencies import require_permission

router = APIRouter(prefix="/transportistas", tags=["Transportistas"])

# 📌 Crear (roles: admin, transporte, almacen)
@router.post("/", response_model=TransportistaOut, dependencies=[Depends(require_permission("edit"))])
def create(data: TransportistaCreate, db: Session = Depends(get_db)):
    return crear_transportista(db, data)


# 📌 Listar (roles: todos incluso vista)
@router.get("/", response_model=list[TransportistaOut], dependencies=[Depends(require_permission("view"))])
def list_all(db: Session = Depends(get_db)):
    return listar_transportistas(db)


# 📌 Obtener por ID (view)
@router.get("/{transportista_id}", response_model=TransportistaOut, dependencies=[Depends(require_permission("view"))])
def get_by_id(transportista_id: str, db: Session = Depends(get_db)):
    obj = obtener_transportista(db, transportista_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Transportista no encontrado")
    return obj


# 📌 Eliminar (edit)
@router.delete("/{transportista_id}", dependencies=[Depends(require_permission("edit"))])
def delete(transportista_id: str, db: Session = Depends(get_db)):
    deleted = eliminar_transportista(db, transportista_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Transportista no encontrado")
    return {"message": "Transportista eliminado"}
