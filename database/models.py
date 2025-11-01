import json
import requests
from datetime import datetime
import sqlite3
from config_data.config import RAPID_API_KEY
from typing import Any, Optional, List

qwery = [
    {
        "date": "31/07/2025",
        "name": "Цветок зла",
        "description": "Женщина-детектив узнаёт о тёмном прошлом собственного мужа и пытается докопаться до правды.",
        "rating": "КП 8.334, IMDB 8.5",
        "year": "2020",
        "countries": "Корея Южная ",
        "genres": "триллер детектив мелодрама криминал ",
        "ageRating": "18+",
        "poster": "https://image.openmoviedb.com/kinopoisk-images/6201401/c692de39-0169-4c45-88b1-022fe1234db8/300x450",
    },
    {
        "date": "31/07/2025",
        "name": "Цветок зла",
        "description": "Загадочная история двух семей Шарпен и Вассер вдруг всплывает во время предвыборной борьбы Анны Шарпен-Вассер за кресло мэра. Некий аноним рассылает избирателям письма содержащие подробности смерти деда Анны, а также странной автокатастрофы, когда погибли ее бывший муж и бывшая жена нынешнего мужа.  Тетушка Линн, пасынок Франсуа и дочь Мишель неожиданно приходят к выводу, что автором анонимок является не кто иной как муж Анны - Жерар - отец Франсуа и отчим Мишель. И на фоне таких вот жарких предвыборных деньков разгорается роман между Франсуа и Мишель.",
        "rating": "КП 6.107, IMDB 6.4",
        "year": "2003",
        "countries": "Франция ",
        "genres": "триллер драма ",
        "ageRating": "16+",
        "poster": "https://image.openmoviedb.com/kinopoisk-images/1900788/5b1027a4-852d-423c-b9de-b86b0ac5c64f/300x450",
    },
    {
        "date": "31/07/2025",
        "name": "Цветок зла",
        "description": "",
        "rating": "КП 0, IMDB 6.2",
        "year": "2022",
        "countries": "Филиппины ",
        "genres": "триллер мелодрама криминал детектив ",
        "ageRating": "None+",
        "poster": "https://image.openmoviedb.com/kinopoisk-images/1898899/3067a715-609f-4b0f-b366-48dbaff1d0d7/300x450",
    },
]


def description_movie(response):
    text_1 = []
    text_4 = []
    result = json.loads(response.text)
    for res in result["docs"]:

        date = datetime.now().strftime("%d/%m/%Y")
        name = f"{res["name"]}"
        description = f"{res['description']}"
        rating = f"КП {res["rating"]["kp"]}, IMDB {res["rating"]["imdb"]}"
        year = f"{res["year"]}г."
        countries = ""
        for countr in res["countries"]:
            countries += f"{countr["name"]} "
        genres = ""
        for genre in res["genres"]:
            genres += f"{genre["name"]} "
        ageRating = f"{res["ageRating"]}+"
        poster = f"{res["poster"]["previewUrl"]}"
        text_2 = (
            f"Название: {name}\n"
            f"\nРейтинг: {rating}\n"
            f"\nСтраны: {countries}\n"
            f"\nГод производства: {year}\n"
            f"\nЖанр: {genres}\n"
            f"\nВозрастной рейтинг: {ageRating}\n"
            f"\nОписание: {description}"
            f"\n{poster}"
        )
        text_3 = {
            "date": date,
            "name": name,
            "description": description,
            "rating": rating,
            "year": year,
            "countries": countries,
            "genres": genres,
            "ageRating": ageRating,
            "poster": poster,
        }
        text_1.append(text_2)
        text_4.append(text_3)
    return text_1, text_4


def init_db() -> None:
    with sqlite3.connect("./database/query_table.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='query'; 
            """
        )
        exists = cursor.fetchone()
        if not exists:
            cursor.executescript(
                """
            CREATE TABLE query 
            (id INTEGER PRIMARY KEY AUTOINCREMENT, 
            date TEXT NOT NULL, 
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            rating TEXT NOT NULL,
            year TEXT NOT NULL,
            countries TEXT NOT NULL,
            genres TEXT NOT NULL,
            ageRating TEXT NOT NULL,
            poster TEXT NOT NULL)
            """
            )


def add_all_query(text):
    with sqlite3.connect("./database/query_table.db") as conn:
        cursor = conn.cursor()
        cursor.executemany(
            "INSERT INTO query (date, name, description, rating, year, countries, genres, ageRating, poster) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    item["date"],
                    item["name"],
                    item["description"],
                    item["rating"],
                    item["year"],
                    item["countries"],
                    item["genres"],
                    item["ageRating"],
                    item["poster"],
                )
                for item in text
            ],
        )


def get_all_query():
    with sqlite3.connect("./database/query_table.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("""SELECT * from query""")
        result = cursor.fetchall()
        if result:
            for res in result:
                print(res)
        else:
            print("У вас не было еще запросов")


def preparation_all_requests():  # просмотр всей истории запросов
    result_1 = []
    with sqlite3.connect("./database/query_table.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("""SELECT * from query""")
        list_query = cursor.fetchall()
        if list_query:
            for lq in list_query:
                result_2 = (
                    f"Дата запроса: {lq[1]}\n"
                    f"\nНазвание: {lq[2]}\n"
                    f"\nРейтинг: {lq[4]}\n"
                    f"\nСтраны: {lq[6]}\n"
                    f"\nГод производства: {lq[5]}г.\n"
                    f"\nЖанр: {lq[7]}\n"
                    f"\nВозрастной рейтинг: {lq[8]}\n"
                    f"\nОписание: {lq[3]}"
                    f"\n{lq[9]}"
                )
                # print(result_2)
                result_1.append(result_2)
            return result_1
        else:
            result = "Ваша история заросов чиста"
            result_1.append(result)
            return result_1


def preparation_all_requests_for_date(my_date):
    result_1 = []

    with sqlite3.connect("./database/query_table.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        # request_query = """SELECT * from 'query' WHERE date = '13/08/2025'"""
        request_query = f"SELECT * from 'query' WHERE date = '{my_date}'"
        cursor.execute(request_query)
        list_query = cursor.fetchall()
        if list_query:
            for lq in list_query:
                result_2 = (
                    f"Дата запроса: {lq[1]}\n"
                    f"\nНазвание: {lq[2]}\n"
                    f"\nРейтинг: {lq[4]}\n"
                    f"\nСтраны: {lq[6]}\n"
                    f"\nГод производства: {lq[5]}г.\n"
                    f"\nЖанр: {lq[7]}\n"
                    f"\nВозрастной рейтинг: {lq[8]}\n"
                    f"\nОписание: {lq[3]}"
                    f"\n{lq[9]}"
                )
                # print(result_2)
                result_1.append(result_2)
            return result_1
        else:
            result_2 = f"За {my_date}г. поиск фильмов не осуществлялся."
            # print(result_2)
            result_1.append(result_2)
            return result_1


def date_verification(my_date):
    format = "%d/%m/%Y"
    try:
        datetime.strptime(f"{my_date}", format)
        return True
    except ValueError:
        return False


def request_preparation(search_attribute, limit, name_films=None, rating_films=None, genre_films=None):
    query = name_films
    rat = rating_films
    genr = genre_films
    API_KEY = RAPID_API_KEY
    url_name = "https://api.kinopoisk.dev/v1.4/movie/search"
    url_all = "https://api.kinopoisk.dev/v1.4/movie"
    headers = {"accept": "application/json", "X-API-KEY": API_KEY}

    if search_attribute == "atr_name":
        print("\nпоиск по названию")
        URL = url_name
        params = {"page": "1",
                  "limit": limit,
                  "selectFields": ["name", "rating", "countries", "year", "genres", "ageRating", "description",
                                   "poster"],
                  "notNullFields": ["name", "rating.kp", "rating.imdb", "countries.name", "year", "genres.name",
                                    "ageRating", "description", "poster.url"],
                  "query": query
                  }
        print(params["limit"], params["query"])

    elif search_attribute == "atr_rating":
        print("\nпоиск по rating")
        URL = url_all
        params = {"page": "1",
                  "limit": limit,
                  "selectFields": ["name", "rating", "countries", "year", "genres", "ageRating", "description",
                                   "poster"],
                  "notNullFields": ["name", "rating.kp", "rating.imdb", "countries.name", "year", "genres.name",
                                    "ageRating", "description", "poster.url"],
                  "sortField": "rating.kp",
                  "sortType": "1",
                  "rating.kp": rat,
                  'genres.name': genr
                  }
        print(params["limit"], params["rating.kp"], params['genres.name'])

    elif search_attribute == "atr_low_budget":
        print("\nпоиск по low_budget")
        URL = url_all
        params = {"page": "1",
                  "limit": limit,
                  "selectFields": ["name", "rating", "countries", "year", "genres", "ageRating", "description",
                                   "poster"],
                  "notNullFields": ["name", "rating.kp", "rating.imdb", "countries.name", "year", "genres.name",
                                    "ageRating", "description", "poster.url"],
                  "sortField": "budget.value",
                  "sortType": "1",
                  'genres.name': genr
                  }
        print(params["limit"], params['genres.name'])

    elif search_attribute == "atr_high_budget":
        print("\nпоиск по high_budget")
        URL = url_all
        params = {"page": "1",
                  "limit": limit,
                  "selectFields": ["name", "rating", "countries", "year", "genres", "ageRating", "description",
                                   "poster"],
                  "notNullFields": ["name", "rating.kp", "rating.imdb", "countries.name", "year", "genres.name",
                                    "ageRating", "description", "poster.url"],
                  "sortField": "budget.value",
                  "sortType": "-1",
                  'genres.name': genr
                  }
        print(params["limit"], params['genres.name'])

    response_new = requests.get(URL, params=params, headers=headers)
    print(response_new.url)
    print(json.loads(response_new.text))

    return response_new


if __name__ == "__main__":
    init_db()
    get_all_query()
