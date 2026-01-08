import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

BOT_USERNAME = "@setVideoBot"
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN not found")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f"👋 أهلًا بك في {BOT_USERNAME}\n\n"
        "📥 أرسل رابط الفيديو\n"
        "⛔️ لازم تكون مشترك بالقناة حتى تستخدم البوت\n\n"
        "⚠️ نسخة تجريبية"
    )

@dp.message()
async def handle_message(message: Message):
    await message.answer(
        "✅ استلمت الرسالة\n"
        "⏳ جاري التجهيز..."
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
