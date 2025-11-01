from telebot.types import Message
from keyboards.reply.contact import menu_history

from loader import bot


@bot.message_handler(text=["История"])
@bot.message_handler(commands=["history"])
def bot_history(message: Message):
    bot.send_message(message.from_user.id,
                     f"Показать историю запросов",
                     reply_markup=menu_history())