from aiogram import types
from loader import dp



@dp.message_handler(content_types=types.ContentTypes.NEW_CHAT_TITLE)
async def title(message: types.Message):
    await message.delete()
    await message.answer("Muvofaqiyatli O'zgartirildi")


@dp.message_handler(content_types=types.ContentTypes.NEW_CHAT_MEMBERS)
async def new_members(message: types.Message):
    await message.delete()
    await message.answer(f"Assalomu alaykum {message.from_user.full_name}")

@dp.message_handler(content_types=types.ContentTypes.LEFT_CHAT_MEMBER)
async def delete_left_members(message: types.Message):
    await message.delete()
    await message.answer(f"Guruhni Tark Etdi {message.from_user.full_name}")


@dp.message_handler(content_types=types.ContentTypes.NEW_CHAT_PHOTO)
async def new_chat_photo(message: types.Message):
    await message.delete()
    await message.answer(f"Guruh Rasmi Muvofaqiyatli O'zgardi {message.from_user.full_name} Tomonidan ")



@dp.message_handler(content_types=types.ContentTypes.PINNED_MESSAGE)
async def pinned(message: types.Message):
    await message.delete()



@dp.message_handler(content_types=types.ContentTypes.MIGRATE_FROM_CHAT_ID)
async def migrate_from(message: types.Message):
    await message.delete()


@dp.message_handler(content_types=types.ContentTypes.MIGRATE_TO_CHAT_ID)
async def migrate_to(message: types.Message):
    await message.delete()
