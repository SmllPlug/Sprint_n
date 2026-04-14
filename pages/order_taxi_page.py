import allure

from locators.order_taxi_page_locators import OrderTaxiPageLocators
from pages.base_page import BasePage


class OrderTaxiPage(BasePage):
    @allure.step('Получить список карточек тарифов')
    def get_tariff_cards(self):
        return self.get_elements(OrderTaxiPageLocators.TARIFF_CARDS)

    @allure.step('Получить количество карточек тарифов')
    def get_tariff_cards_count(self):
        return len(self.get_tariff_cards())

    @allure.step('Проверить, что активный тариф отображается')
    def active_tariff_is_visible(self):
        return self.is_element_visible(OrderTaxiPageLocators.ACTIVE_TARIFF)

    @allure.step('Получить названия тарифов')
    def get_tariff_titles(self):
        return self.get_texts_from_elements(OrderTaxiPageLocators.TARIFF_TITLES)

    @allure.step('Нажать стрелку карусели тарифов')
    def click_tariffs_arrow_button(self):
        element = self.wait_for_element_present(OrderTaxiPageLocators.TARIFFS_ARROW_BUTTON)
        self.click_on_element(element)

    @allure.step('Найти видимую карточку тарифа {name}')
    def get_visible_tariff_card(self, name):
        locator = self.format_locator(OrderTaxiPageLocators.TARIFF_BY_NAME, name=name)
        elements = self.driver.find_elements(*locator)
        for element in elements:
            if element.is_displayed():
                return element
        return None

    @allure.step('Показать тариф {name} в видимой области')
    def open_tariff_in_view(self, name):
        for _ in range(6):
            visible_card = self.get_visible_tariff_card(name)
            if visible_card is not None:
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});",
                    visible_card
                )
                return visible_card
            self.click_tariffs_arrow_button()
        return None

    @allure.step('Выбрать тариф {name}')
    def choose_tariff_by_name(self, name):
        card = self.open_tariff_in_view(name)
        if card is not None:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});",
                card
            )
            self.click_on_element(card)
            active_locator = self.format_locator(
                OrderTaxiPageLocators.ACTIVE_TARIFF_BY_NAME,
                name=name
            )
            self.wait_for_element_visible(active_locator)

    @allure.step('Активировать тариф {name}')
    def activate_tariff(self, name):
        self.choose_tariff_by_name(name)

    @allure.step('Навести на кнопку i у тарифа {name}')
    def hover_on_tariff_info_button(self, name):
        self.activate_tariff(name)
        self.focus_on_element(OrderTaxiPageLocators.ACTIVE_TARIFF_INFO_BUTTON)

    @allure.step('Получить заголовок tooltip')
    def get_info_panel_title(self):
        return self.get_text_from_element(OrderTaxiPageLocators.ACTIVE_TARIFF_INFO_TITLE)

    @allure.step('Получить описание tooltip')
    def get_info_panel_description(self):
        return self.get_text_from_element(OrderTaxiPageLocators.ACTIVE_TARIFF_INFO_DESCRIPTION)

    @allure.step('Получить текст формы заказа')
    def get_extra_form_text(self):
        return self.get_text_from_element(OrderTaxiPageLocators.EXTRA_FORM)

    @allure.step('Нажать на стрелку блока Требования к заказу')
    def click_reqs_arrow(self):
        self.click_js(OrderTaxiPageLocators.REQS_ARROW)

    @allure.step('Включить чекбокс Столик для ноутбука')
    def click_laptop_slider(self):
        self.click_js(OrderTaxiPageLocators.LAPTOP_SLIDER)

    @allure.step('Нажать кнопку Ввести номер и заказать')
    def click_order_button(self):
        self.click(OrderTaxiPageLocators.ORDER_BUTTON)

    @allure.step('Проверить отображение кнопки Ввести номер и заказать')
    def order_button_is_visible(self):
        return self.is_element_visible(OrderTaxiPageLocators.ORDER_BUTTON)

    @allure.step('Получить цену активного тарифа')
    def get_active_tariff_price_text(self):
        return self.get_text_from_element(OrderTaxiPageLocators.ACTIVE_TARIFF_PRICE)

    @allure.step('Получить цену активного тарифа {name}')
    def get_active_tariff_price_text_by_name(self, name):
        locator = self.format_locator(
            OrderTaxiPageLocators.ACTIVE_TARIFF_PRICE_BY_NAME,
            name=name
        )
        return self.get_text_from_element(locator)