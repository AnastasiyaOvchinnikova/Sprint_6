import pytest
import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage


class TestRedirect:
    """Тесты для редиректов по логотипам"""

    @allure.title("Проверка редиректа по логотипу 'Самокат'")
    @allure.description("Кликаем на логотип 'Самоката' и проверяем, что открывается главная страница")
    def test_scooter_logo_redirects_to_main(self, driver):

        main_page = MainPage(driver)
        
        main_page.close_cookie_banner()
        
        driver.get("https://qa-scooter.praktikum-services.ru/order")
        
        main_page.click_scooter_logo()
        
        assert driver.current_url == "https://qa-scooter.praktikum-services.ru/"

    @allure.title("Проверка редиректа по логотипу 'Яндекс'")
    @allure.description("Кликаем на логотип Яндекса и проверяем, что в новом окне открывается Дзен")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):

        main_page = MainPage(driver)
        wait = WebDriverWait(driver, 10)

        main_page.close_cookie_banner()

        original_window = driver.current_window_handle

        main_page.click_yandex_logo()

        wait.until(EC.number_of_windows_to_be(2))

        for window_handle in driver.window_handles:
            if window_handle != original_window:
                driver.switch_to.window(window_handle)
                break

        wait.until(EC.url_changes("about:blank"))

        assert "dzen.ru" in driver.current_url, f"Открылся не Дзен, а {driver.current_url}"

        driver.close()
        driver.switch_to.window(original_window)