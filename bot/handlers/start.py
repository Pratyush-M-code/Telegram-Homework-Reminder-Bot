from aiogram import Router
from aiogram.types import Message

router = Router(name = "start")

@router.message()
async def any_message(message: Message) -> None:
    await message.answer("Message Not understood")