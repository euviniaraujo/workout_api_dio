import asyncio
import asyncpg

async def test():
    try:
        conn = await asyncpg.connect(
            user='workout',
            password='workout',
            database='workoutdb',
            host='127.0.0.1',
            port=5432
        )
        print("Conectou ao banco!")
        await conn.close()
    except Exception as e:
        print("Erro de conexão:", e)

asyncio.run(test())
