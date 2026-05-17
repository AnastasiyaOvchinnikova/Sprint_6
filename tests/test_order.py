import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from test_data import ORDER_USER_1, ORDER_USER_2


class TestOrder:
    """Тесты для заказа самоката"""

    @allure.title("Позитивный сценарий заказа самоката")
    @allure.description("Проверяем полный флоу заказа: выбор кнопки, заполнение формы, подтверждение заказа")
    @pytest.mark.parametrize("user, button_type, color", [
        (ORDER_USER_1, "top", "black"),
        (ORDER_USER_2, "bottom", "grey"),
    ])
    def test_order_scooter_success(self, driver, user, button_type, color):
        """
        Позитивный тест заказа самоката
        - user: данные пользователя (ORDER_USER_1 или ORDER_USER_2)
        - button_type: точка входа ("top" - верхняя кнопка, "bottom" - нижняя)
        - color: цвет самоката ("black" или "grey")
        """
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.close_cookie_banner()

        main_page.click_order_button(button_type)

        # Заполнить форму заказа
        # Первая форма
        order_page.fill_name(user["name"])
        order_page.fill_surname(user["surname"])
        order_page.fill_address(user["address"])
        order_page.select_metro(user["metro"])
        order_page.fill_phone(user["phone"])
        order_page.click_next()

        # Вторая форма
        order_page.fill_date(user["date"])
        order_page.select_rental_period(user["rental_period"])
        order_page.select_color(color)
        order_page.fill_comment(user["comment"])
        order_page.click_order()

        # Подтверждение заказа
        order_page.confirm_order()

        # Проверить, что появилось всплывающее окно с сообщением об успешном создании заказа
        assert order_page.is_success_modal_displayed(), "Заказ не создан"