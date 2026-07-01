# SauceDemo UI Automation Framework

## Overview

This project is a UI Automation Framework developed for the SauceDemo e-commerce website using **Playwright**, **Python**, and **Pytest**. The framework follows the **Page Object Model (POM)** design pattern to provide a scalable, maintainable, and reusable automation solution.

The automation suite covers positive, negative, and end-to-end user scenarios, with support for HTML reporting, automatic screenshots on test failures, and GitHub Actions for continuous integration.

---

# Technology Stack

* **Programming Language:** Python 3.x
* **Automation Framework:** Playwright
* **Test Framework:** Pytest
* **Design Pattern:** Page Object Model (POM)
* **Reporting:** Pytest HTML Report
* **Version Control:** Git & GitHub
* **CI/CD:** GitHub Actions

---

# Framework Choice

## Why Playwright?

Playwright was selected because it offers:

* Fast and reliable browser automation
* Built-in auto-waiting for UI elements
* Cross-browser support (Chromium, Firefox, and WebKit)
* Excellent integration with Python and Pytest
* Stable execution with reduced flaky tests

## Why Page Object Model (POM)?

The framework follows the Page Object Model design pattern to:

* Separate page logic from test logic
* Improve code readability
* Promote code reusability
* Simplify maintenance when UI changes
* Reduce duplication across test scripts

---

# Project Structure

```text
saucedemo-playwright-framework/
│
├── .github/
│   └── workflows/
│       └── playwright.yml
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── reports/
│
├── screenshots/
│
├── test-cases/
│   └── SauceDemo_Manual_Test_Cases.csv
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_browser.py
│   ├── test_login_positive.py
│   ├── test_login_negative.py
│   ├── test_cart.py
│   ├── test_checkout_negative.py
│   └── test_e2e_purchase.py
│
├── utils/
│   ├── __init__.py
│   └── config.py
│
├── .gitignore
├── pytest.ini
├── README.md
└── requirements.txt
```

---

# Test Coverage

## Positive Test Cases

* Successful user login
* Add product to cart
* Complete checkout successfully

## Negative Test Cases

* Login with invalid credentials
* Login with empty credentials
* Checkout with missing mandatory fields

## End-to-End Test

* Complete purchase flow from login to successful order confirmation

---

# Features

* Page Object Model (POM)
* Reusable page classes
* Shared browser fixture using Pytest
* Configuration management through `config.py`
* Automatic screenshots on test failure
* HTML execution reports
* GitHub Actions workflow
* Clean and scalable project structure

---

# Manual Test Cases

The manual test cases used for automation are available in the `test-cases/` directory.

They include:

* Positive scenarios
* Negative scenarios
* End-to-end purchase scenario

These manual scenarios served as the basis for the automated test suite.

---

# Installation

## 1. Clone the Repository

```bash
git clone https://github.com/<your-github-username>/saucedemo-playwright-framework.git
cd saucedemo-playwright-framework
```

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Install Playwright Browsers

```bash
playwright install
```

---

# Running the Test Suite

Execute all automated tests:

```bash
pytest
```

Run a specific test file:

```bash
pytest tests/test_login_positive.py
```

Run tests with verbose output:

```bash
pytest -v
```

---

# Reports

After execution, an HTML report is generated inside the `reports/` directory.

The report contains:

* Total tests executed
* Passed and failed tests
* Execution duration
* Failure details
* Stack traces

---

# Screenshots

Whenever a test fails, the framework automatically captures a screenshot and stores it in the `screenshots/` directory.

These screenshots help with debugging and failure analysis.

---

# GitHub Actions

The repository includes a GitHub Actions workflow located at:

```text
.github/workflows/playwright.yml
```

On every push (or pull request), GitHub Actions automatically:

* Checks out the repository
* Sets up Python
* Installs project dependencies
* Installs Playwright browsers
* Executes the automation suite

---

# Configuration

Application configuration is maintained in:

```text
utils/config.py
```

This file stores reusable configuration values such as:

* Application URL
* Valid test credentials
* Invalid test credentials
* Test constants

Keeping configuration separate from test logic improves maintainability.

---

# Extension Plan

The framework has been designed for future enhancements, including:

* Parallel test execution using `pytest-xdist`
* Cross-browser execution (Chromium, Firefox, and WebKit)
* External test data (JSON/CSV/Excel)
* Allure reporting integration
* Logging and execution tracking
* Environment-based configuration (Development, QA, Production)
* Docker-based execution
* Integration with Jenkins or Azure DevOps pipelines

---

# Future Improvements

Potential future enhancements include:

* Data-driven testing
* API and UI integration testing
* Visual regression testing
* Retry mechanism for flaky tests
* Advanced reporting dashboards
* Cloud execution using BrowserStack or LambdaTest

---

# Author

Developed as a scalable UI Automation Framework using **Playwright**, **Python**, **Pytest**, and the **Page Object Model (POM)** to demonstrate maintainable automation practices for web application testing.
