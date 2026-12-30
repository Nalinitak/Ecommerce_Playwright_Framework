import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
from pages.login_page import LoginPage
from utils.config import BASE_URL, PASSWORD, USERNAME
from pages.inventory_page import InventoryPage

def test_dropdown_sorting(page:Page, login_page:LoginPage,inventory_page:InventoryPage):
    page.goto(BASE_URL)
    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    
    # Verify URL
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    
    # Verify page title
    expect(page).to_have_title("Swag Labs")
    
    # Verify page has title "Products"
    expect(inventory_page.products).to_be_visible()
    
    # Verify inventory item count
    inventory_item_count = inventory_page.get_inventory_iteam_count()
    print("Inventory item count is:", inventory_item_count)
    
    # Sort products by "Price (low to high)"
    inventory_page.get_sort_dropdown_options("lohi")
    # page.wait_for_timeout(2000)  # Wait for 2 seconds after sorting
    
    inventory_page.get_sort_dropdown_options("hilo")
    # page.wait_for_timeout(2000)  # Wait for 2 seconds after sorting 
    # Add assertions or checks to verify the sorting behavior if needed
    inventory_page.get_sort_dropdown_options("az")
    # page.wait_for_timeout(2000)  # Wait for 2 seconds after sorting
    
    inventory_page.get_sort_dropdown_options("za")
    # page.wait_for_timeout(2000)  # Wait for 2 seconds after sorting
    

    #   # 1. Add products to cart
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.add_product_to_cart("Sauce Labs Bike Light")
    inventory_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
    
    # 2. Capture and print the badge count (Should be "3")
    count_after_adding = inventory_page.get_shopping_card_badge_count()
    print("Shopping cart badge count after adding products:", count_after_adding)
    assert count_after_adding == "3"
    
    # page.wait_for_timeout(2000) 
    # Wait for 2 seconds after clicking the shopping cart
     # 3. Remove one item
    inventory_page.remove_product_from_cart("Sauce Labs Bike Light")
     # Wait for 2 seconds after removing from cart  
    
    inventory_page.get_shopping_card_badge_count()
    
    count_after_removing = inventory_page.get_shopping_card_badge_count()
    print("shopping cart count after removing iteam :",count_after_removing)
    assert count_after_removing == "2"
    
    # page.wait_for_timeout(2000) 
    
    # 5. Click on the shopping cart icon to navigate to the cart page\
    inventory_page.click_shopping_cart()
     
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    print(">>> Successfully navigated to the Cart page!")   
    
    # page.wait_for_timeout(2000)