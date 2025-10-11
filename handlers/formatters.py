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
