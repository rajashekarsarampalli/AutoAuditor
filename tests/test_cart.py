from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_add_single_product(logged_in_page):
  inventory = InventoryPage(logged_in_page)
  inventory.add_to_cart("Sauce Labs Backpack")
  expect(inventory.cart_badge).to_have_text("1")


def test_add_multiple_products(logged_in_page):
  inventory = InventoryPage(logged_in_page)

  products =  [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt"
    ]

  for product in products:
    inventory.add_to_cart(product)

  expect(inventory.cart_badge).to_have_text(
    str(len(products))
  )


# def test_remove_product(logged_in_page):
#   inventory = InventoryPage(logged_in_page)
#   products = [
#     "Sauce Labs Bike Light",
#     "Sauce Labs Bolt T-Shirt"
#   ]
#   for product in products:
#     inventory.add_to_cart(product)

#   inventory.remove_from_cart("Sauce Labs Bike Light")

#   expect(inventory.cart_badge).to_have_text(
#     "1"
#   )

def test_remove_product(logged_in_page):
  inventory = InventoryPage(logged_in_page)
  products = [
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt"
  ]
  for product in products:
    inventory.add_to_cart(product)
  inventory.remove_from_cart("Sauce Labs Bike Light")
  expect(inventory.cart_badge).to_have_text("1")

  inventory.open_cart()
  cart = CartPage(logged_in_page)

  assert cart.get_product_names() == [
    "Sauce Labs Bolt T-Shirt"
  ]

  assert cart.get_item_count() == 1

def test_cart_contents(logged_in_page):
  inventory = InventoryPage(logged_in_page)

  expected_products = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light"
  ]

  for product in expected_products:
    inventory.add_to_cart(product)

  inventory.open_cart()

  cart = CartPage(logged_in_page)

  actual_products = cart.get_product_names()

  assert sorted(actual_products) == sorted(expected_products)

def  test_remove_all_products_from_inventory(logged_in_page):
  inventory = InventoryPage(logged_in_page)
  products = [
      "Sauce Labs Bike Light",
      "Sauce Labs Bolt T-Shirt"
    ]
  for product in products:
    inventory.add_to_cart(product)

  for product in products:
    inventory.remove_from_cart(product)

  
def test_empty_cart(logged_in_page):
    inventory = InventoryPage(logged_in_page)

    products = [
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt"
    ]

    for product in products:
        inventory.add_to_cart(product)

    inventory.open_cart()

    cart = CartPage(logged_in_page)

    for product in products:
        cart.remove_product(product)

    expect(cart.items).to_have_count(0)
    expect(inventory.cart_badge).to_have_count(0)