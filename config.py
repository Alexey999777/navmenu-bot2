# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# Обязательные переменные
BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise RuntimeError("❌ BOT_TOKEN не задан в .env")

try:
    OWNER_ID = int(os.getenv("OWNER_ID"))
except (TypeError, ValueError):
    raise RuntimeError("❌ OWNER_ID должен быть целым числом и задан в .env")

MAX_CHANNELS = int(os.getenv("MAX_CHANNELS", "3"))

# === Автоматическое формирование DATABASE_URL для локального запуска ===
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    # Пытаемся собрать из локальных переменных
    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
    POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "")
    POSTGRES_DB = os.getenv("POSTGRES_DB", "navmenu_bot3")

    if not POSTGRES_DB:
        raise RuntimeError("❌ Не задано имя базы данных (POSTGRES_DB)")

    # Формируем URL в формате asyncpg
    if POSTGRES_PASSWORD:
        DATABASE_URL = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    else:
        DATABASE_URL = f"postgresql://{POSTGRES_USER}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"

# Теперь DATABASE_URL точно задан