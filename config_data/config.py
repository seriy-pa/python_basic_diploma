import os
from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
RAPID_API_KEY = os.getenv("RAPID_API_KEY")
DEFAULT_COMMANDS = (
    ("start", "Запустить бота"),
    ("help", "Вывести справку"),
    #("survey", "Опрос"),
    ("movie_search", "Поиск по названию"),
    ("movie_by_rating", "Поиск по рейтингу"),
    ("low_budget_movie", "Поиск с низким бюджетом"),
    ("high_budget_movie", "Поиск с высоким бюджетом"),
    ("history", "История запросов")

)
