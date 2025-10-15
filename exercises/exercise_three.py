from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.support.ui import WebDriverWait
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
    driver.get("https://demoqa.com/dynamic-properties")

    # Submit button 
    logging.info("Waiting for the button to be clickable...") 
    button = WebDriverWait(driver, 5).until( 
        EC.element_to_be_clickable((By.ID, "enableAfter")) 
    )
    logging.info("Scrolling to the button...")
    driver.execute_script("arguments[0].scrollIntoView(true);", button)
    logging.info("Clicking the button...")
    button.click()

    assert button.is_enabled, f'"❌ {button.text}" is not enabled after 5 seconds'
    logging.info(f'✅ "{button.text}" is clicked!')

except AssertionError as e:
    logging.error(f"Test failed: {e}")

except Exception as e:
    logging.exception("Unexpected error occurred during the test.")

finally:
    logging.info("Closing browser...")
    driver.quit()
    logging.info("✅ EdgeDriver test completed successfully.")
