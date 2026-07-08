import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.redis import RedisStorage

from config import cfg
import db
from middlewares import SubCheck, UsernameCheck
from handlers.start import router as start_router
from handlers.sdatchik import router as sdatchik_router
from handlers.operator import router as operator_router
from handlers.admin import router as admin_router


async def main():
    await db.init_db()

    storage = RedisStorage.from_url(cfg.redis_url)
    bot = Bot(
        token=cfg.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher(storage=storage)

    dp.message.middleware(UsernameCheck())
    dp.callback_query.middleware(UsernameCheck())
    dp.message.middleware(SubCheck())
    dp.callback_query.middleware(SubCheck())


    dp.include_router(start_router)
    dp.include_router(admin_router)
    dp.include_router(operator_router)
    dp.include_router(sdatchik_router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
