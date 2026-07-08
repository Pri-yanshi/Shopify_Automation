from selenium.webdriver.common.by import By
class Search:
    def __init__(self,driver):
        self.driver=driver

    def click_search(self):
        self.driver.find_element(By.CSS_SELECTOR, "div[class*='seven columns'] a[href='/search']").click()
