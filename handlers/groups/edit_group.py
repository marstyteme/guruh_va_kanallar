import io

from aiogram.types import Message, InputFile

from filters import IsGroup
from loader import dp, bot

@dp.message_handler(IsGroup(),commands="title_edit")
async def edit(message: Message):
    source_messages = message.reply_to_message
    title = source_messages.text
    # 2-Usul
    await bot.set_chat_title(message.chat.id,title=title)


@dp.message_handler(IsGroup(),commands="edit_photo")
async def edit_photo(message: Message):
    source_messages = message.reply_to_message
    photo = source_messages.photo[-1]
    photo = await photo.download(destination=io.BytesIO())
    input_file = InputFile(photo)
    await message.chat.set_photo(photo=input_file)

