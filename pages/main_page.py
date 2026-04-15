import allure


from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step('Заполнить поле Откуда значением: {address}')
    def fill_address_from(self, address):
        self.enter_text(MainPageLocators.ADDRESS_FROM, address)

    @allure.step('Заполнить поле Куда значением: {address}')
    def fill_address_to(self, address):
        self.enter_text(MainPageLocators.ADDRESS_TO, address)

    @allure.step('Получить количество точек маршрута на карте')
    def get_address_points_count(self):
        return len(self.get_elements(MainPageLocators.ADDRESS_POINTS_LOCATOR))

    @allure.step('Проверить отображение панели выбора маршрута')
    def choose_route_panel_is_visible(self):
        return self.is_element_visible(MainPageLocators.CHOOSE_ROUTE_PANEL)

    @allure.step('Получить список вкладок маршрута')
    def get_tabs_list(self):
        return self.get_elements(MainPageLocators.TABS_LIST_LOCATOR)

    @allure.step('Получить текст активной вкладки')
    def get_active_tab_text(self):
        return self.get_text_from_element(MainPageLocators.ACTIVE_TAB)

    @allure.step('Нажать на вкладку Оптимальный')
    def click_optimal_tab(self):
        self.get_tabs_list()[0].click()

    @allure.step('Нажать на вкладку Быстрый')
    def click_fast_tab(self):
        self.get_tabs_list()[1].click()

    @allure.step('Нажать на вкладку Свой')
    def click_self_tab(self):
        self.get_tabs_list()[2].click()

    @allure.step('Получить описание маршрута')
    def get_route_description(self):
        return self.get_text_from_element(MainPageLocators.ROUTE_DESCRIPTION)

    @allure.step('Получить длительность маршрута')
    def get_route_duration(self):
        return self.get_text_from_element(MainPageLocators.ROUTE_DURATION)

    @allure.step('Нажать кнопку Вызвать такси')
    def click_order_taxi_button(self):
        self.click(MainPageLocators.ORDER_TAXI_BUTTON)

    @allure.step('Проверить кликабельность кнопки Вызвать такси')
    def order_taxi_button_is_clickable(self):
        return self.is_element_clickable(MainPageLocators.ORDER_TAXI_BUTTON)

    @allure.step('Проверить кликабельность кнопки Забронировать')
    def book_taxi_button_is_clickable(self):
        return self.is_element_clickable(MainPageLocators.BOOK_TAXI_BUTTON)

    @allure.step('Выбрать тип транспорта Велосипед')
    def click_self_bike_button(self):
        self.click(MainPageLocators.SELF_BIKE_BUTTON)


    @allure.step('Выбрать тип транспорта Драйв')
    def click_self_drive_button(self):
        self.click(MainPageLocators.SELF_DRIVE_BUTTON)

    @allure.step('Проверить, что тип транспорта Машина активен')
    def self_car_button_is_clickable(self):
        return self.is_element_clickable(MainPageLocators.SELF_CAR_BUTTON)

    @allure.step('Проверить, что тип транспорта Пешком активен')
    def self_walk_button_is_clickable(self):
        return self.is_element_clickable(MainPageLocators.SELF_WALK_BUTTON)

    @allure.step('Проверить, что тип транспорта Такси активен')
    def self_taxi_button_is_clickable(self):
        return self.is_element_clickable(MainPageLocators.SELF_TAXI_BUTTON)

    @allure.step('Проверить, что тип транспорта Велосипед активен')
    def self_bike_button_is_clickable(self):
        return self.is_element_clickable(MainPageLocators.SELF_BIKE_BUTTON)

    @allure.step('Проверить, что тип транспорта Самокат активен')
    def self_scooter_button_is_clickable(self):
        return self.is_element_clickable(MainPageLocators.SELF_SCOOTER_BUTTON)

    @allure.step('Проверить, что тип транспорта Драйв активен')
    def self_drive_button_is_clickable(self):
        return self.is_element_clickable(MainPageLocators.SELF_DRIVE_BUTTON)