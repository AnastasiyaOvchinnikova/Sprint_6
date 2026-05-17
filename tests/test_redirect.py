import allure
from pages.main_page import MainPage
from config import BASE_URL


class TestRedirect:
    """Тесты для редиректов по логотипам"""

    @allure.title("Проверка редиректа по логотипу 'Самокат'")
    @allure.description("Кликаем на логотип 'Самоката' и проверяем, что открывается главная страница")
    def test_scooter_logo_redirects_to_main(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.open_order_page()
        main_page.click_scooter_logo()
        
        assert main_page.get_current_url() == BASE_URL

    @allure.title("Проверка редиректа по логотипу 'Яндекс'")
    @allure.description("Кликаем на логотип Яндекса и проверяем, что в новом окне открывается Дзен")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()

        original_window = main_page.get_current_window_handle()
        main_page.click_yandex_logo()

        main_page.wait_for_number_of_windows(2)
        main_page.switch_to_new_window(original_window)

        main_page.wait_for_url_change("about:blank")

        assert "dzen.ru" in main_page.get_current_url(), f"Открылся не Дзен, а {main_page.get_current_url()}"

        main_page.close_current_window()
        main_page.switch_to_window(original_window)