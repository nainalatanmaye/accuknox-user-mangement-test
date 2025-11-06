class UserFormPage:
    def __init__(self, page):
        self.page = page

    def add_user(self, emp_name, username, password):
        self.page.get_by_text("Add").click()
        self.page.locator("(//div[@class='oxd-select-text-input'])[1]").click()
        self.page.get_by_text("ESS").click()
        self.page.locator("input[placeholder='Type for hints...']").fill(emp_name)
        self.page.get_by_text(emp_name).click()
        self.page.locator("(//input[@class='oxd-input oxd-input--active'])[2]").fill(username)
        self.page.locator("(//input[@type='password'])[1]").fill(password)
        self.page.locator("(//input[@type='password'])[2]").fill(password)
        self.page.get_by_text("Save").click()
