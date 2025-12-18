from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

check_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Obuna Bo'lish", url="https://t.me/your_daates"),
        ],
        [
            InlineKeyboardButton(text="✅ Obunani Tekshirish", callback_data="check_button"),
        ]
    ]
)

