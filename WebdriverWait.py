from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/practice-test-login/")
wait=WebDriverWait(driver,20)

username = wait.until(EC.visibility_of_element_located((By.ID,"username")))
username.send_keys("student")
password = wait.until(EC.visibility_of_element_located((By.ID,"password")))
password.send_keys("Password123")
submit = wait.until(EC.presence_of_element_located((By.ID,"submit")))
submit.click()
wait.until(EC.url_contains("logged-in-successfully"))
time.sleep(5)