import re
from playwright.sync_api import Page, expect


def login_nav(page: Page, user_name, password):
    page.goto("https://www.saucedemo.com/")

    # Expect a title "to contain" a substring.
    expect(page).to_have_title(re.compile("Swag Labs"))
    username_element = page.locator("[data-test=\"username\"]")
    password_element = page.locator("[data-test=\"password\"]")
    username_element.fill(user_name)
    print(f"user name filled: {user_name}")
    password_element.fill(password)
    print(f"user name filled: {password}")
    login_btn = page.get_by_role("button", name="Login")
    login_btn.click( timeout=10000)

def test_locked_user(page: Page):
    # Testing negative case: Locked out user
    user_name = "locked_out_user"
    password = "secret_sauce"
    login_nav(page, user_name, password)
    error_btn = page.get_by_text("Epic sadface: Sorry, this user has been locked out.")
    expect(error_btn).to_be_visible(timeout=10000)

def test_error_user(page: Page):
    # Testing negative case: User sees unwanted function strings in the UI.
    user_name = "error_user"
    password = "secret_sauce"
    login_nav(page, user_name, password)
    # Assert this function string seen in the UI
    expect(page.get_by_text("carry.allTheThings()")).to_be_visible(timeout=10000)
    
    



    
