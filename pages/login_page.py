import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators as Locators


class LoginPage(BasePage):

    @allure.step("Ввести email")
    def enter_email(self, email):
        self.type_text(Locators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.type_text(Locators.PASSWORD_INPUT, password)

    @allure.step("Нажать кнопку «Войти»")
    def click_login(self):
        self.click(Locators.LOGIN_BUTTON)

    @allure.step("Авторизоваться пользователем")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
        