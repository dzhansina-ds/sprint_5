import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from locators import SBLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import SBData

class TestRegistration:
    def test_registration_new_user_success(self, driver, new_login):
        WebDriverWait(driver, 7).until(expected_conditions.element_to_be_clickable(SBLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        driver.find_element(*SBLocators.REGISTRATION_LINK).click()
        WebDriverWait(driver, 7).until(expected_conditions.visibility_of_element_located(SBLocators.REGISTRATION_NAME_FIELD))
        driver.find_element(*SBLocators.REGISTRATION_NAME_FIELD).send_keys(SBData.name)
        driver.find_element(*SBLocators.REGISTRATION_LOGIN_FIELD).send_keys(new_login)
        driver.find_element(*SBLocators.REGISTRATION_PASSWORD_FIELD).send_keys(SBData.valid_password)
        driver.find_element(*SBLocators.REGISTRATION_BUTTON).click()
        
        driver.button_enter = WebDriverWait(driver, 7).until(expected_conditions.element_to_be_clickable(SBLocators.ENTER_BUTTON))

        assert driver.button_enter.is_displayed()