import allure
from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        
        # Locators
        self.first_name_input = page.get_by_role('textbox', name='First Name')
        self.last_name_input = page.get_by_role('textbox', name='Last Name')
        self.postal_code_input = page.get_by_role('textbox', name='Zip/Postal Code')
        self.continue_button = page.get_by_role('button', name='Continue')
        self.cancel_button = page.get_by_role('button', name='Cancel')
            
        # Overview and confirmation locators
        self.finish_button = page.get_by_role('button', name='Finish')
        self.success_header = page.locator('[data-test="complete-header"]') # FIXED: Clean selector syntax
    
    # Customer info method (Single, clean definition!)
    @allure.step("Enter customer checkout information: First Name={first_name}, Last Name={last_name}, Zip={postal_code}")
    def enter_customer_info(self, first_name: str, last_name: str, postal_code: str):
        self.first_name_input.fill(first_name)  
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
    
    @allure.step("Click Continue on checkout information page")    
    def click_continue(self):
        self.continue_button.click()    
    
    
    @allure.step("Click Finish on checkout overview page")    
    def click_finish(self):
        self.finish_button.click()
    
    @allure.step("Get order success confirmation message text")
    def get_success_message(self) -> str:
        return self.success_header.inner_text()