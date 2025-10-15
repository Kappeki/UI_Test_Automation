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

    # Expected correct login credentials, but used incorrect login credentials
    logging.info("Testing login with INCORRECT credentials...")
    inputUsername.send_keys(incorrectPassword)
    inputPassword.send_keys(incorrectPassword)
    logging.info("Sending invalid credentials and submitting form...")
    driver.execute_script("arguments[0].scrollIntoView(true);", buttonLogin)
    buttonLogin.click()

    logging.info("Waiting for success message to appear...")
    alert = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.ID, "flash"))
    )
    logging.info(f"Alert text: {alert.text.strip()}")
    assert "You logged into a secure area!" in alert.text, f"❌ Login failed!"
    logging.info("✅ Valid login successfully navigated to secure area!")

except AssertionError as e:
    logging.error(f"Test failed: {e}")
    logging.error("Capturing screenshot...")
    driver.save_screenshot("C:\\Users\\DusanPetrovic\\Downloads\\UI_Test_Automation\\Screenshots\\login.png")

except Exception as e:
    logging.exception("Unexpected error occurred during the test.")

finally:
    logging.info("Closing browser...")
    driver.quit()
    logging.info("✅ EdgeDriver test completed successfully.")
