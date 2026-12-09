from selenium import webdriver
import time
#Create object named driver in which class named Chrome is called from webdriver module of selenium package.
driver = webdriver.Chrome() 
driver.get("https://github.com/Simranritgithub") #Open the URL in the browser
time.sleep(2) #Wait for 2 seconds
driver=webdriver.Edge()
driver.get("https://github.com/Simranritgithub") #Open the URL in the browser
time.sleep(2) #Wait for 2 seconds
