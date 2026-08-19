import os

from dotenv import load_dotenv
from selenium import webdriver


class Authorization:
    """Класс для взаимодействия со страницей авторизации"""

    def __init__(self, driver: webdriver.Chrome) -> None:
        """Инициализация драйвера и поиск элементов на странице
        Параметры:
        self, driver (webdriver.Chrome): Экземпляр веб-драйвера Chrome.
        return: None
        """
        self.driver = driver
        load_dotenv()
        self.ya_sess_id = os.getenv("YA_SESS_ID")

    def open_page(self) -> None:
        """Открывает главную страницу Кинопоиска и разворачивает окно браузера.
        return: None
        """
        self.driver.get("https://kinopoisk.ru")
        self.driver.maximize_window()

    def login_with_cookies(self) -> None:
        """Выполняет авторизацию на сайте с помощью сессионной куки ya_sess_id.
        return: None
        """
        self.driver.add_cookie({
            "name": "ya_sess_id",
            "value": self.ya_sess_id,
            "domain": ".kinopoisk.ru",
            "path": "/"
        })
        self.driver.refresh()
        self.driver.get("https://hd.kinopoisk.ru")
