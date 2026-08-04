import time
from selenium import webdriver

def test_first_program():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.flipkart.com/")
    assert driver.title == "Flipkart"
    assert driver.current_url == "https://www.flipkart.com/"
    time.sleep(5)
    driver.quit()

def test_second_program():
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.get("https://www.amazon.com")
    assert driver.title == "Amazon"
    assert driver.current_url == "https://www.amazon.com"
    time.sleep(5)
    driver.quit()