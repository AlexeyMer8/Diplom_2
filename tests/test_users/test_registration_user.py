import pytest
import allure


class TestCreateUser:

    @allure.title("Успешное создание пользователя")
    def test_create_user_success(self, user_registration_methods, user_changing_methods):
            user_data, status_code, params = user_registration_methods.create_user()

            assert status_code == 200 and user_data.get("success") is True, f'status_code: {status_code}, response {user_data}'

            access_token = user_data.get('accessToken')
            user_changing_methods.delete_user(access_token)

    @allure.title("Запрещается создавать два пользователя с одинаковыми данными")
    def test_duplicate_user_creation(self, user_registration_methods, user_changing_methods):
            user_data, status_code, sent_data = user_registration_methods.create_user()
            user_data, status_code, sent_data = user_registration_methods.create_user(params=sent_data)

            assert status_code == 403 and user_data.get("message") == "User already exists", f'status_code: {status_code}, response {user_data}'
            
            access_token = user_data.get('accessToken')
            user_changing_methods.delete_user(access_token)

    @allure.title("Ошибка создания пользователя, если переданы не все обязательные поля")
    @pytest.mark.parametrize(
        'payload',[{
            'password': '5555',
            'name': 'igor'
        },
        {
            'email': 'fedor@yandex.ru',
            'name': 'igor'
        },
        {
            'email': 'fedor@yandex.ru',
            'password': '5555'
        }])
    def test_create_user_fail_login_or_password(self, payload, user_registration_methods):
        user_data, status_code, sent_data = user_registration_methods.create_user(payload)

        assert isinstance(user_data, dict) and status_code == 403 and user_data.get("message") == "Email, password and name are required fields", f'status_code: {status_code}, response {courier_data}'