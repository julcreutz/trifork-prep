import os

import asyncpg

async def test_postgres_is_reachable():
    url = os.environ["DATABASE_URL"].replace("postgresql+asyncpg", "postgresql")
    connection = await asyncpg.connect(url)
    await connection.fetchval("select 1") == 1
    await connection.close()