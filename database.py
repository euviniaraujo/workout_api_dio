# database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

# 1️⃣ URL do banco
DATABASE_URL = "postgresql+asyncpg://workout:workout@localhost:5432/workoutdb"
# Substitua usuario:senha e nome_do_banco pelos seus dados reais

# 2️⃣ Criar engine assíncrona
engine = create_async_engine(DATABASE_URL, echo=True)

# 3️⃣ Criar Session assíncrona
async_session = sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)

# 4️⃣ Função para usar no Depends do FastAPI
async def get_db():
    async with async_session() as session:
        yield session

# 5️⃣ Base do SQLAlchemy para criar modelos
Base = declarative_base()
