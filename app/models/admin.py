from sqlalchemy import Column, Integer, String
from app.database import Base

class Administrador(Base):
    __tablename__ = "administrador"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
