from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
from database import Base
import uuid

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    usuario = Column(String(100), nullable=False)
    password_hash = Column(String, nullable=False)
    rol = Column(String(50))  # admin, picker, transportista, etc.
