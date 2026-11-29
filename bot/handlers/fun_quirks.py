import re
from aiogram import F,Router
from aiogram.types import Message
from aiogram.types import LinkPreviewOptions

router = Router(name="fun_quirks")

@router.message(F.text.regexp(re.compile(r"\bdie\b", re.IGNORECASE), mode="search"))
async def suicide_help(message: Message,) -> None:
    links = ("https://telemanas.mohfw.gov.in/home")
    options = LinkPreviewOptions(is_disabled=True)
    await message.answer(
        f"Don't Die! M12 still needs you to finish his homework!!! \n {links}",
        link_preview_options = options
    )

@router.message(F.text.regexp(re.compile(r"\bgoodnight\b", re.IGNORECASE), mode="search"))
@router.message(F.text.regexp(re.compile(r"\bgn\b", re.IGNORECASE), mode="search"))
async def sleep(message: Message,) -> None:
    options = LinkPreviewOptions(is_disabled=True)
    await message.answer(
        "Sleep Tight! Hope you've finished your homework!"
    )
