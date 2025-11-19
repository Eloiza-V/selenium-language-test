from selenium.webdriver.common.by import By
import time

def test_product_page_has_add_to_basket_button(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)

    time.sleep(30)   # Stepik требует для визуальной проверки языка

    button = browser.find_element(By.CSS_SELECTOR, ".btn-add-to-basket")
    assert button, "Add to basket button is not found!"
