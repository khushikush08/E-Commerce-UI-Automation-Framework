# E-Commerce End-to-End UI Automation Framework

A portfolio project demonstrating browser UI automation using Python, Selenium WebDriver, Pytest and the Page Object Model (POM).

## Application under test
SauceDemo: https://www.saucedemo.com/

This is a public demo application. Test behaviour and availability can change; verify results against the live site.

## Tech stack
- Python
- Selenium WebDriver 4
- Pytest
- Page Object Model
- pytest-html
- Git and GitHub

## Coverage
- Login: valid, invalid, empty fields, locked-out user and logout
- Inventory: product listing and sorting by name/price
- Cart: add one/multiple products, verify cart, remove product and empty cart
- Checkout: required-field validation and purchase completion

## Project structure
```text
pages/       Page Object classes
tests/       Automated test cases
utilities/   Configuration and logging
screenshots/ Failure screenshots (generated)
logs/        Execution log (generated)
conftest.py  Browser fixture and failure screenshot hook
pytest.ini   Pytest configuration
```

## Setup
1. Install Python 3.10 or later.
2. Clone/download this repository.
3. Create and activate a virtual environment:
   - Windows: `python -m venv venv`
   - Windows PowerShell: `venv\Scripts\Activate.ps1`
4. Install dependencies: `pip install -r requirements.txt`
5. Run tests: `pytest`

Selenium Manager normally handles compatible browser driver setup automatically. Chrome must be installed.

## Reports
Generate an HTML report:
`pytest --html=reports/report.html --self-contained-html`

Create the `reports` folder first if it does not exist.

## Notes
- Tests run independently with a fresh browser per test.
- Failure screenshots are saved under `screenshots/`.
- Execution logs are saved under `logs/test_execution.log`.
- The framework uses public SauceDemo demo credentials; do not use real personal credentials.
- A passing local run is not guaranteed until the live demo application is available and the tests are executed.

## Resume description
Developed an E-Commerce UI Automation Testing Framework using Python, Selenium WebDriver and Pytest. Applied Page Object Model, explicit waits, parameterized login tests, cart and checkout validations, failure screenshots and execution logging. Generated HTML test reports and maintained the project using Git.
