# main.py
from fastapi import FastAPI, Depends, HTTPException
from fastapi_pagination import Page, add_pagination, paginate
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db, engine, Base
from models import Atleta
from schemas import AtletaCreate, AtletaResponse
import crud
from sqlalchemy.exc import IntegrityError
import asyncio

app = FastAPI(title="WorkoutAPI")

# Criar tabelas no startup
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Criar atleta
@app.post("/atletas", response_model=AtletaResponse)
async def criar_atleta(atleta: AtletaCreate, db: AsyncSession = Depends(get_db)):
    novo_atleta = Atleta(**atleta.dict())
    try:
        result = await crud.criar_atleta(db, novo_atleta)
        return result
    except IntegrityError as e:
        raise HTTPException(status_code=303, detail=f"Já existe um atleta cadastrado com o cpf: {atleta.cpf}")

# Listar atletas com query params e paginação
@app.get("/atletas", response_model=Page[AtletaResponse])
async def listar_atletas(nome: str | None = None, cpf: str | None = None, db: AsyncSession = Depends(get_db)):
    atletas = await crud.listar_atletas(db, nome, cpf)
    return paginate(atletas)

add_pagination(app)
