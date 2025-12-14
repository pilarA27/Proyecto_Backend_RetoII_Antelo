from sqlalchemy.orm import Session
from app.models.admin import Administrador

def authenticate_admin(db: Session, email: str, password: str):
    return db.query(Administrador).filter(
        Administrador.email == email,
        Administrador.password == password
    ).first()
