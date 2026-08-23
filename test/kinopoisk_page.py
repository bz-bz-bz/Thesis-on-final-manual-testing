from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class KinopoiskPage:
    """Класс для взаимодействия с главной страницей Кинопоиска"""

    def __init__(self, driver: webdriver.Chrome) -> None:
        """Инициализация драйвера и поиск элементов на странице
        Параметры:
        self, driver (webdriver.Chrome): Экземпляр веб-драйвера Chrome.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.Search_bttn = (By.CSS_SELECTOR,
                            "[class*='SearchButton_search-icon']")
        self.searchbox = (By.XPATH, "//input[@placeholder='Фильмы и сериалы']")
        self.movie = (By.CSS_SELECTOR, "[data-tid='SuggestListItem']")
        self.watch_button = (By.CSS_SELECTOR, "button[name='Watch']")
        self.movie_title = (By.CSS_SELECTOR, "h1 span[data-tid]")
        self.play_bttn = (By.CSS_SELECTOR, "button[data-tid='PlayToggle']")

    def play_movie(self, text: str) -> None:
        """Ищет фильм через поисковую строку и запускает его воспроизведение.
        Параметры:
        text (str): Название фильма для поиска и запуска.
        """
        self.wait.until(EC.element_to_be_clickable(self.Search_bttn)).click()
        self.wait.until(
            EC.visibility_of_element_located(self.searchbox)).send_keys(text)
        self.wait.until(EC.presence_of_element_located(self.movie)).click()
        self.wait.until(EC.element_to_be_clickable(self.watch_button)).click()

    def get_play_button_status(self) -> str:
        """Возвращает текстовое значение атрибута aria-label у кнопки."""
        button = self.wait.until(
            EC.presence_of_element_located(self.play_bttn)
            )
        return button.get_attribute("aria-label")

    def search_movie(self, text: str) -> str:
        """Вводит название фильма в поиск,
        возвращает введенное значение для проверки.
        Параметры:
            text (str): Название фильма для ввода в форму.
        """
        self.wait.until(EC.element_to_be_clickable(self.Search_bttn)).click()
        input_title = self.wait.until(
                EC.visibility_of_element_located
                (self.searchbox))
        input_title.send_keys(text)
        return input_title.get_attribute("value")
