import allure
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from config import ORDER_URL


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Закрыть баннер с куками")
    def close_cookie_banner(self):
        try:
            self.click(MainPageLocators.COOKIE_BUTTON)
        except:
            pass

    # === КНОПКИ ЗАКАЗА ===

    @allure.step("Нажать на кнопку 'Заказать' ({button_type})")
    def click_order_button(self, button_type):
        if button_type == "top":
            self.click(MainPageLocators.ORDER_BUTTON_TOP)
        else:
            element = self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_BUTTON_BOTTOM))
            element.click()

    # === ЛОГОТИПЫ ===
    
    @allure.step("Кликнуть на логотип 'Самокат'")
    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Кликнуть на логотип 'Яндекс'")
    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)

    # === ВОПРОСЫ О ВАЖНОМ (FAQ) ===
    
    @allure.step("Кликнуть на вопрос FAQ под индексом {index}")
    def click_faq_question(self, index):
        questions = [
            MainPageLocators.FAQ_QUESTION_1,
            MainPageLocators.FAQ_QUESTION_2,
            MainPageLocators.FAQ_QUESTION_3,
            MainPageLocators.FAQ_QUESTION_4,
            MainPageLocators.FAQ_QUESTION_5,
            MainPageLocators.FAQ_QUESTION_6,
            MainPageLocators.FAQ_QUESTION_7,
            MainPageLocators.FAQ_QUESTION_8,
        ]
        self.click(questions[index])

    # === ПОЛУЧЕНИЕ ТЕКСТА ОТВЕТОВ ===
    
    @allure.step("Получить текст ответа FAQ под индексом {index}")
    def get_faq_answer(self, index):
        answers = [
            MainPageLocators.FAQ_ANSWER_1,
            MainPageLocators.FAQ_ANSWER_2,
            MainPageLocators.FAQ_ANSWER_3,
            MainPageLocators.FAQ_ANSWER_4,
            MainPageLocators.FAQ_ANSWER_5,
            MainPageLocators.FAQ_ANSWER_6,
            MainPageLocators.FAQ_ANSWER_7,
            MainPageLocators.FAQ_ANSWER_8,
        ]
        return self.get_text(answers[index])

    @allure.step("Открыть страницу заказа")
    def open_order_page(self):
        self.driver.get(ORDER_URL)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Переключиться на новое окно")
    def switch_to_new_window(self, original_window):
        for window_handle in self.driver.window_handles:
            if window_handle != original_window:
                self.driver.switch_to.window(window_handle)
                return True
        return False

    @allure.step("Закрыть текущее окно")
    def close_current_window(self):
        self.driver.close()

    @allure.step("Переключиться на окно {window_handle}")
    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)

    @allure.step("Получить хэндл текущего окна")
    def get_current_window_handle(self):
        """Получить хэндл текущего окна"""
        return self.driver.current_window_handle

    @allure.step("Ожидать количество окон: {count}")
    def wait_for_number_of_windows(self, count):
        """Ожидать, что откроется определённое количество окон"""
        self.wait.until(EC.number_of_windows_to_be(count))

    @allure.step("Ожидать, что URL изменится с {old_url}")
    def wait_for_url_change(self, old_url):
        self.wait.until(EC.url_changes(old_url))