import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from config import BASE_URL


@pytest.fixture
def driver():
    """Фикстура драйвера для Firefox"""
    options = Options()
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    driver = webdriver.Firefox(options=options)
    driver.get(BASE_URL)
    yield driver
    driver.quit()