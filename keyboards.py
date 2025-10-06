from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

# Главное меню
def main_menu_kb():
    builder = ReplyKeyboardBuilder()
    builder.add(
        KeyboardButton(text="Флеш-карточки"),
        KeyboardButton(text="Квиз"),
        KeyboardButton(text="О боте")
    )
    return builder.as_markup(resize_keyboard=True)

# Меню выбора категорий для флеш-карточек
def flash_cards_categories_kb():
    builder = ReplyKeyboardBuilder()
    builder.add(
        KeyboardButton(text="Напитки"),
        KeyboardButton(text="Десерты"),
        KeyboardButton(text="Сиропы"),
        KeyboardButton(text="Зерно"),
        KeyboardButton(text="Назад")
    )
    return builder.as_markup(resize_keyboard=True)

# Кнопки для навигации в режиме флеш-карточек
def flash_cards_navigation_kb():
    builder = ReplyKeyboardBuilder()
    builder.add(
        KeyboardButton(text="Следующая карточка"),
        KeyboardButton(text="Заново"),
        KeyboardButton(text="Назад к категориям")
    )
    return builder.as_markup(resize_keyboard=True)

# Меню выбора категорий для квиза
def quiz_categories_kb():
    builder = ReplyKeyboardBuilder()
    builder.add(
        KeyboardButton(text="Напитки"),
        KeyboardButton(text="Сиропы"),
        KeyboardButton(text="Десерты"),
        KeyboardButton(text="Зерно"),
        KeyboardButton(text="Назад")
    )
    return builder.as_markup(resize_keyboard=True)

# Кнопки для навигации в режиме квиза
def quiz_navigation_kb():
    builder = ReplyKeyboardBuilder()
    builder.add(
        KeyboardButton(text="Ответить"),
        KeyboardButton(text="Выйти из квиза")
    )
    return builder.as_markup(resize_keyboard=True)

# Кнопки для результатов квиза
def quiz_results_kb():
    builder = ReplyKeyboardBuilder()
    builder.add(
        KeyboardButton(text="Пройти заново"),
        KeyboardButton(text="Другая категория"),
        KeyboardButton(text="Главное меню")
    )
    return builder.as_markup(resize_keyboard=True)

# Кнопка для возврата в главное меню
def back_to_main_kb():
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text="Главное меню"))
    return builder.as_markup(resize_keyboard=True)
