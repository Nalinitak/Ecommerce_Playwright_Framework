
# Import Page class from Playwright.
# Page is used for type hinting and represents a browser tab.
from playwright.sync_api import Page


# Create a class to store all Login Page locators and actions.
class LoginPage:

    # Constructor method (__init__)
    # It automatically executes when an object of LoginPage is created.
    # 'page' is received from the test or conftest.py fixture.
    def __init__(self, page: Page):

        # Store the received Playwright page object inside the class.
        # self.page can now be accessed by all methods in this class.
        self.page = page

        # ---------------- LOGIN PAGE LOCATORS ----------------

        # Locate the Username textbox using its accessible role and name.
        # Store the locator in self.username for reuse.
        self.username = page.get_by_role("textbox", name="Username")

        # Locate the Password textbox.
        self.password = page.get_by_role("textbox", name="Password")

        # Locate the Login button.
        self.login_button = page.get_by_role("button", name="Login")


        # ---------------- INVENTORY PAGE LOCATORS ----------------

        # Locate the Products heading on the inventory page.
        # exact=True means match only the exact text "Products".
        self.products = page.get_by_text("Products", exact=True)

        # Locate all inventory product containers.
        # CSS class selector is used here.
        self.inventory_teams = page.locator(".inventory_item")


    # ---------------- LOGIN PAGE ACTIONS ----------------

    # Method to enter username.
    # username is received as an argument from test_login.py.
    def enter_username(self, username: str):

        # Fill the username textbox with the received value.
        self.username.fill(username)


    # Method to enter password.
    # password is received as an argument from test_login.py.
    def enter_password(self, password: str):

        # Fill the password textbox with the received value.
        self.password.fill(password)


    # Method to click the Login button.
    def click_login(self):

        # Click the previously stored Login button locator.
        self.login_button.click()
