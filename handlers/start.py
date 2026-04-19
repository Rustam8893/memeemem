from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from keyboards.inline import add_expense_kb
router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 Xush kelibsiz!\nQuyidan tanlang:",
        reply_markup=add_expense_kb()
    )