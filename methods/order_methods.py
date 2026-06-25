import allure
import requests

from urls import BASE_URL, ORDER_URL
from json.decoder import JSONDecodeError


class OrderMethods:

    def __init__(self,):
        self.url = f'{BASE_URL}{ORDER_URL}'

    @allure.step("Создание заказа")
    def post_order(self, params, access_token=None):
        headers = {'Authorization': access_token}
        response = requests.post(self.url, headers=headers, data=params)
        try:
            return response.status_code, response.json()
        except JSONDecodeError:
            return response.status_code, response.text

    @allure.step("Получение всех заказов")
    def get_orders(self, access_token=None):
        headers = {'Authorization': access_token}
        response = requests.get(self.url, headers=headers)
        try:
            return response.status_code, response.json()
        except JSONDecodeError:
            return response.status_code, response.text
