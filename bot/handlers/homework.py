# Proper handlers

from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command, CommandObject
from datetime import datetime

from bot.db.crud import get_pending_homework, add_homework, mark_done # The other fuctions!

router = Router(name="homework")

@router.message(Command("list"))
async def list_homework(message: Message,) -> None:
    items = await get_pending_homework()
    if not items:
        await message.answer("NO HOMEWORK! YAYAYA!")
        return
    text = "\n".join(
        f"[{i.id}] {i.subject} {i.task}: {i.specific} which is due {i.due_date:%d.%m}" for i in items
    )
    await message.answer(text)

@router.message(Command("add"))
async def add_homework_handler(message: Message, command: CommandObject) -> None:
    if (command.args is None):
        await message.answer("Use as: /add <subject> <task> <specifics...> <due date - dd.mm)")
        return

    parts = command.args.split()
    if (len(parts)<4):
        await message.answer("Use as: /add <subject> <task> <specifics...> <due date - dd.mm)")
        return

    subject, task, *specific_words, due_date_str = parts
    specific = " ".join(specific_words)

    try:
        due_date = datetime.strptime(due_date_str, "%d.%m").replace(year=datetime.now().year)
    except ValueError:
        await message.answer("Wrong format use dd.mm -> 05.12")
        return

    item = await add_homework (
        subject=subject,
        task=task,
        specific=specific,
        due_date=due_date,
        added_by=message.from_user.id,
    )
    await message.answer(f"Added: {item.subject} {item.task} - {item.specific} due on {due_date:%d.%m}")

@router.message(Command("done"))
async def done_handler(message: Message, command: CommandObject) -> None:
    if command.args is None or not command.args.strip().isdigit():
        await message.answer("Usage: /done <id> (id from the /list)")
        return

    item_id = int(command.args.strip())
    sucess = await mark_done(item_id)
    if sucess:
        await message.answer(f"Marked item {item_id} as done.")
    else:
        await message.answer(f"No item with id {item_id}.")