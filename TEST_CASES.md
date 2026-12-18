# Test Cases Matrix — E-Commerce Web Application (SauceDemo)

| Test ID | Module | Scenario Type | Test Steps | Expected Result | Automated By |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Authentication | Positive | Enter `standard_user` + `secret_sauce` → Click Login | Redirects to `/inventory.html`; page header displays `Products` | `test_01_valid_login_opens_inventory` |
| **TC-02** | Authentication | Negative | Enter `locked_out_user` + `secret_sauce` → Click Login | Login blocked; error banner shows `Sorry, this user has been locked out.` | `test_02_locked_user_login_shows_error` |
| **TC-03** | Catalog & Sorting | Functional | Select `Price (low to high)` from product sort dropdown | All displayed item prices are ordered ascending (`$7.99` → `$49.99`) | `test_03_product_price_sort_low_to_high` |
| **TC-04** | Cart & Checkout | E2E Positive | Add Backpack to cart → Cart → Checkout → Fill Name & Zip (`560085`) → Finish | Cart badge updates to `1`; confirmation displays `Thank you for your order!` | `test_04_add_to_cart_and_checkout_e2e` |
| **TC-05** | Checkout Form | Negative / Boundary | Enter First Name & Last Name, leave Postal Code blank → Click Continue | Progression blocked; error message shows `Error: Postal Code is required` | `test_05_checkout_missing_postal_code_validation` |
