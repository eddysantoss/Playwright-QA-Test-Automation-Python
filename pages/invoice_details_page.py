import re

from playwright.sync_api import expect


class InvoiceDetailsPage:
    """Page Object representing the invoice details page."""

    def __init__(self, page):
        self.page = page

    def _get_list_value(self, label):
        list_item = self.page.locator("li").filter(
            has=self.page.locator("span", has_text=label)
        ).first
        expect(list_item).to_be_visible()
        li_text = list_item.inner_text()
        return li_text.replace(label, "", 1).strip()

    def _get_table_value(self, label):
        row = self.page.locator("tr").filter(
            has=self.page.locator("td", has_text=label)
        ).first
        expect(row).to_be_visible()
        return row.locator("td").nth(1).inner_text().strip()

    def _get_section_text(self, heading):
        section_heading = self.page.get_by_role("heading", name=heading)
        expect(section_heading).to_be_visible()
        return section_heading.locator("xpath=following::div[1]").inner_text().strip()

    def _get_billing_values(self):
        billing_heading = self.page.get_by_role("heading", name="Billing Details")
        expect(billing_heading).to_be_visible()
        table = billing_heading.locator("xpath=following::table[1]")
        cells = table.locator("tbody tr td")
        values = [cells.nth(index).inner_text().strip() for index in range(3)]

        return {
            "DepositNow": values[0],
            "TaxVAT": values[1] if "." in values[1] else f"{values[1]}.00",
            "TotalAmount": values[2] if "." in values[2] else f"{values[2]}.00",
        }

    def get_invoice_details(self):
        invoice_heading = self.page.locator("h6")
        expect(invoice_heading).to_be_visible()
        invoice_number = invoice_heading.inner_text()
        invoice_number = re.sub(r"Invoice #| details", "", invoice_number, flags=re.IGNORECASE).strip()

        return {
            "HotelName": self.page.locator("h4").first.inner_text().strip(),
            "InvoiceDate": self._get_list_value("Invoice Date:"),
            "DueDate": self._get_list_value("Due Date:"),
            "InvoiceNumber": invoice_number,
            "BookingCode": self._get_table_value("Booking Code"),
            "CustomerDetails": self._get_section_text("Customer Details"),
            "Room": self._get_table_value("Room"),
            "CheckIn": self._get_table_value("Check-In"),
            "CheckOut": self._get_table_value("Check-Out"),
            "TotalStayCount": self._get_table_value("Total Stay Count"),
            "TotalStayAmount": self._get_table_value("Total Stay Amount"),
            **self._get_billing_values(),
        }
