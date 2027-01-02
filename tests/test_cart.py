import pytest
from playwright.sync_api import Page, expect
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
        # 5. Verify cart URL
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    # page.wait_for_timeout(2000)
     # 3. Verify URL is cart page

    
    
  # Verify cart contains one product
    expect(cart_page.cart_item).to_have_count(1)

# Get item count after verification
    item_count = cart_page.get_cart_item_count()

    print("Cart count on cart page:", item_count)
     
    
    # Verify item count on cart page using your new cart_page method!
    # item_count = cart_page.get_cart_item_count()
    # # Verify cart contains one product
    # expect(cart_page.cart_item).to_have_count(1)
    
    # print("cart count on cart page :",item_count)
    # assert item_count == 1
    
    cart_page.click_checkout()
    # page.wait_for_timeout(2000)
    

    