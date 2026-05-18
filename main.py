# Import libraries
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL & Setting headers
url = "https://books.toscrape.com/"
headers = {"User-Agent": "Mozilla/5.0"}

# Sending requests
response = requests.get(url, headers=headers)

# Cleaning HTML 
soup = BeautifulSoup(response.text, "html.parser")

# Scraping the products
products = soup.find_all("article", class_="product_pod")

# Creating empty list
final_data = []

# Loop
for product in products:

    try:
        name = product.h3.a["title"]

        price = product.find("p", class_="price_color").text

        # Intentionally error
        # price = product.find("p", class_="wrong_class").text
      
        rating = product.find("p", class_="star-rating")["class"][1]

        price = price.replace("Â£", "")

        price = float(price)

        final_data.append([name, price, rating])

    except:
        print("Skipped broken product")

print(final_data[:5])

# Dataframe
# df = pd.DataFrame(
#     final_data,

#     columns=["Name", "Price", "Rating"]
# )

# Saving
# df.to_csv("error_safe_books.csv", index=False)

print("\nData saved successfully 😎")