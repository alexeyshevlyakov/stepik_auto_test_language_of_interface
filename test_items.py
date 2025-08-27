import time
from selenium.webdriver.common.by import By

def test_guest_should_see_add_to_basket_button_on_the_page(browser, link):
    browser.get(link)
    browser.find_element(By.CSS_SELECTOR, 'button.btn.btn-lg.btn-primary.btn-add-to-basket')
    #Пауза для визуального контроля результата
    time.sleep(5)