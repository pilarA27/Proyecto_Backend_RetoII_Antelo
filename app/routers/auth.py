from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.auth import LoginRequest, Token
from app.services.auth_service import authenticate_admin
from app.core.security import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=Token)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    admin = authenticate_admin(db, data.email, data.password)

    if not admin:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    token = create_access_token({"sub": admin.email})
    return {
        "access_token": token,
        "token_type": "bearer"
    }
