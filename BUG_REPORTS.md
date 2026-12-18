# Sample Defect / Bug Reports

This document demonstrates structured defect logging following standard QA reporting format (**ID, Severity, Priority, Steps to Reproduce, Expected vs. Actual Result**).

---

### BUG-01: Checkout Continues With Whitespace-Only Postal Code
* **Module:** Checkout Step One (`/checkout-step-one.html`)
* **Severity:** Medium
* **Priority:** Medium
* **Environment:** Google Chrome / Windows 11 (`https://www.saucedemo.com/`)

#### Steps to Reproduce:
1. Log in as `standard_user`.
2. Add any product (e.g., `Sauce Labs Backpack`) to the cart.
3. Navigate to Cart → click **Checkout**.
4. Enter `Chinmayi` in First Name, `Gowda` in Last Name, and `"   "` (spaces only) in Postal Code.
5. Click **Continue**.

#### Expected Result:
Form validation should trim whitespace and reject `"   "` with `Error: Postal Code is required`.

#### Actual Result:
Checkout accepts whitespace-only input and proceeds to `/checkout-step-two.html` (Overview) without raising a validation error.

---

### BUG-02: Missing Password Mask Toggle on Login Screen
* **Module:** Authentication (`/`)
* **Severity:** Low
* **Priority:** Low

#### Description:
The password input field does not include an eye-icon toggle (`Show/Hide Password`), increasing login friction for mobile and desktop users entering complex credentials.
