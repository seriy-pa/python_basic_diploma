from telebot.handler_backends import State, StatesGroup


class UserInfoState(StatesGroup):
    name = State()
    age = State()
    country = State()
    city = State()
    phone_number = State()
    movie_search_quantity = State()
    movie_search_name = State()
    movie_by_rating_quantity = State()
    movie_by_rating_rating = State()
    movie_by_rating_genre = State()
    query_history_day = State()
    query_history_month = State()
    query_history_year = State()
    budget_low_quantity = State()
    budget_low_genre = State()
    budget_high_quantity = State()
    budget_high_genre = State()
