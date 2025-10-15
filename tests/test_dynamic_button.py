from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

def test_dynamic_button_enable(driver):
    logging.info("Opening dynamic properties page...")
    driver.get("https://demoqa.com/dynamic-properties")

    logging.info("Waiting for the button to become clickable...")
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    assert button.is_enabled(), "❌ Button did not become enabled after 5 seconds."

    logging.info("✅ Button is enabled and clickable.")
    driver.execute_script("arguments[0].scrollIntoView(true);", button)
    button.click()
