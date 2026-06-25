import allure

from data import ORDER_DATA_BASE, ORDER_DATA_NON_INGREDIENT, ORDER_DATA_NOT_VALID_INGREDIENT


class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_success_with_authorization(self, order_methods, user_login_methods, user_logout_methods):
        user_data, status_code = user_login_methods.login_user()
        access_token = user_data.get('accessToken')
        order_data = ORDER_DATA_BASE
        order_status_code, order_data = order_methods.post_order(order_data, access_token)

        assert order_status_code == 200 and order_data.get('success') is True, (
            f'Status is {status_code} == 200, context is {order_data}'
        )

        refresh_token = user_data.get('refreshToken')
        user_data, status_code = user_logout_methods.logout_user(refresh_token)

    @allure.title("Создание заказа без авторизации")
    def test_create_order_non_authorization(self, order_methods):
        order_data = ORDER_DATA_BASE
        status_code, order_data = order_methods.post_order(order_data)

        assert status_code == 200 and order_data.get('success') is True, (
            f'Status is {status_code} == 200, context is {order_data}'
        )
    
    @allure.title("Создание заказа, с авторизацией, без ингредиентов")
    def test_create_order_with_autorization_non_ingredient(self, order_methods, user_login_methods, user_logout_methods):
        user_data, status_code = user_login_methods.login_user()
        access_token = user_data.get('accessToken')
        order_data = ORDER_DATA_NON_INGREDIENT
        order_status_code, order_data = order_methods.post_order(order_data, access_token)

        assert order_status_code == 400 and order_data.get('success') is False, (
            f'Status is {status_code} == 200, context is {order_data}'
        )

        refresh_token = user_data.get('refreshToken')
        user_data, status_code = user_logout_methods.logout_user(refresh_token)

    @allure.title("Создание заказа, с авторизацией, с несуществующем хэшем ингредиента")
    def test_create_order_with_autorization_not_valid_ingredient(self, order_methods, user_login_methods, user_logout_methods):
        user_data, status_code = user_login_methods.login_user()
        access_token = user_data.get('accessToken')
        order_data = ORDER_DATA_NOT_VALID_INGREDIENT
        order_status_code, order_data = order_methods.post_order(order_data, access_token)

        assert order_status_code == 500, (
            f'Status is {status_code} == 200, context is {order_data}'
        )

        refresh_token = user_data.get('refreshToken')
        user_data, status_code = user_logout_methods.logout_user(refresh_token)

    @allure.title("Успешное получение заказов с авторизацией")
    def test_get_orders_success(self, order_methods, user_login_methods, user_logout_methods):
        user_data, status_code = user_login_methods.login_user()
        access_token = user_data.get('accessToken')
        order_status_code, order_data = order_methods.get_orders(access_token)

        assert order_status_code == 200 and order_data.get('success') is True, (
            f'Status is {order_status_code}, context is {order_data}'
        )

        refresh_token = user_data.get('refreshToken')
        user_logout_methods.logout_user(refresh_token)

    @allure.title("Ошибка получения заказов без авторизацией")
    def test_get_orders_failed_non_authorization(self, order_methods):
        order_status_code, order_data = order_methods.get_orders()

        assert order_status_code == 401 and order_data.get('success') is False, (
            f'Status is {order_status_code}, context is {order_data}'
        )
