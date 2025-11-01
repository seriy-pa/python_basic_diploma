from telebot.types import Message
from keyboards.reply.contact import menu_pusk
from database.models import init_db

from loader import bot


@bot.message_handler(text=["ПУСК"])
@bot.message_handler(commands=["pusk"])
def bot_pusk(message: Message):
    init_db()
    bot.send_message(message.from_user.id,
                     f"Выберите метод поиск фильма",
                     reply_markup=menu_pusk())