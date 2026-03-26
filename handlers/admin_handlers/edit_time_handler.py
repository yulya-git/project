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

class MaxFsmTime(StatesGroup):
    get_time = State()


@router.message_callback(F.callback.payload == 'edit-time')
async def edit_text(callback: MessageCallback, context: MemoryContext):
    """Изменение текста"""
    logging.info('edit_text')
    markup = await admin_keyboard.back_button('back-text')
    await context.set_state(MaxFsmTime.get_time)
    await callback.message.edit('Введите новое кол-во секунд, после которых бот отправляет сообщение 👇', attachments=[markup])


@router.message_created(MaxFsmTime.get_time)
async def get_new_text(message: MessageCreated, context: MemoryContext):
    """Получение нового текста"""
    logging.info('get_new_text')
    try:
        new_time = int(message.message.body.text)
        await admin_requests.edit_time(new_time)
        await context.clear()

        current_data = await admin_requests.get_text_and_time()
        text = (f'Текущие параметры:\n'
                f'📄 Текст: {current_data["text"]}\n\n'
                f'🕘 Секунды: {current_data["seconds"]}\n\n'
                f'Новый текст успешно установлен ✅')

        await message.message.answer(text)
    except:
        await message.message.answer('Введено некорректное число, попробуйте еще раз❌')
