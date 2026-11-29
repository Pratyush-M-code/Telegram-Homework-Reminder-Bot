from aiogram import Router

from . import (start,fun_quirks,)

def get_routers() -> list[Router]:
    return [fun_quirks.router,start.router]