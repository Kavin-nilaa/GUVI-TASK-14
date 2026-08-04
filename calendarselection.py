import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.get("http://seleniumpractise.blogspot.com/2016/08/how-to-handle-calendar-in-selenium.html")
driver.maximize_window()

date=driver.find_element(By.ID,"datepicker")
#date.clear()
#passing date directly using sendKeys
#date.send_keys("06/21/2000")
date.click()
time.sleep(3)
#by xpath
#driver.find_element(By.XPATH,"//a[text()='18']").click()
driver.find_element(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr[5]/td[3]/a").click()
time.sleep(2)



