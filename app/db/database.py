import os
from typing import AsyncGenerator

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

load_dotenv()

DATABASE_URL: str | None = os.getenv("DATABASE_URL")

engine = create_async_engine(
    DATABASE_URL,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession,
)


class Base(DeclarativeBase):
    """
    Базовый класс для всех моделей SQLAlchemy.

    Используется для автоматического определения метаданных ORM.
    """

    pass


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Асинхронный генератор сессии базы данных.

    Используется в FastAPI для внедрения зависимостей,
    обеспечивает корректное открытие и закрытие сессии.

    Yields:
        AsyncSession: сессия для работы с базой данных.
    """
    async with AsyncSessionLocal() as session:
        yield session


async def init_models() -> None:
    """
    Инициализация моделей в базе данных.

    Создает все таблицы, описанные в ORM-моделях,
    при необходимости можно раскомментировать удаление таблиц.

    Не принимает параметров и не возвращает результата.
    """
    async with engine.begin() as conn:

        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
