from selenium import webdriver
from selenium.webdriver.common.by import By
from locators import SBLocators
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from data import SBData

def test_switch_sections_success (driver):
    
    driver.find_element(*SBLocators.PERSONAL_ACCOUNT_BUTTON).click()
    driver.find_element(*SBLocators.LOGIN_FIELD).send_keys(SBData.email)
    driver.find_element(*SBLocators.PASSWORD_FIELD).send_keys(SBData.valid_password)
    driver.find_element(*SBLocators.ENTER_BUTTON).click()
    WebDriverWait(driver, 7).until(expected_conditions.visibility_of_element_located(SBLocators.MAKE_ORDER_BUTTON))
    driver.find_element(*SBLocators.SAUCES_SECTION).click()
    driver.find_element(*SBLocators.FILLINGS_SECTION).click()
    driver.find_element(*SBLocators.BUNS_SECTION).click()
    
    assert driver.find_element(*SBLocators.BUNS_SECTION)
    assert driver.find_element(*SBLocators.SAUCES_SECTION)
    assert driver.find_element(*SBLocators.FILLINGS_SECTION)
