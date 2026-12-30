
# 1. Import pytest to use its fixture functionality
import pytest

# 2. Import LoginPage class from pages/login_page.py
from pages.login_page import LoginPage
from playwright.sync_api import Page


# 3. Create a Pytest fixture named login_page
@pytest.fixture
def login_page(page):

    # 4. 'page' is provided automatically by pytest-playwright.
    # It represents the browser tab (Playwright Page object).

    # 5. Pass the browser page to LoginPage class.
    # LoginPage object is created and returned to the test.
    return LoginPage(page)


# FLOW:
# test_login(login_page)
#       ↓
# Pytest finds login_page fixture
#       ↓
# Pytest provides the 'page' fixture
#       ↓
# LoginPage(page) creates a LoginPage object
#       ↓
# return sends the object to test_login()
#       ↓
# Test can use login_page.enter_username()
# login_page.enter_password()
# login_page.click_login()
