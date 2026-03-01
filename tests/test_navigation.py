import allure
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from data.urls import BASE_URL


@allure.feature("Навигация")
class TestNavigation:

    @allure.title("Переход по клику на Лента заказов")
    def test_go_to_feed(self, driver):
        constructor = ConstructorPage(driver)
        constructor.open(BASE_URL)

        constructor.go_to_feed()

        feed = FeedPage(driver)
        assert "feed" in feed.get_current_url()

    @allure.title("Переход по клику на Конструктор")
    def test_go_to_constructor(self, driver):
        constructor = ConstructorPage(driver)
        constructor.open(BASE_URL + "feed")

        constructor.go_to_constructor()

        assert BASE_URL == constructor.get_current_url()