import allure
import pytest
from auth_page import Authorization
from kinopoisk_page import KinopoiskPage
from later_list_page import AddtolistPage
from random_film import RandomFilmPage
from ranking_film_page import FilmPage
from selenium import webdriver


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()


@allure.title("Тестирование поля ввода")
@allure.story("UI Тесты")
@pytest.mark.ui
def test_input_title_movie(driver):
    page = Authorization(driver)
    with allure.step("Открытие страницы авторизации"):
        page.open_page()
    with allure.step("Авторизация с помощью сессионной куки ya_sess_id"):
        page.login_with_cookies()
    kinopoisk_page = KinopoiskPage(driver)
    with allure.step("Ввод названия фильма"):
        entered_text = kinopoisk_page.search_movie("Человек-паук")
    with allure.step(
        "Проверка, что в поле ввода отобразилось"
        "название, введенное в прошлом шаге"
    ):
        assert entered_text == "Человек-паук"
    f"Ожидали 'Человек-паук', но в поле:'{entered_text}'"


@allure.title("Тестирование воспроизведения фильма")
@allure.story("UI Тесты")
@pytest.mark.ui
def test_play_movie(driver) -> None:
    page = Authorization(driver)
    with allure.step("Открытие страницы авторизации"):
        page.open_page()
    with allure.step("Авторизация с помощью сессионной куки ya_sess_id"):
        page.login_with_cookies()
    kinopoisk_page = KinopoiskPage(driver)
    with allure.step(
        "Воспроизведение фильма путем нажатия на кнопку 'Смотреть'"
    ):
        kinopoisk_page.play_movie("Смешарики")


@allure.title("Тестирование выставления оценки фильму")
@allure.story("UI Тесты")
@pytest.mark.ui
def test_ranking_film(driver):
    page = Authorization(driver)
    with allure.step("Открытие страницы авторизации"):
        page.open_page()
    with allure.step("Авторизация с помощью сессионной куки ya_sess_id"):
        page.login_with_cookies()
    film_page = FilmPage(driver)
    with allure.step("Выставление оценки фильму"):
        film_page.ranking_film(1)


@allure.title("Тестирование добавления фильма в список 'Смотреть позже'")
@allure.story("UI Тесты")
@pytest.mark.ui
def test_add_film_on_the_list(driver):
    page = Authorization(driver)
    with allure.step("Открытие страницы авторизации"):
        page.open_page()
    with allure.step("Авторизация с помощью сессионной куки ya_sess_id"):
        page.login_with_cookies()
    later_list = AddtolistPage(driver)
    with allure.step("Добавление фильма в список 'Смотреть позже'"):
        later_list.add_film_on_list()


@allure.title("Тестирование функуции 'генерация случайного фильма'")
@allure.story("UI Тесты")
@pytest.mark.ui
def test_random_movie(driver):
    page = Authorization(driver)
    with allure.step("Открытие страницы авторизации"):
        page.open_page()
    with allure.step("Авторизация с помощью сессионной куки ya_sess_id"):
        page.login_with_cookies()
    generated_movie = RandomFilmPage(driver)
    with allure.step("Переход на страницу нажатие на кнопку'Случайный фильм'"):
        generated_movie.click_random_film()
    with allure.step(
        "Проверка, что после клика, вернулось название фильма,"
        "а не пустая страница"
    ):
        assert generated_movie != "", "Ошибка! Кнопка нажата,"
    "название фильма не появилось"
