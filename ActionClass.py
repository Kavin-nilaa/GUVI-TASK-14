import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://artoftesting.com/samplesiteforselenium")

actions = ActionChains(driver)

# menu = driver.find_element(By.XPATH,"//ul[@id='menu-artoftestingmenu']/li[4]/a")
# actions.move_to_element(menu).perform() # to hover the mouse
# time.sleep(5)
# driver.find_element(By.XPATH,"//li[@id='menu-item-313']/a").click()
# button = driver.find_element(By.ID,"dblClkBtn")
# actions.double_click(button).perform() #double clicking action

# right_click = driver.find_element(By.ID,"idOfButton")
# actions.context_click(right_click).perform() #to right click

source_image = driver.find_element(By.ID,"myImage")
target_area = driver.find_element(By.ID,"targetDiv")

actions.drag_and_drop(source_image,target_area).perform()


time.sleep(5)


