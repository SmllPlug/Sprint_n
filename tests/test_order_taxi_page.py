import allure
import pytest


from utils.data import Data
from pages.order_taxi_page import OrderTaxiPage


class TestOrderTaxiPage:
    @allure.title('Открывается форма заказа со всеми 6 тарифами по ТЗ')
    def test_tariffs_list_matches_expected(self, driver_open_order_taxi_page):
        page = OrderTaxiPage(driver_open_order_taxi_page)
        assert (
            page.get_tariff_cards_count() == len(Data.EXPECTED_TARIFFS_TAXI_LIST)
            and page.get_tariff_titles() == Data.EXPECTED_TARIFFS_TAXI_LIST
        )

    @allure.title('В списке тарифов по умолчанию один тариф активный')
    def test_tariffs_list_has_active_tariff(self, driver_open_order_taxi_page):
        page = OrderTaxiPage(driver_open_order_taxi_page)
        assert page.active_tariff_is_visible()

    @allure.title('При наведении на кнопку i отображается окно с информацией о тарифе')
    def test_hover_on_info_button_opens_tooltip(self, driver_open_order_taxi_page):
        page = OrderTaxiPage(driver_open_order_taxi_page)
        page.hover_on_tariff_info_button(Data.TARIFFS_INFO_WORK_TEXTS['title'])
        assert (
            page.get_info_panel_title() == Data.TARIFFS_INFO_WORK_TEXTS['title']
            and page.get_info_panel_description() == Data.TARIFFS_INFO_WORK_TEXTS['description']
        )

    @allure.title('Текст заголовка и описания tooltip соответствует ТЗ для всех тарифов')
    @pytest.mark.parametrize(
        'tariff',
        [
            Data.TARIFFS_INFO_WORK_TEXTS,
            pytest.param(
                Data.TARIFFS_INFO_SLEEP_TEXTS,
                marks=pytest.mark.xfail(
                    reason='описания для тарифов Сонный и Разговорчивый перепутаны местами'
                )
            ),
            Data.TARIFFS_INFO_HOLIDAY_TEXTS,
            pytest.param(
                Data.TARIFFS_INFO_TALK_TEXTS,
                marks=pytest.mark.xfail(
                    reason='описания для тарифов Сонный и Разговорчивый перепутаны местами'
                )
            ),
            Data.TARIFFS_INFO_GLAD_TEXTS,
            Data.TARIFFS_INFO_GLAM_TEXTS,
        ]
    )
    def test_tooltip_title_and_description_match_expected_text(
        self,
        driver_open_order_taxi_page,
        tariff
    ):
        page = OrderTaxiPage(driver_open_order_taxi_page)
        page.hover_on_tariff_info_button(tariff['title'])
        assert (
            page.get_info_panel_title() == tariff['title']
            and page.get_info_panel_description() == tariff['description']
        )

    @allure.title('Под тарифами отображаются поля Телефон, Способ оплаты, Комментарий водителю и Требования к заказу')
    def test_order_form_contains_phone_payment_comment_and_requirements_fields(self, driver_open_order_taxi_page):
        page = OrderTaxiPage(driver_open_order_taxi_page)
        form_text = page.get_extra_form_text()
        assert (
            Data.EXTRA_INFO_PHONE_FIELD_TEXT in form_text
            and Data.EXTRA_INFO_PAYMENT_INFO_TEXT in form_text
            and Data.EXTRA_INFO_COMMENT_FIELD_TEXT in form_text
            and Data.EXTRA_INFO_EXTRA_WISHES_TEXT in form_text
        )

    @allure.title('Под формой отображается кнопка Ввести номер и заказать')
    def test_order_button_is_visible(self, driver_open_order_taxi_page):
        page = OrderTaxiPage(driver_open_order_taxi_page)
        assert page.order_button_is_visible()