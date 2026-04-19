from aiogram.utils.keyboard import InlineKeyboardBuilder


def categories_keyboard(categories):
    builder = InlineKeyboardBuilder()

    for cat in categories:
        builder.button(
            text=f"{cat[2]} {cat[1]}",
            callback_data=f"cat_{cat[0]}"
        )

    builder.adjust(2)
    return builder.as_markup()

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def add_expense_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="➕ Xarajat qo‘shish", callback_data="add_expense")]
    ])


def category_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🍔 Ovqat", callback_data="cat_1")],
        [InlineKeyboardButton(text="🚌 Transport", callback_data="cat_2")],
        [InlineKeyboardButton(text="🏠 Uy", callback_data="cat_3")],
        [InlineKeyboardButton(text="💊 Sog'liq", callback_data="cat_4")],
        [InlineKeyboardButton(text="🎮 Ko'ngil ochar", callback_data="cat_5")],
        [InlineKeyboardButton(text="📚 Ta'lim", callback_data="cat_6")],
        [InlineKeyboardButton(text="👗 Kiyim", callback_data="cat_7")],
        [InlineKeyboardButton(text="📦 Boshqa", callback_data="cat_8")]
    ])