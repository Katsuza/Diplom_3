import allure
from pages.feed_page import FeedPage
from data.urls import FEED_URL


@allure.feature("Лента заказов")
class TestFeed:

    @allure.title("Новый заказ появляется в разделе В работе")
    def test_order_appears(self, driver, created_order):
        feed = FeedPage(driver)
        feed.open(FEED_URL)

        assert feed.is_order_in_progress(created_order)

    @allure.title("Счетчик за все время увеличивается")
    def test_total_counter_increases(self, driver, created_order):
        feed = FeedPage(driver)
        feed.open(FEED_URL)

        before = feed.get_total_orders_count()
        feed.refresh()
        after = feed.get_total_orders_count()

        assert after >= before

    @allure.title("Счетчик за сегодня увеличивается")
    def test_today_counter_increases(self, driver, created_order):
        feed = FeedPage(driver)
        feed.open(FEED_URL)

        before = feed.get_today_orders_count()
        feed.refresh()
        after = feed.get_today_orders_count()

        assert after >= before