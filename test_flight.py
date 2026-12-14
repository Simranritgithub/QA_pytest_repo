from selenium import webdriver
import time
import os

from pages.flight import Flight
def test_flight():
  try:
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
    assert driver.current_url == "https://rahulshettyacademy.com/dropdownsPractise/",("URL is not correct")
    driver.maximize_window()
    flight=Flight(driver)
    flight.click_search()
    flight.select_from_list("India")
    
  except AssertionError as e:
    print(e)

