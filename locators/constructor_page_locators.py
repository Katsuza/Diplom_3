from selenium.webdriver.common.by import By


class ConstructorPageLocators:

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