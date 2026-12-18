# Selenium WebDriver QA Automation Suite (E-Commerce Web Flow)

**Author:** Chinmayi C Gowda  
**Role Target:** QA / Software Testing Intern  
**Tech Stack:** Python, Selenium WebDriver 4, `unittest`, Explicit Waits (`WebDriverWait`), Google Chrome  

---

## 📌 Project Overview
An end-to-end automated web UI testing suite built with **Python + Selenium WebDriver** targeting an e-commerce workflow (`saucedemo.com`). It validates positive user journeys, negative authentication checks, dynamic UI sorting, form field validation, and automatically captures screenshot evidence on every test run.

---

## 🧪 Automated Test Coverage

| Test ID | Test Case | Type | Screenshot Evidence |
| :--- | :--- | :--- | :--- |
| **TC-01** | Valid Login → Inventory Dashboard | Positive | `screenshots/01_valid_login_dashboard.png` |
| **TC-02** | Locked-Out User Error Handling | Negative | `screenshots/02_invalid_login_error.png` |
| **TC-03** | Product Sorting (`Price: Low to High`) | Functional | `screenshots/03_sorted_products.png` |
| **TC-04** | Add to Cart & Full Checkout Flow | E2E | `screenshots/04_checkout_complete.png` |
| **TC-05** | Blank Postal Code Checkout Validation | Negative | `screenshots/05_checkout_validation_error.png` |

📄 Full details: [`TEST_CASES.md`](TEST_CASES.md) · [`BUG_REPORTS.md`](BUG_REPORTS.md)

---

## 📸 Sample Execution Screenshots

| Valid Login & Inventory | Checkout Confirmation | Validation Error Check |
| :---: | :---: | :---: |
| ![Valid Login](screenshots/01_valid_login_dashboard.png) | ![Checkout Complete](screenshots/04_checkout_complete.png) | ![Validation Error](screenshots/05_checkout_validation_error.png) |

---

## 🚀 How to Run Locally

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\activate   # Windows PowerShell

# 2. Install Selenium
pip install -r requirements.txt

# 3. Run in headless mode (default)
python -m unittest tests/test_saucedemo_qa.py -v

# 4. Run with visible Chrome browser window (for live demos)
$env:HEADLESS="0"; python -m unittest tests/test_saucedemo_qa.py -v
```
