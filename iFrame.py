import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
# driver.get("https://www.leafground.com/frame.xhtml")
# time.sleep(4)
#
# frame1=driver.find_element(By.XPATH,"//iframe[@src='default.xhtml']")
# driver.switch_to.frame(frame1)
#
# driver.find_element(By.ID,"Click").click()
#
# time.sleep(10)
#
# driver.switch_to.default_content()

driver.get("https://www.leafground.com/frame.xhtml")
frame1 = driver.find_element(By.XPATH,"//iframe[@src='default.xhtml']")
driver.switch_to.frame(frame1)
driver.find_element(By.ID,"Click").click()
driver.switch_to.default_content()