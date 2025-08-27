# schemas.py
from pydantic import BaseModel

class AtletaCreate(BaseModel):
    nome: str
    cpf: str
    centro_treinamento: str | None = None
    categoria: str | None = None

class AtletaResponse(BaseModel):
    nome: str
    centro_treinamento: str | None
    categoria: str | None

    class Config:
        orm_mode = True
