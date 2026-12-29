import pytest 
from pages.login_page import LoginPage 
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from api.products_client import ProductClient

@pytest.fixture
def login_page(page):
  obj = LoginPage(page)
  obj.navigate()
  return obj

@pytest.fixture 
def logged_in_page(login_page):
  login_page.login("standard_user","secret_sauce")
  expect(login_page.page).to_have_url("https://www.saucedemo.com/inventory.html")
  expect(login_page.page.locator(".inventory_item").first).to_be_visible()
  return login_page.page


@pytest.fixture
def checkout_page(logged_in_page):
  inventory = InventoryPage(logged_in_page)

  inventory.add_to_cart("Sauce Labs Bike Light")
  inventory.add_to_cart("Sauce Labs Bolt T-Shirt")

  inventory.open_cart()

  cart = CartPage(logged_in_page)
  cart.checkout()

  return CheckoutPage(logged_in_page)

@pytest.fixture(scope="session")
def product_client():
  return ProductClient("https://dummyjson.com")