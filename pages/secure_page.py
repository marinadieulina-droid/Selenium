from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SecurePage(BasePage):
    # 3. Локаторы в виде кортежей
    SUCCESS_FLASH = (By.ID, "flash")
    LOGOUT_BUTTON = (By.XPATH, "//a[@href='/logout']")

    # 4. Метод получения текста плашки успеха
    def get_success_message(self):
        element = self.find_element(self.SUCCESS_FLASH)
        return element.text

    # 5. Метод клика по кнопке выхода
    def click_logout(self):
        element = self.find_element(self.LOGOUT_BUTTON)
        element.click()
