from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils import executor
import logging
import os

# Токен берём из переменной среды Render
API_TOKEN = os.getenv('API_TOKEN')

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Главное меню с inline-кнопками
main_menu = InlineKeyboardMarkup(row_width=2)
main_menu.add(
    InlineKeyboardButton("🔍 Поиск билетов", callback_data="search"),
    InlineKeyboardButton("📈 Прогноз цен", callback_data="forecast"),
    InlineKeyboardButton("⏰ Трекинг", callback_data="tracking"),
    InlineKeyboardButton("📊 История цен", callback_data="history"),
    InlineKeyboardButton("⚙️ Настройки", callback_data="settings"),
    InlineKeyboardButton("❓ Помощь", callback_data="help")
)

# Команда /start
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("Привет! Я AviaGuruBot ✈️\nВыберите действие:", reply_markup=main_menu)

# Обработка нажатий inline-кнопок
@dp.callback_query_handler(lambda c: True)
async def process_callback(callback_query: types.CallbackQuery):
    code = callback_query.data
    if code == "search":
        await bot.answer_callback_query(callback_query.id)
        await bot.send_message(callback_query.from_user.id,
                               "Тестовый поиск билетов: Москва → Стамбул, 2025-12-10\n1. S7 — $120\n2. Pegasus — $85\n3. Turkish — $150\n\nКнопки: Купить прогноз 📈 / Трекинг ⏰")
    elif code == "forecast":
        await bot.answer_callback_query(callback_query.id)
        await bot.send_message(callback_query.from_user.id,
                               "Прогноз для MOW → IST на 2025-12-10:\nЦена: $120\nМедиана: $110\nТренд: растёт\nРекомендация: купить сейчас")
    elif code == "tracking":
        await bot.answer_callback_query(callback_query.id)
        await bot.send_message(callback_query.from_user.id,
                               "Трекинг установлен на маршрут Москва → Стамбул, цель $85.\nМы уведомим вас, когда цена достигнет цели.")
    else:
        await bot.answer_callback_query(callback_query.id)
        await bot.send_message(callback_query.from_user.id, "Эта функция пока в разработке.")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
