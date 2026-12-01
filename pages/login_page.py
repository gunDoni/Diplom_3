import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step("Ввести электронную почту")
    def enter_email(self, email):
        field = self.wait_visible(LoginPageLocators.EMAIL_INPUT)
        field.clear()
        field.send_keys(email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        field = self.wait_visible(LoginPageLocators.PASSWORD_INPUT)
        field.clear()
        field.send_keys(password)

    @allure.step("Нажать кнопку «Войти»")
    def click_login_button(self):
        self.click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Авторизоваться под тестовым пользователем")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(
                LoginPageLocators.LOGIN_FORM
            )
        )