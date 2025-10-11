import asyncio
from aiogram import Bot, Dispatcher
from config import bot_config
from handlers import main_menu, flash_cards, quiz

bot = Bot(token=bot_config.token)
dp = Dispatcher()

dp.include_router(main_menu.router)
dp.include_router(flash_cards.router)
dp.include_router(quiz.router)

async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
