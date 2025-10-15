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

correctUsername = "tomsmith"
correctPassword = "SuperSecretPassword!"
incorrectUsername = "dusan"
incorrectPassword = "test123"

logging.info("Starting EdgeDriver setup...")
driver = webdriver.Edge()

try:
    logging.info("Opening login page...")
    driver.get("https://the-internet.herokuapp.com/login")

    logging.info("Locating username, password, and login button elements...")
    inputUsername = driver.find_element(By.ID, "username")
    inputPassword = driver.find_element(By.ID, "password")
    buttonLogin = driver.find_element(By.XPATH, '//button[@type="submit"]')

    # --- Test 1: Invalid credentials ---
    logging.info("Testing login with INCORRECT credentials...")
    inputUsername.send_keys(incorrectUsername)
    inputPassword.send_keys(incorrectPassword)
    logging.info("Sending invalid credentials and submitting form...")
    driver.execute_script("arguments[0].scrollIntoView(true);", buttonLogin)
    buttonLogin.click()

    logging.info("Waiting for error message to appear...")
    alert = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.ID, "flash"))
    )
    logging.info(f"Alert text: {alert.text.strip()}")
    assert "is invalid!" in alert.text, f"❌ Login unexpectedly succeeded with invalid credentials!"
    logging.info("✅ Invalid login correctly produced an error message.")

    # --- Test 2: Valid credentials ---
    logging.info("Reloading login form for valid credentials test...")
    inputUsername = driver.find_element(By.ID, "username")
    inputPassword = driver.find_element(By.ID, "password")

    logging.info("Clearing input fields...")
    inputUsername.clear()
    inputPassword.clear()

    logging.info("Entering VALID credentials...")
    inputUsername.send_keys(correctUsername)
    inputPassword.send_keys(correctPassword)

    logging.info("Submitting form with valid credentials...")
    buttonLogin = driver.find_element(By.XPATH, '//button[@type="submit"]')
    driver.execute_script("arguments[0].scrollIntoView(true);", buttonLogin)
    buttonLogin.click()

    logging.info("Waiting for success message to appear...")
    alert = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.ID, "flash"))
    )
    logging.info(f"Alert text: {alert.text.strip()}")
    assert "You logged into a secure area!" in alert.text, f"❌ Login failed with correct credentials!"
    logging.info("✅ Valid login successfully navigated to secure area!")

except AssertionError as e:
    logging.error(f"Test failed: {e}")

except Exception as e:
    logging.exception("Unexpected error occurred during the test.")
finally:
    logging.info("Closing browser...")
    driver.quit()
    logging.info("✅ EdgeDriver test completed successfully.")
