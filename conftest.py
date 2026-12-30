
# 1. Import pytest to use its fixture functionality
import pytest

# 2. Import LoginPage class from pages/login_page.py
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from playwright.sync_api import Page



# 3. Create a Pytest fixture named login_page
@pytest.fixture
def login_page(page):

    return LoginPage(page)

@pytest.fixture
def inventory_page(page):
    return InventoryPage(page)

@pytest.fixture
def cart_page(page):
    return CartPage(page)

@pytest.fixture
def checkout_page(page):
    return CheckoutPage(page)
#The mismatch is in the fixture: it returns the CheckoutPage class itself, not an instance, so the test arguments bind to the wrong parameters and omit postal_code.