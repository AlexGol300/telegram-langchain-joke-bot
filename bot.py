# bot.py

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv
from chains import generate_joke

# Загружаем .env
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

# Логирование
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Состояние выбранной цепочки
user_chain = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Приветствие и выбор ассистента"""
    keyboard = [
        [InlineKeyboardButton("CoT", callback_data="CoT")],
        [InlineKeyboardButton("Verification", callback_data="Verification")],
        [InlineKeyboardButton("Knowledge", callback_data="Knowledge")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Привет! Выбери тип ассистента:",
        reply_markup=reply_markup
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка нажатий кнопок выбора ассистента"""
    query = update.callback_query
    await query.answer()
    user_chain[query.from_user.id] = query.data
    await query.edit_message_text(text=f"Выбран ассистент: {query.data}\nТеперь напиши текст для шутки.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка сообщений и генерация шутки"""
    user_id = update.message.from_user.id
    user_text = update.message.text
    chain_type = user_chain.get(user_id, "CoT")  # по умолчанию CoT
    try:
        joke = generate_joke(user_text, chain_type)
        await update.message.reply_text(joke)
    except Exception as e:
        logger.error(f"Ошибка при генерации шутки: {e}")
        await update.message.reply_text(f"Произошла ошибка: {e}")

def main():
    """Запуск бота"""
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()


