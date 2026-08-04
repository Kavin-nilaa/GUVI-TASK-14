import time
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.w3schools.com/html/html_tables.asp")

# content = driver.find_elements(By.XPATH,"//table[@id='customers']/tbody/tr")
country = driver.find_elements(By.XPATH,"//table[@id='customers']/tbody/tr[5]/td[2]")
for values in country:
    print(values.text)

