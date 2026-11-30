from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

router = Router()

class UserAccess(StatesGroup):
    waiting_for_age = State()
    verified = State()

shop_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛍 Каталог товарів"), KeyboardButton(text="ℹ️ Про магазин")]
    ],
    resize_keyboard=True
)

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        f"Вітаємо у закритому онлайн-магазині, {message.from_user.first_name}! 🔞\n"
        "Доступ до каталогу дозволено лише особам, яким виповнилося 18 років.\n\n"
        "Будь ласка, введіть ваш повний вік (числом):"
    )
    await state.set_state(UserAccess.waiting_for_age)

@router.message(UserAccess.waiting_for_age)
async def process_age(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("⚠️ Будь ласка, введіть вік цифрами (наприклад: 20).")
        return

    age = int(message.text)

    if age < 18:
        await message.answer(
            "⛔️ На жаль, вам ще немає 18 років.\n"
            "Доступ до магазину закрито. Повертайтеся, коли станете повнолітнім!"
        )
    elif age > 120:
        await message.answer("🤔 Введіть реальний вік.")
    else:
        await state.set_state(UserAccess.verified)
        await message.answer(
            "✅ Вік підтверджено! Ласкаво просимо до магазину.\n"
            "Оберіть потрібний розділ у меню нижче:",
            reply_markup=shop_keyboard
        )
