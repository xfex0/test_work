#(Requests + BS4)


import requests
from bs4 import BeautifulSoup
import csv
import psycopg2

url = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# ---- Парсинг ----
title = soup.find("h1", class_="product__title").text.strip()
price = soup.find("span", class_="product-price__cost").text.strip()
code = soup.find("span", class_="product__code").text.strip()

# Фото
photos = [img["src"] for img in soup.select(".product-gallery__thumbs img")]

# Характеристики
chars = {}
for row in soup.select(".product-properties__item"):
    key = row.find("div", class_="product-properties__title").text.strip()
    value = row.find("div", class_="product-properties__value").text.strip()
    chars[key] = value

data = {
    "title": title,
    "price": price,
    "code": code,
    "photos": photos,
    "chars": chars
}

print(data)