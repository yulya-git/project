import logging
from maxapi import Router, F
from maxapi.types import MessageCreated, MessageCallback
from maxapi.context.state_machine import State, StatesGroup
from maxapi.context.context import MemoryContext


from config_data.config_data import Config, load_config
from database.requests import admin_requests
from keyboard import admin_keyboard

config: Config = load_config()
router = Router()
admin_ids = str(config.tg_bot.admin_ids).split(',')

class MaxFsm(StatesGroup):
    get_text = State()


@router.message_callback(F.callback.payload == 'edit-text')
async def edit_text(callback: MessageCallback, context: MemoryContext):
    """Изменение текста"""
    logging.info('edit_text')
    markup = await admin_keyboard.back_button('back-text')
    await context.set_state(MaxFsm.get_text)
    await callback.message.edit('Введите новый текст 👇', attachments=[markup])


@router.message_created(MaxFsm.get_text)
async def get_new_text(message: MessageCreated, context: MemoryContext):
    """Получение нового текста"""
    logging.info('get_new_text')
    new_text = str(message.message.body.text)
    await admin_requests.edit_text(new_text)
    await context.clear()

    current_data = await admin_requests.get_text_and_time()
    text = (f'Текущие параметры:\n'
            f'📄 Текст: {current_data["text"]}\n\n'
            f'🕘 Секунды: {current_data["seconds"]}\n\n'
            f'Новый текст успешно установлен ✅')

    await message.message.answer(text)


@router.message_callback(F.callback.payload == 'back-text')
async def back_to_main(callback: MessageCallback, context: MemoryContext):
    """Назад на главную"""
    logging.info('back_to_main')
    markup = await admin_keyboard.main_admin_buttons()
    current_data = await admin_requests.get_text_and_time()
    text = (f'Текущие параметры:\n'
            f'📄 Текст: {current_data["text"]}\n\n'
            f'🕘 Секунды: {current_data["seconds"]}\n\n'
            f'Выберите что вы хотите изменить 👇 ')
    await context.clear()
    await callback.message.edit(text, attachments=[markup])


















