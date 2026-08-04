import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait

#Test data

test_data=[
    ("student","Password123"),
    ("student","Test123"),
    ("admin","Password123")
]


@pytest.mark.parametrize("username,password", test_data)
def test_login(driver,username,password):

    driver.get("https://practicetestautomation.com/")

    wait = WebDriverWait(driver,10)

    wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys(username)

    wait.until(EC.visibility_of_element_located((By.ID,"password"))).send_keys(password)
    wait.until(EC.element_to_be_clickable((By.ID, "submit"))).click()
    print(f"Executed with username: {username} Password: {password}" )