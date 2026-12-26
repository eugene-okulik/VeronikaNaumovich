from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    yield chrome_driver
    chrome_driver.quit()


def test_dynamic_loading(driver):
    driver.get('https://the-internet.herokuapp.com/dynamic_loading/2')
    start_button = driver.find_element(By.CSS_SELECTOR, '#start > button')
    start_button.click()

    wait = WebDriverWait(driver, 10)
    finish_block = wait.until(
        EC.visibility_of_element_located((By.ID, 'finish'))
    )
    print(finish_block.text)
    assert finish_block.text == 'Hello World!'
