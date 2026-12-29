from playwright.sync_api import Page 

class InventoryPage:

  def __init__(self,page: Page):
    self.page = page
    self.cart_badge = page.locator(".shopping_cart_badge")
    self.cart_link = page.locator(".shopping_cart_link")

    self.products = page.locator(".inventory_item")
    self.prices = page.locator(".inventory_item_price")
    self.sort_dropdown = page.locator(
      '[data-test="product-sort-container"]'
    )

  def get_product_count(self):
    return self.products.count()

  def sort_products(self,option):
    self.sort_dropdown.select_option(option)

  def get_prices(self):
    prices = self.prices.all_text_contents()
    return [float(price.replace("$", "")) for price in prices]

  def get_product(self,name):
    return self.products.filter(
      has=self.page.locator(".inventory_item_name").get_by_text(
        name,exact=True
      )
    )

  def add_to_cart(self,name):
    product = self.get_product(name)
    product.get_by_role("button",name="Add to cart").click()

  def remove_from_cart(self,name):
    product = self.get_product(name)
    product.get_by_role(
      "button",name="Remove",exact=True
    ).click()

  def open_cart(self):
    self.cart_link.click()