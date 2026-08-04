import time
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

# driver.find_element(By.XPATH,"//input[@value='radio3']").click()
# time.sleep(2)
# dropdown = driver.find_element(By.ID,"dropdown-class-example")
# select = Select(dropdown)
# # select.select_by_value("option1")
# # select.select_by_index(2)
# select.select_by_visible_text("Option3")
# time.sleep(3)
# # select.deselect_by_visible_text("Option3")
# # time.sleep(5)

driver.find_element(By.ID,"autocomplete").send_keys("Ne")
time.sleep(3)

country = driver.find_elements(By.CSS_SELECTOR,"li.ui-menu-item")
for i in country:

    if i.text == "Netherlands":
        print(i.text)
        i.click()
        break
# driver.find_element(By.ID,"checkBoxOption1").click()

time.sleep(5)


