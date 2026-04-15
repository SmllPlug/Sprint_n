from selenium.webdriver.common.by import By


class SearchTaxiPageLocators:
    ORDER_SEARCH_TITLE = (
        By.XPATH,
        '//div[contains(@class,"order-header-title") and normalize-space()="Поиск машины"]'
    )

    ORDER_SEARCH_TIMER = (
        By.XPATH,
        '//div[contains(@class,"order-header-time")]'
    )

    ORDER_CANCEL_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"order-btn-group")][.//div[normalize-space()="Отменить"]]//button[contains(@class,"order-button")]'
    )

    ORDER_DETAILS_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"order-btn-group")][.//div[normalize-space()="Детали"]]//button[contains(@class,"order-button")]'
    )

    ORDER_DETAILS_PANEL = (
        By.XPATH,
        '//div[contains(@class,"order-details") and contains(@class,"shown")]'
    )