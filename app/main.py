from fastapi import FastAPI
from app.routers import auth_router, registros_router
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(registros_router)
