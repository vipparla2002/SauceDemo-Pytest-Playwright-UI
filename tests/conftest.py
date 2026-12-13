import base64

import pytest
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import PASSWORD, STANDARD_USER


@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright):
    """saucedemo marks elements with data-test, not data-testid."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page).goto()


@pytest.fixture
def inventory_page(login_page: LoginPage) -> InventoryPage:
    return login_page.login(STANDARD_USER, PASSWORD)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Embed a screenshot of the failing page in the pytest-html report."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    page = item.funcargs.get("page")
    html = item.config.pluginmanager.getplugin("html")
    if page is None or html is None or page.is_closed():
        return
    png = base64.b64encode(page.screenshot(full_page=True)).decode()
    report.extras = getattr(report, "extras", []) + [html.extras.png(png, "Screenshot at failure")]


def pytest_html_report_title(report):
    report.title = "SauceDemo UI tests (Playwright + pytest)"
