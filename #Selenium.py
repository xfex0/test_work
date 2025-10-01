#Selenium


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://brain.com.ua/")

search_box = driver.find_element(By.XPATH, '//input[@name="search"]')
search_box.send_keys("Apple iPhone 15 128GB Black")
search_box.send_keys(Keys.RETURN)

time.sleep(3)
first_result = driver.find_element(By.XPATH, '//div[@class="product-card__title"]/a')
first_result.click()

time.sleep(2)
title = driver.find_element(By.XPATH, '//h1[@class="product__title"]').text
price = driver.find_element(By.XPATH, '//span[@class="product-price__cost"]').text
code = driver.find_element(By.XPATH, '//span[@class="product__code"]').text

print({
    "title": title,
    "price": price,
    "code": code
})
driver.quit()