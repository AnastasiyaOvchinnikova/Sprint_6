from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
import allure


class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    # === ТЕКСТОВЫЕ ПОЛЯ (простой ввод) ===
    @allure.step("Заполнить поле 'Имя' значением {name}")
    def fill_name(self, name):
        self.send_keys(OrderPageLocators.NAME_FIELD, name)

    @allure.step("Заполнить поле 'Фамилия' значением {surname}")
    def fill_surname(self, surname):
        self.send_keys(OrderPageLocators.SURNAME_FIELD, surname)

    @allure.step("Заполнить поле 'Адрес' значением {address}")
    def fill_address(self, address):
        self.send_keys(OrderPageLocators.ADDRESS_FIELD, address)

    @allure.step("Заполнить поле 'Телефон' значением {phone}")
    def fill_phone(self, phone):
        self.send_keys(OrderPageLocators.PHONE_FIELD, phone)

    @allure.step("Заполнить поле 'Комментарий' значением {comment}")
    def fill_comment(self, comment):
        self.send_keys(OrderPageLocators.COMMENT_FIELD, comment)

    # === ПОЛЕ С ВЫПАДАЮЩИМ СПИСКОМ (МЕТРО) ===
    @allure.step("Выбрать станцию метро: {metro_station}")
    def select_metro(self, metro_station):
        self.click(OrderPageLocators.METRO_FIELD)
        field = self.find_element(OrderPageLocators.METRO_FIELD)
        field.send_keys(metro_station)

        station = (By.XPATH, f"//div[text()='{metro_station}']")
        self.wait.until(EC.visibility_of_element_located(station))
        self.click(station)

    # === ПОЛЕ С КАЛЕНДАРЁМ (ДАТА) ===
    @allure.step("Заполнить поле 'Дата' значением {date}")
    def fill_date(self, date):
        self.click(OrderPageLocators.DATE_FIELD)
        date_field = self.find_element(OrderPageLocators.DATE_FIELD)
        date_field.clear()
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)

    # === ВЫПАДАЮЩИЙ СПИСОК (СРОК АРЕНДЫ) ===
    @allure.step("Выбрать срок аренды: {period}")
    def select_rental_period(self, period):
        self.click(OrderPageLocators.RENTAL_PERIOD)
        period_option = (By.XPATH, f"//div[text()='{period}']")
        self.click(period_option)

    # === ЧЕКБОКСЫ (ЦВЕТ) ===
    @allure.step("Выбрать цвет самоката: {color}")
    def select_color(self, color):
        if color == "black":
            self.click(OrderPageLocators.CHECKBOX_BLACK)
        else:
            self.click(OrderPageLocators.CHECKBOX_GREY)

    # === КНОПКИ ===
    @allure.step("Нажать кнопку 'Далее'")
    def click_next(self):
        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Нажать кнопку 'Заказать'")
    def click_order(self):
        self.click(OrderPageLocators.ORDER_BUTTON)

    @allure.step("Подтвердить заказ (кнопка 'Да')")
    def confirm_order(self):
        self.click(OrderPageLocators.CONFIRM_YES_BUTTON)

    @allure.step("Проверить, что появилось окно об успешном заказе")
    def is_success_modal_displayed(self):
        return self.is_displayed(OrderPageLocators.SUCCESS_MESSAGE)
