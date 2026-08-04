from selenium import webdriver
import time
from datetime import datetime

# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.devtools.v146.css import SelectorList
# from selenium.webdriver.support.ui import Select
#
# from BrowserCapabilities import options

#
# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://www.google.com/")
# driver.get("https://www.bing.com/")
# print("Both Browser is opened")
# time.sleep(3)
# driver.back()
# time.sleep(3)
# print("back to google")
# driver.forward()
# time.sleep(3)
# print("back to bing")
# driver.refresh()
# print("Browser is refreshed")

# Locators
# driver = webdriver.Chrome()
# driver.get("https://practicetestautomation.com/practice-test-login/")
# driver.maximize_window()
# driver.find_element(By.ID,"username").send_keys("student")
# time.sleep(2)
# driver.find_element(By.NAME,"password").send_keys("Password123")
# time.sleep(2)
# driver.find_element(By.CLASS_NAME,"btn").click()
# header = driver.find_element(By.TAG_NAME, "h1")
# print(header.text)
# time.sleep(2)
# driver.find_element(By.PARTIAL_LINK_TEXT,"out").click()
# print("Logged out successfully")
# time.sleep(3)

#XPATH
# driver = webdriver.Chrome()
# driver.get("https://practicetestautomation.com/practice-test-login/")
# driver.maximize_window()
# driver.find_element(By.XPATH,'//input[@id="username"]').send_keys("student")
# driver.find_element(By.XPATH,'//input[@name="password"]').send_keys("Password123")
# driver.find_element(By.XPATH,'//button[text()="Submit"]').click()
# time.sleep(3)

# CSS Selector

# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://practicetestautomation.com/practice-test-login/")
# driver.find_element(By.CSS_SELECTOR,"#username",).send_keys("student")
# driver.find_element(By.CSS_SELECTOR,"input[name='password']").send_keys("Password123")
# driver.find_element(By.CSS_SELECTOR,".btn").click()
# print("Wohoooooo!!!!!!")

# Automating login page

# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://practicetestautomation.com/contact/")
# driver.find_element(By.ID,"wpforms-161-field_0").send_keys("Kavinnilaa")
# driver.find_element(By.NAME,"wpforms[fields][0][last]").send_keys("Giridharan")
# driver.find_element(By.XPATH,"//input[@type='email']").send_keys("test@gmail.com")
# driver.find_element(By.XPATH,"//textarea[@class='wpforms-field-medium wpforms-field-required']").send_keys("Testing this Page")
# time.sleep(3)
# frame1 = driver.find_element(By.XPATH,"//iframe[@title='reCAPTCHA']")
# driver.switch_to.frame(frame1)
# driver.find_element(By.CLASS_NAME,"recaptcha-checkbox-border").click()
# time.sleep(3)
# driver.switch_to.default_content()
# driver.find_element(By.CSS_SELECTOR,"#wpforms-submit-161").click()
# print("Logging in...")
# time.sleep(3)

#open new window
# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://practicetestautomation.com/contact/")
#
# parent_window = driver.current_window_handle
# time.sleep(3)
# #to open new window
#
# driver.switch_to.new_window("window")
# child_window = driver.current_window_handle
# driver.get('https://www.amazon.in')
# time.sleep(3)
# print("Child Window Title:", driver.title)
# time.sleep(3)
# driver.switch_to.window(parent_window)
# print(driver.title)

# "Child Window Title:",

# #open new tab
# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://practicetestautomation.com/contact/")
#
# parent_tab = driver.current_window_handle
# time.sleep(3)
# # to open a new tab
#
# driver.switch_to.new_window("tab")
# time.sleep(3)
# driver.get("https://www.amazon.in")
# time.sleep(3)
# print(driver.title)
# time.sleep(3)
#
# driver.switch_to.window(parent_tab)

#is_enabled, is_displayed
# is_displayed
# def verify(element, name):
#     assert element.is_enabled(),f"{name} is not enabled"
#     assert element.is_displayed(),f"{name} is not displayed"
#
# def login():
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     driver.get("https://practicetestautomation.com/practice-test-login/")
#
#     username = driver.find_element(By.ID,"username")
#     password = driver.find_element(By.ID,"password")
#     login = driver.find_element(By.ID, "submit")
#
#     verify(username,"Username Field")
#     verify(password,"Password Field")
#     verify(login,"Login Field")
#
#     username.send_keys("Student")
#     password.send_keys("Password")
#     login.click()
#
# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://rahulshettyacademy.com/AutomationPractice/")
#
# driver.find_element(By.XPATH,"//input[@value='radio3']").click()
# dropdown = driver.find_element(By.ID,"dropdown-class-example")
# dropdown.click()
# select = Select(dropdown)
# select.select_by_value("Position1")
#
#
# time.sleep(5)

#multiple window handle

# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://rahulshettyacademy.com/AutomationPractice/")

# driver.find_element(By.ID,"openwindow").click()
# time.sleep(5)
#
# parent_window = driver.current_window_handle
# print("Parent Window: ", driver.title)
#
# windows = driver.window_handles
#
# for window in windows:
#     if window!= parent_window:
#         driver.switch_to.window(window)
#         break
# print("Child Window: ", driver.title)
# time.sleep(5)
# driver.switch_to.window(parent_window)
# driver.quit()

# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("http://seleniumpractise.blogspot.com/2016/08/how-to-handle-calendar-in-selenium.html")
# time.sleep(3)
#
# date = driver.find_element(By.ID,"datepicker")
# date.click()
# time.sleep(3)
# # date.send_keys("12/12/2025")
# # time.sleep(3)
# #
# # date.clear()
# # time.sleep(3)
# # date.send_keys("09/04/1999")
# # time.sleep(3)
# # driver.find_element(By.XPATH,"//a[text()=15]").click()
# # time.sleep(3)
# driver.find_element(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr[2]/td[5]/a").click()
# time.sleep(5)
# driver.quit()

# driver=webdriver.Chrome()
#
# driver.get("http://seleniumpractise.blogspot.com/2016/08/how-to-handle-calendar-in-selenium.html")
# driver.maximize_window()
#
# date=driver.find_element(By.ID,"datepicker")
# #date.clear()
# #passing date directly using sendKeys
# #date.send_keys("06/21/2000")
# date.click()
# time.sleep(3)
# #by xpath
# #driver.find_element(By.XPATH,"//a[text()='18']").click()
# driver.find_element(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr[3]/td[4]/a").click()
# time.sleep(2)


# kll = webdriver.ChromeOptions()
# kll.add_argument("--start-maximized")
# driver = webdriver.Chrome(options = kll)
# driver.get("https://google.com")
# time.sleep(5)


# driver.get('https://www.amazon.in/')

driver = webdriver.Chrome()
driver.get("https://artoftesting.com/samplesiteforselenium")
driver.maximize_window()
time.sleep(3)
driver.execute_script("window.scrollBy(0,600)")
time.sleep(6)
# driver.save_screenshot("samplesiteforselenium.png")
# driver.save_screenshot(r"/Users/kavinnilaaj/Desktop/Screenshot/image.png")
filename = datetime.now().strftime("%Y%m%d%H%M%S") + ".png"
driver.save_screenshot(r"/Users/kavinnilaaj/Desktop/Screenshot/" + filename)
# check_box = driver.find_element(By.CLASS_NAME,"Automation")
# if check_box.is_enabled() and check_box.is_displayed() and not check_box.is_selected():
#     check_box.click()
#     print("check box is clicked")
# else:
#     print("check box is not clickable")
























