# from keyboards.reply.contact import request_contact
# from loader import bot
# from states.contact_information import UserInfoState
# from telebot.types import Message
#
#
# @bot.message_handler(commands=["survey"])
# def start_survey(message: Message) -> None:
#     bot.set_state(message.from_user.id, UserInfoState.name, message.chat.id)
#     bot.send_message(message.from_user.id, "Привет, {message.from_user} введи свое имя")
#
#
# @bot.message_handlers(state=UserInfoState.name)
# def get_name(message: Message):
#     if message.text.isalpha():
#         bot.set_state(message.from_user.id, UserInfoState.age, message.chat.id)
#         bot.send_message(message.from_user.id, "Спасибо записал. Таперь введи свой возраст.")
#
#         with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
#             data["name"] = message.text
#
#     else:
#         bot.send_message(message.from_user.id, "Имя может содержать только буквы")
#
#
# @bot.message_handlers(state=UserInfoState.age)
# def grt_age(message: Message):
#     if message.text.isdigit():
#         bot.set_state(message.from_user.id, UserInfoState.country, message.chat.id)
#         bot.send_message(message.from_user.id, "Спасибо записал. Таперь введи страну проживания.")
#
#         with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
#             data["age"] = message.text
#
#     else:
#         bot.send_message(message.from_user.id, "Возраст может содержать только цифры")
#
#
# @bot.message_handlers(state=UserInfoState.country)
# def grt_country(message: Message):
#     bot.set_state(message.from_user.id, UserInfoState.city, message.chat.id)
#     bot.send_message(message.from_user.id, "Спасибо записал. Таперь введи город.")
#
#     with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
#         data["country"] = message.text
#
#
# @bot.message_handlers(state=UserInfoState.city)
# def get_city(message: Message):
#     bot.send_message(message.from_user.id,
#                      f"Спасибо записал. Отправь номер нажав на кнопку",
#                      reply_markup=request_contact())
#     bot.set_state(message.from_user.id, UserInfoState.phone_number, message.chat.id)
#
#     with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
#         data["city"] = message.text
#
#
# @bot.message_handlers(content_type=["text", "contact"],state=UserInfoState.phone_number)
# def get_contact(message: Message):
#     if message.content_type == "contact":
#
#         with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
#             data["phone_number"] = message.contact.phone_number
#
#             text = (f"Спасибо\nИмя {data["name"]}\n"
#                     f"Взраст {data["age"]}\n"
#                     f"Страна {data["country"]}\n"
#                     f"Город {data["city"]}\n"
#                     f"Номер тел {data["phone_number"]}")
#             bot.send_message(message.from_user.id, text)
#
#     else:
#         bot.send_message(message.from_user.id, f"Жми кнопку")
