from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
class Checkbox():
  checkbox = (By.CSS_SELECTOR,"input[type='checkbox']")
  button = (By.CSS_SELECTOR,"input[type='radio']")
  Hide=(By.CSS_SELECTOR,"input[placeholder='Hide/Show Example']")
  hide_button=(By.CSS_SELECTOR,"input[id='hide-textbox']")
  def __init__(self, driver):
    self.driver = driver
    self.wait=WebDriverWait(self.driver, 10)
    
  def click_checkbox2(self,value):
    try:
       checkboxes = self.wait.until(EC.visibility_of_all_elements_located(self.checkbox))
       for checkbox in checkboxes:
            if checkbox.get_attribute("value") == value:
              checkbox.click()
              assert checkbox.is_selected()
              print(f"Checkbox with value '{value}' clicked")
              break
    except Exception as e:
        print(f"Checkbox with value '{value}' not found")
  def radio_button(self,value):
    try:
       radio_buttons = self.wait.until(EC.visibility_of_all_elements_located(self.button))
       for radio_button in radio_buttons:
            if radio_button.get_attribute("value") == value:
              radio_button.click()
              assert radio_button.is_selected()
              print(f"Radio button with value '{value}' clicked")
              break
    except Exception as e:
        print(f"Radio button with value '{value}' not found")
  def hide_show(self):
    try:
       self.driver.execute_script("window.scrollTo(0, 500);")
       hide_show_field = self.wait.until(EC.visibility_of_element_located(self.Hide))
       assert  hide_show_field.is_displayed(),("Hide/Show field is not visible before clicking the button")
       hide_but = self.wait.until(EC.element_to_be_clickable(self.hide_button)).click()
       assert not hide_show_field.is_displayed(),("Hide/Show field is still visible after clicking the button")
       
    except Exception as e:
        print("Hide/Show field not found")

 