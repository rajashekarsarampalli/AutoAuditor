from pages.inventory_page import InventoryPage 
import pytest

def test_products_available(logged_in_page):
  inventory = InventoryPage(logged_in_page)
  assert inventory.get_product_count() > 0

# def test_price_low_to_high(logged_in_page,option,reverse):
#   inventory = InventoryPage(logged_in_page)
#   # inventory.sort_products("lohi")
#   inventory.sort_products(option)
#   prices = inventory.get_prices()

#   assert prices == sorted(prices)

# def test_price_high_to_low(logged_in_page):
#   inventory = InventoryPage(logged_in_page)
#   inventory.sort_products("hilo")
#   prices = inventory.get_prices()
#   assert prices == sorted(prices,reverse=True)

@pytest.mark.parametrize(
    "option,reverse",
    [("lohi",False),
     ("hilo",True)
     ]
)

def test_price_sorting(logged_in_page,option,reverse):
  inventory = InventoryPage(logged_in_page)
  inventory.sort_products(option)

  prices = inventory.get_prices()

  assert prices, "No product prices found"
  assert prices == sorted(prices,reverse=reverse)


