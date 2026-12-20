from selenium import webdriver
from selenium.webdriver.common.by import By
from pages.checkbox import Checkbox
import time
def test_checkbox():
  try:
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/AutomationPractice/")
    driver.maximize_window()
    checkbox = Checkbox(driver)
    checkbox.click_checkbox2("option2")
    checkbox.radio_button("radio2")
    checkbox.hide_show()
    time.sleep(2) #Wait for 2 seconds
  except Exception as e:
    print(f"An error occurred: {e}")
  finally:
    driver.quit()