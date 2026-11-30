import asyncio

import structlog
from structlog.typing import FilteringBoundLogger

from aiogram import Bot, Dispatcher
from bot.config import Settings
from bot.handlers import get_routers
from bot.logging_config import get_structlog_config

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from bot.db.engine import init_db
from bot.db.crud import get_pending_homework

logger: FilteringBoundLogger = structlog.get_logger()

async def post_reminder(bot: Bot, channel_id: int)-> None:
    items = await get_pending_homework()
    if not items:
        return
    text = "HOMEWORK HAS ARRIVED!!! \n" + "\n".join(
        f"{i.subject} {i.task} : {i.specific} due {i.due_date:%d.%m}" for i in items
    )
    await bot.send_message(channel_id,text)

async def main() -> None:
    settings = Settings()
    structlog.configure(**get_structlog_config(settings.logs))

    bot = Bot(token = settings.bot.token.get_secret_value(),)

    await init_db()

    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        post_reminder,
        trigger="cron",
        hour=16,
        minute=0,
        args=[bot, settings.bot.public_channel_id],
    )
    scheduler.start()
    
    dp = Dispatcher()
    dp.include_routers(*get_routers())

    await logger.ainfo("Started Logging")
    try:
        await dp.start_polling(bot)
    finally:
        await logger.ainfo("Bot stopped")

asyncio.run(main())