import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Welcome to Premium Modeling India Bot 💎\n"
        "Bot is online!\n"
        "Use /help to see commands."
    )

@dp.message()
async def reply(message: Message):
    await message.answer(
        "Thank you for messaging Premium Modeling India 💎"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
