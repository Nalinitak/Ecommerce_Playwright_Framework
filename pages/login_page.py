from playwright.sync_api import Page
import allure

class LoginPage:

    def __init__(self, page: Page):
        self.page = page

        # Store username, password and login button locators
        self.username = page.get_by_role("textbox", name="Username")
        self.password = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_button = page.get_by_role("button", name="Logout")
        self.sort_dropdown = page.get_by_role("combobox", name="Sort products")
        
        
        
        

       
       
         # Inventory locators
        
        # self.products = page.get_by_text("Products", exact=True)
        # self.inventory_teams = page.locator(".inventory_item")
        
        # Error message locator using the data-test attribute we found by inspecting!
        self.error_message = page.locator('[data-test="error"]')
         
       

    # Receive username from test_login.py
    @allure.step("Enter username:")
    def enter_username(self, username:str):
        self.username.fill(username)

    # Receive password from test_login.py
    @allure.step("Enter password")
    def enter_password(self, password):
        self.password.fill(password)

    # Click login button
    allure.step("Click on the Login button")
    def click_login(self):
        self.login_button.click()
    
    def get_error_message(self)->str:
        return self.error_message.inner_text()
    
    def click_menu(self):
        self.menu_button.click()
    
    def click_logout(self):
        self.logout_button.click()    