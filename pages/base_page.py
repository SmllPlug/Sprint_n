import allure

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

from utils.waiters import DEFAULT_WAIT_TIME


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_WAIT_TIME)

    @allure.step('Ожидание видимости элемента')
    def wait_for_element_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Ожидание кликабельности элемента')
    def wait_for_element_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step('Ожидание исчезновения элемента')
    def wait_for_element_invisible(self, locator):
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step('Ожидание наличия элемента в DOM')
    def wait_for_element_present(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    @allure.step('JS-клик по элементу')
    def click_on_element(self, element):
        self.driver.execute_script(
            'arguments[0].click();',
            element
        )

    @allure.step('Клик по локатору')
    def click(self, locator):
        element = self.wait_for_element_clickable(locator)
        element.click()

    @allure.step('Клик по локатору через JS')
    def click_js(self, locator):
        element = self.wait_for_element_clickable(locator)
        self.click_on_element(element)

    @allure.step('Получение текста элемента')
    def get_text_from_element(self, locator):
        element = self.wait_for_element_visible(locator)
        return element.text

    @allure.step('Ввод текста')
    def enter_text(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Получение списка элементов')
    def get_elements(self, locator):
        self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )
        return self.driver.find_elements(*locator)

    @allure.step('Получение текстов элементов')
    def get_texts_from_elements(self, locator):
        elements = self.get_elements(locator)
        return [element.text for element in elements]

    @allure.step('Проверка видимости элемента')
    def is_element_visible(self, locator):
        self.wait_for_element_visible(locator)
        return True

    @allure.step('Проверка кликабельности элемента')
    def is_element_clickable(self, locator):
        self.wait_for_element_clickable(locator)
        return True

    @allure.step('Наведение курсора на элемент с прокруткой')
    def focus_on_element(self, locator):
        element = self.wait_for_element_visible(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )
        ActionChains(self.driver).move_to_element(element).perform()

    @allure.step('Форматирование динамического локатора')
    def format_locator(self, locator, **kwargs):
        by, value = locator
        return by, value.format(**kwargs)