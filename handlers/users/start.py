from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from filters.bot_filter import BotFilter
from loader import dp


@dp.message_handler(BotFilter(),CommandStart())
async def bot_start(message: types.Message):
    await message.answer(f"Salom,siz botdasiz  {message.from_user.full_name}!")
