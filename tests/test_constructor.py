import allure
from pages.constructor_page import ConstructorPage
from data.urls import BASE_URL
from data.test_data import BUN_NAME, SAUCE_NAME


@allure.feature("Конструктор")
class TestConstructor:

    @allure.title("Открывается модальное окно ингредиента")
    def test_ingredient_modal_opens(self, driver):
        page = ConstructorPage(driver)
        page.open(BASE_URL)

        page.open_ingredient_modal(BUN_NAME)

        assert page.is_order_modal_displayed()

    @allure.title("Окно ингридиента закрывается крестиком")
    def test_order_modal_closes_by_cross(self, driver):
        page = ConstructorPage(driver)
        page.open(BASE_URL)

        page.open_ingredient_modal(BUN_NAME)

        page.close_order_modal()

        assert page.is_modal_closed()

    @allure.title("У булок счетчик увеличивается до 2")
    def test_bun_counter(self, driver):
        page = ConstructorPage(driver)
        page.open(BASE_URL)

        page.add_ingredient_to_constructor(BUN_NAME)

        assert page.get_ingredient_counter(BUN_NAME) == 2

    @allure.title("У соуса увеличивается счетчик до 1")
    def test_sauce_counter(self, driver):
        page = ConstructorPage(driver)
        page.open(BASE_URL)

        page.add_ingredient_to_constructor(SAUCE_NAME)

        assert page.get_ingredient_counter(SAUCE_NAME) == 1