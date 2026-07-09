import pytest
from constants import BASE_URL, VALID_USERNAME, VALID_PASSWORD, EXPECTED_ERROR
from pages.login_page import LoginPage
from pages.logout_page import HomePage

def test_login_positive(page):
    
    """ Test that a valid user can log in successfully """
    
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    assert login_page.is_login_successful()
    home_page = HomePage(page)
    home_page.logout()

invalid_data = [
    ("Demouser", "abc123"),
    ("demouser_", "xyz"),
    ("demouser", "nananana"),
    ("demouser", "abc123"),  
]

@pytest.mark.parametrize("username,password", invalid_data)
def test_login_negative(page, username, password):
    
    """ Test that invalid credentials show the correct error message. """   
    
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(username, password)

    assert login_page.get_error_message() == EXPECTED_ERROR