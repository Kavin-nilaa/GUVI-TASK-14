import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#Test data

test_data=[
    ("student","Password123"),
    ("Admin","admin123"),
    ("Test","123")
]

driver=webdriver.Chrome()
driver.maximize_window()

for username,password in test_data:

    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    wait = WebDriverWait(driver, 10)

    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='username']"))).clear()
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='username']"))).send_keys(username)

    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@type='password']"))).clear()
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@type='password']"))).send_keys(password)

    wait.until(EC.element_to_be_clickable((By.TAG_NAME,"button"))).click()

    print("Username : ",username)
    print("Password : ",password)
    print("********************************")


driver.quit()


