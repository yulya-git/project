import logging
from maxapi import Router
from maxapi.types import MessageCreated, BotStarted
from maxapi.filters.command import Command

from config_data.config_data import Config, load_config
from database.requests import admin_requests
from keyboard import admin_keyboard

config: Config = load_config()
router = Router()
admin_ids = str(config.tg_bot.admin_ids).split(',')

@router.bot_started()
async def start(message: BotStarted):
    """Старт"""
    logging.info('start')
    user_id = str(message.from_user.user_id)
    logging.info(f'Пользователь {user_id} запустил бота')
    if user_id in admin_ids:
        await message.bot.send_message(
            chat_id=message.chat_id,
            text='Чтобы внести изменения в функционал бота введите команду /set_data 👇 '
        )
    else:
        await message.bot.send_message(
            chat_id=message.chat_id,
            text='Данный бот доступен только администраторам ❌ '
        )


@router.message_created(Command('set_data'))
async def set_data(message: MessageCreated):
    """Вывод кнопок для выбора вырианта"""
    logging.info('set_data')
    user_id = str(message.from_user.user_id)
    logging.info(f'Пользователь {user_id} запустил бота')
    if user_id in admin_ids:
        markup = await admin_keyboard.main_admin_buttons()
        current_data = await admin_requests.get_text_and_time()
        text = (f'Текущие параметры:\n'
                f'📄 Текст: {current_data["text"]}\n\n'
                f'🕘 Секунды: {current_data["seconds"]}\n\n'
                f'Выберите что вы хотите изменить 👇 ')
        await message.message.answer(text, attachments=[markup])

    else:
        await message.bot.send_message(
            chat_id=message.chat.chat_id,
            text='Данный бот доступен только администраторам ❌ '
        )


























