from pydantic import BaseModel

class RegistroCreate(BaseModel):
    titulo: str
    autor: str
