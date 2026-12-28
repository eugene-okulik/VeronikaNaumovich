from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture()
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument(
        "--unsafely-treat-insecure-origin-as-secure=http://testshop.qa-practice.com"
    )
    chrome_driver = webdriver.Chrome(options=options)
    chrome_driver.maximize_window()
    yield chrome_driver
    chrome_driver.quit()


def test_add_desk_to_cart_from_new_tab(driver):
    wait = WebDriverWait(driver, 10)
    driver.get("http://testshop.qa-practice.com/")

    product_link = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/shop/customizable-desk-9']"))
    )
    ActionChains(driver).key_down(Keys.COMMAND).click(product_link).key_up(Keys.COMMAND).perform()

    tabs = driver.window_handles
    driver.switch_to.window(tabs[1])

    driver.find_element(By.ID, 'add_to_cart').click()

    continue_shopping_btn = wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, 'btn-secondary'))
    )
    continue_shopping_btn.click()
    wait.until(
        EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, 'sup.my_cart_quantity'), '1'
        )
    )

    driver.close()
    driver.switch_to.window(tabs[0])

    cart_link = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '/shop/cart')]"))
    )
    cart_link.click()

    cart_item = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h6[contains(text(), 'Customizable Desk')]"))
    )
    assert "Customizable Desk" in cart_item.text


def test_hover_and_add_to_cart_popup(driver):
    wait = WebDriverWait(driver, 10)
    driver.get("http://testshop.qa-practice.com/")
    first_product_img = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//a[@href='/shop/customizable-desk-9']//img")
        )
    )
    ActionChains(driver).move_to_element(first_product_img).perform()
    hover_cart_btn = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "div.o_wsale_product_btn a.btn-primary")
        )
    )
    hover_cart_btn.click()
    popup = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "div.modal.show .modal-content")
        )
    )
    assert "Customizable Desk" in popup.text
