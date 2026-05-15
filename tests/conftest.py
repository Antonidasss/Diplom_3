import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
import os
import time

@pytest.fixture(params=["chrome", "firefox"])
def browser(request):
    browser_name = request.param
    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        chromedriver_path = "chromedriver.exe"
        if not os.path.exists(chromedriver_path):
            raise FileNotFoundError(f"ChromeDriver не найден по пути: {chromedriver_path}")
        service = ChromeService(executable_path=chromedriver_path)
        driver = webdriver.Chrome(service=service, options=options)
    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    else:
        raise ValueError("Unsupported browser")
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def authorized_driver(browser):
    driver = browser
    driver.get("https://stellarburgers.education-services.ru/")
    
    # Закрытие возможного модального окна
    wait = WebDriverWait(driver, 5)
    try:
        close_btn = driver.find_element(By.XPATH, "//button[contains(@class, 'Modal_close')]")
        driver.execute_script("arguments[0].click();", close_btn)
        time.sleep(0.5)
    except:
        pass
    try:
        driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        time.sleep(0.5)
    except:
        pass

    # Авторизация
    wait = WebDriverWait(driver, 10)
    login_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[text()='Войти в аккаунт']")))
    driver.execute_script("arguments[0].click();", login_btn)
    email_field = wait.until(EC.presence_of_element_located((By.NAME, "name")))
    email_field.clear()
    email_field.send_keys("1234@yamdex.ru")
    password_field = driver.find_element(By.XPATH, "//input[@type='password']")
    password_field.clear()
    password_field.send_keys("Parol#123")
    submit_btn = driver.find_element(By.XPATH, "//button[text()='Войти']")
    submit_btn.click()
    wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
    
    return driver