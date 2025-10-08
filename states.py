from aiogram.fsm.state import State, StatesGroup

class BotStates(StatesGroup):
    main_menu = State()              # Главное меню
    flash_cards_categories = State() # Выбор категории флеш-карточек
    flash_cards_mode = State()       # Режим флеш-карточек
    quiz_mode = State()              # Режим квиза
    quiz_categories = State()        # Выбор категории квиза
    quiz_results = State()           # Результаты квиза
