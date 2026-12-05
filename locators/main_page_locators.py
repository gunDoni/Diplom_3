from selenium.webdriver.common.by import By


class MainPageLocators:

    # --- Навигация ---

    # Кнопка «Конструктор»
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//nav//ul//a[@href='/']"
    )

    # Кнопка «Лента заказов»
    ORDER_FEED_BUTTON = (
        By.XPATH,
        "//nav//ul//a[@href='/feed']"
    )

    # --- Ингредиенты ---

    # Карточка ингредиента (в {} подставляем название)
    INGREDIENT_CARD = (
        By.XPATH,
        "//a[contains(@href, '/ingredient/')][.//p[normalize-space()='{}']]"
    )

    # Счётчик ингредиента (в {} подставляем название)
    INGREDIENT_COUNTER = (
        By.XPATH,
        "//a[contains(@href, '/ingredient/')][.//p[normalize-space()='{}']]"
        "//div[contains(@class, 'counter_counter')]//p"
    )

    # Область конструктора для добавления ингредиентов
    CONSTRUCTOR_AREA = (
        By.XPATH,
        "//section[contains(@class, 'BurgerConstructor_basket')]"
        "//ul[contains(@class, 'basket__list')]"
    )

    # --- Модальное окно ингредиента ---

    # Открытое модальное окно
    INGREDIENT_MODAL = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]"
    )

    # Заголовок модального окна
    INGREDIENT_MODAL_TITLE = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]//h2"
    )

    # Кнопка закрытия модального окна
    MODAL_CLOSE_BUTTON = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]"
        "//button[contains(@class, 'Modal_modal__close')]"
    )

    # --- Оформление заказа и авторизация ---

    # Кнопка входа для неавторизованного пользователя
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Войти в аккаунт']"
    )

    # Кнопка оформления заказа для авторизованного пользователя
    ORDER_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Оформить заказ']"
    )

    # --- Оформленный заказ ---

    ORDER_MODAL = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened') "
        "and .//h2[contains(@class, 'Modal_modal__title_shadow')]]"
    )

    ORDER_NUMBER = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]"
        "//h2[contains(@class, 'Modal_modal__title_shadow')]"
    )

    # --- Модальные оверлеи ---

    MODAL_OVERLAYS = (
        By.CSS_SELECTOR,
        "div[class*='Modal_modal_overlay']"
    )