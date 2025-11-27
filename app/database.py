from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

DB_HOST = "localhost"
DB_PORT = 5432
DB_USER = "postgres"
DB_PASS = "postgres"
DB_NAME = "postgres"

# Создаем URL
DATABASE_URL = f"postgresql+asyncpg://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# И даем понять Алхимии где находится база и как с ней контактировать. 
# Алхимия создает движок
engine = create_async_engine(DATABASE_URL)

# Этот движок затем испольщуется для создания сессий.
# Сессии - это транзакций в БД.
async_session_maker = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

# Используется для миграций. Мы будем все модели наследовать от этого класса.
class Base(DeclarativeBase):
    pass
