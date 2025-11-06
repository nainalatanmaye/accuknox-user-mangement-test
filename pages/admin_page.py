class AdminPage:
    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.get_by_text("Admin").click()

    def search_user(self, username):
        self.page.locator("input[placeholder='Username']").fill(username)
        self.page.get_by_text("Search").click()

    def delete_user(self):
        self.page.locator("i.oxd-icon.bi-trash").first.click()
        self.page.get_by_text("Yes, Delete").click()
