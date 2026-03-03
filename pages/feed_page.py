import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators as Locators


class FeedPage(BasePage):

    def order_by_number(self, number):
        return By.XPATH, Locators.ORDER_TEMPLATE.format(order_number=number)

    @allure.step("Получить общее количество заказов")
    def get_total_orders_count(self):
        return int(self.get_text(Locators.TOTAL_COUNTER))

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(Locators.TODAY_COUNTER))

    @allure.step("Проверить наличие заказа {number} в работе")
    def is_order_in_progress(self, number):
        return self.wait_for_visibility(self.order_by_number(number))