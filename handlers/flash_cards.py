import random
from aiogram import Router, types
from aiogram.fsm.context import FSMContext
from states import BotStates
from keyboards import *
from standarts.drinks import drinks
from standarts.syrups import syrups
from standarts.deserts import deserts
from standarts.grains import beans
from .formatters import *

router = Router()

@router.message(BotStates.flash_cards_categories)
async def handle_flash_cards_category(message: types.Message, state: FSMContext):
    if message.text == "Назад":
        await state.set_state(BotStates.main_menu)
        await message.answer("Главное меню:", reply_markup=main_menu_kb())
        return

    category_map = {
        "Напитки": ('drinks', drinks),
        "Сиропы": ('syrups', syrups),
        "Десерты": ('deserts', deserts),
        "Зерно": ('beans', beans)
    }

    if message.text in category_map:
        category_key, category_dict = category_map[message.text]

        if not category_dict:  # если словарь пустой
            await message.answer("Эта категория пока в разработке 🛠️")
            return

        await state.set_state(BotStates.flash_cards_mode)
        item_names = list(category_dict.keys())
        random.shuffle(item_names)

        await state.update_data({
            'current_category': category_key,
            'item_list': item_names,
            'current_index': 0
        })

        # Показываем первую карточку
        item_name = item_names[0]
        if category_key == 'drinks':
            card_text = format_drink_card(item_name, drinks[item_name])
        elif category_key == 'syrups':
            card_text = format_syrup_card(item_name, syrups[item_name])
        elif category_key == 'deserts':
            card_text = format_dessert_card(item_name, deserts[item_name])
        elif category_key == 'beans':
            card_text = format_bean_card(item_name, beans[item_name])
        else:
            card_text = f"Ошибка: неизвестная категория"

        await message.answer(
            card_text,
            parse_mode='HTML',
            reply_markup=flash_cards_navigation_kb()
        )
    else:
        await message.answer("Пожалуйста, используйте кнопки меню")


# Обработчик режима флеш-карточек
@router.message(BotStates.flash_cards_mode)
async def handle_flash_cards_mode(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    current_category = user_data.get('current_category', 'drinks')
    item_list = user_data.get('item_list', [])
    current_index = user_data.get('current_index', 0)

    if message.text == "Назад к категориям":
        await state.set_state(BotStates.flash_cards_categories)
        await message.answer("Выберите категорию:", reply_markup=flash_cards_categories_kb())
        return

    elif message.text == "Заново":
        random.shuffle(item_list)
        current_index = 0
        await state.update_data({'item_list': item_list, 'current_index': current_index})

    elif message.text == "Следующая карточка":
        current_index = (current_index + 1) % len(item_list)
        await state.update_data({'current_index': current_index})

    if item_list:
        item_name = item_list[current_index]

        if current_category == 'drinks':
            card_text = format_drink_card(item_name, drinks[item_name])
        elif current_category == 'syrups':
            card_text = format_syrup_card(item_name, syrups[item_name])
        elif current_category == 'deserts':
            card_text = format_dessert_card(item_name, deserts[item_name])
        elif current_category == 'beans':
            card_text = format_bean_card(item_name, beans[item_name])
        else:
            card_text = f"Ошибка: неизвестная категория"

        await message.answer(card_text, parse_mode='HTML', reply_markup=flash_cards_navigation_kb())
    else:
        await message.answer("Ошибка: нет данных для показа")
