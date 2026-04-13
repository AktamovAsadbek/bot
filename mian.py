import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart,Command
from aiogram.types import Message
from btns import menu_btn,helpbtn

TOKEN = ("8642926280:AAGFG-JsfaL_h5cr-jO-Bd7dCnRU-CcHox8")
dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!",reply_markup=menu_btn)

@dp.message(Command("help"))
async def CommandStart(message:Message):
    await message.answer("Sizga qanday yordam beraolman")



@dp.message(Command("contackt"))
async def command_start_handle(message:Message):
    await message.answer("""Telefon raqamingiz  
lokatsiani ham kiriting:""",reply_markup=helpbtn)


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())