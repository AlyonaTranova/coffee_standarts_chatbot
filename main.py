import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram import F
from config import bot_config
from keyboards import *
from states import BotStates
from standarts.drinks import drinks
from standarts.syrups import syrups
from standarts.deserts import deserts
from standarts.grains import beans

bot = Bot(token=bot_config.token)
dp = Dispatcher()

def check_syrup_answer(user_answer: str, correct_ingredients: dict) -> tuple:
    """
    Проверяет ответ пользователя на состав сиропа
    Возвращает (bool, list) - правильный ли ответ и список ошибок
    """
    # Приводим к нижнему регистру и разбиваем на компоненты
    user_components = [comp.strip().lower() for comp in user_answer.split(',')]
    correct_components = [comp.lower() for comp in correct_ingredients.keys()]

    # Проверяем совпадение
    user_set = set(user_components)
    correct_set = set(correct_components)

    missing = list(correct_set - user_set)  # пропущенные компоненты
    extra = list(user_set - correct_set)    # лишние компоненты

    is_correct = len(missing) == 0 and len(extra) == 0

    return is_correct, missing, extra

# Функция для форматирования карточки напитка
def format_drink_card(drink_name: str, drink_data: dict) -> str:
    card_text = f"<b>☕ {drink_name}</b>\n\n"

    if drink_data.get('ingredients'):
        card_text += "<b>Ингредиенты:</b>\n"
        for ingredient, volumes in drink_data['ingredients'].items():
            if isinstance(volumes, dict):
                volume_text = []
                for volume, grams in volumes.items():
                    volume_text.append(f"{volume} - {grams}")
                card_text += f"• {ingredient}: {', '.join(volume_text)}\n"
            else:
                card_text += f"• {ingredient}: {volumes}\n"

    if drink_data.get('storytelling'):
        card_text += f"\n<b>Описание:</b>\n{drink_data['storytelling']}\n"

    if drink_data.get('tags'):
        card_text += f"\n<b>Категория:</b> {drink_data['tags']}"

    return card_text

def format_syrup_card(syrup_name: str, syrup_data: dict) -> str:
    card_text = f"<b>☕ {syrup_name}</b>\n\n"

    if syrup_data.get("состав (в гр/мл)"):
        card_text += "<b>Состав:</b>\n"
        for ingredient, amount in syrup_data["состав (в гр/мл)"].items():
            if isinstance(amount, (int, float)):
                card_text += f"• {ingredient}: {amount}\n"
            else:
                card_text += f"• {ingredient}: {amount}\n"

#    if syrup_data.get("рецепт"):
#        card_text += f"\n<b>Рецепт:</b>\n{syrup_data['рецепт']}\n"

    if syrup_data.get("выход (в л/кг)"):
        card_text += f"\n<b>Выход:</b> {syrup_data['выход (в л/кг)']}"

    return card_text

def format_dessert_card(desert_name: str, desert_data: dict) -> str:
    card_text = f"<b>{desert_name}</b>\n\n"

    if desert_data.get('ингредиенты'):
        card_text += "<b>Ингредиенты:</b>\n"
        for ingredient in desert_data['ингредиенты']:
            card_text += f"• {ingredient}\n"

    if desert_data.get('аллергены'):
        card_text += f"\n<b>Аллергены:</b>\n"
        for allergen in desert_data['аллергены']:
            card_text += f"• {allergen}\n"

    # if dessert_data.get('теги'):
    #     card_text += f"\n<b>Теги:</b> {', '.join(dessert_data['теги'])}"

    return card_text

def format_bean_card(bean_name: str, bean_data: dict) -> str:
    card_text = f"<b>{bean_name}</b>\n\n"

    if bean_data.get('регион'):
        card_text += f"<b>Регион:</b> {bean_data['регион']}\n"

    if bean_data.get('разновидность'):
        card_text += f"<b>Разновидность:</b> {', '.join(bean_data['разновидность'])}\n"

    if bean_data.get('способ обработки'):
        card_text += f"<b>Обработка:</b> {bean_data['способ обработки']}\n"

    if bean_data.get('вкусовой профиль'):
        card_text += f"\n<b>Вкусовой профиль:</b>\n"
        for note in bean_data['вкусовой профиль']:
            card_text += f"• {note}\n"

    if bean_data.get('описание'):
        card_text += f"\n<b>Описание:</b>\n{bean_data['описание']}\n"

    # if bean_data.get('теги'):
    #     card_text += f"\n<b>Теги:</b> {', '.join(bean_data['теги'])}"

    return card_text

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext):
    await state.set_state(BotStates.main_menu)
    await message.answer(
        "Добро пожаловать в учебного бота для бариста!\n\n"
        "Выберите режим обучения:",
        reply_markup=main_menu_kb()
    )

# Обработчик главного меню
@dp.message(BotStates.main_menu, F.text.in_(["Флеш-карточки", "Квиз", "О боте"]))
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

# Обработчик выбора категории флеш-карточек
@dp.message(BotStates.flash_cards_categories)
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
@dp.message(BotStates.flash_cards_mode)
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

@dp.message(BotStates.quiz_categories)
async def handle_quiz_category(message: types.Message, state: FSMContext):
    if message.text == "Назад":
        await state.set_state(BotStates.main_menu)
        await message.answer("Главное меню:", reply_markup=main_menu_kb())
        return

    if message.text == "Сиропы":
        await state.set_state(BotStates.quiz_mode)

        # Выбираем 6 случайных сиропов
        syrup_names = list(syrups.keys())
        if len(syrup_names) > 3:
            quiz_items = random.sample(syrup_names, 3)
        else:
            quiz_items = syrup_names.copy()
        random.shuffle(quiz_items)

        # Подготавливаем данные для квиза
        quiz_data = []
        for syrup_name in quiz_items:
            syrup_data = syrups[syrup_name]
            ingredients = list(syrup_data.get("состав (в гр/мл)", {}).keys())
            quiz_data.append({
                'name': syrup_name,
                'ingredients': ingredients,
                'user_answer': None,
                'is_correct': False,
                'errors': []
            })

        await state.update_data({
            'quiz_category': 'syrups',
            'quiz_items': quiz_data,
            'current_quiz_index': 0,
            'correct_answers': 0
        })

        # Задаем первый вопрос
        await ask_quiz_question(message, state)

    else:
        await message.answer("Эта категория квиза пока в разработке")

# Функция для задания вопроса квиза
async def ask_quiz_question(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    quiz_items = user_data.get('quiz_items', [])
    current_index = user_data.get('current_quiz_index', 0)

    if current_index < len(quiz_items):
        current_item = quiz_items[current_index]
        question_text = (
            f"Вопрос {current_index + 1} из {len(quiz_items)}\n\n"
            f"Сироп: {current_item['name']}\n\n"
            f"Напишите через запятую все компоненты состава:"
        )

        await message.answer(question_text, parse_mode='HTML', reply_markup=quiz_navigation_kb())
    else:
        # Завершаем квиз
        await finish_quiz(message, state)

# Обработчик ответов в режиме квиза
@dp.message(BotStates.quiz_mode)
async def handle_quiz_mode(message: types.Message, state: FSMContext):
    if message.text == "Выйти из квиза":
        await state.set_state(BotStates.quiz_categories)
        await message.answer("Выберите категорию для квиза:", reply_markup=quiz_categories_kb())
        return

    user_data = await state.get_data()
    quiz_items = user_data.get('quiz_items', [])
    current_index = user_data.get('current_quiz_index', 0)
    correct_answers = user_data.get('correct_answers', 0)

    if current_index < len(quiz_items):
        # Проверяем ответ
        current_item = quiz_items[current_index]
        correct_ingredients = syrups[current_item['name']].get("состав (в гр/мл)", {})

        is_correct, missing, extra = check_syrup_answer(message.text, correct_ingredients)

        # Обновляем данные
        quiz_items[current_index].update({
            'user_answer': message.text,
            'is_correct': is_correct,
            'errors': {'missing': missing, 'extra': extra}
        })

        if is_correct:
            correct_answers += 1
            feedback = "Правильно!"
        else:
            feedback = "Неправильно!"

            if missing:
                feedback += f"\nПропущено: {', '.join(missing)}"
            if extra:
                feedback += f"\nЛишнее: {', '.join(extra)}"

        await message.answer(feedback)

        # Переходим к следующему вопросу
        current_index += 1
        await state.update_data({
            'quiz_items': quiz_items,
            'current_quiz_index': current_index,
            'correct_answers': correct_answers
        })

        # Ждем 1 секунду перед следующим вопросом
        await asyncio.sleep(1)
        await ask_quiz_question(message, state)

# Завершение квиза и показ результатов
async def finish_quiz(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    quiz_items = user_data.get('quiz_items', [])
    correct_answers = user_data.get('correct_answers', 0)

    total_questions = len(quiz_items)
    score = f"{correct_answers}/{total_questions}"

    # Формируем текст результатов
    result_text = f"Результаты квиза\n\n"
    result_text += f"Правильных ответов: {score}\n\n"

    # Добавляем ошибки
    errors_exist = any(not item['is_correct'] for item in quiz_items)
    if errors_exist:
        result_text += "Ошибки:\n"
        for item in quiz_items:
            if not item['is_correct']:
                result_text += f"\nСироп: {item['name']}\n"
                result_text += f"Правильный состав: {', '.join(item['ingredients'])}\n"
                if item['errors']['missing']:
                    result_text += f"Пропущено: {', '.join(item['errors']['missing'])}\n"
                if item['errors']['extra']:
                    result_text += f"Лишнее: {', '.join(item['errors']['extra'])}\n"

    await state.set_state(BotStates.quiz_results)
    await message.answer(result_text, parse_mode='HTML', reply_markup=quiz_results_kb())

# Обработчик результатов квиза
@dp.message(BotStates.quiz_results)
async def handle_quiz_results(message: types.Message, state: FSMContext):
    if message.text == "Пройти заново":
        await state.set_state(BotStates.quiz_categories)
        await message.answer("Выберите категорию:", reply_markup=quiz_categories_kb())
    elif message.text == "Другая категория":
        await state.set_state(BotStates.quiz_categories)
        await message.answer("Выберите другую категорию:", reply_markup=quiz_categories_kb())
    elif message.text == "Главное меню":
        await state.set_state(BotStates.main_menu)
        await message.answer("Главное меню:", reply_markup=main_menu_kb())
    else:
        await message.answer("Пожалуйста, используйте кнопки меню")

# Запуск бота
async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
