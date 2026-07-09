from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pytest


@pytest.fixture(scope="function")
def url_details(request):
    ch_option = webdriver.ChromeOptions()
    ch_option.add_experimental_option('detach',True)
    ch_option.add_argument('--headless')
    ch_option.add_argument("--no-sandbox")
    ch_option.add_argument("--disable-dev-shm-usage")
    ch_option.add_argument("--window-size=1920,1080")
    driver=webdriver.Chrome(options=ch_option)
    driver.maximize_window()
    yield driver
    driver.close()


