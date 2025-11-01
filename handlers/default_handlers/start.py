from telebot.types import Message
from keyboards.reply.contact import menu_start

from loader import bot


@bot.message_handler(commands=["start"])
def bot_start(message: Message):
    bot.reply_to(message, f"Добрый день, {message.from_user.full_name}!")
    bot.send_message(message.from_user.id,
                     f"Для вывода всех команд нажмите \nкнопку ХЕЛП.\n"
                     f"Для запуска бота нажмите \nкнопку ПУСК",
                     reply_markup=menu_start())
