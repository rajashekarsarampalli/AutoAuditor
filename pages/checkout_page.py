from playwright.sync_api import Page 
from decimal import Decimal

class CheckoutPage:

  def __init__(self,page: Page):
    self.page = page 
    self.confirmation_message = page.locator(".complete-header")
    self.first_name = page.locator("#first-name")
    self.last_name = page.locator("#last-name")
    self.postal_code = page.locator("#postal-code")
    self.continue_button = page.locator("#continue")
    self.finish_button = page.locator("#finish")

    self.error_message = page.locator('[data-test="error"]')
    self.subtotal = page.locator(".summary_subtotal_label")
    self.tax = page.locator(".summary_tax_label")
    self.total = page.locator(".summary_total_label")

  def fill_information(self,first,last,postal):
    self.first_name.fill(first)
    self.last_name.fill(last)
    self.postal_code.fill(postal)

  def continue_checkout(self):
    self.continue_button.click()

  def get_amount(self,locator):
    text = locator.inner_text()
    return Decimal(text.split("$")[-1].strip())

  def finish_checkout(self):
    self.finish_button.click()