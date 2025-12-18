from aiogram import  types

from data.config import CHANNELS
from keyboards.inline.subscription_inline import check_button
from loader import dp, bot


@dp.callback_query_handler(text="check_sub")
async def check_sub(query: types.CallbackQuery):
    user_id = query.from_user.id
    not_subscribed = []

    # Kanallarni tekshirish
    for channel in CHANNELS:
        try:
            member = await bot.get_chat_member(channel, user_id)
            if member.status in ["left", "kicked"]:
                not_subscribed.append(channel)
        except:
            not_subscribed.append(channel)

    if not_subscribed:
        text = "❗ Siz hali quyidagi kanallarga obuna bo‘lmagansiz:\n\n"
        for ch in not_subscribed:
            text += f"➡ {ch}\n"
        text += "\nObuna bo‘lgach 'Tekshirish' tugmasini bosing."

        await query.message.answer(text, reply_markup=check_button())
        await query.answer()
        return

    await query.message.answer("🎉 Tabriklayman! Siz botni ishlata olasiz!")
    await query.answer()
    await query.message.answer("✨ Bot menyusi:")

