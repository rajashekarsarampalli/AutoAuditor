import pytest
from playwright.sync_api import expect 

@pytest.mark.parametrize(
  "first,last,postal,error",
  [
    ("","Kumar","500001","First Name is required"),
    ("Red","","500001","Last Name is required"),
    ("Red","Kumar","","Postal Code is required")
  ]
)

def test_checkout_validation(checkout_page,first,last,postal,error):
  checkout_page.fill_information(first,last,postal)
  checkout_page.continue_checkout()
  expect(checkout_page.error_message).to_contain_text(error)


def test_checkout_total(checkout_page):
  checkout_page.fill_information("Red","Kumar","500001")
  checkout_page.continue_checkout()
  subtotal = checkout_page.get_amount(checkout_page.subtotal)
  tax = checkout_page.get_amount(checkout_page.tax)
  total = checkout_page.get_amount(checkout_page.total)

  assert subtotal + tax == total , "Incorrect order total"


def test_successful_checkout(checkout_page):
  checkout_page.fill_information("Red","Kumar","500001")
  checkout_page.continue_checkout()
  checkout_page.finish_button.click()
  expect(checkout_page.page).to_have_url(
    "https://www.saucedemo.com/checkout-complete.html"
)
  message = checkout_page.page.locator(".complete-header")

  expect(checkout_page.confirmation_message).to_contain_text(
    "Thank you for your order!"
)

