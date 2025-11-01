from keyboards.reply.contact import menu_budget
from loader import bot
from telebot.types import Message


@bot.message_handler(text=["По бюджету"])
@bot.message_handler(commands=["budget_movie"])
def bot_movie_search(message: Message):
    bot.reply_to(message, f"Итак,\nищем фильм по бюджету!")
    bot.send_message(message.from_user.id,
                     f"Выберите параметры поиска фильма.",
                     reply_markup=menu_budget())