from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandHelp
from filters.bot_filter import BotFilter
from loader import dp


@dp.message_handler(BotFilter(),CommandHelp())
async def bot_help(message: types.Message):
    text = ("Buyruqlar: ",
            "/start - Botni ishga tushirish",
            "/help - Yordam")
    
    await message.answer("\n".join(text))
