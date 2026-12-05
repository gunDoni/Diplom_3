import allure

from helpers.ingredient_data import BUN_NAME, FILLING_NAME


@allure.step("Создать заказ")
def create_order(main_page):
    main_page.add_ingredient_to_constructor(BUN_NAME)
    main_page.add_ingredient_to_constructor(FILLING_NAME)

    main_page.click_order_button()
    order_number = main_page.get_order_number()
    main_page.close_order_modal()

    return order_number