import os
from dotenv import load_dotenv

load_dotenv()  # Загружаем переменные из .env
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден! Проверьте файл .env")

import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery

from config import BOT_TOKEN
from keyboards import main_menu, projects_keyboard, info_menu
from projects import PROJECTS

# Включаем логирование (полезно для дебага)
logging.basicConfig(level=logging.INFO)

# Создаём объекты бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ======================
# /start
# ======================
@dp.message(F.text == "/start")
async def start(message: Message):
    await message.answer(
        "👋 Привет! Я портфолио-бот разработчика.\n\n"
        "Выберите раздел в меню ниже, чтобы посмотреть проекты, над которыми я работал, информацию обо мне, и мои контакты. 👇",
        reply_markup=main_menu()
    )


# ======================
# Главные кнопки
# ======================
@dp.callback_query(F.data == "projects")
async def show_projects(callback: CallbackQuery):
    await callback.message.edit_text(
        "📂 Мои проекты:",
        reply_markup=projects_keyboard()
    )

@dp.callback_query(F.data == "info")
async def info(callback: CallbackQuery):
    await callback.message.edit_text(
        "ℹ️ Выберите раздел:",
        reply_markup=info_menu()
    )

@dp.callback_query(F.data == "contacts")
async def contacts(callback: CallbackQuery):
    await callback.message.edit_text(
        "📬 **Контакты**\n\n"
        "Telegram: @username\n"
        "Email: mail@example.com",
        parse_mode="Markdown",
        reply_markup=main_menu()
    )


# ======================
# Подменю "Информация"
# ======================
@dp.callback_query(F.data == "about")
async def about(callback: CallbackQuery):
    await callback.message.edit_text(
        "👤 **Обо мне**\n\n"
        "Я создаю интеллектуальных Telegram-ботов, которые работают как 24/7 ассистенты, помогая бизнесу автоматизировать коммуникацию, повышать продажи и улучшать обслуживание клиентов. Моя цель — превратить сложные технические задачи в простые и эффективные решения, доступные каждому.",
        parse_mode="Markdown",
        reply_markup=info_menu()
    )

@dp.callback_query(F.data == "approach")
async def approach(callback: CallbackQuery):
    await callback.message.edit_text(
        "🔧 **Мой подход и технологии**\n\n"
        "· Язык и основной фреймворк: Python 3.11+, aiogram 3.14 \n"
        "· Архитектура: Четкое разделение логики (FMS, CQRS), использование middleware, filters и router для создания модульной и поддерживаемой кодовой базы. \n"
        "· Работа с данными: SQLAlchemy 2.0 (ORM) для надежной работы с базами данных (PostgreSQL, SQLite), кэширование с помощью Redis. \n"
        "· Интеграции: Глубокое использование aiohttp для асинхронных запросов к внешним API (платежные системы, CRM, погодные сервисы, OpenAI и др.).",
        parse_mode="Markdown",
        reply_markup=info_menu()
    )

@dp.callback_query(F.data == "why_choose")
async def why_choose(callback: CallbackQuery):
    await callback.message.edit_text(
        "🤝 **Почему стоит выбрать мои услуги**\n\n"
        "Я не просто «делаю бота». Я создаю инструмент, который решает вашу бизнес-задачу. Я предлагаю:\n\n"
        "· Консультацию и подбор решения: Помогу выбрать между быстрым конструктором и кастомной разработкой.\n"
        "· Четкий план и сроки: От постановки задачи до запуска и поддержки.\n"
        "· Фокус на вашу пользу: Каждая функция в боте направлена на достижение вашего KPI.\n\n"
        "Если вам нужен надежный цифровой помощник для Telegram — давайте обсудим вашу задачу.",
        parse_mode="Markdown",
        reply_markup=info_menu()
    )

# ======================
# Кнопка "Назад" в подменю
# ======================
@dp.callback_query(F.data == "back_main")
async def back_main(callback: CallbackQuery):
    await callback.message.edit_text(
        "Главное меню:",
        reply_markup=main_menu()
    )


# ======================
# Подробности проектов
# ======================
@dp.callback_query(F.data.startswith("project_"))
async def project_detail(callback: CallbackQuery):
    project_key = callback.data.replace("project_", "")
    project = PROJECTS[project_key]

    text = (
        f"**{project['title']}**\n\n"
        f"{project['description']}\n\n"
        f"🔗 {project['link']}"
    )

    await callback.message.edit_text(
        text,
        parse_mode="Markdown",
        reply_markup=projects_keyboard()
    )


# ======================
# Запуск бота
# ======================
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
