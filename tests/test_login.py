from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

def test_login_form(driver):
    logging.info("Opening login page...")
    driver.get("https://the-internet.herokuapp.com/login")

    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")
    button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    # --- Invalid credentials ---
    logging.info("Testing login with invalid credentials...")
    username.send_keys("wronguser")
    password.send_keys("wrongpass")
    button.click()

    alert = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.ID, "flash"))
    )
    logging.info(f"Alert text: {alert.text.strip()}")
    assert "invalid" in alert.text, "❌ Expected invalid login message."

    # --- Valid credentials ---
    logging.info("Retesting with valid credentials...")
    driver.get("https://the-internet.herokuapp.com/login")

    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")
    button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    username.send_keys("tomsmith")
    password.send_keys("SuperSecretPassword!")
    button.click()

    alert = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.ID, "flash"))
    )
    logging.info(f"Alert text: {alert.text.strip()}")
    assert "You logged into a secure area!" in alert.text, "❌ Valid login failed."
    logging.info("✅ Login flow verified successfully!")
