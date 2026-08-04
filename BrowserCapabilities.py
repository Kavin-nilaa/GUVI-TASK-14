import time

from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
#options.add_argument('headless')
options.add_argument('--incognito')
#options.add_argument('--start-maximized')

#pref={ "profile.default_content_settings.notifications": 2 }
#options.add_experimental_option("pref", pref)

#options.set_capability("acceptInsecureCerts", True)

#selenium->Open website-->Selenium certificate is invalid->ignore warning->website will open


driver = webdriver.Chrome(options=options)
driver.get("https://google.com")

time.sleep(5)
