import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.config import BASE_URL, PASSWORD, USERNAME


#without using fixture from conftest.py

# def test_Login_positive(page:Page):
    
#     page.goto(BASE_URL)
#     login = LoginPage(page)
#     login.enter_username(USERNAME)
#     page.wait_for_timeout(1000)  # Wait for 1 second before entering the password
#     login.enter_password(PASSWORD)
#     page.wait_for_timeout(1000)  # Wait for 1 second before clicking the login button
#     login.click_login()
#     page.wait_for_timeout(2000)  # Wait for 2 seconds after clicking the login button
#       # Adjust the URL to match the expected post-login page
    
    
    
#with using fixture from conftest.py
def test_Login_positive(page: Page, login_page: LoginPage, inventory_page: InventoryPage):
    page.goto(BASE_URL)
    login_page.enter_username(USERNAME)
    # page.wait_for_timeout(1000)  # Wait for 1 second before entering the password
    login_page.enter_password(PASSWORD)
    # page.wait_for_timeout(1000)  # Wait for 1 second before clicking the login button
    login_page.click_login()
    # page.wait_for_timeout(2000)  # Wait for 2 seconds after clicking the login button
     
     # Verify URL
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    
    # verify page title
    page_title = page.title()
    print("Title of the page is:", page_title)
    expect(page).to_have_title("Swag Labs")
    # print("Title of the page is:",title)
    #verify page have titale product
    expect(inventory_page.products).to_be_visible()
    
        
    #verify inventory item count 
    # inventory_teams_count = login_page.inventory_teams.count()
    # print("Inventory item count is:",inventory_teams_count)
    # count = expect(login_page.inventory_teams).to_have_count(6)
    # # 

@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("invalid_user", PASSWORD, "Epic sadface: Username and password do not match any user in this service"),
        (USERNAME, "wrong_password", "Epic sadface: Username and password do not match any user in this service"),
        ("", "", "Epic sadface: Username is required"),
        ("locked_out_user", PASSWORD, "Epic sadface: Sorry, this user has been locked out."),
    ],
)


def test_login_negative(page:Page, login_page:LoginPage, username, password, expected_error):
    page.goto(BASE_URL)
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()
    actual_error = login_page.get_error_message()
    print(f"\n--- DEBUG: Captured Error Message: '{actual_error}' ---")
    # print("Actual error message:", actual_error)
    # print("Expected error message:", expected_error)
    assert actual_error == expected_error

def test_logout(page:Page,login_page:LoginPage):
    page.goto(BASE_URL)
    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    
    # Click on the menu button
    login_page.click_menu()
    # page.wait_for_timeout(1000)  # Wait for 1 second before clicking the logout button
    
    # Click on the logout button
    login_page.click_logout()
    # page.wait_for_timeout(1000)  # Wait for 1 second after clicking the logout button
    # Verify that the user is redirected to the login page after logout
    expect(page).to_have_url(BASE_URL)