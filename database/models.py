import logging

from sqlalchemy import String, Integer, Boolean, BigInteger, MetaData, Table, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine, AsyncSession


engine = create_async_engine("sqlite+aiosqlite:///database/database.sql")

async_session = async_sessionmaker(engine)


class Base(AsyncAttrs, DeclarativeBase):
    pass


class Text(Base):
    __tablename__ = 'Text'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    text: Mapped[str] = mapped_column(String, default='Не установлен')


class Time(Base):
    __tablename__ = 'Time'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    seconds: Mapped[int] = mapped_column(BigInteger, default=1200)


class Chats(Base):
    __tablename__ = 'Chats'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, default='---')
    chat_id: Mapped[int] = mapped_column(BigInteger, default=0)




async def insert_first_data() -> None:
    """Постановка изначальных значений"""
    logging.info('insert_first_data')
    async with async_session() as session:
        old_text = await session.scalar(select(Text.text).where(Text.id == 1))
        if not old_text:
            new_text = Text()
            new_time = Time()
            session.add(new_text)
            session.add(new_time)
            await session.commit()


async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)