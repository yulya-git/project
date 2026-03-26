from database.models import async_session, Text, Time, Chats
from sqlalchemy import select, or_, and_, delete, func, case, cast, Integer, String
import logging


async def get_text_and_time() -> dict:
    """Получение текущих текста и секунд"""
    logging.info('get_text_and_time')
    async with async_session() as session:
        text = await session.scalar(select(Text.text).where(Text.id == 1))
        seconds = await session.scalar(select(Time.seconds).where(Time.id == 1))

        data = {
            'text': text,
            'seconds': seconds
        }
        return data


async def edit_text(new_text: str) -> None:
    """Обновление текста"""
    logging.info('edit_text')
    async with async_session() as session:
        old_text = await session.scalar(select(Text).where(Text.id == 1))
        old_text.text = new_text
        await session.commit()


async def edit_time(new_time: int) -> None:
    """Обновление времени"""
    logging.info('edit_time')
    async with async_session() as session:
        old_time = await session.scalar(select(Time).where(Time.id == 1))
        old_time.seconds = new_time
        await session.commit()


async def get_all_chats() -> list:
    """Получение списка всех чатов"""
    logging.info('get_all_chats')
    async with async_session() as session:
        chats = await session.scalars(select(Chats.chat_id))
        if chats:
            return chats.all()
        else:
            return []


async def add_new_chat(title: str, chat_id: int) -> None:
    """Добавление нового чата"""
    logging.info('add_new_chat')
    async with async_session() as session:
        chat = await session.scalar(select(Chats).where(Chats.chat_id == chat_id))
        if not chat:
            new_chat = Chats(
                title=title,
                chat_id=chat_id
            )
            session.add(new_chat)
            await session.commit()


async def remove_chat(chat_id: int) -> None:
    """Удаление чата"""
    logging.info('remove_chat')
    async with async_session() as session:
        chat = await session.scalar(select(Chats).where(Chats.chat_id == chat_id))
        if chat:
            await session.delete(chat)
            await session.commit()























