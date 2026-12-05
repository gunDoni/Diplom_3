import allure

from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):

    @allure.step("Получить количество выполненных заказов за всё время")
    def get_total_orders_count(self):
        return int(self.get_text(FeedPageLocators.TOTAL_ORDERS_COUNT))

    @allure.step("Получить количество выполненных заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(FeedPageLocators.TODAY_ORDERS_COUNT))

    @allure.step("Проверить наличие заказа {order_number} в списке «В работе»")
    def is_order_in_work(self, order_number):
        order_number = str(order_number).strip().lstrip("#").zfill(5)

        locator = self.format_locator(
            FeedPageLocators.WORK_ORDER_NUMBER, order_number
        )

        orders = self.find_elements(locator)
        return any(order.is_displayed() for order in orders)

    @allure.step("Дождаться увеличения счётчика выполненных заказов за всё время")
    def wait_for_total_orders_count_increase(self, previous_count, timeout=60):
        return self.wait_for_condition(
            lambda: self.get_total_orders_count() > previous_count,
            timeout
        )


    @allure.step("Дождаться увеличения счётчика выполненных заказов за сегодня")
    def wait_for_today_orders_count_increase(self, previous_count, timeout=60):
        return self.wait_for_condition(
            lambda: self.get_today_orders_count() > previous_count,
            timeout
        )


    @allure.step("Дождаться появления заказа {order_number} в списке «В работе»")
    def wait_for_order_in_work(self, order_number, timeout=60):
        return self.wait_for_condition(
            lambda: self.is_order_in_work(order_number),
            timeout
        )