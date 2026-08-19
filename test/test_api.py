import os

import allure
import requests
from dotenv import load_dotenv

load_dotenv()
base_url = os.getenv("BASE_URL")
token = os.getenv("TOKEN", "")
invalid_token = os.getenv("INVTOKEN", "")
HEADERS = {"X-API-KEY": token,
           "Content-Type": "application/json"
           }
invalid_headers = {"X-API-KEY": invalid_token,
                   "Content-Type": "application/json"
                   }
MOVIEURL = base_url + "/v1.4/movie/search"
ACTORSURL = base_url + "/v1.4/person/search"
REVIEWSURL = base_url + "/v1.5/review"


@allure.title("Поиск фильма по названию через API")
@allure.story("Позитивные проверки")
def test_search_for_a_movie_by_title():
    url = MOVIEURL
    payload = {"query": "Мстители"}
    with allure.step("Отправка GET-запроса на поиск фильма 'Мстители'"):
        resp = requests.get(url, headers=HEADERS, params=payload)
    with allure.step("Проверка возвращения успешного статус-кода от сервера"):
        assert resp.status_code in [200, 201]
    with allure.step("Проверка, что тело ответо пришло не пустое"):
        data = resp.json()
        assert "docs" in data
        assert len(data["docs"]) > 0
    with allure.step("Проверка, что фильм присутсвует в перых 6 строках"):
        movie = data["docs"][5]
        assert "id" in movie
        assert "Мстители" in movie["name"]


@allure.title("Поиск актера по имени через API")
@allure.story("Позитивные проверки")
def test_search_actor():
    url = ACTORSURL
    payload = {"query": "Скарлетт", "limit": 100}
    with allure.step(
        "Отправка GET-запроса на поиск актера по имени 'Скарлетт'"
    ):
        resp = requests.get(url, headers=HEADERS, params=payload)
    with allure.step("Проверка возвращения успешного статус-кода от сервера"):
        assert resp.status_code in [200, 201]
    with allure.step("Проверка, что длиина списка в теле ответа больше 0"):
        data = resp.json()
        assert "docs" in data
        assert len(data["docs"]) > 0
    with allure.step("Проверка, что Имя актера есть в теле ответа"):
        actors_list = data["docs"]
        all_names = "".join([actor["name"] for actor in actors_list])
        assert "Скарлетт" in all_names, (
            "Имя 'Скарлетт не найдено в результатах поиска"
        )
    with allure.step("Проверка, что Фамилия актера есть в теле ответа"):
        assert "Йоханссон" in all_names, (
            "Фамилия 'Йоханссон' не найдена в результатах поиска"
            )


@allure.title(
    "Получение списка рецензий на фильм 'Мстители' по его id через API"
    )
@allure.story("Позитивные проверки")
def test_get_list_of_reviews():
    url = REVIEWSURL
    payload = {"movieId": 263531}
    with allure.step(
            "Отправка GET-запроса на получение списка рецензий по id фильма"
            ):
        resp = requests.get(url, headers=HEADERS, params=payload)
    with allure.step("Проверка на возвращение успешного статус-кода"):
        assert resp.status_code in [200, 201]

    with allure.step("Проверка, что длина списка больше 0"):
        data = resp.json()
        assert "docs" in data
        assert len(data["docs"]) > 0


@allure.title("Использование невалидного ключа авторизации")
@allure.story("Негативные проверки")
def test_invalid_token():
    url = MOVIEURL
    payload = {"query": "Мстители"}
    with allure.step("Ввод неверного токена при поиске фильма"):
        resp = requests.get(url, headers=invalid_headers, params=payload)
    with allure.step("Проверка, что серверу не удалось выполнить запрос"):
        assert resp.status_code in [401]


@allure.title("Проверка незаполнения обязательного поля")
@allure.story("Негативные проверки")
def test_empty_required_field():
    url = MOVIEURL
    payload = {"query": ""}
    with allure.step("Отправка GET-запроса с пустым параметром 'query'"):
        resp = requests.get(url, headers=HEADERS, params=payload)
    with allure.step("Проверка,что сервер отклонил невалидный запрос"):
        assert resp.status_code in [400, 404], (
            f"БАГ ОБНАРУЖЕН! Сервер не должен обрабатывать пустой запрос. "
            f"Ожидался статус 400/404, но сервер вернул {resp.status_code}"
            )
