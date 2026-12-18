"""Automated E2E, Negative, and Functional Selenium WebDriver tests for SauceDemo."""
import os
import unittest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

BASE_URL = "https://www.saucedemo.com/"
SCREENSHOT_DIR = Path(__file__).resolve().parents[1] / "screenshots"


class TestSauceDemoQA(unittest.TestCase):
    """Selenium WebDriver QA test suite covering login, sorting, cart, and checkout."""

    def setUp(self):
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        options = Options()
        if os.getenv("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1366,900")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        # Disable Chrome password leak popup during automated test runs
        options.add_experimental_option(
            "prefs",
            {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
                "profile.password_manager_leak_detection": False,
            },
        )
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)
        self.driver.get(BASE_URL)

    def tearDown(self):
        if hasattr(self, "driver") and self.driver:
            self.driver.quit()

    def _login(self, username: str, password: str):
        self.wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()

    def _save_screenshot(self, filename: str):
        self.driver.save_screenshot(str(SCREENSHOT_DIR / filename))

    def test_01_valid_login_opens_inventory(self):
        """TC-01: Valid user login redirects to the Products inventory dashboard."""
        self._login("standard_user", "secret_sauce")
        title = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
        self.assertIn("inventory.html", self.driver.current_url)
        self.assertEqual(title.text, "Products")
        self._save_screenshot("01_valid_login_dashboard.png")

    def test_02_locked_user_login_shows_error(self):
        """TC-02 (Negative): Locked-out user sees clear error banner and stays on login page."""
        self._login("locked_out_user", "secret_sauce")
        err = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
        self.assertIn("Sorry, this user has been locked out.", err.text)
        self.assertNotIn("inventory.html", self.driver.current_url)
        self._save_screenshot("02_invalid_login_error.png")

    def test_03_product_price_sort_low_to_high(self):
        """TC-03: Selecting 'Price (low to high)' sorts inventory prices in ascending order."""
        self._login("standard_user", "secret_sauce")
        dropdown = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "product_sort_container")))
        Select(dropdown).select_by_value("lohi")

        price_elements = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        prices = [float(el.text.replace("$", "").strip()) for el in price_elements]
        self.assertGreater(len(prices), 0)
        self.assertEqual(prices, sorted(prices))
        self._save_screenshot("03_sorted_products.png")

    def test_04_add_to_cart_and_checkout_e2e(self):
        """TC-04 (E2E): Add backpack to cart, fill checkout form, and verify order confirmation."""
        self._login("standard_user", "secret_sauce")
        add_btn = self.wait.until(
            EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
        )
        add_btn.click()

        badge = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
        self.assertEqual(badge.text, "1")

        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

        self.wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys("Chinmayi")
        self.driver.find_element(By.ID, "last-name").send_keys("Gowda")
        self.driver.find_element(By.ID, "postal-code").send_keys("560085")
        self.driver.find_element(By.ID, "continue").click()

        self.wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()
        header = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "complete-header")))
        self.assertEqual(header.text, "Thank you for your order!")
        self._save_screenshot("04_checkout_complete.png")

    def test_05_checkout_missing_postal_code_validation(self):
        """TC-05 (Negative): Submitting checkout without postal code blocks progression and shows error."""
        self._login("standard_user", "secret_sauce")
        self.wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

        self.wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys("Chinmayi")
        self.driver.find_element(By.ID, "last-name").send_keys("Gowda")
        self.driver.find_element(By.ID, "continue").click()

        err = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
        self.assertEqual(err.text, "Error: Postal Code is required")
        self._save_screenshot("05_checkout_validation_error.png")


if __name__ == "__main__":
    unittest.main(verbosity=2)
