from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
class Alert():
  textbox = (By.CSS_SELECTOR,"#name")
  alert_button = (By.CSS_SELECTOR,"#alertbtn")


  def __init__(self, driver):
    self.driver = driver
    self.wait=WebDriverWait(self.driver, 10)
  def alert_handling(self,name):
    try:
       self.wait.until(EC.visibility_of_element_located(self.textbox)).send_keys(name)
       self.wait.until(EC.element_to_be_clickable(self.alert_button)).click()
       alert = self.driver.switch_to.alert
       alert_text = alert.text
       assert alert_text == f"Hello {name}, share this practice page and share your knowledge"
       print(f"Alert text: {alert_text}")
       alert.accept()
    except Exception as e:
        print("Alert not found")
