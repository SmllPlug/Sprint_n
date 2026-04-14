from selenium.webdriver.common.by import By


class FinishOrderLocators:
    ORDER_COMPLETED_TITLE = (
        By.XPATH,
        '//div[contains(@class,"order-header-title") and contains(normalize-space(),"мин. и приедет")]'
    )

    ORDER_CAR_NUMBER = (
        By.XPATH,
        '//div[contains(@class,"order-number")]//div[contains(@class,"number")]'
    )

    ORDER_CAR_IMAGE = (
        By.XPATH, 
        '//div[contains(@class,"order-btn-rating")]/parent::div//img'
    )   

    ORDER_DRIVER_PHOTO = (
        By.XPATH,
        '//div[contains(@class,"order-btn-group")][.//div[contains(@class,"order-btn-rating")]]//img'
    )

    ORDER_DRIVER_NAME = (
        By.XPATH,
        '//div[contains(@class,"order-btn-group")][.//div[contains(@class,"order-btn-rating")]]/div[normalize-space() and not(contains(@class,"order-btn-rating"))]'
    )

    ORDER_DRIVER_RATING = (
        By.XPATH,
        '//div[contains(@class,"order-btn-rating")]'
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

    ORDER_DETAILS_PRICE = (
        By.XPATH,
        '//div[contains(@class,"order-details") and contains(@class,"shown")]'
        '//div[contains(@class,"o-d-h") and normalize-space()="Еще про поездку"]'
        '/following-sibling::div[contains(@class,"o-d-sh")]'
    )