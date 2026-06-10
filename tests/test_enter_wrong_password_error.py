from selenium import webdriver
from selenium.webdriver.common.by import By
from locators import SBLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

def test_enter_wrong_password_error(driver):
    driver.find_element(*SBLocators.PERSONAL_ACCOUNT_BUTTON).click()
    driver.find_element(*SBLocators.LOGIN_FIELD).send_keys('gadjianar53000@yandex.ru')
    driver.find_element(*SBLocators.PASSWORD_FIELD).send_keys('1234')
    driver.find_element(*SBLocators.ENTER_BUTTON).click()
    WebDriverWait(driver, 7).until(expected_conditions.visibility_of_element_located(SBLocators.WRONG_PASSWORD_MESSAGE))

    assert driver.find_element(*SBLocators.WRONG_PASSWORD_MESSAGE).is_displayed()
    
    driver.quit()