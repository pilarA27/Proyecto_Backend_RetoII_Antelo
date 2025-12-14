from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Registro(Base):
    __tablename__ = "registros"

    id = Column(Integer, primary_key=True)
    titulo = Column(String)
    autor = Column(String)
    activo = Column(Boolean, default=True)
