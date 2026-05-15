import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage

@allure.feature("Основная функциональность")
class TestConstructor:

    @allure.story("Переход на Конструктор")
    def test_transition_to_constructor(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        main_page.add_ingredient("Флюоресцентная булка R2-D3")
        main_page.click_feed()
        main_page.click_constructor()
        assert main_page.is_visible(main_page.ORDER_BTN), "Кнопка 'Оформить заказ' не отображается"

    @allure.story("Переход в Ленту заказов")
    def test_transition_to_feed(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        main_page.click_feed()
        feed_page = FeedPage(authorized_driver)
        assert feed_page.is_open(), "Страница ленты заказов не открылась"

    @allure.story("Открытие модального окна ингредиента")
    def test_ingredient_modal_open(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        modal = main_page.click_ingredient("Флюоресцентная булка R2-D3")
        assert modal.is_open(), "Модальное окно не появилось"
        modal.close()

    @allure.story("Закрытие модального окна ингредиента крестиком")
    def test_ingredient_modal_close(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        modal = main_page.click_ingredient("Флюоресцентная булка R2-D3")
        assert modal.is_open()
        modal.close()
        assert not modal.is_open(), "Модальное окно не закрылось"

    @allure.story("Увеличение счётчика ингредиента при добавлении")
    def test_ingredient_counter_increases(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        ingredient = "Соус Spicy-X"
        before = main_page.get_ingredient_counter(ingredient)
        main_page.add_ingredient(ingredient)
        after = main_page.get_ingredient_counter(ingredient)
        assert after == before + 1, f"Счётчик не увеличился: {before} -> {after}"