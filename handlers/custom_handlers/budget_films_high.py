import json

from database.models import description_movie, init_db, add_all_query, request_preparation
from keyboards.reply.contact import menu_quantity, menu_genre, menu_yes_no
from loader import bot
from telebot.types import Message
from states.contact_information import UserInfoState


@bot.message_handler(text=["С высоким бюджетом"])
@bot.message_handler(commands=["high_budget_movie"])
def bot_budget_film_high(message: Message):
    bot.reply_to(message, f"Итак,\nищем фильм с высоким бюджетом!")
    bot.set_state(
        message.from_user.id, UserInfoState.budget_high_quantity, message.chat.id
    )

    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data["sear_att_hig"] = "atr_high_budget"

    bot.send_message(
        message.from_user.id,
        f"Выберите количество фильмов для вывода на экран.",
        reply_markup=menu_quantity(),
    )


@bot.message_handler(state=UserInfoState.budget_high_quantity)
def budget_high_quantity(message: Message):
    if message.text.isdigit():
        bot.set_state(
            message.from_user.id, UserInfoState.budget_high_genre, message.chat.id
        )
        bot.send_message(
            message.from_user.id,
            f"Спасибо записал. Теперь выберите жанр.",
            reply_markup=menu_genre(),
        )

        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data["high_budget_quantity"] = message.text

    else:
        bot.send_message(
            message.from_user.id, "Количество фильмов может содержать только цифры."
        )
        bot.send_message(message.from_user.id, "Введите количество фильмов заново.")


@bot.message_handler(state=UserInfoState.budget_high_genre)
def budget_high_genre(message: Message):
    if message.text.isalpha():

        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data["high_budget_genre"] = message.text

        response = request_preparation(data["sear_att_hig"], data["high_budget_quantity"],
                                       genre_films=data["high_budget_genre"])

        print(response)

        if response.status_code != 200:
            bot.send_message(message.from_user.id, "Не удалось выполнить поиск")

        elif not json.loads(response.text)["docs"]:
            bot.send_message(message.from_user.id, "Не удалось найти фильм по указанным параметрам")

        else:
            text_telebot, text_basedat = description_movie(response)
            add_all_query(text_basedat)
            for text_2 in text_telebot:
                bot.send_message(message.from_user.id, text_2)

        bot.delete_state(message.from_user.id, message.chat.id)
        bot.send_message(
            message.from_user.id,
            f"Продолжим поиск фильмов ?",
            reply_markup=menu_yes_no(),
        )

    else:
        bot.send_message(message.from_user.id, "Жанр может содержать только буквы.")
        bot.send_message(message.from_user.id, "Введите Жанр фильма заново.")
