from selenium import webdriver
from selenium.webdriver.common.by import By
import logging

# --- Configure logging ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%H:%M:%S"
)

logging.info("Starting EdgeDriver setup...")
driver = webdriver.Edge()

try:
    logging.info("Opening page...")
    driver.get("https://www.w3schools.com/html/html_tables.asp")

    logging.info("Finding the table...")
    table = driver.find_element(By.ID, "customers")
    
    # All rows except the header row
    logging.info("Finding all rows inside the table (except the header row)...")
    rows = table.find_elements(By.XPATH, ".//tr[position()>1]")

    companies = []

    logging.info("Finding company names...")
    for row in rows:
        companies.append(row.find_element(By.XPATH, "./td[1]").text)
    
    # for company in companies:
    #     print(company)

    assert "Island Trading" in companies, "❌ 'Island Trading' not found in table!"
    logging.info("✅ 'Island Trading' found in the company list!")
    

except AssertionError as e:
    logging.error(f"Test failed: {e}")

except Exception as e:
    logging.exception("Unexpected error occurred during the test.")

finally:
    logging.info("Closing browser...")
    driver.quit()
    logging.info("✅ EdgeDriver test completed successfully.")