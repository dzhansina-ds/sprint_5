import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from generator import generate_random_login



@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.get("https://stellarburgers.education-services.ru/")
    yield browser
    browser.quit()

@pytest.fixture
def new_login():
    return generate_random_login()