import asyncio
import logging

from aiogram import Bot, Dispatcher

from budget_bot.config import BOT_TOKEN
from database.db import init_db, seed_categories

from handlers import start, expense, report

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Routers ulash
dp.include_router(start.router)
dp.include_router(expense.router)
dp.include_router(report.router)


async def main():
    init_db()
    seed_categories()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())