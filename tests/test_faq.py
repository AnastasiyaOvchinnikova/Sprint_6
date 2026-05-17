import pytest
import allure
from pages.main_page import MainPage
from test_data import EXPECTED_ANSWERS


class TestFaq:
    """Тесты для выпадающего списка 'Вопросы о важном'"""

    @allure.title("Проверка ответа на первый вопрос")
    @allure.description("Кликаем на вопрос 'Сколько это стоит? И как оплатить?' и проверяем, что открылся правильный ответ")
    def test_question_1(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question_1()
        assert main_page.get_faq_answer_1() == EXPECTED_ANSWERS[0]

    @allure.title("Проверка ответа на второй вопрос")
    @allure.description("Кликаем на вопрос 'Хочу сразу несколько самокатов! Так можно?' и проверяем, что открылся правильный ответ")
    def test_question_2(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question_2()
        assert main_page.get_faq_answer_2() == EXPECTED_ANSWERS[1]

    @allure.title("Проверка ответа на третий вопрос")
    @allure.description("Кликаем на вопрос 'Как рассчитывается время аренды?' и проверяем, что открылся правильный ответ")
    def test_question_3(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question_3()
        assert main_page.get_faq_answer_3() == EXPECTED_ANSWERS[2]

    @allure.title("Проверка ответа на четвёртый вопрос")
    @allure.description("Кликаем на вопрос 'Можно ли заказать самокат прямо на сегодня?' и проверяем, что открылся правильный ответ")
    def test_question_4(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question_4()
        assert main_page.get_faq_answer_4() == EXPECTED_ANSWERS[3]

    @allure.title("Проверка ответа на пятый вопрос")
    @allure.description("Кликаем на вопрос 'Можно ли продлить заказ или вернуть самокат?' и проверяем, что открылся правильный ответ")
    def test_question_5(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question_5()
        assert main_page.get_faq_answer_5() == EXPECTED_ANSWERS[4]

    @allure.title("Проверка ответа на шестой вопрос")
    @allure.description("Кликаем на вопрос 'А есть ли сейчас самокаты в наличии?' и проверяем, что открылся правильный ответ")
    def test_question_6(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question_6()
        assert main_page.get_faq_answer_6() == EXPECTED_ANSWERS[5]

    @allure.title("Проверка ответа на седьмой вопрос")
    @allure.description("Кликаем на вопрос 'Можно ли отменить заказ?' и проверяем, что открылся правильный ответ")
    def test_question_7(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question_7()
        assert main_page.get_faq_answer_7() == EXPECTED_ANSWERS[6]

    @allure.title("Проверка ответа на восьмой вопрос")
    @allure.description("Кликаем на вопрос 'Я живу за МКАД, привезёте?' и проверяем, что открылся правильный ответ")
    def test_question_8(self, driver):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question_8()
        assert main_page.get_faq_answer_8() == EXPECTED_ANSWERS[7]