from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()

browser.get('https://inventwithpython.com/')

elems = browser.find_elements(By.CSS_SELECTOR, 'a[href="/3e/chapter0.html"]')

print(len(elems))
