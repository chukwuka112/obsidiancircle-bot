import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import API_TOKEN, ADMIN_IDS
from database import init_db
from handlers.user_handlers import user_router

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

dp.include_router(user_router)

@dp.startup()
async def startup():
    await init_db()
    print("✅ Bot is running...")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
