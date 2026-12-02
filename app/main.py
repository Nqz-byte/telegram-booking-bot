
import asyncio
import logging

from aiogram import Bot, Dispatcher

from app.config.settings import BOT_TOKEN
from app.bot.handlers import router

from app.database.connection import (
    create_db_pool,
    check_database
)


async def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    if not BOT_TOKEN:
        raise ValueError(
            "BOT_TOKEN belum dikonfigurasi!"
        )

    db_pool = await create_db_pool()

    bot = Bot(token=BOT_TOKEN)

    try:

        database_status = await check_database(db_pool)

        if not database_status:
            raise RuntimeError(
                "Database connection failed!"
            )

        logging.info(
            "MySQL connected successfully!"
        )

        dp = Dispatcher()

        dp.include_router(router)

        logging.info(
            "Telegram Bot is starting..."
        )

        await dp.start_polling(
            bot,
            db_pool=db_pool
        )

    finally:

        await bot.session.close()

        db_pool.close()

        await db_pool.wait_closed()

        logging.info(
            "Application stopped."
        )


if __name__ == "__main__":
    asyncio.run(main())
