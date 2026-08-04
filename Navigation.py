from selenium import webdriver
import time
driver = webdriver.Chrome()
driver.get('https://www.google.com/')
driver.maximize_window()
time.sleep(2)
driver.get('https://www.bing.com/')
time.sleep(2)
driver.back()
time.sleep(2)
driver.forward()
time.sleep(2)
driver.refresh()
time.sleep(5)


