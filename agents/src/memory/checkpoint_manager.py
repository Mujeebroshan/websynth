import os
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from psycopg_pool import AsyncConnectionPool

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://websynth:websynth_pass@postgres:5432/websynth_db")

# Clean up SQLAlchemy-style prefixes for raw psycopg usage
conn_str = DATABASE_URL.replace("+asyncpg", "").replace("+psycopg", "")

class CheckpointManager:
    _pool = None

    @classmethod
    def get_pool(cls):
        if cls._pool is None:
            cls._pool = AsyncConnectionPool(
                conninfo=conn_str,
                max_size=20,
                open=False,
            )
        return cls._pool

    @classmethod
    async def setup(cls):
        pool = cls.get_pool()
        await pool.open()
        async with pool.connection() as conn:
            # We don't need to manually create tables if we use PostgresSaver.setup()
            # but PostgresSaver requires the connection pool.
            pass

    @classmethod
    def get_saver(cls):
        return AsyncPostgresSaver(cls.get_pool())
