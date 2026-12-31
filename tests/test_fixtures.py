import pytest

# excercise 1:

@pytest.fixture
def browser_config():
    return {
    "browser": "Chrome",
    "timeout": 10,
    "headless": False
}

def test_browser_validation(browser_config):
    assert browser_config["browser"] == "Chrome"

def test_browser_validation_timeout(browser_config):
    assert browser_config["timeout"] == 10

def test_browser_validation_headless(browser_config):
    assert browser_config["headless"] == False

#Exercise 2 – Setup and teardown

@pytest.fixture
def browser():
    print("setup started")
    yield "Test environment ready"
    print("Teardown Completed")


def test_login(browser):
    print("test login")


def test_checkout(browser):
    with pytest.raises(ZeroDivisionError):
        int("sel")
    print("test checkout")