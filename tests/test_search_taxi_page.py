import allure


from utils.data import Data
from pages.search_taxi_page import SearchTaxiPage


class TestSearchTaxiPage:
    @allure.title('После выбора тарифа Рабочий и включения Столик для ноутбука открывается окно ожидания машины')
    def test_click_order_button_opens_search_taxi_window(self, driver_open_search_taxi_page):
        page = SearchTaxiPage(driver_open_search_taxi_page)
        assert page.get_order_search_title_text() == Data.SEARCH_TAXI_TITLE_TEXT

    @allure.title('Элементы окна ожидания машины соответствуют ТЗ')
    def test_search_taxi_panel_elements_are_visible_and_have_expected_texts(self, driver_open_search_taxi_page):
        page = SearchTaxiPage(driver_open_search_taxi_page)
        assert (
            page.get_order_search_title_text() == Data.SEARCH_TAXI_TITLE_TEXT
            and page.order_search_timer_is_visible()
            and page.order_cancel_button_is_visible()
            and page.order_details_button_is_visible()
        )

    @allure.title('В окне Детали отображаются адреса, способ оплаты и стоимость')
    def test_click_details_button_opens_order_details_panel(self, driver_open_search_taxi_page):
        page = SearchTaxiPage(driver_open_search_taxi_page)
        page.click_order_details_button()
        details_text = page.get_order_details_text()
        assert (
            Data.FIRST_ADDRESS in details_text
            and Data.SECOND_ADDRESS in details_text
            and Data.PAYMENT_METHOD_TEXT in details_text
            and Data.ORDER_DETAILS_ABOUT_TRIP_TEXT in details_text
            and Data.ORDER_DETAILS_PRICE_TEXT in details_text
        )