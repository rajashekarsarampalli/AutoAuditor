from playwright.sync_api import Page

class CartPage:

  def __init__(self,page: Page):
    self.page = page 

    self.items = page.locator(".cart_item")
    self.product_names = page.locator(".inventory_item_name")
    self.checkout_button = page.locator("#checkout")

  def get_product_names(self):
    return self.product_names.all_text_contents()

  def get_item_count(self):
    return self.items.count()

  def remove_product(self,name):
    product = self.items.filter(
      has=self.page.get_by_text(name,exact=True)
    )

    product.get_by_role(
      "button",name="Remove",exact="True"
    ).click()

  def checkout(self):
    self.checkout_button.click()