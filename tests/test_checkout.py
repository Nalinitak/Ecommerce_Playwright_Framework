import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from utils.config import BASE_URL, PASSWORD, USERNAME

def test_checkout(page:Page,login_page:LoginPage,inventory_page:InventoryPage,cart_page:CartPage,checkout_page:CheckoutPage):
    page.goto(BASE_URL)
    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    # page.wait_for_timeout(2000)
    #add product
    
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.click_shopping_cart()
    # page.wait_for_timeout(2000)
    # go to card
    cart_page.click_checkout()
    
    #check out add customer details
    checkout_page.enter_customer_info("nalini", "tak", "41061")
    # page.wait_for_timeout(2000)
    checkout_page.click_continue()
     # finish
    checkout_page.click_finish()
    # check header
    sucess_massage= checkout_page.get_success_message()
    
    assert sucess_massage == "Thank you for your order!"
    
    
    
    
    