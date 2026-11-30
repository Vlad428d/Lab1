import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

# Імпортуємо наші роутери з папки handlers
from handlers import age_check, shop

async def main():
    # Завантажуємо змінні з файлу .env
    load_dotenv()
    bot_token = os.getenv("BOT_TOKEN")

    if not bot_token:
        raise ValueError("Помилка: не знайдено BOT_TOKEN у файлі .env!")

    # Вмикаємо виведення логів у термінал
    logging.basicConfig(level=logging.INFO)

    # Створюємо об'єкти бота та диспетчера
    bot = Bot(token=bot_token)
    dp = Dispatcher(storage=MemoryStorage())

    # Підключаємо роутери до диспетчера
    dp.include_router(age_check.router)
    dp.include_router(shop.router)

    # Видаляємо старі вебхуки та запускаємо опитування серверів Telegram
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот зупинений.")
