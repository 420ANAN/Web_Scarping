from bs4 import BeautifulSoup
import openpyxl
import os

# Step 1: Read the HTML file
with open("Amazon.html", "r", encoding="utf-8") as file:
    soup = BeautifulSoup(file, "html.parser")

# Step 2: Check if Excel file exists
file_name = "Amazon_Laptops.xlsx"

if os.path.exists(file_name):
    # Load existing workbook
    wb = openpyxl.load_workbook(file_name)
    ws = wb.active
else:
    # Create a new workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Amazon_Laptops"
    # Add headers
    ws.append(["Product_Name", "Product_Price", "Product_Reviews"])

# Step 3: Define the container class
TARGET_CLASS = (
    "puis-card-container s-card-container s-overflow-hidden aok-relative "
    "puis-include-content-margin puis puis-v2dedio7i062j12oa38qtc8evog "
    "s-latency-cf-section puis-card-border"
)

# Step 4: Loop through all product containers
for div in soup.find_all("div", class_=TARGET_CLASS, attrs={"data-cy": "asin-faceout-container"}):
    # Extract product details
    name_tag = div.find("span", class_="a-size-medium a-spacing-none a-color-base a-text-normal")
    price_tag = div.find("span", class_="a-price-whole")
    reviews_tag = div.find("span", class_="a-icon-alt")

    product_name = name_tag.get_text(strip=True) if name_tag else "N/A"
    product_price = price_tag.get_text(strip=True) if price_tag else "N/A"
    product_reviews = reviews_tag.get_text(strip=True) if reviews_tag else "N/A"

    # Append to Excel
    ws.append([product_name, product_price, product_reviews])

# Step 5: Save workbook
wb.save(file_name)

print(f"Scraping complete! Data saved to {file_name}")
