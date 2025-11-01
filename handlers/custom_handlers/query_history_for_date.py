from database.models import (
    date_verification,
    preparation_all_requests_for_date,
    init_db,
)
from keyboards.reply.contact import menu_yes_no, menu_pusk, menu_start, new_date
from loader import bot
from telebot.types import Message, ReplyKeyboardRemove
from states.contact_information import UserInfoState
from datetime import datetime


@bot.message_handler(text=["За дату", "Повторно ввести дату"])
@bot.message_handler(commands=["movie_by_rating"])
def bot_query_for_date(message: Message):
    bot.reply_to(message, f"Для просмотра истории необходимо указать дату!")
    bot.set_state(
        message.from_user.id, UserInfoState.query_history_day, message.chat.id
    )
    bot.send_message(
        message.from_user.id, f"Введите день.", reply_markup=ReplyKeyboardRemove()
    )


@bot.message_handler(state=UserInfoState.query_history_day)
def query_for_date_day(message: Message):
    # print(len(message.text))
    if message.text.isdigit() and (int(message.text) > 0) and (int(message.text) < 32):
        bot.set_state(
            message.from_user.id, UserInfoState.query_history_month, message.chat.id
        )
        bot.send_message(
            message.from_user.id, f"Спасибо записал.\nТеперь введите месяц."
        )

        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            if len(message.text) < 2:
                data["history_day"] = f"0{message.text}"
            else:
                data["history_day"] = message.text

    else:
        bot.send_message(
            message.from_user.id,
            "День месяца может состоять только из цифр от 1 до 31.",
        )
        bot.send_message(message.from_user.id, "Введите день заново.")


@bot.message_handler(state=UserInfoState.query_history_month)
def query_for_date_month(message: Message):
    # print(message.text)
    if message.text.isdigit() and (int(message.text) > 0) and (int(message.text) < 13):
        bot.set_state(
            message.from_user.id, UserInfoState.query_history_year, message.chat.id
        )
        bot.send_message(
            message.from_user.id,
            f"Спасибо записал.\nТеперь введите год.\nКак пример - 2025.",
        )

        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            if len(message.text) < 2:
                data["history_month"] = f"0{message.text}"
            else:
                data["history_month"] = message.text

    else:
        bot.send_message(
            message.from_user.id, "Месяц может состоять только из цифр от 1 до 12."
        )
        bot.send_message(message.from_user.id, "Введите месяц заново.")


@bot.message_handler(state=UserInfoState.query_history_year)
def query_for_date_year(message: Message):
    # print(message.text)
    if (
        message.text.isdigit()
        and (int(message.text) <= int(datetime.now().strftime("%Y")))
        and (len(message.text) == 4)
    ):
        bot.send_message(message.from_user.id, f"Спасибо записал.")

        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data["history_year"] = message.text

        search_date = (
            f"{data["history_day"]}/{data["history_month"]}/{data["history_year"]}"
        )
        verification_result = date_verification(search_date)

        if verification_result == True:
            ##################################################
            query_history_for_date = preparation_all_requests_for_date(search_date)
            for g_h_d in query_history_for_date:
                bot.send_message(message.from_user.id, g_h_d)

            # bot.send_message(message.from_user.id, search_date)
            bot.delete_state(message.from_user.id, message.chat.id)
            bot.send_message(
                message.from_user.id,
                f"Продолжим поиск фильмов",
                reply_markup=menu_yes_no(),
            )

        elif verification_result == False:
            bot.send_message(message.from_user.id, "Ошибка в дате поиска.")
            bot.send_message(
                message.from_user.id,
                f"Для повторного поиска\nвведите дату заново.",
                reply_markup=new_date(),
            )

    else:
        bot.send_message(
            message.from_user.id,
            f"Год должен состоять из 4 цифр и не больше {datetime.now().strftime('%Y')}.",
        )
        bot.send_message(message.from_user.id, "Введите год заново.")
