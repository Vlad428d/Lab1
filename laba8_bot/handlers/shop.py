from aiogram import Router, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from handlers.age_check import UserAccess

router = Router()

PRODUCTS = {
    "item_1": {"name": "🎮 Гра Cyberpunk 2077 (18+)", "price": "1200 грн"},
    "item_2": {"name": "☕️ Елітна кава Espresso Strong", "price": "450 грн"},
    "item_3": {"name": "🍷 Подарунковий набір (18+)", "price": "1850 грн"},
}

def get_catalog_keyboard() -> InlineKeyboardMarkup:
    buttons = []
    for item_id, info in PRODUCTS.items():
        buttons.append([
            InlineKeyboardButton(
                text=f"{info['name']} — {info['price']}",
                callback_data=f"buy_{item_id}"
            )
        ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

@router.message(UserAccess.verified, F.text == "🛍 Каталог товарів")
async def show_catalog(message: Message):
    await message.answer(
        "🔥 <b>Доступні товари (18+):</b>\nНатисніть на товар, щоб оформити замовлення:",
        reply_markup=get_catalog_keyboard(),
        parse_mode="HTML"
    )

@router.message(UserAccess.verified, F.text == "ℹ️ Про магазин")
async def show_about(message: Message):
    await message.answer(
        "🏪 <b>Закритий онлайн-магазин</b>\n"
        "Ми суворо дотримуємося законодавства та продаємо товари лише повнолітнім клієнтам.",
        parse_mode="HTML"
    )

@router.callback_query(UserAccess.verified, F.data.startswith("buy_"))
async def process_buy(callback: CallbackQuery):
    item_id = callback.data.split("_", 1)[1]
    product = PRODUCTS.get(item_id)

    if product:
        await callback.message.answer(
            f"🎉 Замовлення оформлено!\n"
            f"Товар: <b>{product['name']}</b>\n"
            f"До сплати: <b>{product['price']}</b>\n\n"
            f"Менеджер зв'яжеться з вами найближчим часом.",
            parse_mode="HTML"
        )
    await callback.answer()

@router.message(UserAccess.verified)
async def unknown_verified_message(message: Message):
    await message.answer("Скористайтеся кнопками меню нижче 👇")
