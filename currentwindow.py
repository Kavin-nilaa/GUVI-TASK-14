import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

#storing the parent window
parent_window=driver.current_window_handle

print("Parent Window Title ",driver.title)
#click open tab button
driver.find_element(By.ID,"opentab").click()

time.sleep(5)

#get all child window
windows=driver.window_handles

#switch to child window

for  window in windows:
     if window !=parent_window:
         driver.switch_to.window(window)
         break
print("Child Window Title ",driver.title)

time.sleep(3)

driver.close()
#driver.quit()
driver.switch_to.window(parent_window)
print("Parent Window Title ",driver.title)
time.sleep(5)