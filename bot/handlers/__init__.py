from aiogram import Router

from . import (start,fun_quirks,homework,)

def get_routers() -> list[Router]:
    return [homework.router,fun_quirks.router,start.router]