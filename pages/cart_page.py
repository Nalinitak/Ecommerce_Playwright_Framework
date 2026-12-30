import allure
from playwright.sync_api import Page

class CartPage:
    def __init__(self,page:Page):
        self.page = page
        
#locator
        self.checkout_button =  page.get_by_role("button",name="Checkout")  
        self.cart_item =page.locator(".cart_item")
    
    @allure.step("Click on Checkout button from cart page")
    def click_checkout(self):
        self.checkout_button.click()
    
    
    #count card iteam
    @allure.step("Get total item count in the cart")
    def get_card_item_count(self)-> int:
        return self.cart_item.count()           