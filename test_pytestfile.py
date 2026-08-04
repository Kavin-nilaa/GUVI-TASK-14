from selenium import webdriver

def test_flipkart():
    driver = webdriver.Chrome()
    driver.get("https://www.flipkart.com/")
    assert "Online" in driver.title
    assert "flipkart.com" in driver.current_url
    driver.quit()

def test_amazon():
    driver = webdriver.Edge()
    driver.get("https://www.amazon.com")
    #print (driver.title)
    assert "amazon.com" in driver.current_url
    driver.quit()

