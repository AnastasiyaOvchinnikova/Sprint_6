from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from locators.order_page_locators import OrderPageLocators


class OrderPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # === ТЕКСТОВЫЕ ПОЛЯ (простой ввод) ===
    def fill_name(self, name):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.NAME_FIELD)).send_keys(name)

    def fill_surname(self, surname):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.SURNAME_FIELD)).send_keys(surname)

    def fill_address(self, address):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.ADDRESS_FIELD)).send_keys(address)

    def fill_phone(self, phone):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.PHONE_FIELD)).send_keys(phone)

    def fill_comment(self, comment):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.COMMENT_FIELD)).send_keys(comment)

    # === ПОЛЕ С ВЫПАДАЮЩИМ СПИСКОМ (МЕТРО) ===
    def select_metro(self, metro_station):
        """Выбор станции метро"""
        field = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.METRO_FIELD))
        field.click()
        field.send_keys(metro_station)
        
        # Ждём появления варианта в выпадающем списке и кликаем
        station = (By.XPATH, f"//div[text()='{metro_station}']")
        self.wait.until(EC.visibility_of_element_located(station))
        self.wait.until(EC.element_to_be_clickable(station)).click()

    # === ПОЛЕ С КАЛЕНДАРЁМ (ДАТА) ===
    def fill_date(self, date):
        """Ввод даты и закрытие календаря"""
        date_field = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.DATE_FIELD))
        date_field.click()
        date_field.clear()
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)  # закрываем календарь

    # === ВЫПАДАЮЩИЙ СПИСОК (СРОК АРЕНДЫ) ===
    def select_rental_period(self, period):
        """Выбор срока аренды из выпадающего списка"""
        # Клик по полю, чтобы открыть список
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENTAL_PERIOD)).click()
        
        # Выбор нужного варианта
        period_option = (By.XPATH, f"//div[text()='{period}']")
        self.wait.until(EC.element_to_be_clickable(period_option)).click()

    # === ЧЕКБОКСЫ (ЦВЕТ) ===
    def select_color(self, color):
        """color: "black" - чёрный, "grey" - серый"""
        if color == "black":
            self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CHECKBOX_BLACK)).click()
        else:
            self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CHECKBOX_GREY)).click()

    # === КНОПКИ ===
    def click_next(self):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.NEXT_BUTTON)).click()

    def click_order(self):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.ORDER_BUTTON)).click()

    def confirm_order(self):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_YES_BUTTON)).click()

    def is_success_modal_displayed(self):
        return self.wait.until(EC.visibility_of_element_located(OrderPageLocators.SUCCESS_MESSAGE)).is_displayed()
