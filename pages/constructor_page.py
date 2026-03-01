import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ConstructorPage(BasePage):

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")

    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(),'Войти')]")

    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")

    CONSTRUCTOR_AREA = (By.CLASS_NAME, "BurgerConstructor_basket__list__l9dp_")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[contains(text(),'Оформить заказ')]")

    ORDER_MODAL = (By.XPATH, "//div[contains(@class,'Modal_modal__container')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class,'text_type_digits-large')]")
    CLOSE_MODAL_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")
    MODAL_OVERLAY = (By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")

    INGREDIENT_BY_NAME = "//p[text()='{name}']"
    INGREDIENT_COUNTER = "//p[text()='{name}']/..//p[contains(@class,'counter')]"


    def ingredient_by_name(self, name: str):
        return By.XPATH, self.INGREDIENT_BY_NAME.format(name=name)

    def ingredient_counter_by_name(self, name: str):
        return By.XPATH, self.INGREDIENT_COUNTER.format(name=name)
    

    @allure.step("Перейти во вкладку Лента заказов")
    def go_to_feed(self):
        self.click(self.FEED_BUTTON)

    @allure.step("Перейти во вкладку Конструктор")
    def go_to_constructor(self):
        self.click(self.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать кнопку Войти в аккаунт")
    def click_login_button(self):
        self.click(self.LOGIN_BUTTON)

    @allure.step("Перейти в раздел Начинки")
    def go_to_fillings(self):
        self.click(self.FILLINGS_TAB)

    @allure.step("Добавить ингредиент {name}")
    def add_ingredient_to_constructor(self, name):
        self.drag_and_drop(self.ingredient_by_name(name), self.CONSTRUCTOR_AREA)

    @allure.step("Получить счётчик ингредиента {name}")
    def get_ingredient_counter(self, name):
        return int(self.get_text(self.ingredient_counter_by_name(name)))

    @allure.step("Открыть модальное окно ингредиента {name}")
    def open_ingredient_modal(self, name):
        self.click(self.ingredient_by_name(name))

    @allure.step("Оформить заказ")
    def place_order(self):
        self.click(self.PLACE_ORDER_BUTTON)

    @allure.step("Получить номер заказа")
    def get_order_number(self):

        def order_number_is_valid(driver):
            text = driver.find_element(*self.ORDER_NUMBER).text.strip()
            return text and text != "9999"

        self.wait.until(order_number_is_valid)
        return self.get_text(self.ORDER_NUMBER)

    @allure.step("Проверить отображение модального окна")
    def is_order_modal_displayed(self):
        return self.is_visible(self.ORDER_MODAL)
    
    @allure.step("Закрыть модальное окно")
    def close_order_modal(self):
        self.wait_for_visibility(self.ORDER_MODAL)

        self.wait.until(EC.element_to_be_clickable(self.CLOSE_MODAL_BUTTON))

        button = self.driver.find_element(*self.CLOSE_MODAL_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)

        self.wait.until(EC.invisibility_of_element_located(self.MODAL_OVERLAY))

    @allure.step("Проверить закрытие модального окна")
    def is_modal_closed(self):
        return self.wait.until(EC.invisibility_of_element_located(self.ORDER_MODAL))