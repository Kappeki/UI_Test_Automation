import pytest
from selenium import webdriver
import logging

@pytest.fixture
def driver():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%H:%M:%S"
    )

    logging.info("Starting EdgeDriver...")
    driver = webdriver.Edge()
    driver.maximize_window()

    yield driver  # provide the driver to the test

    logging.info("Closing EdgeDriver...")
    driver.quit()