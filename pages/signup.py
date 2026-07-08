from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
class Signup:
    def __init__(self, driver):
        self.driver = driver
        self.driver.wait = WebDriverWait(self.driver, 20)

    def signup(self,fname,lname,email,password):
        sign = self.driver.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"div[class*='seven columns'] a[id='customer_register_link']")))
        sign.click()
        firstN=self.driver.wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id='first_name']")))
        firstN.send_keys(fname)
        self.driver.find_element(By.XPATH,"//input[@id='last_name']").send_keys(lname)
        self.driver.find_element(By.XPATH,"//input[@id='email']").send_keys(email)
        self.driver.find_element(By.XPATH,"//input[@id='password']").send_keys(password)
        self.driver.find_element(By.CSS_SELECTOR,"div.action_bottom input[value='Create']").click()
        time.sleep(10)
        # self.driver.execute_script("window.scrollTo(0,100)")
        # h=self.driver.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div[id='breadcrumb'] span[itemprop='title']")))
        # h.click()