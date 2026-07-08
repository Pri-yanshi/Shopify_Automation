from selenium.webdriver.common.by import By

from pages.login import Login
from pages.search import Search
from pages.signup import Signup


class Home:
    url='https://sauce-demo.myshopify.com/'
    def __init__(self, driver):
        self.driver=driver

    def open_home_page(self):
        self.driver.get(self.url)

    def about_page(self):
        self.driver.find_element(By.CSS_SELECTOR,"div[class*='seven columns'] a[href*='about-us']").click()
        # self.driver.find_element(By.XPATH,"//div[@class='wysiwyg']//strong[contains(text(),'This is a demo site')]").text()  #XPATH
        a=self.driver.find_element(By.CSS_SELECTOR,"div.wysiwyg strong").text
        assert 'This is a demo site created for' in a
        self.driver.find_element(By.CSS_SELECTOR, "div[id='breadcrumb'] span[itemprop='title']").click()

    def search_page(self):
        search=Search(self.driver)
        return search.click_search()

    def sign_up(self,firstname, lastname, email, password):
        sign=Signup(self.driver)
        return sign.signup(firstname, lastname, email, password)


    def login_p(self,email,password):
        login=Login(self.driver)
        return login.login_page(email,password)
