from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def request_contact() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(True, True)
    keyboard.add(KeyboardButton("Отправить контакт", request_contact=True))
    return keyboard


def menu_start():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="ХЕЛП")
    button_2 = KeyboardButton(text="ПУСК")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(button_1, button_2)
    return keyboard


def menu_pusk():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="По названию")
    button_2 = KeyboardButton(text="По рейтингу")
    button_3 = KeyboardButton(text="По бюджету")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(button_1, button_2, button_3)
    return keyboard


def menu_quantity():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="1")
    button_2 = KeyboardButton(text="3")
    button_3 = KeyboardButton(text="5")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, input_field_placeholder="Количество фильмов", row_width=2)
    keyboard.add(button_1, button_2, button_3)

    return keyboard


def menu_reyting():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="1")
    button_2 = KeyboardButton(text="2")
    button_3 = KeyboardButton(text="3")
    button_4 = KeyboardButton(text="4")
    button_5 = KeyboardButton(text="5")
    button_6 = KeyboardButton(text="6")
    button_7 = KeyboardButton(text="7")
    button_8 = KeyboardButton(text="8")
    button_9 = KeyboardButton(text="9")
    button_10 = KeyboardButton(text="10")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
    keyboard.add(button_1, button_2, button_3, button_4, button_5, button_6, button_7, button_8, button_9, button_10)
    return keyboard


def menu_yes_no():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="Да")
    button_2 = KeyboardButton(text="Нет")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(button_1, button_2)
    return keyboard


def menu_genre():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="аниме")
    button_2 = KeyboardButton(text="мультфильм")
    button_3 = KeyboardButton(text="комедия")
    button_4 = KeyboardButton(text="ужасы")
    button_5 = KeyboardButton(text="детектив")
    button_6 = KeyboardButton(text="криминал")
    button_7 = KeyboardButton(text="драма")
    button_8 = KeyboardButton(text="мелодрама")
    button_9 = KeyboardButton(text="семейный")
    button_10 = KeyboardButton(text="спорт")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add(button_1, button_2, button_3, button_4, button_5, button_6, button_7, button_8, button_9, button_10)
    return keyboard


def menu_budget():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="С низким бюджетом")
    button_2 = KeyboardButton(text="С высоким бюджетом")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(button_1, button_2)
    return keyboard


def menu_history():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="Всю историю")
    button_2 = KeyboardButton(text="За дату")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(button_1, button_2)
    return keyboard


def new_date():
    # Создаём объекты кнопок.
    button_1 = KeyboardButton(text="Повторно ввести дату")

    # Создаём объект клавиатуры, добавляя в него кнопки.
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(button_1)
    return keyboard

