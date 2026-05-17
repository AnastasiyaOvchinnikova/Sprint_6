from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовый класс для всех Page Object страниц"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        """Найти элемент"""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator):
        """Найти все элементы"""
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def click(self, locator):
        """Кликнуть по элементу"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys(self, locator, text):
        """Ввести текст в элемент"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Получить текст элемента"""
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def is_displayed(self, locator):
        """Проверить, отображается ли элемент"""
        return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    def scroll_to_element(self, locator):
        """Скролл до элемента"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)