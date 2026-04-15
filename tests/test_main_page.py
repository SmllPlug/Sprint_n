import allure
import pytest


from utils.data import Data
from pages.main_page import MainPage


class TestMainPage:
    @allure.title('Отрисовка маршрута: на карте отображаются точки начала и конца маршрута')
    def test_route_points_are_displayed(self, driver_with_addresses):
        page = MainPage(driver_with_addresses)
        assert page.get_address_points_count() == 2

    @allure.title('При вводе двух разных адресов отображается блок выбора маршрута')
    def test_route_panel_is_displayed(self, driver_with_addresses):
        page = MainPage(driver_with_addresses)
        assert page.choose_route_panel_is_visible()

    @allure.title('При вводе одинаковых адресов отображается текст Авто Бесплатно и В пути 0 мин.')
    def test_identical_addresses_show_free_route(self, driver_with_identical_addresses):
        page = MainPage(driver_with_identical_addresses)
        assert (
            Data.DESCRIPTION_FOR_IDENTICAL_ADDRESSES in page.get_route_description()
            and Data.DURATION_FOR_IDENTICAL_ADDRESSES in page.get_route_duration()
        )

    @pytest.mark.parametrize(
        'tab_method, expected_tab_text',
        [
            (MainPage.click_optimal_tab, Data.TEXT_FROM_TAB_OPTIMAL),
            (MainPage.click_fast_tab, Data.TEXT_FROM_TAB_FAST)
        ]
    )
    @allure.title('Переключение между Оптимальный и Быстрый меняет активный таб')
    def test_switch_between_tabs_changes_active_tab(self, driver_with_addresses, tab_method, expected_tab_text):
        page = MainPage(driver_with_addresses)
        tab_method(page)
        assert page.get_active_tab_text() == expected_tab_text

    @allure.title('При переключении на Быстрый пересчитывается время и стоимость маршрута')
    def test_fast_tab_recalculates_route(self, driver_with_addresses):
        page = MainPage(driver_with_addresses)
        page.click_optimal_tab()
        old_description = page.get_route_description()
        old_duration = page.get_route_duration()
        page.click_fast_tab()
        new_description = page.get_route_description()
        new_duration = page.get_route_duration()

        assert (
            old_description != new_description
            or old_duration != new_duration
        )

    @allure.title('При выборе вкладки Свой становятся активны все типы передвижения')
    def test_self_tab_makes_all_transport_options_active(self, driver_with_addresses):
        page = MainPage(driver_with_addresses)
        page.click_fast_tab()
        page.click_self_tab()
        assert (
            page.self_car_button_is_clickable()
            and page.self_walk_button_is_clickable()
            and page.self_taxi_button_is_clickable()
            and page.self_bike_button_is_clickable()
            and page.self_scooter_button_is_clickable()
            and page.self_drive_button_is_clickable()
        )

    @allure.title('При выборе Быстрый отображается кнопка Вызвать такси')
    def test_fast_tab_shows_call_taxi_button(self, driver_with_addresses):
        page = MainPage(driver_with_addresses)
        page.click_fast_tab()
        assert page.order_taxi_button_is_clickable()

    @allure.title('При выборе Свой и Драйв отображается кнопка Забронировать')
    def test_self_drive_shows_book_button(self, driver_with_addresses):
        page = MainPage(driver_with_addresses)
        page.click_self_tab()
        page.click_self_drive_button()
        assert page.book_taxi_button_is_clickable()