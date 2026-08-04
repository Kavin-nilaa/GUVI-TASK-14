import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

# driver.get("https://google.com")
driver.get("https://practice-automation.com/form-fields/")

driver.find_element(By.ID,"name-input").send_keys("Kavinnilaa")
driver.find_element(By.XPATH,"//input[@type='password']").send_keys('password')
driver.find_element(By.ID,'drink3').click()
time.sleep(3)
# driver.execute_script("window.scrollBy(20000, 0);")
# color = (driver.find_element(By.XPATH,"//input[@type='radio' and @value='Yellow']"))
# driver.execute_script("arguments[0].scrollIntoView({block: 'center']);", color)
# driver.execute_script("arguments[0].click();", color)
# time.sleep(3)
# color.click()

driver.execute_script("window.scrollBy(0,500)")
time.sleep(3)
color = driver.find_element(By.XPATH,"//input[@id='color3']")
color.click()

time.sleep(3)

dropdown = driver.find_element(By.XPATH,'//select[@name="automation"]')
select = Select(dropdown)
select.select_by_value('yes')
# driver.find_element(By.CSS_SELECTOR,'option[value="yes"]').click()

time.sleep(5)

