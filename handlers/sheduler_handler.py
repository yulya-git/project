import logging
from maxapi import Router,Bot


from config_data.config_data import Config, load_config
from database.requests import admin_requests
from keyboard import admin_keyboard

config: Config = load_config()
router = Router()
admin_ids = str(config.tg_bot.admin_ids).split(',')


async def sheduler_func(bot: Bot):
    """Функция проверки сообщений"""
    logging.info('sheduler_func')