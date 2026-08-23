from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class AddtolistPage:
    """ Класс для взаимодействия со страницей фильма """

    def __init__(self, driver: webdriver.Chrome) -> None:
        """Инициализация драйвера и поиск элементов на странице
         Параметры:
        self, driver (webdriver.Chrome): Экземпляр веб-драйвера Chrome.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.watch_later_bttn = (
            By.CSS_SELECTOR, "button[title='Буду смотреть']"
            )

    def add_film_on_list(self) -> None:
        """ Переход на страницу фильма и
        добавление в список "Смотреть позже" """
        self.driver.get(
            "https://www.kinopoisk.ru/film/14288/?socialAlias=NDcyMDc4NzM%3D"
            )
        self.wait.until(
            EC.element_to_be_clickable(self.watch_later_bttn)
            ).click()

    def get_button_pressed_status(self) -> str:
        """Возвращает текстовое значение атрибута aria-pressed у кнопки."""
        button = self.wait.until(
            EC.presence_of_element_located(self.watch_later_bttn)
            )
        self.wait.until(
            EC.text_to_be_present_in_element_attribute(
                self.watch_later_bttn, 'aria-pressed', 'true')
        )
        return button.get_attribute("aria-pressed")
