from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import load_workbook
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Read Excel
workbook = load_workbook(r"/Users/kavinnilaaj/Downloads/Login Data.xlsx")
sheet = workbook["Sheet1"]

driver = webdriver.Chrome()
driver.maximize_window()


# Read each row (skip header)
for row in range(2, sheet.max_row + 1):

   username = sheet.cell(row, 1).value
   password = sheet.cell(row, 2).value

   driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

   wait = WebDriverWait(driver, 10)

   username1 = wait.until(
       EC.visibility_of_element_located((By.XPATH, "//input[@name='username']"))
   )
   username1.clear()
   username1.send_keys(username)


   driver.find_element(By.XPATH, "//input[@type='password']").clear()
   driver.find_element(By.XPATH, "//input[@type='password']").send_keys(password)

   driver.find_element(By.TAG_NAME, "button").click()

   print(f"Executed with Username: {username}, Password: {password}")

driver.quit()
workbook.close()