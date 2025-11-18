from sqlalchemy.orm import Session
from models.transportistas import Transportista
from schemas.transportistas import TransportistaCreate

def crear_transportista(db: Session, data: TransportistaCreate):
    nuevo = Transportista(**data.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def listar_transportistas(db: Session):
    return db.query(Transportista).all()

def obtener_transportista(db: Session, transportista_id: str):
    return db.query(Transportista).filter(Transportista.id == transportista_id).first()

def eliminar_transportista(db: Session, transportista_id: str):
    obj = obtener_transportista(db, transportista_id)
    if obj:
        db.delete(obj)
        db.commit()
        return True
    return False
