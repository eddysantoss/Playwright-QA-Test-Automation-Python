from playwright.sync_api import expect


class HomePage:
    def __init__(self, page):
        self.page = page
        self.logout_button = "a[href='/logout']"

    def logout(self):
        """Perform logout and wait until the login page is visible."""
        logout_link = self.page.locator(self.logout_button)
        expect(logout_link).to_be_visible()
        logout_link.click()
        expect(self.page.locator("h1")).to_have_text("Login")
        
