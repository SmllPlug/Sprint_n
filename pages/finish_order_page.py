import allure


from pages.base_page import BasePage
from locators.finish_order_locators import FinishOrderLocators


class FinishOrderPage(BasePage):
    @allure.step('Получить текст заголовка завершенного заказа')
    def get_order_completed_title_text(self):
        return self.get_text_from_element(FinishOrderLocators.ORDER_COMPLETED_TITLE)

    @allure.step('Проверить отображение номера машины')
    def order_car_number_is_visible(self):
        return self.is_element_visible(FinishOrderLocators.ORDER_CAR_NUMBER)

    @allure.step('Получить номер машины')
    def get_order_car_number_text(self):
        return self.get_text_from_element(FinishOrderLocators.ORDER_CAR_NUMBER)

    @allure.step('Проверить отображение изображения машины')
    def order_car_image_is_visible(self):
        return self.is_element_visible(FinishOrderLocators.ORDER_CAR_IMAGE)

    @allure.step('Проверить отображение фото водителя')
    def order_driver_photo_is_visible(self):
        return self.is_element_visible(FinishOrderLocators.ORDER_DRIVER_PHOTO)

    @allure.step('Проверить отображение рейтинга водителя')
    def order_driver_rating_is_visible(self):
        return self.is_element_visible(FinishOrderLocators.ORDER_DRIVER_RATING)

    @allure.step('Получить текст рейтинга водителя')
    def get_order_driver_rating_text(self):
        return self.get_text_from_element(FinishOrderLocators.ORDER_DRIVER_RATING)
    
    @allure.step('Проверить отображение имени водителя')
    def order_driver_name_is_visible(self):
        return self.is_element_visible(FinishOrderLocators.ORDER_DRIVER_NAME)

    @allure.step('Нажать кнопку Отменить в завершенном заказе')
    def click_order_cancel_button(self):
        self.click(FinishOrderLocators.ORDER_CANCEL_BUTTON)

    @allure.step('Нажать кнопку Детали в завершенном заказе')
    def click_order_details_button(self):
        self.click(FinishOrderLocators.ORDER_DETAILS_BUTTON)

    @allure.step('Проверить, что изображение машины исчезло')
    def order_car_picture_invisible(self):
        return self.wait_for_element_invisible(FinishOrderLocators.ORDER_CAR_IMAGE)
    
    @allure.step('Проверить отображение панели деталей')
    def order_details_panel_is_visible(self):
        return self.is_element_visible(FinishOrderLocators.ORDER_DETAILS_PANEL)
    
    @allure.step('Получить текст деталей завершенного заказа')
    def get_order_details_text(self):
        return self.get_text_from_element(FinishOrderLocators.ORDER_DETAILS_PANEL)
    
    @allure.step('Получить текст стоимости в деталях завершенного заказа')
    def get_order_details_price_text(self):
        return self.get_text_from_element(FinishOrderLocators.ORDER_DETAILS_PRICE)