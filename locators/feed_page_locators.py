from selenium.webdriver.common.by import By


class FeedPageLocators:

    # --- Заголовок страницы ---

    ORDER_FEED_TITLE = (
        By.XPATH,
        "//h1[normalize-space()='Лента заказов']"
    )

    # --- Список заказов ---

    ORDERS_LIST = (
        By.CSS_SELECTOR,
        "ul[class*='OrderFeed_list']"
    )

    ORDER_CARDS = (
        By.CSS_SELECTOR,
        "li[class*='OrderHistory_listItem']"
    )

    # --- Статистика заказов ---

    TOTAL_ORDERS_COUNT = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']/following-sibling::p[1]"
    )

    TODAY_ORDERS_COUNT = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p[1]"
    )

    # --- Заказы в работе ---

    # Список заказов, находящихся в работе
    WORK_ORDERS_LIST = (
        By.XPATH,
        "//div[contains(@class, 'OrderFeed_orderStatusBox')]"
        "//ul[contains(@class, 'OrderFeed_orderList') "
        "and not(contains(@class, 'OrderFeed_orderListReady'))]"
    )

    # Номер заказа в списке «В работе»
    WORK_ORDER_NUMBER = (
        By.XPATH,
        "//div[contains(@class, 'OrderFeed_orderStatusBox')]"
        "//ul[contains(@class, 'OrderFeed_orderList') "
        "and not(contains(@class, 'OrderFeed_orderListReady'))]"
        "//li[normalize-space()='{}']"
    )