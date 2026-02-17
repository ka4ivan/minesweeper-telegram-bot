from aiogram import Router, F
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery

from bot.dependencies import game_service
from bot.keyboards.statisitcs_keyboard import statistics_keyboard
from bot.utils.i18n import _

router = Router()


@router.callback_query(F.data.startswith("statistics:"))
async def statistics_handler(query: CallbackQuery):
    user_id = query.from_user.id
    mode = query.data.split(":")[1]

    stats = await game_service.get_statistics(user_id, mode)

    if mode != "overall":
        text = _("📊 <b>Statistics — {mode}</b>\n\n").format(mode=mode)
    else:
        text = _("📊 <b>Your Overall Statistics</b>\n\n")

    text += _("🎮 Games played: <b>{total}</b>\n").format(total=stats["total"])
    text += _("🏆 Wins: <b>{wins}</b>\n").format(wins=stats["wins"])
    text += _("💥 Losses: <b>{loses}</b>\n").format(loses=stats["loses"])
    text += _("📈 Win rate: <b>{rate}%</b>\n").format(rate=stats["win_rate"])

    if stats["best_time"]:
        text += _("\n⚡ Best time: <b>{time}s</b>").format(time=stats["best_time"])
    else:
        text += _("\n⚡ Best time: —")

    try:
        await query.message.edit_text(
            text,
            reply_markup=statistics_keyboard()
        )
    except TelegramBadRequest as e:
        if "message is not modified" not in str(e):
            raise\

    await query.answer()
