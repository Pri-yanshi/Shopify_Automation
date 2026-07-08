from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time


class Login:
    def __init__(self,driver):
        self.driver = driver
        self.driver.wait = WebDriverWait(self.driver, 20)

    def login_page(self,email,password):
        login= self.driver.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div[class*='seven columns'] a[id='customer_login_link']")))
        login.click()
        self.driver.find_element(By.CSS_SELECTOR,"div#login_email input[id='customer_email']").send_keys(email)
        self.driver.find_element(By.CSS_SELECTOR,"div#login_password input[id='customer_password']").send_keys(password)
        self.driver.find_element(By.CSS_SELECTOR,"div.action_bottom input[value='Sign In']").click()
        try:
            error = WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "div.errors li")
                )
            )
            return error.text


        except Exception as e:
            print(e)
            # print(self.driver.page_source)
            return None

