# E-Commerce End-to-End UI Automation Framework

An end-to-end web UI automation testing framework built using **Python, Selenium WebDriver, and Pytest**. This project demonstrates practical automation testing skills using the Page Object Model (POM) design pattern.

## 🌐 Application Under Test

**Website:** https://www.saucedemo.com/

SauceDemo is a publicly available demo e-commerce application used for practicing software testing and automation.

## 🛠️ Tech Stack

- Python
- Selenium WebDriver 4
- Pytest
- Page Object Model (POM)
- pytest-html
- Git and GitHub

## 📌 Testing Scope

The framework covers the following application functionalities:

| Module | Test Scenarios |
|---|---|
| Login | Valid login, invalid credentials, empty fields, locked-out user and logout |
| Inventory | Product listing and product sorting |
| Shopping Cart | Add products, verify cart items, remove products and empty cart |
| Checkout | Required-field validation and successful purchase |

## 📊 Test Execution Results

The framework contains **23 automated test cases**.

| Module | Test Cases |
|---|---:|
| Login | 8 |
| Inventory & Sorting | 6 |
| Shopping Cart | 5 |
| Checkout | 4 |
| **Total** | **23** |

**Latest recorded execution:**
- Passed: 23
- Failed: 0
- Execution time: Approximately 2 minutes 14 seconds.

## 📁 Project Structure

```text
E-Commerce-UI-Automation-Framework/
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── utilities/
│   ├── config.py
│   └── logger.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/khushikush08/E-Commerce-UI-Automation-Framework.git
```

### 2. Navigate to the project directory

```bash
cd E-Commerce-UI-Automation-Framework
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

**Prerequisite:** Python 3.10 or later and Google Chrome must be installed. Selenium Manager normally handles compatible browser driver setup automatically.

## ▶️ Running the Tests

Run the complete test suite:

```bash
pytest -v
```

Run a specific test module:

```bash
pytest tests/test_login.py -v
```

## 📄 HTML Test Report

Create a reports directory:

```bash
mkdir reports
```

Generate an HTML test report:

```bash
pytest --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in your browser to view the execution results.

## 🔍 Key Automation Features

- Page Object Model for reusable and maintainable code.
- Explicit waits for reliable browser interactions.
- Pytest fixtures for browser setup and teardown.
- Parameterized testing for multiple login scenarios.
- Failure screenshots for debugging.
- Logging for test execution tracking.
- HTML test reporting.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Web application automation testing.
- Writing and executing Selenium test scripts.
- Organizing automation frameworks using POM.
- Identifying and debugging automation failures.
- Using Git and GitHub for version control.

## 📝 Resume Description

Developed an E-Commerce End-to-End UI Automation Framework using Python, Selenium WebDriver, and Pytest. Implemented Page Object Model (POM), explicit waits, reusable page classes, and automated 23 test cases covering login, inventory, shopping cart, and checkout functionalities. Integrated failure screenshots, execution logging, and HTML test reporting.

## 👩‍💻 Author

**Khushi Kumari**

GitHub: https://github.com/khushikush08
