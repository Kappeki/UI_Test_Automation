from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%H:%M:%S"
)

logging.info("Starting EdgeDriver setup...")
driver = webdriver.Edge()

try:
    logging.info("Opening checkboxes page...")
    driver.get("https://demoqa.com/checkbox")

    # --- Locate both the visual span and the real input ---
    visible_checkbox = driver.find_element(By.CSS_SELECTOR, ".rct-checkbox")
    real_checkbox = driver.find_element(By.ID, "tree-node-home")

    logging.info(f"Visible: {visible_checkbox.is_displayed()}")
    logging.info(f"Enabled: {visible_checkbox.is_enabled()}")
    logging.info(f"Initially selected: {real_checkbox.is_selected()}")

    # Scroll to view
    driver.execute_script("arguments[0].scrollIntoView(true);", visible_checkbox)
    time.sleep(1)

    # Click the visible checkbox
    visible_checkbox.click()
    time.sleep(1)

    # Check real checkbox state now
    logging.info(f"After click selected: {real_checkbox.is_selected()}")

    # Assertions
    assert visible_checkbox.is_displayed(), "Checkbox not visible!"
    assert visible_checkbox.is_enabled(), "Checkbox not enabled!"
    assert real_checkbox.is_selected(), "Checkbox not selected after clicking!"

    logging.info("✅ Checkbox visibility, enablement, and selection verified successfully!")

except AssertionError as e:
    logging.error(f"Test failed: {e}")

except Exception as e:
    logging.exception("Unexpected error occurred during the test.")

finally:
    logging.info("Closing browser...")
    driver.quit()
    logging.info("✅ EdgeDriver test completed successfully.")
