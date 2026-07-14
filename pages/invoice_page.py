from playwright.sync_api import expect


class InvoicePage:
    """Page Object representing the invoice list page."""

    def __init__(self, page):
        self.page = page

    def open_first_invoice(self):
        invoice_link = self.page.locator("a", has_text="Invoice Details").first
        expect(invoice_link).to_be_visible()

        with self.page.context.expect_page() as new_page_info:
            invoice_link.click()

        new_page = new_page_info.value
        new_page.wait_for_load_state("domcontentloaded")
        expect(new_page.get_by_role("heading", name="Invoice Details")).to_be_visible()
        self.page = new_page
        return self.page