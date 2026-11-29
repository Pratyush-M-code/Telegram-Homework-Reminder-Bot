# Proper handlers

from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from bot.db.crud import get_pending_homework # The other fuctions!

router = Router(name="homework")

@router.message(Command("list"))
async def list_homework(message: Message,) -> None:
    items = await get_pending_homework()
    if not items:
        await message.answer("NO HOMEWORK! YAYAYA!")
        return
    text = "\n".join(
        f"{i.subject} {i.task}: {i.specific} which is due {i.due_date:%d.%m}" for i in items
    )
    await message.answer(text)