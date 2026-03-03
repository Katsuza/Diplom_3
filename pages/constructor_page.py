import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.constructor_page_locators import ConstructorPageLocators as Locators


class ConstructorPage(BasePage):

    def ingredient_by_name(self, name: str):
        return By.XPATH, Locators.INGREDIENT_BY_NAME.format(name=name)

    def ingredient_counter_by_name(self, name: str):
        return By.XPATH, Locators.INGREDIENT_COUNTER.format(name=name)
    

    @allure.step("Перейти во вкладку Лента заказов")
    def go_to_feed(self):
        self.click(Locators.FEED_BUTTON)

    @allure.step("Перейти во вкладку Конструктор")
    def go_to_constructor(self):
        self.click(Locators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать кнопку Войти")
    def click_login_button(self):
        self.click(Locators.LOGIN_BUTTON)

    @allure.step("Перейти в раздел Начинки")
    def go_to_fillings(self):
        self.click(Locators.FILLINGS_TAB)


    @allure.step("Добавить ингредиент {name}")
    def add_ingredient_to_constructor(self, name):
        self.drag_and_drop(self.ingredient_by_name(name), Locators.CONSTRUCTOR_AREA)

    @allure.step("Получить счётчик ингредиента {name}")
    def get_ingredient_counter(self, name):
        return int(self.get_text(self.ingredient_counter_by_name(name)))

    @allure.step("Открыть модальное окно ингредиента {name}")
    def open_ingredient_modal(self, name):
        self.click(self.ingredient_by_name(name))


    @allure.step("Оформить заказ")
    def place_order(self):
        self.click(Locators.PLACE_ORDER_BUTTON)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        self.wait_for_text_not_equal(Locators.ORDER_NUMBER, "9999")
        return self.get_text(Locators.ORDER_NUMBER)

    @allure.step("Проверить отображение модального окна заказа")
    def is_order_modal_displayed(self):
        return self.wait_for_visibility(Locators.ORDER_MODAL)

    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        self.wait_for_visibility(Locators.ORDER_MODAL)
        self.js_click(Locators.CLOSE_MODAL_BUTTON)
        self.wait_for_invisibility(Locators.MODAL_OVERLAY)

    @allure.step("Проверить закрытие модального окна")
    def is_modal_closed(self):
        return self.wait_for_invisibility(Locators.ORDER_MODAL)