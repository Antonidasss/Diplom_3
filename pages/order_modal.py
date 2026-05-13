import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class OrderModal(BasePage):
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal')]")
    ORDER_NUMBER = (By.XPATH, "//div[contains(@class, 'Modal')]//h2[contains(@class, 'text_type_digits-large')]")
    CLOSE_BTN = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

    @allure.step("Получить номер созданного заказа")
    def get_order_number(self):
        def wait_for_real_number(driver):
            try:
                element = driver.find_element(*self.ORDER_NUMBER)
                text = element.text.replace('#', '').strip()
                if text.isdigit() and text != "9999":
                    return text.lstrip('0')
            except:
                pass
            return False

        number = self.long_wait.until(wait_for_real_number)
        return number

    @allure.step("Закрыть модальное окно заказа")
    def close(self):
        close_btn = self.wait.until(EC.presence_of_element_located(self.CLOSE_BTN))
        self.driver.execute_script("arguments[0].click();", close_btn)
        self.wait.until(EC.invisibility_of_element_located(self.MODAL))