from selenium import webdriver
from selenium.webdriver.common.by import By
from locators import SBLocators
from selenium.webdriver.support import expected_conditions 
from selenium.webdriver.support.wait import WebDriverWait
from data import SBData
import pytest

class TestSections:
    @pytest.mark.parametrize('section, header_name', [(SBLocators.SAUCES_SECTION, SBLocators.SAUCES_HEADER), (SBLocators.FILLINGS_SECTION, SBLocators.FILLINGS_HEADER), (SBLocators.BUNS_SECTION, SBLocators.BUNS_HEADER)])
    def test_switch_sections_success(self, driver, section, header_name):
        driver.find_element(*SBLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*SBLocators.LOGIN_FIELD).send_keys(SBData.email)
        driver.find_element(*SBLocators.PASSWORD_FIELD).send_keys(SBData.valid_password)
        driver.find_element(*SBLocators.ENTER_BUTTON).click()
        WebDriverWait(driver, 7).until(expected_conditions.visibility_of_element_located(SBLocators.MAKE_ORDER_BUTTON))
        
        if section == SBLocators.BUNS_SECTION:
            driver.find_element(*SBLocators.SAUCES_SECTION).click()
            
        driver.find_element(*section).click()
        WebDriverWait(driver, 7).until(expected_conditions.visibility_of_element_located(header_name))
        
        assert driver.find_element(*header_name).is_displayed()
