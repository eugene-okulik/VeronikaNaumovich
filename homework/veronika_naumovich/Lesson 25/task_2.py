from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    yield chrome_driver
    chrome_driver.quit()


def test_task_2(driver):
    driver.set_window_size(1920, 1080)
    driver.get('https://demoqa.com/automation-practice-form')
    driver.execute_script("""
        document.querySelectorAll('#fixedban, footer').forEach(el => el.remove());
    """)
    wait = WebDriverWait(driver, 10)

    driver.find_element(By.ID, 'firstName').send_keys('Veronika')
    driver.find_element(By.ID, 'lastName').send_keys('Naumovich')
    driver.find_element(By.ID, 'userEmail').send_keys('veronika@test.com')
    driver.find_element(By.ID, 'userNumber').send_keys('9991234567')

    wait.until(
        EC.element_to_be_clickable((By.XPATH, '//label[@for="gender-radio-2"]'))
    ).click()

    dob = driver.find_element(By.ID, 'dateOfBirthInput')
    dob.click()
    dob.send_keys(Keys.COMMAND + 'a')
    dob.send_keys('10 May 1995')
    dob.send_keys(Keys.ENTER)

    subjects = driver.find_element(By.ID, 'subjectsInput')
    subjects.send_keys('Maths')

    maths_option = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[contains(@class, 'subjects-auto-complete__option') and normalize-space(text())='Maths']")
        )
    )
    maths_option.click()

    wait.until(
        EC.element_to_be_clickable((By.XPATH, '//label[@for="hobbies-checkbox-1"]'))
    ).click()

    driver.find_element(By.ID, 'currentAddress').send_keys('Minsk, Belarus')

    state_input = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '#state input'))
    )
    state_input.click()
    state_input.send_keys('NCR')
    state_option = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[contains(@class, '-option') and normalize-space(text())='NCR']")
        )
    )
    state_option.click()

    city_input = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '#city input'))
    )
    city_input.click()
    city_input.send_keys('Delhi')
    city_option = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[contains(@class, '-option') and normalize-space(text())='Delhi']")
        )
    )
    city_option.click()
    submit_button = wait.until(
        EC.presence_of_element_located((By.ID, 'submit'))
    )
    submit_button.click()

    modal_body = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '.modal-content'))
    )
    print(modal_body.text)
