import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Дождаться видимости элемента {locator}")
    def wait_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Прокрутить страницу к элементу {locator}")
    def scroll_to_element(self, locator):
        element = self.wait_visible(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    @allure.step("Дождаться кликабельности элемента {locator}")
    def wait_clickable(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Кликнуть по элементу {locator}")
    def click(self, locator):
        self.wait_clickable(locator).click()

    @allure.step("Ввести текст «{text}» в элемент {locator}")
    def type_text(self, locator, text):
        self.wait_visible(locator).send_keys(text)

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        return self.wait_visible(locator).text

    @staticmethod
    @allure.step("Подставить значение «{value}» в шаблон локатора")
    def format_locator(locator, value):
        by, template = locator
        return by, template.format(value)

    @allure.step("Дождаться, что URL содержит «{text}»")
    def wait_url_contains(self, text):
        WebDriverWait(self.driver, 10).until(
            EC.url_contains(text)
        )

    @allure.step("Дождаться, что URL равен {url}")
    def wait_url_equals(self, url):
        WebDriverWait(self.driver, 10).until(
            lambda d: d.current_url.rstrip("/") == url.rstrip("/")
        )

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Найти элементы по локатору {locator}")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Дождаться исчезновения элемента {locator}")
    def wait_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Дождаться исчезновения всех элементов по локатору {locator}")
    def wait_all_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            lambda driver: all(
                not element.is_displayed()
                for element in driver.find_elements(*locator)
            )
        )

    @allure.step("Получить название браузера")
    def get_browser_name(self):
        return self.driver.capabilities["browserName"]

    @allure.step("Выполнить JavaScript")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Перетащить элемент в целевую область")
    def drag_and_drop(self, source, target):
        ActionChains(self.driver).drag_and_drop(
            source, target
        ).perform()

    @allure.step("Отправить клавиши в элемент {locator}")
    def send_keys(self, locator, keys):
        self.wait_visible(locator).send_keys(keys)

    @allure.step("Дождаться числового значения в элементе {locator}")
    def wait_for_numeric_text(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.find_element(
                *locator
            ).text.strip().isdigit()
        )

    @allure.step("Дождаться выполнения условия")
    def wait_for_condition(self, condition, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            lambda _: condition()
        )

    @allure.step("Проверить видимость элемента {locator}")
    def is_element_visible(self, locator):
        elements = self.find_elements(locator)
        return any(element.is_displayed() for element in elements)