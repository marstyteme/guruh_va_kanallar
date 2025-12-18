from aiogram import types


async def set_default_commands(dp):
    await dp.bot.set_my_commands(
        [
            types.BotCommand("start", "Botni ishga tushurish"),
            types.BotCommand("help", "Yordam Uchun"),
            types.BotCommand("/edit_photo", "Rasmni Tahrirlash"),
            types.BotCommand("/title_edit", "Sarlavhani Tahrirlash"),
        ]
    )
