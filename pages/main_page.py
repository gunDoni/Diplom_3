import allure
from selenium.webdriver.common.action_chains import ActionChains

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.support.wait import WebDriverWait


class MainPage(BasePage):

    @allure.step("Нажать кнопку «Конструктор»")
    def click_constructor_button(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать кнопку «Лента заказов»")
    def click_order_feed_button(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Открыть ингредиент «{ingredient_name}»")
    def click_ingredient(self, ingredient_name):
        locator = self.format_locator(
            MainPageLocators.INGREDIENT_CARD, ingredient_name
        )
        self.scroll_to_element(locator)
        self.click(locator)

    @allure.step("Получить заголовок окна с деталями ингредиента")
    def get_ingredient_modal_title(self):
        return self.get_text(MainPageLocators.INGREDIENT_MODAL_TITLE)

    @allure.step("Закрыть окно с деталями ингредиента")
    def close_ingredient_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Перетащить ингредиент «{ingredient_name}» в конструктор")
    def add_ingredient_to_constructor(self, ingredient_name):
        locator = self.format_locator(
            MainPageLocators.INGREDIENT_CARD, ingredient_name
        )
        ingredient = self.wait_visible(locator)
        constructor = self.wait_visible(MainPageLocators.CONSTRUCTOR_AREA)

        ActionChains(self.driver).drag_and_drop(
            ingredient, constructor
        ).perform()

    @allure.step("Получить счётчик ингредиента «{ingredient_name}»")
    def get_ingredient_counter(self, ingredient_name):
        locator = self.format_locator(
            MainPageLocators.INGREDIENT_COUNTER, ingredient_name
        )
        return int(self.get_text(locator))

    @allure.step("Нажать кнопку «Войти в аккаунт»")
    def click_login_button(self):
        WebDriverWait(self.driver, 10).until(
            lambda driver: all(
                not overlay.is_displayed()
                for overlay in driver.find_elements(
                    *MainPageLocators.MODAL_OVERLAYS
                )
            )
        )
        self.click(MainPageLocators.LOGIN_BUTTON)

    @allure.step("Нажать кнопку «Оформить заказ»")
    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)