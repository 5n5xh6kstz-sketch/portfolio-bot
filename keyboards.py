from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from projects import PROJECTS

# Главное меню
def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📂 Проекты", callback_data="projects")],
        [InlineKeyboardButton(text="ℹ️ Информация", callback_data="info")],
        [InlineKeyboardButton(text="📬 Контакты", callback_data="contacts")]
    ])

# Подменю "Информация"
def info_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👤 Обо мне", callback_data="about")],
        [InlineKeyboardButton(text="🔧 Мой подход и технологии", callback_data="approach")],
        [InlineKeyboardButton(text="🤝 Почему стоит выбрать мои услуги", callback_data="why_choose")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="back_main")]
    ])

# Меню проектов
def projects_keyboard():
    keyboard = []
    for key, project in PROJECTS.items():
        keyboard.append([
            InlineKeyboardButton(
                text=project["title"],
                url=project["link"]  # Кнопка ведёт на бота напрямую
            )
        ])
    keyboard.append([InlineKeyboardButton(text="⬅️ Назад", callback_data="back_main")])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
