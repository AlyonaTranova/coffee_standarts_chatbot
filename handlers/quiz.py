import asyncio
import random
from aiogram import Router, types
from aiogram.fsm.context import FSMContext
from states import BotStates
from keyboards import *
from standarts.drinks import drinks
from standarts.syrups import syrups
from standarts.deserts import deserts
from standarts.grains import beans

router = Router()

def check_syrup_answer(user_answer: str, correct_ingredients: dict) -> tuple:
    user_components = [comp.strip().lower() for comp in user_answer.split(',')]
    correct_components = [comp.lower() for comp in correct_ingredients.keys()]

    user_set = set(user_components)
    correct_set = set(correct_components)

    missing = list(correct_set - user_set)
    extra = list(user_set - correct_set)

    is_correct = len(missing) == 0 and len(extra) == 0
    return is_correct, missing, extra

def check_dessert_answer(user_answer: str, correct_ingredients: list) -> tuple:
    user_components = [comp.strip().lower() for comp in user_answer.split(',')]
    correct_components = [comp.lower() for comp in correct_ingredients]

    matched = []
    missing = []

    for correct in correct_components:
        found = False
        for user_comp in user_components:
            if user_comp in correct or correct in user_comp:
                matched.append(correct)
                found = True
                break
        if not found:
            missing.append(correct)

    extra = []
    for user_comp in user_components:
        found = False
        for correct in correct_components:
            if user_comp in correct or correct in user_comp:
                found = True
                break
        if not found:
            extra.append(user_comp)

    is_correct = len(missing) <= 3
    return is_correct, missing, extra

async def ask_quiz_question(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    quiz_items = user_data.get('quiz_items', [])
    current_index = user_data.get('current_quiz_index', 0)
    quiz_category = user_data.get('quiz_category', '')

    if current_index < len(quiz_items):
        current_item = quiz_items[current_index]

        if quiz_category == 'syrups':
            question_text = (
                f"Вопрос {current_index + 1} из {len(quiz_items)}\n\n"
                f"{current_item['name']}\n\n"
                f"Напишите через запятую все компоненты состава:"
            )
        elif quiz_category == 'deserts':
            question_text = (
                f"Вопрос {current_index + 1} из {len(quiz_items)}\n\n"
                f"{current_item['name']}\n\n"
                f"Напишите через запятую основные ингредиенты:"
            )
        else:
            question_text = f"Вопрос {current_index + 1} из {len(quiz_items)}"

        await message.answer(question_text, parse_mode='HTML', reply_markup=quiz_navigation_kb())
    else:
        await finish_quiz(message, state)

async def finish_quiz(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    quiz_items = user_data.get('quiz_items', [])
    correct_answers = user_data.get('correct_answers', 0)
    quiz_category = user_data.get('quiz_category', '')

    total_questions = len(quiz_items)
    score = f"{correct_answers}/{total_questions}"

    result_text = f"Результаты квиза\n\n"
    result_text += f"Правильных ответов: {score}\n\n"

    errors_exist = any(not item['is_correct'] for item in quiz_items)
    if errors_exist:
        result_text += "Ошибки:\n"
        for item in quiz_items:
            if not item['is_correct']:
                category_name = "Сироп" if quiz_category == 'syrups' else "Десерт"
                result_text += f"\n{category_name}: {item['name']}\n"
                result_text += f"Правильный состав: {', '.join(item['ingredients'])}\n"
                if item['errors']['missing']:
                    result_text += f"Пропущено: {', '.join(item['errors']['missing'])}\n"
                if item['errors']['extra']:
                    result_text += f"Лишнее: {', '.join(item['errors']['extra'])}\n"

    await state.set_state(BotStates.quiz_results)
    await message.answer(result_text, parse_mode='HTML', reply_markup=quiz_results_kb())

@router.message(BotStates.quiz_categories)
async def handle_quiz_category(message: types.Message, state: FSMContext):
    if message.text == "Назад":
        await state.set_state(BotStates.main_menu)
        await message.answer("Главное меню:", reply_markup=main_menu_kb())
        return

    if message.text == "Сиропы":
        await state.set_state(BotStates.quiz_mode)
        syrup_names = list(syrups.keys())
        if len(syrup_names) > 3:
            quiz_items = random.sample(syrup_names, 3)
        else:
            quiz_items = syrup_names.copy()
        random.shuffle(quiz_items)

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
        await ask_quiz_question(message, state)

    elif message.text == "Десерты":
        await state.set_state(BotStates.quiz_mode)
        dessert_names = list(deserts.keys())
        if len(dessert_names) > 5:
            quiz_items = random.sample(dessert_names, 5)
        else:
            quiz_items = dessert_names.copy()
        random.shuffle(quiz_items)

        quiz_data = []
        for dessert_name in quiz_items:
            dessert_data = deserts[dessert_name]
            ingredients = dessert_data.get("ингредиенты", [])
            quiz_data.append({
                'name': dessert_name,
                'ingredients': ingredients,
                'user_answer': None,
                'is_correct': False,
                'errors': []
            })

        await state.update_data({
            'quiz_category': 'deserts',
            'quiz_items': quiz_data,
            'current_quiz_index': 0,
            'correct_answers': 0
        })
        await ask_quiz_question(message, state)

    else:
        await message.answer("Эта категория квиза пока в разработке")

@router.message(BotStates.quiz_mode)
async def handle_quiz_mode(message: types.Message, state: FSMContext):
    if message.text == "Выйти из квиза":
        await state.set_state(BotStates.quiz_categories)
        await message.answer("Выберите категорию для квиза:", reply_markup=quiz_categories_kb())
        return

    user_data = await state.get_data()
    quiz_items = user_data.get('quiz_items', [])
    current_index = user_data.get('current_quiz_index', 0)
    correct_answers = user_data.get('correct_answers', 0)
    quiz_category = user_data.get('quiz_category', '')

    if current_index < len(quiz_items):
        current_item = quiz_items[current_index]

        if quiz_category == 'syrups':
            correct_ingredients = syrups[current_item['name']].get("состав (в гр/мл)", {})
            is_correct, missing, extra = check_syrup_answer(message.text, correct_ingredients)
        elif quiz_category == 'deserts':
            correct_ingredients = deserts[current_item['name']].get("ингредиенты", [])
            is_correct, missing, extra = check_dessert_answer(message.text, correct_ingredients)
        else:
            is_correct, missing, extra = False, [], []

        quiz_items[current_index].update({
            'user_answer': message.text,
            'is_correct': is_correct,
            'errors': {'missing': missing, 'extra': extra}
        })

        if is_correct:
            correct_answers += 1
            feedback = "Правильно"
            if missing:
                feedback += f"\nНо можно добавить: {', '.join(missing)}"
        else:
            feedback = "Неправильно"
            if missing:
                feedback += f"\nПропущено: {', '.join(missing)}"
            if extra:
                feedback += f"\nЛишнее: {', '.join(extra)}"

        await message.answer(feedback)

        current_index += 1
        await state.update_data({
            'quiz_items': quiz_items,
            'current_quiz_index': current_index,
            'correct_answers': correct_answers
        })

        await asyncio.sleep(1)
        await ask_quiz_question(message, state)

@router.message(BotStates.quiz_results)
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
