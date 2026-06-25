import pytest
import allure
import helpers


class TestLoginUser:

    @allure.title("Успешная авторизация пользователя")
    def test_login_user_success(self, user_login_methods, user_logout_methods):
        user_data, status_code = user_login_methods.login_user()

        assert status_code == 200 and user_data.get("success") == True, f'status_code: {status_code}, response {user_data}'

        refresh_token = user_data.get('refreshToken')
        user_data, status_code = user_logout_methods.logout_user(refresh_token)

    @allure.title("Ошибка авторизации пользователя, с неверным паролем или логином")
    @pytest.mark.parametrize(
        'payload',[{
            'login': '',
            'password': '5555'
        },
        {
            'login': 'petrinho@yandex,ru',
            'password': ''
        }])
    def test_login_user_without_login_or_password(self, payload, user_login_methods):
        user_data, status_code = user_login_methods.login_user(payload)

        assert isinstance(user_data, dict) and status_code == 401 and user_data.get("message") == "email or password are incorrect", f'status_code: {status_code}, response {user_data}'
    
    @allure.title("Изменение данных пользователя с авторизацией")
    @pytest.mark.parametrize(
        'payload',[{
            'email': helpers.generate_random_email
        }, 
        {
            'password': helpers.generate_random_password
        },
        {
            'name': helpers.generate_random_name
        }])
    def test_changing_user_data_with_authorization(self, payload, user_changing_methods, user_registration_methods):
        user_data, status_code, params = user_registration_methods.create_user()
        access_token = user_data.get('accessToken')
        change_data, change_status = user_changing_methods.changing_user(access_token, payload)

        assert change_data.get("success") == True and change_status == 200, f'status_code: {change_status}, response {change_data}'

        user_changing_methods.delete_user(access_token)

    @allure.title("Изменение данных пользователя буз авторизации")
    @pytest.mark.parametrize(
        'payload',[{
            'email': helpers.generate_random_email
        }, 
        {
            'password': helpers.generate_random_password
        },
        {
            'name': helpers.generate_random_name
        }])
    def test_changing_user_data_non_authorization(self, payload, user_changing_methods, user_registration_methods):
        user_data, status_code = user_changing_methods.changing_user(access_token=None, params=payload)

        assert user_data.get("message") == "You should be authorised" and status_code == 401, f'status_code: {status_code}, response {user_data}'