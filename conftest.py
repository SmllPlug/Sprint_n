import allure
import pytest


from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


from locators.finish_order_locators import FinishOrderLocators
from utils.data import Data
from pages.main_page import MainPage
from pages.order_taxi_page import OrderTaxiPage


@allure.title('Открываем главную страницу')
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(Data.BASE_URL)
    yield driver
    driver.quit()

@allure.title('Открываем главную страницу и вводим два адреса')
@pytest.fixture
def driver_with_addresses(driver):
    page = MainPage(driver)
    page.fill_address_from(Data.FIRST_ADDRESS)
    page.fill_address_to(Data.SECOND_ADDRESS)
    yield driver

@allure.title('Открываем главную страницу и вводим одинаковые адреса')
@pytest.fixture
def driver_with_identical_addresses(driver):
    page = MainPage(driver)
    page.fill_address_from(Data.IDENTICAL_ADDRESS)
    page.fill_address_to(Data.IDENTICAL_ADDRESS)
    yield driver

@allure.title('Открываем главную страницу, вводим два адреса и выбираем вкладку Быстрый')
@pytest.fixture
def driver_fast_route(driver_with_addresses):
    page = MainPage(driver_with_addresses)
    page.click_fast_tab()
    yield driver_with_addresses

@allure.title('Открываем главную страницу, вводим два адреса и выбираем вкладку Свой')
@pytest.fixture
def driver_self_route(driver_with_addresses):
    page = MainPage(driver_with_addresses)
    page.click_self_tab()
    yield driver_with_addresses

@allure.title('Открываем главную страницу, вводим два адреса, выбираем вкладку Свой и тип Велосипед')
@pytest.fixture
def driver_option_bike(driver_with_addresses):
    page = MainPage(driver_with_addresses)
    page.click_self_tab()
    page.click_self_bike_button()
    yield driver_with_addresses

@allure.title('Открываем окно выбора тарифа такси')
@pytest.fixture
def driver_open_order_taxi_page(driver_fast_route):
    page = MainPage(driver_fast_route)
    page.click_order_taxi_button()
    yield driver_fast_route

@allure.title('Открываем окно поиска такси: тариф Рабочий и включён Столик для ноутбука')
@pytest.fixture
def driver_open_search_taxi_page(driver_open_order_taxi_page):
    page = OrderTaxiPage(driver_open_order_taxi_page)
    page.choose_tariff_by_name('Рабочий')
    page.click_reqs_arrow()
    page.click_laptop_slider()
    page.click_order_button()
    yield driver_open_order_taxi_page

@allure.title('Открываем окно завершения заказа')
@pytest.fixture
def driver_open_finish_order_page(driver_open_order_taxi_page):
    order_page = OrderTaxiPage(driver_open_order_taxi_page)
    order_page.choose_tariff_by_name('Рабочий')
    order_page.click_reqs_arrow()
    order_page.click_laptop_slider()
    order_page.click_order_button()
    WebDriverWait(driver_open_order_taxi_page, 50).until(
        EC.visibility_of_element_located(FinishOrderLocators.ORDER_COMPLETED_TITLE)
    )
    yield driver_open_order_taxi_page

@allure.title('Открываем окно завершения заказа и сохраняем цену выбранного тарифа')
@pytest.fixture
def finish_order_with_price(driver_open_order_taxi_page):
    order_page = OrderTaxiPage(driver_open_order_taxi_page)
    order_page.choose_tariff_by_name('Рабочий')
    tariff_price = order_page.get_active_tariff_price_text_by_name('Рабочий')
    order_page.click_reqs_arrow()
    order_page.click_laptop_slider()
    order_page.click_order_button()
    WebDriverWait(driver_open_order_taxi_page, 50).until(
        EC.visibility_of_element_located(FinishOrderLocators.ORDER_COMPLETED_TITLE)
    )
    return driver_open_order_taxi_page, tariff_price