from selenium import webdriver
from selenium.webdriver.common.by import By
from pages.alert import Alert
from pages.checkbox import Checkbox
import time
def test_alert():
  try:
    driver = webdriver.Edge()
    driver.get("https://rahulshettyacademy.com/AutomationPractice/")
    driver.maximize_window()
    alert = Alert(driver)
    alert.alert_handling("Simran")

    time.sleep(2) #Wait for 2 seconds
  except Exception as e:
    print(f"An error occurred: {e}")
  finally:
    driver.quit()