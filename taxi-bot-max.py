import asyncio
import logging

from maxapi import Bot, Dispatcher
from maxapi.context.context import MemoryContext
from apscheduler.schedulers.asyncio import AsyncIOScheduler


from handlers import start_handler, group_handler, sheduler_handler
from handlers.admin_handlers import edit_text_handler, edit_time_handler
from handlers.sheduler_handler import sheduler_func

from database.models import async_main, insert_first_data
from config_data.config_data import Config, load_config

# Инициализируем logger
logger = logging.getLogger(__name__)

# Функция конфигурирования и запуска бота
async def main():
    # Конфигурируем логирование
    logging.basicConfig(
        level=logging.INFO,

        # filename="py_log.log",
        # filemode='w',
        format='%(filename)s:%(lineno)d #%(levelname)-8s '
               '[%(asctime)s] - %(name)s - %(message)s')

    # Выводим в консоль информацию о начале запуска бота
    logger.info('Starting bot')

    # Загружаем конфиг в переменную config
    config: Config = load_config()

    # Инициализируем бот и диспетчер

    bot = Bot(token=config.tg_bot.token)
    dp = Dispatcher(storage=MemoryContext)

    sheduler = AsyncIOScheduler(timezone='Europe/Moscow')
    # sheduler.add_job(sheduler_func, 'cron', second='*', args=(bot,))
    sheduler.start()

    #Регистрация роутеров
    dp.include_routers(group_handler.router)
    dp.include_routers(edit_time_handler.router)
    dp.include_routers(edit_text_handler.router)
    dp.include_routers(start_handler.router)
    dp.include_routers(sheduler_handler.router)


    await async_main()
    await insert_first_data()
    await dp.start_polling(bot, skip_updates=True)

if __name__ == '__main__':
    asyncio.run(main())