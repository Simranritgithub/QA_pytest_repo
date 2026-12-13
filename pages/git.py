from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time


class GitHubRepo:
    repositories = (By.XPATH, "//a[contains(@href,'?tab=repositories')]")
    users = (By.XPATH, "//input[@autocomplete='username']")
    password = (By.ID, "password")
    signin = (By.XPATH, "//input[@value='Sign in']")
    edit_profile = (By.XPATH, "//button[text()='Edit profile']")
    values = (By.XPATH, "//input[@value='Open to Work']")
    save = (By.XPATH, "//span[text()='Save']")
    cancel = (By.XPATH, "//span[text()='Cancel']")
    subrepo = (By.XPATH, "//a[normalize-space()='QA_pytest_repo']")
    def __init__(self, driver):
        self.driver = driver
        self.wait=WebDriverWait(self.driver, 10)
    def username(self, username):
        self.wait.until(EC.visibility_of_element_located(self.users)).send_keys(username)
    def enter_password(self, password):
        self.wait.until(EC.visibility_of_element_located(self.password)).send_keys(password)
    def click_signin(self):
        self.wait.until(EC.element_to_be_clickable(self.signin)).click()
    def click_repositories(self):
        self.wait.until(EC.element_to_be_clickable(self.repositories)).click()
       
    def click_edit_profile(self):
        self.wait.until(EC.element_to_be_clickable(self.edit_profile)).click()
        
        
        self.driver.execute_script("window.scrollTo(0, 500);")
    def enter_values(self,company_name):
        try:
            self.wait.until(EC.visibility_of_element_located(self.values)).clear()
            self.wait.until(EC.visibility_of_element_located(self.values)).send_keys(company_name)
            self.wait.until(EC.element_to_be_clickable(self.save)).click()
        except Exception as e:
            self.wait.until(EC.visibility_of_element_located(self.cancel)).click()
            print("cancel button clicked successfully")
            

    