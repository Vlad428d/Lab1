import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привіт, {message.from_user.first_name}! 👋\n"
        "Я ехо-бот для 7-ї лаби. Напиши мені щось, і я повторю!"
    )

@dp.message()
async def echo_handler(message: Message):
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Не можу скопіювати це повідомлення 😅")

async def main():
    load_dotenv()
    bot_token = os.getenv("BOT_TOKEN")

    if not bot_token:
        raise ValueError("Помилка: не знайдено BOT_TOKEN у файлі .env!")

    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=bot_token)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Ехо-бот зупинений.")
