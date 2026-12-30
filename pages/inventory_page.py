import allure
from playwright.sync_api import Page

class InventoryPage:
     
    def __init__(self,page:Page):
        self.page = page
         
         #locator 
        self.title = page.get_by_title("Swag Labs")
        self.sort_dropdown = page.get_by_role("combobox", name="Sort products")
        # self.sort_dropdown = page.locator('[data-test="product-sort-container"]')
        self.products = page.get_by_text("Products", exact=True)
        self.inventory_teams = page.locator(".inventory_item")
        # shoping cartlocator
        self.shopping_cart = page.locator('[data-test="shopping-cart-link"]')
         
         #shoping card number locator
        self.shopping_cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        
    @allure.step("Get total inventory item count")
    def get_inventory_iteam_count(self)->int:
        return self.inventory_teams.count() 
    
    @allure.step("Sort products by option:")    
    def get_sort_dropdown_options(self,options_value:str):
        self.sort_dropdown.select_option(value=options_value)
    
    # Add any product to cart parent locator
    @allure.step("Add product to cart")
    def add_product_to_cart(self,product_name:str):
        product_locator = self.inventory_teams.filter(has_text =product_name)    
   
            # Add any product to cart child locator
        add_button_locator = product_locator .get_by_role("button", name="Add to cart")  
    
        add_button_locator.click()
    
    @allure.step("Remove product from cart: {product_name}")
    def remove_product_from_cart(self,product_name:str):
        product_locator = self.inventory_teams.filter(has_text =product_name)    
   
            # Remove any product from cart child locator
        remove_button_locator = product_locator .get_by_role("button", name="Remove")  
    
        remove_button_locator.click()    
    
    @allure.step("Click on the shopping cart icon")
    def click_shopping_cart(self):
        self.shopping_cart.click()   
    
    @allure.step("Get shopping cart badge count")
    def get_shopping_card_badge_count(self)->str:
        return self.shopping_cart_badge.inner_text()