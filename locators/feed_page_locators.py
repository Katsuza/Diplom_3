from selenium.webdriver.common.by import By


class FeedPageLocators:

    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")

    ORDER_TEMPLATE = "//p[text()='{order_number}']"