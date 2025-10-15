from selenium import webdriver
from selenium.webdriver.common.by import By
import logging

# --- Configure logging ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%H:%M:%S"
)

expected_outputs = {
    "Name": "Dusan Petrovic",
    "Email": "dusan@example.com",
    "Current Address ": "Adresa 123, 18000 Nis",
    "Permananet Address ": "DrugaAdr 012, 18100 Nis, TrecaAdresan 43A, 11000 Bg"
}

logging.info("Starting EdgeDriver setup...")
driver = webdriver.Edge()

try:
    logging.info("Opening form page...")
    driver.get("https://demoqa.com/text-box")

    # Full name input
    logging.info("Finding full name input using ID...")
    inputFullName = driver.find_element(By.ID, "userName")
    logging.info("Typing into full name input...")
    inputFullName.send_keys(expected_outputs.get("Name"))

    # Email input
    logging.info("Finding email input using XPATH...")
    inputEmail = driver.find_element(By.XPATH, '//input[@placeholder="name@example.com"]')
    logging.info("Typing into email input...")
    inputEmail.send_keys(expected_outputs.get("Email"))

    # CurrentAddress text area
    # Since both text areas share the same class "form-control"
    # Selenium will grab the 1st one from top to bottom
    # Which in this case is the text area for Current Address
    # This is just an example - using ID is better
    logging.info("Finding current address text area using CSS selector...")
    txtareaCurrentAddress = driver.find_element(By.CSS_SELECTOR, "textarea.form-control")
    logging.info("Typing into current address text area...")
    txtareaCurrentAddress.send_keys(expected_outputs.get("Current Address "))

    # PermanentAddress text area
    logging.info("Finding current address text area using XPATH...")
    txtareaPermanentAddress = driver.find_element(By.XPATH, '//textarea[@id="permanentAddress"]')
    logging.info("Typing into current address text area...")
    txtareaPermanentAddress.send_keys(expected_outputs.get("Permananet Address "))

    # Submit button
    logging.info("Finding the submit button...")
    btnSubmit = driver.find_element(By.ID, "submit")
    logging.info("Scrolling to submit button...")
    driver.execute_script("arguments[0].scrollIntoView(true);", btnSubmit)
    logging.info("Clicking the submit button...")
    btnSubmit.click()

    # Output paragraphs
    logging.info("Finding output paragraphs using XPATH... ")
    outputParagraphs = driver.find_elements(By.XPATH, '//p[@class="mb-1"]')
    
    for p in outputParagraphs:
        text = p.text
        if ":" not in text:
            continue  # skip lines that don’t follow key:value format
        
        key, value = text.split(":", 1)
        value = value.strip()

        expected_value = expected_outputs.get(key)
        assert expected_value == value, f"❌ {key} mismatch: expected '{expected_value}', got '{value}'"
        logging.info(f"✅ {key} is correct: {value}")
        
    logging.info("✅ All outputs are correct!\n")

except AssertionError as e:
    logging.error(f"Test failed: {e}")

except Exception as e:
    logging.exception("Unexpected error occurred during the test.")

finally:
    logging.info("Closing browser...")
    driver.quit()
    logging.info("✅ EdgeDriver test completed successfully.")
