from playwright.sync_api import Page,expect
from pages.login_page import LoginPage
import pytest


def test_login_valid(login_page):
  # page.goto("https://www.saucedemo.com/")
  # page.locator("#user-name").fill("standard_user")
  # page.locator("#password").fill("secret_sauce")
  # page.locator("#login-button").click()

  # expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


  login_page.navigate()

  login_page.login("standard_user","secret_sauce")

  expect(login_page.page).to_have_url(
    "https://www.saucedemo.com/inventory.html"
  )
  

@pytest.mark.parametrize(
    "username,password,error",[
      ("standard_user","wrong_password","Username and password do not match"),
      ("", "secret_sauce", "Username is required"),

      ("standard_user", "", "Password is required"),

      ("", "", "Username is required")

    ]
)

def test_login_invalid(login_page,username,password,error):
  # page.goto("https://www.saucedemo.com/")
  # page.locator("#user-name").fill(username)
  # page.locator("#password").fill(password)
  # page.locator("#login-button").click()

  # expect(page.locator('[data-test="error"]')).to_be_visible() 

  login_page.navigate()
  login_page.login(username,password)

  expect(login_page.error_message).to_contain_text(error)



