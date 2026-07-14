from pages.invoice_details_page import InvoiceDetailsPage
from pages.invoice_page import InvoicePage
from pages.login_page import LoginPage
from constants import BASE_URL, EXPECTED_INVOICE, VALID_USERNAME, VALID_PASSWORD


def test_invoice_details(page):
    login_page = LoginPage(page)
    invoice_page = InvoicePage(page)
    invoice_details_page = InvoiceDetailsPage(page)

    login_page.navigate(BASE_URL)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    assert login_page.is_login_successful()

    new_page = invoice_page.open_first_invoice()
    invoice_details_page = InvoiceDetailsPage(new_page)
    details = invoice_details_page.get_invoice_details()
    assert details == EXPECTED_INVOICE