from selenium import webdriver
import time
#Create object named driver in which class named Chrome is called from webdriver module of selenium package.
driver = webdriver.Chrome() 
# driver.get("https://github.com/Simranritgithub") #Open the URL in the browser
# driver.maximize_window()
# print(driver.title)
try:
  driver.get("https://github.com/Simranritgithub")
  assert driver.current_url == "https://github.com/Simranritgithub",("URL is not correct")
  driver.maximize_window()
  print(driver.title)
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
except AssertionError as e:
  print(e)
 
time.sleep(2) #Wait for 2 seconds
