import pytest

from methods.user_registration_methods import UserRegistrationMethods
from methods.order_methods import OrderMethods
from methods.user_login_methods import UserLoginMethods, UserLogoutMethods, UserChangingMethods

@pytest.fixture()
def user_registration_methods():
    return UserRegistrationMethods()

@pytest.fixture()
def user_login_methods():
    return UserLoginMethods()

@pytest.fixture()
def user_logout_methods():
    return UserLogoutMethods()

@pytest.fixture()
def user_changing_methods():
    return UserChangingMethods()

@pytest.fixture()
def order_methods():
    return OrderMethods()