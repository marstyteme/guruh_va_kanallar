from aiogram.types import Message
from loader import dp
from filters.group_filter import  IsGroup


@dp.message_handler(IsGroup(),commands="start")
async def start(message: Message):
    await message.answer(f"Salom, siz guruhdasiz {message.from_user.first_name}!")


@dp.message_handler(IsGroup(),commands="help")
async def help(message: Message):
    await message.answer(f"Yordam kerak bo'lsa Adminga murojaat qiling {message.from_user.first_name}!")