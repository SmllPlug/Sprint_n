import allure


from pages.base_page import BasePage
from locators.search_taxi_page_locators import SearchTaxiPageLocators


class SearchTaxiPage(BasePage):
    @allure.step('Проверить отображение таймера поиска машины')
    def order_search_timer_is_visible(self):
        return self.is_element_visible(SearchTaxiPageLocators.ORDER_SEARCH_TIMER)

    @allure.step('Нажать кнопку Детали в окне поиска')
    def click_order_details_button(self):
        self.click_js(SearchTaxiPageLocators.ORDER_DETAILS_BUTTON)

    @allure.step('Проверить отображение кнопки Отменить')
    def order_cancel_button_is_visible(self):
        return self.is_element_visible(SearchTaxiPageLocators.ORDER_CANCEL_BUTTON)

    @allure.step('Проверить отображение кнопки Детали')
    def order_details_button_is_visible(self):
        return self.is_element_visible(SearchTaxiPageLocators.ORDER_DETAILS_BUTTON)
    
    @allure.step('Получить текст окна деталей заказа')
    def get_order_details_text(self):
        return self.get_text_from_element(SearchTaxiPageLocators.ORDER_DETAILS_PANEL)
    
    @allure.step('Получить текст заголовка Поиск машины')
    def get_order_search_title_text(self):
        return self.get_text_from_element(SearchTaxiPageLocators.ORDER_SEARCH_TITLE)