import os
from datetime import datetime

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def page():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=os.getenv("CI", "").lower() == "true"
        )

        context = browser.new_context()

        page = context.new_page()

        yield page

        context.close()
        browser.close()


# ---------- Screenshot on Failure ----------

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        page = item.funcargs.get("page")

        if page:

            os.makedirs("screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            file_name = f"screenshots/{item.name}_{timestamp}.png"

            page.screenshot(path=file_name, full_page=True)

            print(f"\nScreenshot saved: {file_name}")
