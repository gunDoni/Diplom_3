
import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class MainPage(BasePage):

    @allure.step("Нажать кнопку «Конструктор»")
    def click_constructor_button(self):
        self.wait_for_modal_overlays()
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать кнопку «Лента заказов»")
    def click_order_feed_button(self):
        self.wait_for_modal_overlays()
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Открыть ингредиент «{ingredient_name}»")
    def click_ingredient(self, ingredient_name):
        locator = self.format_locator(
            MainPageLocators.INGREDIENT_CARD, ingredient_name
        )
        self.scroll_to_element(locator)
        self.wait_for_modal_overlays()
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
        self.scroll_to_element(locator)
        self.scroll_to_element(MainPageLocators.CONSTRUCTOR_AREA)

        ingredient = self.wait_visible(locator)
        constructor = self.wait_visible(MainPageLocators.CONSTRUCTOR_AREA)

        if self.driver.capabilities["browserName"] == "firefox":
            self.driver.execute_script("""
                const source = arguments[0];
                const target = arguments[1];
                const dataTransfer = new DataTransfer();

                source.dispatchEvent(new DragEvent('dragstart', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                }));

                target.dispatchEvent(new DragEvent('dragenter', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                }));

                target.dispatchEvent(new DragEvent('dragover', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                }));

                target.dispatchEvent(new DragEvent('drop', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                }));

                source.dispatchEvent(new DragEvent('dragend', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                }));
            """, ingredient, constructor)
        else:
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
        self.wait_for_modal_overlays()
        self.click(MainPageLocators.LOGIN_BUTTON)

    @allure.step("Нажать кнопку «Оформить заказ»")
    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)
        WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(
                MainPageLocators.ORDER_MODAL
            )
        )

    @allure.step("Получить номер оформленного заказа")
    def get_order_number(self):
        WebDriverWait(self.driver, 60).until(
            lambda driver: driver.find_element(
                *MainPageLocators.ORDER_NUMBER
            ).text.strip().isdigit()
        )

        return self.get_text(MainPageLocators.ORDER_NUMBER)

    @allure.step("Закрыть окно оформленного заказа")
    def close_order_modal(self):
        self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)

        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(
                MainPageLocators.ORDER_MODAL
            )
        )

    @allure.step("Дождаться закрытия модальных оверлеев")
    def wait_for_modal_overlays(self):
        WebDriverWait(self.driver, 10).until(
            lambda driver: all(
                not overlay.is_displayed()
                for overlay in driver.find_elements(
                    *MainPageLocators.MODAL_OVERLAYS
                )
            )
        )
    @allure.step("Дождаться закрытия модальных оверлеев")
    def wait_for_modal_overlays(self):
        WebDriverWait(self.driver, 10).until(
            lambda driver: all(
                not overlay.is_displayed()
                for overlay in driver.find_elements(
                    *MainPageLocators.MODAL_OVERLAYS
                )
            )
        )