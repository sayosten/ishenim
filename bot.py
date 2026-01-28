import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message


# === TOKEN ===
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set. Add it to docker-compose.yml")


# === BOT & DISPATCHER ===
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# === /start ===
@dp.message(CommandStart())
async def start_handler(message: Message):
    text = (
        "🕵️ ISHENIM — проверь Instagram перед тем как доверять\n\n"
        "Я помогаю выявлять мошенников и скамеров в Instagram.\n"
        "Проанализирую профиль и покажу признаки риска.\n\n"
        "Что я проверяю:\n"
        "• возраст аккаунта\n"
        "• активность и поведение\n"
        "• подозрительные признаки\n"
        "• общий уровень риска\n\n"
        "⚠️ Я не выношу приговор —\n"
        "я помогаю оценить, стоит ли доверять.\n\n"
        "👉 Отправь @username или ссылку на профиль"
    )

    await message.answer(text)


# === MAIN ===
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

