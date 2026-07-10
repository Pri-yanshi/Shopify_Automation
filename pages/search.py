from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class Search:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(self.driver,5)

    def click_search(self,product):
        self.driver.find_element(By.CSS_SELECTOR, "div[class*='seven columns'] a[href='/search']").click()
        self.driver.find_element(By.ID,"search-field").send_keys(product)
        self.driver.find_element(By.ID,"search-field").send_keys(Keys.ENTER)

    def validate_search(self):
        # return self.wait.until(EC.visibility_of_element_located((By.XPATH,'//p[contains(text(),"No search performed")]'))).text
        try:
            return self.wait.until(EC.visibility_of_element_located((By.ID, "keyword"))).text

        except:
            return self.wait.until(EC.visibility_of_element_located((By.XPATH, "//p[contains(text(),'No search performed')]"))).text