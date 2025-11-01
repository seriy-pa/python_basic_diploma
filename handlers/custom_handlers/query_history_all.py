from database.models import preparation_all_requests, init_db
from keyboards.reply.contact import menu_yes_no, menu_pusk, menu_start
from loader import bot
from telebot.types import Message




@bot.message_handler(text=["Всю историю"])
#@bot.message_handler(commands=["movie_by_rating"])
def bot_all_query_history(message: Message):
    all_query_history = preparation_all_requests()
    for a_q_h in all_query_history:
        bot.send_message(message.from_user.id, a_q_h)
    bot.delete_state(message.from_user.id, message.chat.id)
    bot.send_message(message.from_user.id,
                     f"Продолжим поиск фильмов ?",
                     reply_markup=menu_yes_no())




