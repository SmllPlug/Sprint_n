from selenium.webdriver.common.by import By


class MainPageLocators:
    ADDRESS_FROM = (
        By.ID,
        'from'
    )

    ADDRESS_TO = (
        By.ID,
        'to'
    )

    CHOOSE_ROUTE_PANEL = (
        By.XPATH,
        '//div[contains(@class,"type-picker") and contains(@class,"shown")]'
    )

    TABS_LIST_LOCATOR = (
        By.XPATH,
        '//div[@class="modes-container"]/div[contains(@class, "mode")]'
    )
    
    ACTIVE_TAB = (
        By.XPATH,
        '//div[@class="modes-container"]/div[contains(@class, "mode") and contains(@class, "active")]'
    )

    ORDER_TAXI_BUTTON = (
        By.XPATH,
        '//button[normalize-space()="Вызвать такси"]'
    )

    BOOK_TAXI_BUTTON = (
        By.XPATH,
        '//button[normalize-space()="Забронировать"]'
    )

    ROUTE_DESCRIPTION = (
        By.CLASS_NAME,
        'text'
    )

    ROUTE_DURATION = (
        By.CLASS_NAME,
        'duration'
    )

    SELF_CAR_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"types-container")]/div[contains(@class,"type")][1]'
    )

    SELF_WALK_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"types-container")]/div[contains(@class,"type")][2]'
    )

    SELF_TAXI_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"types-container")]/div[contains(@class,"type")][3]'
    )

    SELF_BIKE_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"types-container")]/div[contains(@class,"type")][4]'
    )

    SELF_SCOOTER_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"types-container")]/div[contains(@class,"type")][5]'
    )

    SELF_DRIVE_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"types-container")]/div[contains(@class,"type")][6]'
    )

    ADDRESS_POINTS_LOCATOR = (
        By.XPATH, 
        '//ymaps[contains(@class, "ymaps-2-1-79-route-pin__text")]/ymaps[@id]'
    )