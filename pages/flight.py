from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

class Flight():
  list= (By.CSS_SELECTOR,"li[class='ui-menu-item'] a")
  search= (By.CSS_SELECTOR,"input[id='autosuggest']")

  def __init__(self, driver):
    self.driver = driver
    self.wait=WebDriverWait(self.driver, 10)

  def click_search(self):
    try:
       self.wait.until(EC.visibility_of_element_located(self.search)).send_keys("ind")
       time.sleep(2)
    except Exception as e:
        print("Search field not found")

  def select_from_list(self, value):
    try:
        options = self.wait.until(EC.presence_of_all_elements_located(self.list))
        for option in options:
            if option.text == value:
                option.click()
                print(f"Option '{value}' selected")
                break
            assert option.text == value, f"Option '{value}' not found in the list"
    except Exception as e:
        print("Options not found")

