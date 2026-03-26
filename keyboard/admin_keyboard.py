from maxapi.types import CallbackButton
from maxapi.utils.inline_keyboard import InlineKeyboardBuilder


async def main_admin_buttons():
    markup = InlineKeyboardBuilder()
    btn_1 = CallbackButton(text='Текст сообщения 📄', payload='edit-text')
    btn_2 = CallbackButton(text='Изменить время 🕘', payload='edit-time')

    markup.add(btn_1)
    markup.add(btn_2)
    return markup.as_markup()


async def back_button(callback: str):
    markup = InlineKeyboardBuilder()
    btn_1 = CallbackButton(text='Назад ◀️', payload=callback)
    markup.add(btn_1)
    return markup.as_markup()