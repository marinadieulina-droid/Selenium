import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from seleniumlesson.pages.login_page import LoginPage
from seleniumlesson.pages.secure_page import SecurePage


# Фикстура для инициализации и закрытия браузера
@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    chrome_driver = webdriver.Chrome(service=service)
    yield chrome_driver
    chrome_driver.quit()


def test_valid_login_and_logout(driver):
    # 1. Создаем объект LoginPage и открываем страницу
    login_page = LoginPage(driver)
    login_page.open()

    # 2. Логинимся с правильными данными
    login_page.login('tomsmith', 'SuperSecretPassword!')

    # 3. Создаем объект второй страницы
    secure_page = SecurePage(driver)

    # 4. Проверяем, что в сообщении есть слово "secure area"
    # Приводим к нижнему регистру (.lower()), чтобы избежать проблем с регистром букв
    success_msg = secure_page.get_success_message().lower()
    assert "secure area" in success_msg, f"Ожидаемый текст 'secure area' не найден в сообщении: {success_msg}"

    # 5. Вызываем метод выхода
    secure_page.click_logout()
