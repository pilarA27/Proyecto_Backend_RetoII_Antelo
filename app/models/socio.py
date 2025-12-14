from sqlalchemy import Column, Integer, String, Date, Boolean
from app.database import Base

class Socio(Base):
    __tablename__ = "socios"

    ci = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    apellido = Column(String(50), nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    activo = Column(Boolean, default=True)
