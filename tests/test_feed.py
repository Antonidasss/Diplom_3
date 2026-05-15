import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage

@allure.feature("Лента заказов")
class TestFeed:

    @allure.story("Увеличение счётчика 'Выполнено за всё время' после создания заказа")
    def test_all_time_counter_increases(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        main_page.click_feed()
        feed_page = FeedPage(authorized_driver)
        all_time_before = feed_page.get_all_time_counter()

        main_page.click_constructor()
        main_page.add_ingredient("Флюоресцентная булка R2-D3")
        main_page.add_ingredient("Соус Spicy-X")
        order_modal = main_page.place_order()
        order_modal.close()

        main_page.click_feed()
        feed_page.wait_for_all_time_counter(all_time_before + 1)
        assert feed_page.get_all_time_counter() == all_time_before + 1

    @allure.story("Увеличение счётчика 'Выполнено за сегодня' после создания заказа")
    def test_today_counter_increases(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        main_page.click_feed()
        feed_page = FeedPage(authorized_driver)
        today_before = feed_page.get_today_counter()

        main_page.click_constructor()
        main_page.add_ingredient("Флюоресцентная булка R2-D3")
        main_page.add_ingredient("Соус Spicy-X")
        order_modal = main_page.place_order()
        order_modal.close()

        main_page.click_feed()
        feed_page.wait_for_today_counter(today_before + 1)
        assert feed_page.get_today_counter() == today_before + 1

    @allure.story("Номер заказа появляется в разделе 'В работе'")
    def test_order_number_in_work_section(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        main_page.add_ingredient("Флюоресцентная булка R2-D3")
        main_page.add_ingredient("Соус Spicy-X")
        order_modal = main_page.place_order()
        order_number = order_modal.get_order_number()
        order_modal.close()

        main_page.click_feed()
        feed_page = FeedPage(authorized_driver)
        feed_page.wait_for_order_number_in_work(order_number, timeout=60)
        assert order_number in feed_page.get_work_numbers()