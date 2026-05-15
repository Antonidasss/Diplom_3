import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage

class FeedPage(BasePage):
    ALL_TIME_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    WORK_IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li")

    @allure.step("Проверить, открыта ли страница ленты заказов")
    def is_open(self):
        return self.is_visible(self.ALL_TIME_COUNTER, timeout=5)

    @allure.step("Получить счётчик 'Выполнено за все время'")
    def get_all_time_counter(self):
        text = self.get_text(self.ALL_TIME_COUNTER)
        return int(text) if text.isdigit() else 0

    @allure.step("Получить счётчик 'Выполнено за сегодня'")
    def get_today_counter(self):
        text = self.get_text(self.TODAY_COUNTER)
        return int(text) if text.isdigit() else 0

    @allure.step("Получить список номеров заказов в разделе 'В работе'")
    def get_work_numbers(self):
        elements = self.driver.find_elements(*self.WORK_IN_PROGRESS_LIST)
        numbers = []
        for el in elements:
            text = el.text.strip()
            clean = text.replace('#', '').strip()
            if clean.isdigit():
                clean = clean.lstrip('0')
                if clean == '':
                    clean = '0'
                numbers.append(clean)
        return numbers

    @allure.step("Ожидать, что счётчик 'Выполнено за все время' станет равен {expected_value}")
    def wait_for_all_time_counter(self, expected_value, timeout=10):
        def check(driver):
            return self.get_all_time_counter() == expected_value
        WebDriverWait(self.driver, timeout).until(check)

    @allure.step("Ожидать, что счётчик 'Выполнено за сегодня' станет равен {expected_value}")
    def wait_for_today_counter(self, expected_value, timeout=10):
        def check(driver):
            return self.get_today_counter() == expected_value
        WebDriverWait(self.driver, timeout).until(check)

    @allure.step("Ожидать появления номера заказа {order_number} в разделе 'В работе'")
    def wait_for_order_number_in_work(self, order_number, timeout=60):
        def check(driver):
            numbers = self.get_work_numbers()
            return order_number in numbers
        WebDriverWait(self.driver, timeout).until(check)