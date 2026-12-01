import pytest
from selenium import webdriver

from pages.main_page import MainPage
from pages.login_page import LoginPage
from locators.main_page_locators import MainPageLocators
from settings import BASE_URL, EMAIL, PASSWORD


@pytest.fixture(params=["chrome", "firefox"], ids=["Chrome", "Firefox"])
def driver(request):
    if request.param == "chrome":
        browser = webdriver.Chrome()
    else:
        browser = webdriver.Firefox()

    try:
        browser.set_window_size(1280, 900)
        browser.get(BASE_URL)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def authorized_user(driver):
    if not EMAIL or not PASSWORD:
        pytest.fail(
            "Не указаны STELLAR_BURGERS_EMAIL и STELLAR_BURGERS_PASSWORD в .env"
        )

    main_page = MainPage(driver)
    main_page.click_login_button()

    login_page = LoginPage(driver)
    login_page.login(EMAIL, PASSWORD)

    main_page.wait_visible(MainPageLocators.ORDER_BUTTON)

    return driver