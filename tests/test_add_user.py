from pages.login_page import LoginPage
from pages.admin_page import AdminPage
from pages.user_form_page import UserFormPage
from playwright.sync_api import sync_playwright

def test_add_user():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://opensource-demo.orangehrmlive.com/")

        LoginPage(page).login("Admin", "admin123")
        admin = AdminPage(page)
        admin.navigate()

        user = UserFormPage(page)
        user.add_user("Linda Anderson", "testUser01", "Test@1234")

        browser.close()
