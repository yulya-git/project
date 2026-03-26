import logging
import time
import asyncio
from maxapi import Router, Bot
from maxapi.types import MessageCreated, BotAdded, BotRemoved

from config_data.config_data import Config, load_config
from database.requests import admin_requests
from keyboard import admin_keyboard


config: Config = load_config()
router = Router()
admin_ids = str(config.tg_bot.admin_ids).split(',')

active_timers = {}
last_message_ids = {}


async def start_timer(chat_id, seconds, bot: Bot, message: MessageCreated):
    """Запуск таймера"""
    try:
        start_time = asyncio.get_event_loop().time()

        while (asyncio.get_event_loop().time() - start_time) < seconds:
            await asyncio.sleep(1)
            print(f'Чат {chat_id}: {asyncio.get_event_loop().time() - start_time:.0f} сек')

        data = await admin_requests.get_text_and_time()
        text = data['text']

        if message.message.body.text == text:
            await message.message.delete()
            send_message = await bot.send_message(chat_id=chat_id, text=text)
        else:
            send_message = await bot.send_message(chat_id=chat_id, text=text)

        await asyncio.sleep(1)

        active_timers[chat_id] = asyncio.create_task(start_timer(chat_id, seconds, bot, send_message))


    except asyncio.CancelledError:
        print(f'Таймер для чата {chat_id} сброшен')
        raise

@router.message_created()
async def get_message_in_chat(message: MessageCreated):
    """Получение сообщений из группы"""
    logging.info('get_message_in_chat')
    user_id = str(message.from_user.user_id)
    chat_id = int(message.chat.chat_id)
    logging.info(f'Пользователь {user_id} запустил бота')

    chats_ids_admin = await admin_requests.get_all_chats()
    if chat_id in chats_ids_admin:
        data = await admin_requests.get_text_and_time()
        seconds = data['seconds']

        if chat_id in active_timers:
            active_timers[chat_id].cancel()

        # Запускаем новый таймер
        active_timers[chat_id] = asyncio.create_task(start_timer(chat_id, seconds, message.bot, message))

    else:
        if user_id in admin_ids:
            await message.bot.send_message(
                chat_id=message.chat.chat_id,
                text='Чтобы внести изменения в функционал бота введите команду /set_data 👇 '
            )
        else:
            await message.bot.send_message(
                chat_id=message.chat.chat_id,
                text='Данный бот доступен только администраторам ❌ '
            )


@router.bot_added()
async def bot_added(event: BotAdded):
    """Добавление бота в группу"""
    logging.info('bot_added')
    user_id = str(event.from_user.user_id)
    chat_id = int(event.chat.chat_id)
    title = str(event.chat.title)
    bot_data = await event.bot.get_me()

    if user_id in admin_ids:
        await admin_requests.add_new_chat(title, chat_id)
        await event.bot.send_message(chat_id=chat_id, text=f'Бот успешно добавлен в группу: {title} ✅')

    else:
        await event.bot.send_message(chat_id, text='Добавлять нашего бота в другие ресурсы запрещено ❌')
        await event.bot.kick_chat_member(chat_id, bot_data.user_id)


@router.bot_removed()
async def bot_deleted(event: BotRemoved):
    """Удаление бота из группы"""
    logging.info('bot_deleted')
    chat_id = int(event.chat.chat_id)
    await admin_requests.remove_chat(chat_id)















