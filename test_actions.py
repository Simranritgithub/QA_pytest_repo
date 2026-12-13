from dotenv import load_dotenv
from selenium import webdriver
import time
import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

GIT_USERNAME = os.getenv("GIT_USERNAME")
GIT_PASSWORD = os.getenv("GIT_PASSWORD")
COMPANY_NAME = os.getenv("Company")

from pages.git import GitHubRepo
#Create object named driver in which class named Chrome is called from webdriver module of selenium package.
driver = webdriver.Chrome() 
# driver.get("https://github.com/Simranritgithub") #Open the URL in the browser
# driver.maximize_window()
# print(driver.title)
try:
  driver.get("https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2FSimranritgithub")
  assert driver.current_url == "https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2FSimranritgithub",("URL is not correct")
  driver.maximize_window()
  print(driver.title)

  repo=GitHubRepo(driver)
  repo.username(GIT_USERNAME)
  repo.enter_password(GIT_PASSWORD)
  repo.click_signin()
  print("Login successful")
  repo.click_repositories()
  print("Repositories tab clicked successfully")

  repo.click_edit_profile()
  print("Edit profile tab clicked successfully")
  repo.enter_values(COMPANY_NAME)
  print("Values entered successfully")
  

except AssertionError as e:
  print(e)


time.sleep(2) #Wait for 2 seconds
#Edge Browser
driver=webdriver.Edge()
try:
  driver.get("https://github.com/Simranritgithub")
  assert driver.current_url == "https://github.com/Simranritgithub",("URL is not correct")
  driver.maximize_window()
  print(driver.title)
  repo=GitHubRepo(driver)
  repo.click_repositories()
  print("Repositories tab clicked successfully")
except AssertionError as e:
  print(e)
 
time.sleep(2) #Wait for 2 seconds

#Firefox Browser
driver=webdriver.Firefox()
try:
  driver.get("https://github.com/Simranritgithub")
  assert driver.current_url == "https://github.com/Simranritgithub",("URL is not correct")
  driver.maximize_window()
  print(driver.title) 
  repo=GitHubRepo(driver)
  repo.click_repositories()
  print("Repositories tab clicked successfully")
except AssertionError as e:
  print(e)
 
time.sleep(2)
driver.quit() #Wait for 2 seconds
