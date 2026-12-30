from selenium import webdriver
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout():

    driver = webdriver.Chrome()

    try:
        # Initialize page objects
        login_page = LoginPage(driver)
        product_page = ProductPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        expected_products = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light"
        ]

        # Step 1: Login
        login_page.open_url("https://www.saucedemo.com/")
        login_page.login("standard_user", "secret_sauce")

        assert "inventory.html" in driver.current_url, "Login failed"
        print("Login validation: Pass")

        # Step 2: Add products
        for product in expected_products:
            product_page.add_product_to_cart(product)

        # Step 3: Validate cart count
        assert product_page.get_cart_count() == len(expected_products), \
            "Cart count mismatch"


        print("Cart count validation: Pass")

        # Step 4: Validate cart products
        product_page.open_cart()

        actual_products = cart_page.get_cart_products()

        assert sorted(actual_products) == sorted(expected_products), (
            f"Cart product mismatch. "
            f"Expected: {expected_products}, Actual: {actual_products}"
        )

        print("Cart product validation: Pass")

        # Step 5: Enter checkout details
        cart_page.proceed_to_checkout()

        checkout_page.enter_customer_details(
            "Jeevitha", "Balakrishnan", "600001"
        )

        checkout_page.continue_checkout()

        # Step 6: Validate checkout products
        checkout_products = checkout_page.get_checkout_products()

        assert sorted(checkout_products) == sorted(expected_products), \
            "Checkout product mismatch"

        print("Checkout product validation: Pass")
        print(checkout_page.get_total_amount())

        # Step 7: Complete the order
        checkout_page.finish_checkout()

        assert checkout_page.get_success_message() == \
            "Thank you for your order!", "Checkout failed"

        print("Checkout validation: Pass")
        print("End-to-end test: PASSED")

    except Exception:
        driver.save_screenshot("checkout_failure.png")
        raise

    finally:
        driver.quit()


if __name__ == "__main__":
    test_checkout()