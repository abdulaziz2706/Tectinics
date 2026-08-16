import asyncio
import logging
from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
import database as db
from handlers import main_router

logging.basicConfig(level=logging.INFO)

async def main():
    db.init_db()
    
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    
    dp.include_router(main_router)
    
    print("TECTONICS Bot (bot.py) muvaffaqiyatli ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())