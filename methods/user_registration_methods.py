import requests
import allure
import random
import string

from urls import BASE_URL, CREATE_USER_URL, AUTH_USER_URL
from json.decoder import JSONDecodeError


class UserRegistrationMethods:

    def __init__(self):
        self.url = f'{BASE_URL}{CREATE_USER_URL}'

    @allure.step("Создать пользователя")
    def create_user(self, params=None):
        if params is None:
            params = self.generate_new_user()
        response = requests.post(self.url, data=params)
        try:
            return response.json(), response.status_code, params
        except JSONDecodeError:
            return response.text, response.status_code, params

    @allure.step("Генерация данных пользователя")
    def generate_new_user(self):
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

        # генерируем почту, пароль и имя пользователя
        email = generate_random_string(10) + '@yandex.ru'
        password = generate_random_string(10)
        first_name = generate_random_string(10)

        # собираем тело запроса
        payload = {
            "email": email,
            "password": password,
            "name": first_name
        }
        return payload