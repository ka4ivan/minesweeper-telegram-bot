from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from bot.models.game_mode import GameMode
from bot.utils.i18n import _

def statistics_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=_("🎮 5x5"),
                    callback_data="statistics:" + GameMode.BEGINNER,
                ),
                InlineKeyboardButton(
                    text=_("🎮 7x7"),
                    callback_data="statistics:" + GameMode.INTERMEDIATE,
                ),
                InlineKeyboardButton(
                    text=_("🎮 8x12"),
                    callback_data="statistics:" + GameMode.EXPERT,
                )
            ],
            [
                InlineKeyboardButton(
                    text=_("⚙️ Custom"),
                    callback_data="statistics:" + GameMode.CUSTOM,
                ),
                InlineKeyboardButton(
                    text=_("🎮 Overall"),
                    callback_data="statistics:overall",
                ),
            ],
            [
                InlineKeyboardButton(
                    text=_("⬅️ Back"),
                    callback_data="start",
                ),
            ]
        ]
    )