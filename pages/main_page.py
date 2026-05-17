from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page_locators import MainPageLocators


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


    def close_cookie_banner(self):
        """Закрывает баннер с куками, если он есть"""
        try:
            cookie_button = self.wait.until(EC.element_to_be_clickable(MainPageLocators.COOKIE_BUTTON))
            cookie_button.click()
        except:
            pass  # если баннера нет — просто идём дальше
    # === КНОПКИ ЗАКАЗА ===
    
    def click_order_button(self, button_type):
        """
        button_type: "top" - верхняя кнопка, "bottom" - нижняя
        """
        if button_type == "top":
            button = self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_BUTTON_TOP))
        else:
            button = self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_BUTTON_BOTTOM))
        button.click()

    # === ЛОГОТИПЫ ===
    
    def click_scooter_logo(self):
        """Клик по логотипу 'Самокат'"""
        logo = self.wait.until(EC.element_to_be_clickable(MainPageLocators.SCOOTER_LOGO))
        logo.click()

    def click_yandex_logo(self):
        """Клик по логотипу 'Яндекс'"""
        logo = self.wait.until(EC.element_to_be_clickable(MainPageLocators.YANDEX_LOGO))
        logo.click()

    # === ВОПРОСЫ О ВАЖНОМ (FAQ) ===
    
    def click_faq_question_1(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.FAQ_QUESTION_1)).click()

    def click_faq_question_2(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.FAQ_QUESTION_2)).click()

    def click_faq_question_3(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.FAQ_QUESTION_3)).click()

    def click_faq_question_4(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.FAQ_QUESTION_4)).click()

    def click_faq_question_5(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.FAQ_QUESTION_5)).click()

    def click_faq_question_6(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.FAQ_QUESTION_6)).click()

    def click_faq_question_7(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.FAQ_QUESTION_7)).click()

    def click_faq_question_8(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.FAQ_QUESTION_8)).click()

    # === ПОЛУЧЕНИЕ ТЕКСТА ОТВЕТОВ ===
    
    def get_faq_answer_1(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_ANSWER_1)).text

    def get_faq_answer_2(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_ANSWER_2)).text

    def get_faq_answer_3(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_ANSWER_3)).text

    def get_faq_answer_4(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_ANSWER_4)).text

    def get_faq_answer_5(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_ANSWER_5)).text

    def get_faq_answer_6(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_ANSWER_6)).text

    def get_faq_answer_7(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_ANSWER_7)).text

    def get_faq_answer_8(self):
        return self.wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_ANSWER_8)).text