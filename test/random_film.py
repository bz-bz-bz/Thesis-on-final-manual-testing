from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class RandomFilmPage:
    """Класс для взаимодействия со страницей генерации случайного фильма"""
    def __init__(self, driver: webdriver.Chrome) -> None:
        """Инициализация драйвера и поиск элементов на странице
        Параметры:
        self, driver (webdriver.Chrome): Экземпляр веб-драйвера Chrome.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.Search_bttn = (By.ID, "search")
        self.movie_title_locator = (By.CSS_SELECTOR, "div.filmName a")

    def click_random_film(self) -> str:
        """ Генерирует случайный фильм и возвращает его название  """
        self.driver.get(
            "https://www.kinopoisk.ru/chance/?utm_referrer=www.kinopoisk.ru"
            )
        self.driver.maximize_window()
        self.wait.until(EC.element_to_be_clickable(self.Search_bttn)).click()
        movie_title = self.wait.until(
            EC.visibility_of_element_located(self.movie_title_locator))
        return movie_title.text.strip()
