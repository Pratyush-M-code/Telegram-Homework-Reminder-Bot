import asyncio
from os import getenv

from aiogram import Bot, Dispatcher
from aiogram.types import Message

dp = Dispatcher()
BOT_TOKEN = ""

@dp.message()
async def any_message( message: Message, ):
    await message.answer("Hello World!")

async def main():
    token = BOT_TOKEN
    if not token:
        error = "No token provided"
        raise ValueError(error)
    bot = Bot(token=token)

    print("Starting...")
    try:
        await dp.start_polling(bot)
    finally: 
        print('Stopped')

if __name__ == '__main__':
    asyncio.run(main())