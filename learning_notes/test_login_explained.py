
# Import Page and expect from Playwright.
from playwright.sync_api import Page, expect

# Import LoginPage class from pages/login_page.py.
from pages.login_page import LoginPage

# Import application credentials and URL from config.py.
from utils.config import USERNAME, PASSWORD, BASE_URL


# =====================================================
# POSITIVE LOGIN TEST CASE
# =====================================================

# page:Page
# page is provided automatically by pytest-playwright fixture.
# It represents the browser tab.

# login_page:LoginPage
# login_page is a custom fixture from conftest.py.
# It provides an object of the LoginPage class.

def test_Login_positive(page: Page, login_page: LoginPage):

    # Open the application URL in the browser.
    page.goto(BASE_URL)

    # Call the enter_username method from LoginPage class.
    # USERNAME value is passed from config.py.
    login_page.enter_username(USERNAME)

    # Call the enter_password method.
    # PASSWORD value is passed from config.py.
    login_page.enter_password(PASSWORD)

    # Call the click_login method to click Login button.
    login_page.click_login()


    # ---------------- VERIFICATION / ASSERTIONS ----------------

    # Verify that the browser navigated to the inventory page.
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Get the title of the current browser page.
    page_title = page.title()

    # Print the page title in the terminal.
    print("Title of the page is:", page_title)

    # Verify that the page title is Swag Labs.
    expect(page).to_have_title("Swag Labs")

    # Verify that the Products heading is visible.
    # products locator is already stored in login_page.py.
    expect(login_page.products).to_be_visible()

    # Count the number of inventory product elements.
    inventory_teams_count = login_page.inventory_teams.count()

    # Print the inventory item count in terminal.
    print("Inventory item count is:", inventory_teams_count)

    # Verify that exactly 6 inventory items are displayed.
    expect(login_page.inventory_teams).to_have_count(6)


# =====================================================
# NEGATIVE LOGIN TEST CASE
# =====================================================

def test_login_negative(page: Page, login_page: LoginPage):

    # Open the application.
    page.goto(BASE_URL)

    # Enter invalid username.
    login_page.enter_username("invalid_user")

    # Enter invalid password.
    login_page.enter_password("invalid_password")

    # Click Login button.
    login_page.click_login()

    # Verify that the page title is NOT Swag Labs.
    # This checks that the expected successful login page
    # has not been reached.
    expect(page).not_to_have_title("Swag Labs")
