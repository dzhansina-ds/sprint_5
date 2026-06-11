from selenium import webdriver
from selenium.webdriver.common.by import By
from locators import SBLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import SBData

class TestButtonPasswordRecovery:
    def test_login_from_button_password_recovery (self,driver):
        driver.find_element(*SBLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*SBLocators.RECOVERY_PASSWORD_LINK).click()
        driver.find_element(*SBLocators.ENTER_LINK).click()
        driver.find_element(*SBLocators.LOGIN_FIELD).send_keys(SBData.email)
        driver.find_element(*SBLocators.PASSWORD_FIELD).send_keys(SBData.valid_password)
        driver.find_element(*SBLocators.ENTER_BUTTON).click()
        
        WebDriverWait(driver, 7).until(expected_conditions.visibility_of_element_located(SBLocators.MAKE_ORDER_BUTTON))
        
        assert driver.find_element(*SBLocators.MAKE_ORDER_BUTTON).is_displayed()