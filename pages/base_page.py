import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Клик по элементу")
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Ввод текста")
    def type_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    @allure.step("Проверить видимость элемента")
    def is_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    @allure.step("Дождаться видимости элемента")
    def wait_for_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Перетащить элемент")
    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_visibility(source_locator)
        target = self.wait_for_visibility(target_locator)

        self.driver.execute_script("""
            function simulateHTML5DragAndDrop(source, target) {
                const dataTransfer = new DataTransfer();

                source.dispatchEvent(new DragEvent('dragstart', {
                    dataTransfer: dataTransfer,
                    bubbles: true
                }));

                target.dispatchEvent(new DragEvent('dragover', {
                    dataTransfer: dataTransfer,
                    bubbles: true
                }));

                target.dispatchEvent(new DragEvent('drop', {
                    dataTransfer: dataTransfer,
                    bubbles: true
                }));

                source.dispatchEvent(new DragEvent('dragend', {
                    dataTransfer: dataTransfer,
                    bubbles: true
                }));
            }
            simulateHTML5DragAndDrop(arguments[0], arguments[1]);
        """, source, target)


    @allure.step("Обновить страницу")
    def refresh(self):
        self.driver.refresh()
    
    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Дождаться появления текста")
    def wait_for_text_not_empty(self, locator):
        return self.wait.until(
            lambda driver: driver.find_element(*locator).text.strip() != ""
        )