import allure
import pytest
import re

from utils.data import Data
from pages.finish_order_page import FinishOrderPage


class TestFinishOrderPage:
    @allure.title('После окончания таймера отображается окно завершенного заказа с обязательными элементами')
    def test_finish_order_panel_elements_visible_and_have_expected_texts(self, driver_open_finish_order_page):
        page = FinishOrderPage(driver_open_finish_order_page)
        assert (
            Data.FINISH_ORDER_TAXI_TITLE_TEXT in page.get_order_completed_title_text()
            and page.order_car_image_is_visible()
            and page.order_car_number_is_visible()
            and page.get_order_car_number_text() != ''
            and page.order_driver_photo_is_visible()
            and page.order_driver_rating_is_visible()
            and page.order_driver_name_is_visible()
            and page.get_order_driver_rating_text() != ''
        )

    @allure.title('При нажатии на кнопку Детали открывается окно с деталями заказа и стоимость соответствует выбранному тарифу')
    def test_click_details_button_opens_details_panel(self, finish_order_with_price):
        driver, tariff_price = finish_order_with_price
        page = FinishOrderPage(driver)
        page.click_order_details_button()
        tariff_price_value = re.search(r'\d+', tariff_price).group()
        details_price_text = page.get_order_details_price_text()
        details_price_value = re.search(r'\d+', details_price_text).group()
        assert (
            page.order_details_panel_is_visible()
            and tariff_price_value == details_price_value
        )

    @pytest.mark.xfail(reason='Кнопка Отменить не работает, заведен баг')
    @allure.title('При нажатии на кнопку Отменить окно завершенного заказа закрывается')
    def test_click_return_button_closes_finish_order_panel(self, driver_open_finish_order_page):
        page = FinishOrderPage(driver_open_finish_order_page)
        page.click_order_cancel_button()
        assert page.order_car_picture_invisible()