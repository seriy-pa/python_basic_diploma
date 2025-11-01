import json

from database.models import description_movie, init_db, add_all_query, request_preparation
from keyboards.reply.contact import menu_quantity, menu_yes_no
from loader import bot
from telebot.types import Message, ReplyKeyboardRemove
from states.contact_information import UserInfoState
from config_data.config import RAPID_API_KEY


@bot.message_handler(text=["По названию"])
@bot.message_handler(commands=["movie_search"])
def bot_movie_search(message: Message):
    bot.reply_to(message, f"Итак,\nищем фильм по названию!")
    bot.set_state(
        message.from_user.id, UserInfoState.movie_search_quantity, message.chat.id
    )

    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data["sear_att_nam"] = "atr_name"

    bot.send_message(
        message.from_user.id,
        f"Выберите количество фильмов для вывода на экран",
        reply_markup=menu_quantity(),
    )


@bot.message_handler(state=UserInfoState.movie_search_quantity)
def movie_search_quantity(message: Message):
    if message.text.isdigit():
        bot.set_state(
            message.from_user.id, UserInfoState.movie_search_name, message.chat.id
        )
        bot.send_message(
            message.from_user.id,
            f"Спасибо записал. Теперь введите название фильма",
            reply_markup=ReplyKeyboardRemove(),
        )

        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data["name_quantity"] = message.text

    else:
        bot.send_message(
            message.from_user.id, "Количество фильмов может содержать только цифры"
        )
        bot.send_message(message.from_user.id, "Введите количество фильмов заново.")


@bot.message_handler(state=UserInfoState.movie_search_name)
def movie_search_name(message: Message):
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data["name_movie"] = message.text

    #print(data["sear_att_nam"], data["name_quantity"], data["name_movie"])
    #URL = f"https://api.kinopoisk.dev/v1.4/movie/search?page=1&limit={data["name_quantity"]}&query={data["name_movie"]}"
    #headers = {"accept": "application/json", "X-API-KEY": RAPID_API_KEY}
    #response = requests.get(URL, headers=headers)

    response = request_preparation(data["sear_att_nam"], data["name_quantity"], name_films=data["name_movie"])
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
        message.from_user.id, f"Продолжим поиск фильмов ?", reply_markup=menu_yes_no()
    )
