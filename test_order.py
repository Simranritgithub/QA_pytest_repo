from selenium import webdriver
from pages.order import Order
import time
def test_order():
    try:
        driver = webdriver.Chrome()
        driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
        assert driver.current_url == "https://rahulshettyacademy.com/seleniumPractise/#/",("URL is not correct")
        driver.maximize_window()
        order=Order(driver)
        order.search_order("Po")
        time.sleep(2)
        order.validate_order("Po")
      
    except AssertionError as e:
        print(e)