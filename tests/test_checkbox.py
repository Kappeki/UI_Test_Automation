from selenium.webdriver.common.by import By
import time
import logging

def test_checkbox_selection(driver):
    logging.info("Opening checkbox page...")
    driver.get("https://demoqa.com/checkbox")

    # Locate visible span (click target) and hidden input (real state)
    visible_checkbox = driver.find_element(By.CSS_SELECTOR, ".rct-checkbox")
    hidden_input = driver.find_element(By.ID, "tree-node-home")

    logging.info(f"Visible: {visible_checkbox.is_displayed()} | Enabled: {visible_checkbox.is_enabled()}")
    assert visible_checkbox.is_displayed(), "❌ Checkbox not visible."
    assert visible_checkbox.is_enabled(), "❌ Checkbox not enabled."

    driver.execute_script("arguments[0].scrollIntoView(true);", visible_checkbox)
    visible_checkbox.click()
    time.sleep(1)

    assert hidden_input.is_selected(), "❌ Checkbox not selected after clicking."
    logging.info("✅ Checkbox is visible, enabled, and selected correctly.")
