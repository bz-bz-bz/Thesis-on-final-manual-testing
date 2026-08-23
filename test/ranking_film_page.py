from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class FilmPage:
    """ Класс для взаимодействия со страницей фильма"""
    def __init__(self, driver: webdriver.Chrome) -> None:
        """Инициализация драйвера и поиск элементов на странице
        Параметры:
        self, driver (webdriver.Chrome): Экземпляр веб-драйвера Chrome.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.stars = (By.CSS_SELECTOR, "label[data-value='{}']")
        self.movie_title = (By.CSS_SELECTOR, "h1 span[data-tid]")

    def ranking_film(self, score: int) -> None:
        """ Переход на страницу фильма выставление оценки"""
        self.driver.get(
            "https://www.kinopoisk.ru/film/8484833/?socialAlias=NDcyMDc4NzM%3D"
            )
        self.wait.until(EC.visibility_of_element_located(self.movie_title))
        concrete_star_locator = (
            self.stars[0],
            self.stars[1].format(score)
            )
        self.wait.until(
            EC.element_to_be_clickable(concrete_star_locator)).click()

    def is_star_filled(self, score: int) -> bool:
        """Проверяет, закрасилась ли звезда с выбранной оценкой."""
        locator_string = (
            self.stars[0],
            self.stars[1].format(score)
        )
        star_element = self.wait.until(
            EC.presence_of_element_located(locator_string)
            )
        return "styles_rootHighlighted" in star_element.get_attribute("class")
