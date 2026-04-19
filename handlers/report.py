from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
import os

from utils.chart import create_chart
from database.db import cursor

router = Router()


@router.message(Command("report"))
async def report_handler(message: Message):
    user_id = message.from_user.id

    cursor.execute("""
        SELECT c.name, SUM(e.amount)
        FROM expenses e
        JOIN categories c ON e.category_id = c.id
        JOIN users u ON u.id = e.user_id
        WHERE u.telegram_id = ?
        GROUP BY c.name
    """, (user_id,))

    data = cursor.fetchall()

    if not data:
        await message.answer("❌ Hozircha ma'lumot yo‘q")
        return

    labels = [i[0] for i in data]
    values = [i[1] or 0 for i in data]

    path = os.path.join(os.getcwd(), "chart.png")

    create_chart(labels, values, path)

    photo = FSInputFile(path)
    await message.answer_photo(photo, caption="📊 Oylik xarajatlar grafigi")