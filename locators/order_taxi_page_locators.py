from selenium.webdriver.common.by import By


class OrderTaxiPageLocators:
    TARIFF_CARDS = (
        By.XPATH,
        '//div[contains(@class,"tariff-cards")]/div[contains(@class,"tcard")]'
    )

    ACTIVE_TARIFF = (
        By.XPATH,
        '//button[contains(@class,"tcard-i") and contains(@class,"active")]'
    )

    TARIFF_TITLES = (
        By.XPATH,
        '//div[contains(@class,"tariff-cards")]//div[contains(@class,"tcard-title")]'
    )

    TARIFF_BY_NAME = (
        By.XPATH,
        '//div[contains(@class,"tcard")][.//div[normalize-space()="{name}"]]'
    )

    ACTIVE_TARIFF_BY_NAME = (
        By.XPATH,
        '//div[contains(@class,"tcard") and contains(@class,"active")][.//div[normalize-space()="{name}"]]'
    )

    ACTIVE_TARIFF_INFO_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'tcard') and contains(@class,'active')]//button[contains(@class,'tcard-i')]"
    )

    ACTIVE_TARIFF_INFO_TITLE = (
        By.XPATH,
        "//div[contains(@class,'tcard') and contains(@class,'active')]//div[contains(@class,'i-title')]"
    )

    ACTIVE_TARIFF_INFO_DESCRIPTION = (
        By.XPATH,
        "//div[contains(@class,'tcard') and contains(@class,'active')]//div[contains(@class,'i-dPrefix')]"
    )

    ACTIVE_TARIFF_PRICE = (
        By.XPATH,
        "//div[contains(@class,'tcard') and contains(@class,'active')]//div[contains(@class,'tcard-price')]"
    )

    ACTIVE_TARIFF_PRICE_BY_NAME = (
        By.XPATH,
        '//div[contains(@class,"tcard") and contains(@class,"active")][.//div[normalize-space()="{name}"]]//div[contains(@class,"tcard-price")]'
    )

    EXTRA_FORM = (
        By.XPATH,
        '//div[contains(@class,"form")]'
    )

    REQS_ARROW = (
        By.XPATH,
        '//div[contains(@class,"reqs-header")]'
    )

    LAPTOP_SLIDER = (
        By.XPATH,
        '//div[contains(@class,"r-sw-container")][.//div[normalize-space()="Столик для ноутбука"]]//span[contains(@class,"slider")]'
    )

    ORDER_BUTTON = (
        By.XPATH,
        '//button[contains(@class,"smart-button")]'
    )

    TARIFFS_ARROW_BUTTON = (
        By.XPATH,
        '//button[contains(@class,"tariffs-arrow-button")]'
    )