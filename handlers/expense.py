from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

import re

from state import ExpenseState
from database.models import add_expense, get_user
from keyboards.inline import category_kb

router = Router()


# ===================== PARSER =====================

def parse_expense(text: str):
    match = re.search(r'(.+?)\s+([\d\.\s]+)$', text)

    if not match:
        return None, None

    desc = match.group(1).strip()
    raw_amount = match.group(2)

    clean_amount = raw_amount.replace(".", "").replace(" ", "")

    if not clean_amount.isdigit():
        return None, None

    return desc, int(clean_amount)


# ===================== START ADD EXPENSE =====================

@router.callback_query(F.data == "add_expense")
async def add_expense_start(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer(
        "📂 Kategoriyani tanlang:",
        reply_markup=category_kb()
    )


# ===================== CATEGORY SELECT =====================

@router.callback_query(F.data.startswith("cat_"))
async def choose_category(callback: CallbackQuery, state: FSMContext):
    cat_id = int(callback.data.split("_")[1])

    # FSM ichiga saqlaymiz (global dict YO‘Q ❌)
    await state.update_data(category_id=cat_id)

    await state.set_state(ExpenseState.waiting_amount)

    await callback.message.answer("💰 Summani kiriting:")


# ===================== AMOUNT INPUT =====================

@router.message(ExpenseState.waiting_amount)
async def get_amount(message: Message, state: FSMContext):

    user = get_user(message.from_user.id)
    if not user:
        return

    # amountni tozalash
    text = message.text.replace(".", "").replace(" ", "")

    if not text.isdigit():
        await message.answer("❌ Noto‘g‘ri format! Masalan: 300000")
        return

    amount = int(text)

    # FSM data olish
    data = await state.get_data()
    category_id = data.get("category_id", 8)

    # DB ga saqlash
    add_expense(user[0], category_id, amount, "manual")

    await message.answer(f"✅ Saqlandi!\n💰 {amount:,} so'm")

    await state.clear()


# ===================== TEXT EXPENSE (OPTIONAL) =====================

@router.message(F.text)
async def text_expense(message: Message):

    user = get_user(message.from_user.id)
    if not user:
        return

    desc, amount = parse_expense(message.text)

    if not amount:
        return

    # default category
    category_id = 8

    add_expense(user[0], category_id, amount, desc)

    await message.answer(f"✅ Saqlandi!\n{desc} — {amount:,} so'm")