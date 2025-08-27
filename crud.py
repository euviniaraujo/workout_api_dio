# crud.py
from sqlalchemy.exc import IntegrityError
from sqlalchemy.future import select
from models import Atleta
from database import AsyncSession

async def criar_atleta(db: AsyncSession, atleta):
    db.add(atleta)
    try:
        await db.commit()
        await db.refresh(atleta)
        return atleta
    except IntegrityError:
        await db.rollback()
        raise IntegrityError(f"Já existe um atleta cadastrado com o cpf: {atleta.cpf}", params=None, orig=None)

async def listar_atletas(db: AsyncSession, nome=None, cpf=None):
    query = select(Atleta)
    if nome:
        query = query.where(Atleta.nome.ilike(f"%{nome}%"))
    if cpf:
        query = query.where(Atleta.cpf == cpf)
    result = await db.execute(query)
    return result.scalars().all()
