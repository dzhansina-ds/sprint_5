from selenium import webdriver
from selenium.webdriver.common.by import By

class SBLocators():
    ENTER_TO_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']") # кнопка Войти в аккаунт
    LOGIN_FIELD  = (By.XPATH, ".//input[@name='name']") # поле ввода логина
    PASSWORD_FIELD = (By.XPATH, ".//h2[text()='Вход']/..//input[@type='password']") # поле ввода пароля 
    ENTER_BUTTON = (By.XPATH, ".//button[text()='Войти']") # кнопка Войти
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']") # кнопка Личный кабинет
    REGISTRATION_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']") # кнопка Регистрация 
    REGISTRATION_NAME_FIELD = (By.XPATH, ".//*[text()='Имя']/../input") # поле ввода имени при регистрации
    REGISTRATION_LOGIN_FIELD = (By.XPATH, ".//*[text()='Email']/../input") # поле ввода логина при регистрации
    REGISTRATION_PASSWORD_FIELD = (By.XPATH, ".//input[@type='password']") # поле ввода пароля при регистрации
    REGISTRATION_LINK = (By.XPATH, ".//a[text()='Зарегистрироваться']") # кликабельная надпись Зарегистрироваться
    RECOVERY_PASSWORD_LINK = (By.XPATH, ".//a[text()='Восстановить пароль']") # кликабельная надпись Восстановить пароль
    MAKE_ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']") # кнопка Оформить заказ
    SAUCES_SECTION = (By.XPATH, ".//span[text()='Соусы']/..") # раздел Соусы
    FILLINGS_SECTION = (By.XPATH, ".//span[text()='Начинки']/..") # раздел Начинки
    BUNS_SECTION = (By.XPATH, ".//span[text()='Булки']/..") # раздел Булки
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']") # кнопка Конструктор
    EXIT_BUTTON = (By.XPATH, ".//button[text()='Выход']") # кнопка Выход
    ENTER_LINK = (By.XPATH, ".//a[text()='Войти']") # кликабельная надпись Войти
    LOGO = (By.CSS_SELECTOR, "header a[href='/']") # логотип StellarBurgers на главной странице
    WRONG_PASSWORD_MESSAGE = (By.XPATH, ".//p[text()='Некорректный пароль']") # надпись Некорректный пароль
    SAVE_BUTTON = (By.XPATH, ".//button[text()='Сохранить']") # кнопка Сохранить
    SAUCES_HEADER = (By.XPATH, ".//h2[text()='Соусы']") # заголовок Соусы
    FILLINGS_HEADER = (By.XPATH, ".//h2[text()='Начинки']") # заголовок Начинки
    BUNS_HEADER = (By.XPATH, ".//h2[text()='Булки']") # заголовок Булки
