from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#Keyword and Testdata

test_steps=[
    ("open_browser",""),
    ("enter_username","Admin"),
    ("enter_password","admin123"),
    ("click_login",""),
    ("close_browser","")
]

#execute the Keywords

for keyword,value in test_steps:

    if keyword == "open_browser":
        driver=webdriver.Chrome()
        driver.maximize_window()
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    elif keyword=="enter_username":

        wait = WebDriverWait(driver, 10)

        username1 = wait.until(
            EC.visibility_of_element_located((By.XPATH, "//input[@name='username']"))
        )
        username1.send_keys(value)

    elif keyword=="enter_password":
        driver.find_element(By.XPATH, "//input[@type='password']").send_keys(value)

    elif keyword=="click_login":
        driver.find_element(By.TAG_NAME, "button").click()

    elif keyword=="close_browser":
        driver.quit()

print("All the keywords are executed successfully")
