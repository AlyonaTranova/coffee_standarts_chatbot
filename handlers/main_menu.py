from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from states import BotStates
from keyboards import main_menu_kb, flash_cards_categories_kb, quiz_categories_kb

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext):
    await state.set_state(BotStates.main_menu)
    await message.answer(
        "Добро пожаловать в учебного бота для бариста\n\n"
        "Выберите режим обучения:",
        reply_markup=main_menu_kb()
    )

@router.message(BotStates.main_menu, F.text.in_(["Флеш-карточки", "Квиз", "О боте"]))
async def handle_main_menu(message: types.Message, state: FSMContext):
    if message.text == "Флеш-карточки":
        await state.set_state(BotStates.flash_cards_categories)
        await message.answer(
            "Выберите категорию для изучения:",
            reply_markup=flash_cards_categories_kb()
        )
    elif message.text == "Квиз":
        await state.set_state(BotStates.quiz_categories)
        await message.answer(
            "Выберите категорию для квиза:",
            reply_markup=quiz_categories_kb()
        )
    elif message.text == "О боте":
        await message.answer(
            "Этот бот поможет вам изучить стандарты!\n\n"
            "Доступные режимы:\n"
            "Флеш-карточки - изучение рецептов\n"
            "Квиз - проверка знаний (скоро)\n\n"
            "Выберите режим в главном меню!",
            reply_markup=main_menu_kb()
        )
    else:
        await message.answer("Пожалуйста, используйте кнопки меню")
