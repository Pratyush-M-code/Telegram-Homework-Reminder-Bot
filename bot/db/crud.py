# Basically fuctions for handelers, but it's in this file because I want to keep all db files together to debug easily!

from datetime import datetime

from sqlalchemy import select

from bot.db.engine import async_session
from bot.db.models import HomeworkItem

async def add_homework(subject:str, task:str, specific:str, due_date:datetime,added_by:int) -> HomeworkItem:
    async with async_session() as session:
        item = HomeworkItem(
            subject=subject,
            task=task,
            specific=specific,
            due_date=due_date,
            added_by=added_by,
        )
        session.add(item)
        await session.commit()
        await session.refresh(item)
        return item

async def get_pending_homework() -> list[HomeworkItem]:
    async with async_session() as session:
        result = await session.execute( select( HomeworkItem ).where( HomeworkItem.done.is_(False)))
        return list(result.scalars().all())


async def mark_done(item_id: int) -> bool:
    async with async_session() as session:
        item = await session.get(HomeworkItem, item_id)
        if item is None:
            return False
        item.done = True
        await session.commit()
        return True