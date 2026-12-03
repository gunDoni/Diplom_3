import allure
from selenium.webdriver.support.wait import WebDriverWait

from pages.main_page import MainPage
from pages.feed_page import FeedPage
from locators.feed_page_locators import FeedPageLocators


BUN_NAME = "Краторная булка N-200i"
FILLING_NAME = "Хрустящие минеральные кольца"


@allure.step("Создать заказ")
def create_order(main_page):
    main_page.add_ingredient_to_constructor(BUN_NAME)
    main_page.add_ingredient_to_constructor(FILLING_NAME)

    main_page.click_order_button()
    order_number = main_page.get_order_number()
    main_page.close_order_modal()

    return order_number


@allure.title("Увеличение счётчика выполненных заказов за всё время")
@allure.description("Проверяем увеличение общего счётчика после создания заказа.")
def test_total_orders_count_increases(authorized_user):
    driver = authorized_user
    main_page = MainPage(driver)
    feed_page = FeedPage(driver)

    main_page.click_order_feed_button()
    feed_page.wait_visible(FeedPageLocators.ORDER_FEED_TITLE)

    count_before = feed_page.get_total_orders_count()

    main_page.click_constructor_button()
    create_order(main_page)
    main_page.click_order_feed_button()

    WebDriverWait(driver, 60).until(
        lambda d: feed_page.get_total_orders_count() > count_before
    )

    assert feed_page.get_total_orders_count() > count_before


@allure.title("Увеличение счётчика выполненных заказов за сегодня")
@allure.description("Проверяем увеличение счётчика заказов за сегодня после создания заказа.")
def test_today_orders_count_increases(authorized_user):
    driver = authorized_user
    main_page = MainPage(driver)
    feed_page = FeedPage(driver)

    main_page.click_order_feed_button()
    feed_page.wait_visible(FeedPageLocators.ORDER_FEED_TITLE)

    count_before = feed_page.get_today_orders_count()

    main_page.click_constructor_button()
    create_order(main_page)
    main_page.click_order_feed_button()

    WebDriverWait(driver, 60).until(
        lambda d: feed_page.get_today_orders_count() > count_before
    )

    assert feed_page.get_today_orders_count() > count_before


@allure.title("Появление номера заказа в разделе «В работе»")
@allure.description("Проверяем, что после оформления заказа его номер отображается в разделе «В работе».")
def test_order_appears_in_work_list(authorized_user):
    driver = authorized_user
    main_page = MainPage(driver)
    feed_page = FeedPage(driver)

    order_number = create_order(main_page)

    main_page.click_order_feed_button()
    feed_page.wait_visible(FeedPageLocators.ORDER_FEED_TITLE)

    WebDriverWait(driver, 60).until(
        lambda d: feed_page.is_order_in_work(order_number)
    )

    assert feed_page.is_order_in_work(order_number)