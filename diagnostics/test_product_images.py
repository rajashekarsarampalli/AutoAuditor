import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.parametrize(
    "username",
    ["standard_user", "problem_user"]
)
def test_distinct_product_images(page, username):

    login = LoginPage(page)
    login.navigate()
    login.login(username, "secret_sauce")

    inventory = InventoryPage(page)

    backpack = inventory.get_product(
        "Sauce Labs Backpack"
    )

    bike_light = inventory.get_product(
        "Sauce Labs Bike Light"
    )

    image1 = backpack.locator("img").get_attribute("src")
    image2 = bike_light.locator("img").get_attribute("src")

    assert image1 and image2, "Product image source missing"

    assert image1 != image2, (
        "Different products are displaying the same image"
    )