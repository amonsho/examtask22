import asyncpg

class DatabaseConfig:

    def __init__(self,user, password, db_name, port=5432, host='localhost'):
        self.user=user
        self.password=password
        self.db_name=db_name
        self.port=port
        self.host=host

    async def connect(self):
        try:
            self.pool = await asyncpg.create_pool(
                user=self.user,
                password=self.password,
                database=self.db_name,
                port=self.port,
                host=self.host
            )
        except Exception as e:
            print('Error:',e)

    async def close(self):
        await self.pool.close()

    async def create_table(self):
        try:
            async with self.pool.acquire() as conn:
                await conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255),
                description TEXT,
                completed BOOLEAN DEFAULT FALSE                    
            );
    """)
        except Exception as e:
            print('Error:',e)