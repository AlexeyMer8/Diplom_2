import random
import string
import allure


@allure.step("Генерация имейла пользователя")
def generate_random_email(self):
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # генерируем почту, пароль и имя пользователя
    email = generate_random_string(10) + '@yandex.ru'

    # собираем тело запроса
    payload = {
         "email": email
    }
    return payload

@allure.step("Генерация пароля пользователя")
def generate_random_password(self):
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # генерируем почту, пароль и имя пользователя
    password = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "password": password
    }
    return payload

@allure.step("Генерация имени пользователя")
def generate_random_name(self):
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # генерируем почту, пароль и имя пользователя
    name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "name": name
    }
    return payload