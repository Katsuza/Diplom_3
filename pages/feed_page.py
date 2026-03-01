import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class FeedPage(BasePage):

    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")

    ORDER_TEMPLATE = "//p[text()='{order_number}']"

    def order_by_number(self, number):
        return By.XPATH, self.ORDER_TEMPLATE.format(order_number=number)

    @allure.step("Получить общее количество заказов")
    def get_total_orders_count(self):
        return int(self.get_text(self.TOTAL_COUNTER))

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(self.TODAY_COUNTER))

    @allure.step("Проверить наличие заказа {number} в работе")
    def is_order_in_progress(self, number):
        return self.is_visible(self.order_by_number(number))