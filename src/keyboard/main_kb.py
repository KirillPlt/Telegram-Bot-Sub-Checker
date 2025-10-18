from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton

from src.config import LINKS


def create_btn(count: int):
    builder = InlineKeyboardBuilder()

    _count: int = 1
    while _count <= count:
        builder.button(
            text=f"Подписаться №{_count}", url=f"{LINKS[_count-1][0]}"
        )
        _count += 1

    builder.adjust(2)
    builder.row(
        InlineKeyboardButton(
            text="✅ Я подписался",
            callback_data="try"
        )
    )
    return builder.as_markup()
