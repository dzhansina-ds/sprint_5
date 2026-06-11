from selenium import webdriver
from selenium.webdriver.common.by import By
from locators import SBLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import SBData

class TestButtonPersonalAccount:
    def test_button_personal_account_success(self,driver):
        driver.find_element(*SBLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*SBLocators.LOGIN_FIELD).send_keys(SBData.email)
        driver.find_element(*SBLocators.PASSWORD_FIELD).send_keys(SBData.valid_password)
        driver.find_element(*SBLocators.ENTER_BUTTON).click()
        driver.find_element(*SBLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 7).until(expected_conditions.visibility_of_element_located(SBLocators.SAVE_BUTTON))
        
        assert driver.find_element(*SBLocators.SAVE_BUTTON).is_displayed()