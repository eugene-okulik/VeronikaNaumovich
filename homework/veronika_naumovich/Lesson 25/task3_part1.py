from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    yield chrome_driver
    chrome_driver.quit()


def test_single_select(driver):
    driver.get('https://www.qa-practice.com/elements/select/single_select')
    select_element = driver.find_element(By.ID, 'id_choose_language')
    dropdown = Select(select_element)

    chosen_language = 'Python'
    dropdown.select_by_visible_text(chosen_language)

    submit_button = driver.find_element(By.NAME, 'submit')
    submit_button.click()

    wait = WebDriverWait(driver, 5)
    result = wait.until(
        EC.visibility_of_element_located((By.ID, 'result'))
    )
    print(result.text)
    assert chosen_language in result.text
