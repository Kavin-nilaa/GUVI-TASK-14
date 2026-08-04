from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver =  webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

#Storing the current window as parent window
parent_window = driver.current_window_handle
print("Parent Window Title:", driver.title)
time.sleep(3)
driver.find_element(By.ID,"opentab").click()
time.sleep(5)

#to get all child windows

windows = driver.window_handles
for window in windows:
    if window!= parent_window:
        driver.switch_to.window(window)
        break
print("Child Window Title:", driver.title)
driver.close()
time.sleep(2)
driver.switch_to.window(parent_window)
print("Parent Window Title:", driver.title)
time.sleep(2)
driver.switch_to.new_window('window')
print("New window is opened")
time.sleep(3)
driver.switch_to.new_window('tab')
print("New tab is opened")
time.sleep(3)
