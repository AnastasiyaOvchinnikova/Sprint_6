import pytest
import allure
from pages.main_page import MainPage
from test_data import EXPECTED_ANSWERS, FAQ_QUESTIONS_DATA


class TestFaq:
    """Тесты для выпадающего списка 'Вопросы о важном'"""

    @pytest.mark.parametrize("index, title, description", FAQ_QUESTIONS_DATA)
    @allure.title("{title}")
    @allure.description("{description}")
    def test_faq_question(self, driver, index, title, description):
        main_page = MainPage(driver)
        main_page.close_cookie_banner()
        main_page.click_faq_question(index)
        assert main_page.get_faq_answer(index) == EXPECTED_ANSWERS[index]