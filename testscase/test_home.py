import pytest
from pages.home import Home
from testdata.SignupData import signup_test_data
from testdata.loginData import login_test_data
from testdata.searchData import search_data


def test_home_page(url_details):
    home= Home(url_details)
    home.open_home_page()
    assert 'Sauce Demo' in home.driver.title
    home.about_page()
# Signup Page testing
@pytest.mark.parametrize(
    "firstname,lastname,email,password",
    signup_test_data
)
def test_sign_up_page(url_details,firstname,lastname,email,password):
    home= Home(url_details)
    home.open_home_page()
    home.sign_up(firstname,lastname,email,password)
# Signup Page End

# Login Page Testing
@pytest.mark.parametrize(
    "email,password",
    login_test_data
)
def test_login_page(url_details,email,password):
    home= Home(url_details)
    home.open_home_page()
    actual_er=home.login_p(email,password)
    # assert actual_er is not None, \
    #     "Expected an error message, but none was displayed."

    assert actual_er == "Incorrect email or password."

#Login Page End

# search_Page Start
@pytest.mark.parametrize("product",search_data)

def test_search_page(url_details,product):
    home2= Home(url_details)
    home2.open_home_page()
    search=home2.search_page()
    search.click_search(product)
    actual=search.validate_search()
    if product == "":
        assert "No search performed" in actual
    else:
        assert "No results found" or "Showing results for" in actual
        assert product in actual


#End Search_page

