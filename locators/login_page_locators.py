from selenium.webdriver.common.by import By


class LoginPageLocators:

    # --- Форма авторизации ---

    LOGIN_FORM = (
        By.CSS_SELECTOR,
        "form[class*='Auth_form']"
    )

    # Поле электронной почты
    EMAIL_INPUT = (
        By.CSS_SELECTOR,
        "form[class*='Auth_form'] input[type='text']"
    )

    # Поле пароля
    PASSWORD_INPUT = (
        By.CSS_SELECTOR,
        "form[class*='Auth_form'] input[type='password']"
    )

    # Кнопка входа
    LOGIN_BUTTON = (
        By.XPATH,
        "//form[contains(@class, 'Auth_form')]"
        "//button[normalize-space()='Войти']"
    )