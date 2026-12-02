import aiomysql

from app.config.settings import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)


async def create_db_pool():

    pool = await aiomysql.create_pool(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        db=DB_NAME,
        minsize=1,
        maxsize=5,
        autocommit=True,
        charset="utf8mb4"
    )

    return pool


async def check_database(pool):

    async with pool.acquire() as connection:

        async with connection.cursor() as cursor:

            await cursor.execute("SELECT 1")

            result = await cursor.fetchone()

            return result[0] == 1