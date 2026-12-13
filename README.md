# SauceDemo UI tests: Playwright + pytest

[![Playwright tests](https://github.com/vipparla2002/SauceDemo-Pytest-Playwright-UI/actions/workflows/playwright.yml/badge.svg)](https://github.com/vipparla2002/SauceDemo-Pytest-Playwright-UI/actions/workflows/playwright.yml)

**TL;DR:** A small, runnable UI test suite for the [saucedemo.com](https://www.saucedemo.com) demo shop, written in Python with Playwright and pytest. It runs on Chromium, Firefox and WebKit whenever CI is started by hand (Actions → Playwright tests → Run workflow). When a test fails, the HTML report, a screenshot and a Playwright trace are kept as build artifacts.

## What it shows

- **Playwright's own patterns:** role and test-id locators (`get_by_role`, `get_by_test_id`) and web-first `expect(...)` assertions. Nothing waits on a fixed sleep.
- **pytest-playwright used as intended:** its `page` fixture, `base_url` in `pytest.ini`, and `--browser`, `--screenshot` and `--tracing` instead of hand-rolled browser setup.
- **Data-driven tests:** `@pytest.mark.parametrize` covers every saucedemo account, every login failure and every mandatory checkout field.
- **Page objects that return page objects**, so a flow reads like the user journey: `login(...).add_to_cart(...).open_cart().checkout()`.
- **A documented known defect:** `problem_user` cannot type a last name. That test is a strict `xfail`, so the build goes red if the behaviour ever changes.
- **Cross-browser CI:** a GitHub Actions matrix over three browsers, started by hand, with HTML reports uploaded for every run.

## Coverage

The manual cases in [`test-cases/UItestCases.csv`](test-cases/UItestCases.csv) map to these tests:

| Manual case | Test |
|---|---|
| POS-001 Successful login | `test_login.py::test_valid_user_reaches_inventory` (all 5 accounts that can log in) |
| POS-002 Add product to cart | `test_cart.py::test_add_product_to_cart` |
| POS-003 Complete order | `test_checkout.py::test_complete_purchase_and_logout` |
| NEG-001 Invalid login | `test_login.py::test_login_is_rejected[unknown-user]` |
| NEG-002 Empty credentials | `test_login.py::test_login_is_rejected[empty-credentials]` |
| NEG-003 First name required | `test_checkout.py::test_checkout_requires_customer_details[missing-first-name]` |
| E2E-001 Purchase, then log out | `test_checkout.py::test_complete_purchase_and_logout` |

Extra tests cover a wrong password, an empty username or password, the locked-out user, opening the inventory without logging in, removing items, a cart with several items, and each remaining checkout field. That is 22 tests per browser.

## Run it locally

```bash
git clone https://github.com/vipparla2002/SauceDemo-Pytest-Playwright-UI.git
cd SauceDemo-Pytest-Playwright-UI

python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium firefox webkit
```

```bash
pytest                                  # all tests, Chromium, headless
pytest --browser firefox                # another browser
pytest --browser webkit --headed        # watch it run
pytest -m smoke                         # critical path only
pytest -k checkout                      # tests matching a name
pytest --browser chromium --browser firefox --browser webkit   # all three
```

Open `reports/report.html` for the results. When a test fails, its screenshot is embedded in the report, and `test-results/` holds the PNG and a `trace.zip`. Open the trace with `python -m playwright show-trace <path>/trace.zip`.

![pytest-html report](docs/report.png)

## Project layout

```text
.
├── .github/workflows/playwright.yml   # CI: browser matrix, report and trace artifacts
├── pages/                             # page objects
│   ├── base_page.py                   # header, cart link, menu and logout shared by every page
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py               # information, overview and complete steps
├── tests/
│   ├── conftest.py                    # data-test id attribute, login fixtures, screenshot in report
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
├── test-cases/UItestCases.csv         # manual test cases the automation is based on
├── utils/config.py                    # demo accounts and test data
├── docs/report.png
├── pytest.ini                         # base_url, markers, report, screenshot and trace options
└── requirements.txt
```

## Design notes

- **Locators.** saucedemo marks its elements with `data-test`, so `conftest.py` sets that as Playwright's test-id attribute. Tests use `get_by_test_id("checkout")` instead of CSS strings, and `get_by_role` where the accessible name is the clearest handle (the menu button, the add and remove buttons inside a product card).
- **Waiting.** All waiting is done by Playwright's auto-wait and `expect` retries. The one slow account, `performance_glitch_user`, gets a longer `expect` timeout in its own test instead of a sleep.
- **Isolation.** Every test gets a fresh browser context from pytest-playwright, so no test depends on another's cart or session.
- **Credentials.** The accounts in `utils/config.py` are the public demo accounts shown on saucedemo's login page. A real project would read them from environment variables or a secrets store.

## Next steps

- Run in parallel with `pytest-xdist`.
- Add API-level setup (e.g. seeding the cart via storage state) to shorten the UI flows.
- Add visual checks for `visual_user`.
