import pytest


@pytest.fixture(scope='module')
def browser():
    print("setup started")
    yield "Test environment ready"
    print("Teardown Completed")


def test_login(browser):
    print("test login")


def test_checkout(browser):
    print("test checkout")

def test_add_to_cart(browser):
    print("test add_to_cart")