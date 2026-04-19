from aiogram.fsm.state import State, StatesGroup

class ExpenseState(StatesGroup):
    waiting_amount = State()