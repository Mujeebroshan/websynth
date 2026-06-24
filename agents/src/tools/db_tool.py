import os
from psycopg_pool import AsyncConnectionPool

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://websynth:websynth_pass@postgres:5432/websynth_db")
conn_str = DATABASE_URL.replace("+asyncpg", "").replace("+psycopg", "")

class DBTool:
    def __init__(self):
        self.pool = AsyncConnectionPool(conninfo=conn_str, max_size=10)

    async def update_job_status(self, job_id: str, status: str):
        async with self.pool.connection() as conn:
            await conn.execute(
                "UPDATE jobs SET status = %s WHERE id = %s",
                (status, job_id)
            )
            
    async def get_job_status(self, job_id: str) -> str:
        async with self.pool.connection() as conn:
            async with conn.cursor() as cur:
                await cur.execute("SELECT status FROM jobs WHERE id = %s", (job_id,))
                result = await cur.fetchone()
                return result[0] if result else None
