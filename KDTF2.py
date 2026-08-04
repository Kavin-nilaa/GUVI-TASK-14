from openpyxl.reader.excel import load_workbook
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

workbook=load_workbook(r"/Users/kavinnilaaj/Downloads/KEYWORD.xlsx")
sheet=workbook["Sheet1"]

for row in range(2,sheet.max_row+1):
    keyword=sheet.cell(row,2).value
    value=sheet.cell(row,3).value

    if keyword == "open_browser":
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        wait = WebDriverWait(driver, 10)


    elif keyword == "enter_username":
        wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@name='username']"))).send_keys(value)

    elif keyword == "enter_password":
        wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@type='password']"))).send_keys(value)

    elif keyword == "click_login":
        wait.until(EC.element_to_be_clickable((By.TAG_NAME, "button"))).click()

    elif keyword=="close_browser":
        driver.close()

workbook.close()
print("Executed Successfully")



