from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium_stealth import stealth
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
import pandas as pd
import time
import os


URL = "https://coinmarketcap.com/"
FILE_NAME = "crypto_prices.csv"
NUM_COINS = 10
HEADLESS_MODE = False


chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--ignore-certificate-errors")
chrome_options.add_argument("--disable-gpu")

if HEADLESS_MODE:
    chrome_options.add_argument("--headless=new")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

# Apply stealth settings to mask automation
stealth(driver,
        languages=["en-US", "en"],
        vendor="Google Inc.",
        platform="Win32",
        webgl_vendor="Intel Inc.",
        renderer="Intel Iris OpenGL Engine",
        fix_hairline=True
        )


print("Accessing CoinMarketCap website...")
driver.get(URL)

try:
    WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "table tbody tr"))
    )
    time.sleep(4)
except Exception as e:
    print("Error loading page:", e)
    driver.quit()
    exit()


driver.execute_script("window.scrollTo(0, 600);")
time.sleep(2)

rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
print(f"Found {len(rows)} cryptocurrencies listed.")

crypto_list = []

for i, row in enumerate(rows[:NUM_COINS], start=1):
    try:
        cells = row.find_elements(By.TAG_NAME, "td")
        if len(cells) >= 8:
            full_name = cells[2].text.split('\n')
            coin_name = full_name[0]
            coin_symbol = full_name[1] if len(full_name) > 1 else ''
            coin_price = cells[3].text
            coin_change = cells[4].text
            coin_cap = cells[7].text

            crypto_list.append({
                "Name": coin_name,
                "Symbol": coin_symbol,
                "Price": coin_price,
                "24h Change": coin_change,
                "Market Cap": coin_cap,
                "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
    except Exception as err:
        print(f"Skipping row {i} due to error: {err}")
        continue


df = pd.DataFrame(crypto_list)
print(df)

if not df.empty:
    file_exists = os.path.exists(FILE_NAME)
    df.to_csv(FILE_NAME, mode='a', index=False, header=not file_exists)
    print(f"\nData successfully saved to '{FILE_NAME}'")
else:
    print("No data extracted — try again or adjust wait time.")


driver.quit()
