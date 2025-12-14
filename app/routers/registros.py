from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.registro import Registro
from app.schemas.registro import RegistroCreate
from app.dependencies.auth import get_current_admin

router = APIRouter(prefix="/registros", tags=["Registros"])

@router.get("/")
def listar(db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    return db.query(Registro).filter(Registro.activo == True).all()

@router.post("/")
def crear(data: RegistroCreate, db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    nuevo = Registro(**data.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.put("/{id}")
def editar(id: int, data: RegistroCreate, db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    reg = db.query(Registro).get(id)
    if not reg or not reg.activo:
        raise HTTPException(status_code=404, detail="No encontrado")

    for k, v in data.dict().items():
        setattr(reg, k, v)

    db.commit()
    return reg

@router.delete("/{id}")
def eliminar(id: int, db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    reg = db.query(Registro).get(id)
    if not reg:
        raise HTTPException(status_code=404, detail="No encontrado")

    reg.activo = False
    db.commit()
    return {"msg": "Eliminado lógicamente"}
