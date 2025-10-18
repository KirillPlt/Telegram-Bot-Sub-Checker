import logging
import asyncio

from aiogram import Dispatcher, types, Bot
from aiogram.filters.command import Command

from src.utils import answ
from src.keyboard.main_kb import create_btn
from src.config import bot, LINKS, CHANNEL
from src.callback import check_sub


logging.basicConfig(level=logging.DEBUG)

dp = Dispatcher()


@dp.chat_join_request()
async def join_user(message: types.Message, bot: Bot):
    if message.chat.id == CHANNEL[1]:
        await bot.send_message(
            chat_id=message.from_user.id,
            text=answ.START_MSG,
            reply_markup=create_btn(len(LINKS))
        )


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        text=answ.START_MSG,
        reply_markup=create_btn(len(LINKS))
    )


async def main() -> None:
    dp.include_router(check_sub.rt)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
