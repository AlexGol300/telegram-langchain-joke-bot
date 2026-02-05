import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env
load_dotenv()

# Токен Telegram-бота
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

# API-ключ OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


