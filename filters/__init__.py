from aiogram import Dispatcher
from aiogram.dispatcher.filters.filters import NotFilter

from loader import dp
# from .is_admin import AdminFilter
from .bot_filter import BotFilter
from .group_filter import IsGroup

if __name__ == "filters":
    #dp.filters_factory.bind(is_admin)
    dp.filters_factory.bind(BotFilter)
    dp.filters_factory.bind(IsGroup)
    # pass
