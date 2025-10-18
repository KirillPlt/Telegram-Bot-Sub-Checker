from aiogram import types, Router, F

from src.config import bot, LINKS, CHANNEL
from src.utils import answ

rt = Router()


@rt.callback_query(F.data == "try")
async def check_sub_callback(c: types.CallbackQuery):
    await c.answer()

    count: int = 0
    while count+1 <= len(LINKS):
        chat = await bot.get_chat(LINKS[count][1])
        print(chat.id)
        member = await bot.get_chat_member(
            chat_id=chat.id,
            user_id=c.from_user.id
        )
        if member.status not in ["administrator", "member", "creator"]:
            await c.message.answer(
                text=answ.USER_NOT_SUB
            )
            return
        count += 1
    await bot.approve_chat_join_request(
        chat_id=CHANNEL[1],
        user_id=c.from_user.id,
    )

    await c.message.delete()
    await c.message.answer(
        text=answ.USER_SUB
    )
