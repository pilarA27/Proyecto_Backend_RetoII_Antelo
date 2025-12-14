from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Libro(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(150), nullable=False)
    autor = Column(String(100), nullable=False)
    activo = Column(Boolean, default=True)
