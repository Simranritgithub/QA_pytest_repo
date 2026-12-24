from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
class Order:
    search_order_locator = (By.XPATH, "//input[@placeholder='Search for Vegetables and Fruits']")
    products = (By.CSS_SELECTOR, "h4.product-name")
    Add_to_cart = (By.XPATH, "//div[@class='product'][.//h4[@class='product-name']]/div[@class='product-action']/button[normalize-space()='ADD TO CART']")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait=WebDriverWait(self.driver, 10)
    def search_order(self, order_name):
        self.wait.until(EC.element_to_be_clickable(self.search_order_locator)).send_keys(order_name)

    def validate_order(self, order_name):
        try:
            products = self.wait.until(EC.presence_of_all_elements_located(self.products))
            for product in products:
                if order_name in product.text:
                    results=self.driver.find_elements(*self.Add_to_cart)
                    count=len(results) 
                    
                    print(f"Product with name '{product.text}' is displayed")
            print(f"Add to cart displayed: {count}")
            for result in results:
                result.click()
            assert product.is_displayed(),("correct product is not displayed")
        except Exception as e:
            print(e,"product name not found")
        
    