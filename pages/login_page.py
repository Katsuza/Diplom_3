import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(),'Войти')]")

    @allure.step("Ввести email")
    def enter_email(self, email):
        self.type_text(self.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)

    @allure.step("Нажать кнопку «Войти»")
    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    @allure.step("Авторизоваться пользователем")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
        