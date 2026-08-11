import os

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


def test_search_for_a_movie_by_title():
    url = MOVIEURL
    payload = {"query": "Мстители"}
    resp = requests.get(url, headers=HEADERS, params=payload)

    assert resp.status_code in [200, 201]

    data = resp.json()
    assert "docs" in data
    assert len(data["docs"]) > 0

    movie = data["docs"][5]
    assert "id" in movie
    assert "Мстители" in movie["name"]


def test_search_actor():
    url = ACTORSURL
    payload = {"query": "Скарлетт", "limit": 100}
    resp = requests.get(url, headers=HEADERS, params=payload)

    assert resp.status_code in [200, 201]

    data = resp.json()
    assert "docs" in data
    assert len(data["docs"]) > 0

    actors_list = data["docs"]
    all_names = "".join([actor["name"] for actor in actors_list])
    assert "Скарлетт" in all_names, (
        "Имя 'Скарлетт не найдено в результатах поиска"
    )
    assert "Йоханссон" in all_names, (
        "Фамилия 'Йоханссон' не найдена в результатах поиска"
    )


def test_get_list_of_reviews():
    url = REVIEWSURL
    payload = {"movieId": 263531}
    resp = requests.get(url, headers=HEADERS, params=payload)

    assert resp.status_code in [200, 201]

    data = resp.json()
    assert "docs" in data
    assert len(data["docs"]) > 0

    movie = data["docs"][5]
    assert "id" in movie


def test_invalid_token():
    url = MOVIEURL
    payload = {"query": "Мстители"}
    resp = requests.get(url, headers=invalid_headers, params=payload)

    assert resp.status_code in [401]


def test_empty_required_field():
    url = MOVIEURL
    payload = {"query": ""}
    resp = requests.get(url, headers=HEADERS, params=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "docs" in data
    assert len(data["docs"]) > 0
