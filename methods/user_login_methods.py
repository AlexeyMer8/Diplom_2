import requests
import allure


from urls import BASE_URL, LOGIN_USER_URL, LOGOUT_USER_URL, AUTH_USER_URL
from data import DEFAULT_LOGIN_DATA
from json.decoder import JSONDecodeError


class UserLoginMethods():

    def __init__(self):
        self.url = f'{BASE_URL}{LOGIN_USER_URL}'
        self.default_login_data = DEFAULT_LOGIN_DATA

    @allure.step("Авторизация пользователя")
    def login_user(self, params=None):
        if params is None:
            params = self.default_login_data
        response = requests.post(self.url, data=params)
        try:
            return response.json(), response.status_code
        except JSONDecodeError:
            return response.text, response.status_code


class UserLogoutMethods():

    def __init__(self):
        self.url = f'{BASE_URL}{LOGOUT_USER_URL}'

    @allure.step("Выход пользователя из системы")
    def logout_user(self, refresh_token):
        payload = {"token": refresh_token}
        response = requests.post(self.url, json=payload)
        try:
            return response.json(), response.status_code
        except JSONDecodeError:
            return response.text, response.status_code    
        
class UserChangingMethods():

    def __init__(self):
        self.url = f'{BASE_URL}{AUTH_USER_URL}'

    @allure.step("Изменить пользователя")
    def changing_user(self, access_token=None, params=None):
        headers = {'Authorization': access_token}
        response = requests.patch(self.url, headers=headers, data=params)
        try:
            return response.json(), response.status_code
        except JSONDecodeError:
            return response.text, response.status_code

    @allure.step("Удалить пользователя")
    def delete_user(self, access_token):
        headers = {'Authorization': access_token}
        response = requests.delete(self.url, headers=headers)
        try:
            return response.json(), response.status_code
        except JSONDecodeError:
            return response.text, response.status_code