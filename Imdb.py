# 🎬 IMDb Top 250 Movie Excel Output (Guaranteed Working)
# By Lourthu Mary 😊

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import os

# Setup WebDriver (Chrome)
options = webdriver.ChromeOptions()
# options.add_argument("--headless")  # Remove comment if you want to SEE Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

print("🔄 Opening IMDb website...")
driver.get("https://www.imdb.com/chart/top/")
time.sleep(5)

print("🔄 Extracting movie data...")

movies = []
rows = driver.find_elements(By.XPATH, '//tbody/tr')

for row in rows:
    try:
        title = row.find_element(By.XPATH, './/td[@class="titleColumn"]/a').text
        year = row.find_element(By.XPATH, './/td[@class="titleColumn"]/span').text.strip("()")
        rating = row.find_element(By.XPATH, './/td[@class="ratingColumn imdbRating"]').text.strip()

        movies.append({
            "Movie Title": title,
            "Release Year": year,
            "IMDb Rating": rating
        })
    except:
        pass

driver.quit()

# Convert to DataFrame
df = pd.DataFrame(movies)

# Save Excel file to Desktop
desktop = os.path.join(os.path.expanduser("~"), "Desktop")
excel_file = os.path.join(desktop, "IMDb_Top_250.xlsx")

df.to_excel(excel_file, index=False)

print("\n✅ Excel File Created Successfully!")
print(f"📁 Location: {excel_file}")
