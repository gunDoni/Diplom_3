import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.main_page import MainPage
from settings import BASE_URL
from locators.main_page_locators import MainPageLocators


BUN_NAME = "Краторная булка N-200i"


@allure.title("Переход в конструктор по кнопке «Конструктор»")
@allure.description("Проверяем переход на страницу конструктора из ленты заказов.")
def test_constructor_button_opens_constructor(driver):
    main_page = MainPage(driver)

    main_page.click_order_feed_button()
    main_page.wait_url_equals(f"{BASE_URL}/feed")

    main_page.click_constructor_button()
    main_page.wait_url_equals(BASE_URL)

    assert main_page.get_current_url().rstrip("/") == BASE_URL


@allure.title("Переход в ленту заказов по кнопке «Лента заказов»")
@allure.description("Проверяем переход на страницу ленты заказов.")
def test_order_feed_button_opens_feed(driver):
    main_page = MainPage(driver)

    main_page.click_order_feed_button()
    main_page.wait_url_equals(f"{BASE_URL}/feed")

    assert main_page.get_current_url().rstrip("/") == f"{BASE_URL}/feed"


@allure.title("Открытие окна с деталями ингредиента")
@allure.description("Проверяем, что при нажатии на ингредиент открывается окно с его деталями.")
def test_click_ingredient_opens_modal(driver):
    main_page = MainPage(driver)

    main_page.click_ingredient(BUN_NAME)

    assert main_page.get_ingredient_modal_title() == "Детали ингредиента"


@allure.title("Закрытие окна с деталями ингредиента")
@allure.description("Проверяем закрытие окна с деталями ингредиента по кнопке закрытия.")
def test_close_ingredient_modal(driver):
    main_page = MainPage(driver)

    main_page.click_ingredient(BUN_NAME)
    main_page.close_ingredient_modal()

    WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located(
            MainPageLocators.INGREDIENT_MODAL
        )
    )


@allure.title("Увеличение счётчика после добавления ингредиента")
@allure.description("Проверяем, что после добавления ингредиента в конструктор его счётчик увеличивается.")
def test_add_ingredient_increases_counter(driver):
    main_page = MainPage(driver)

    counter_before = main_page.get_ingredient_counter(BUN_NAME)
    main_page.add_ingredient_to_constructor(BUN_NAME)

    WebDriverWait(driver, 10).until(
        lambda d: main_page.get_ingredient_counter(BUN_NAME) > counter_before
    )

    assert main_page.get_ingredient_counter(BUN_NAME) > counter_before