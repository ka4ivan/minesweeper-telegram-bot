from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

from bot.db import AsyncSessionLocal
from bot.keyboards.start_keyboard import start_keyboard
from bot.repositories.user_repository import UserRepository
from bot.services.user_service import UserService
from bot.utils.i18n import _

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await send_start(message)

@router.callback_query(F.data == "start")
async def start_callback_handler(query: CallbackQuery):
    await send_start(query)

async def send_start(obj: Message | CallbackQuery):
    async with AsyncSessionLocal() as session:
        user_service = UserService(UserRepository(session))
        await user_service.get_or_create(obj.from_user)

    text = _("👋 Welcome!\n\nPress the button to start the game.")
    markup = start_keyboard()

    if isinstance(obj, CallbackQuery):
        await obj.message.edit_text(text=text, reply_markup=markup)
        await obj.answer()
    else:
        await obj.answer(text=text, reply_markup=markup)
