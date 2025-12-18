from aiogram import types
from filters.bot_filter import BotFilter

from loader import dp


# Echo bot
@dp.message_handler(BotFilter(),state=None)
async def bot_echo(message: types.Message):
    await message.answer(message.text)
