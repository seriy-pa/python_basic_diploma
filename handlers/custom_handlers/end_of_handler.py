from keyboards.reply.contact import menu_pusk, menu_start
from loader import bot
from telebot.types import Message


@bot.message_handler(text=["Да"])
def movie_search_yes(message: Message):
    bot.send_message(message.from_user.id,
                     f"Выберите метод поиск фильма",
                     reply_markup=menu_pusk())


@bot.message_handler(text=["Нет"])
def movie_search_yes(message: Message):
    bot.send_message(message.from_user.id,
                     f"Всего доброго!\nБуду ждать новой встречи.",
                     reply_markup=menu_start())