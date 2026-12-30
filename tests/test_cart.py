import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
from pages.login_page import LoginPage
from utils.config import BASE_URL, PASSWORD, USERNAME
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_cart_count(page:Page,login_page:LoginPage,inventory_page:InventoryPage,cart_page:CartPage):
    page.goto(BASE_URL)
   
    #log in
    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    
    #add product
    inventory_page.add_product_to_cart("Sauce Labs Backpack") 
    # page.wait_for_timeout(2000)
    inventory_page.click_shopping_cart()
    # page.wait_for_timeout(2000)
     # 3. Verify URL is cart page
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
     
    
    # Verify item count on cart page using your new cart_page method!
    item_count = cart_page.get_card_item_count()
    print("cart count on cart page :",item_count)
    assert item_count == 1
    
    cart_page.click_checkout()
    # page.wait_for_timeout(2000)
    

    