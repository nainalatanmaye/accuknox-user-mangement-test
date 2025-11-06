from pages.login_page import LoginPage
from pages.admin_page import AdminPage
from playwright.sync_api import sync_playwright, expect

def test_validate_user():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://opensource-demo.orangehrmlive.com/")

        LoginPage(page).login("Admin", "admin123")
        admin = AdminPage(page)
        admin.navigate()
        admin.search_user("testUser01")

        expect(page.get_by_text("Disabled")).to_be_visible()

        browser.close()
