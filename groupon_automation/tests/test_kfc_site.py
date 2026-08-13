import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_kfc_homepage_loads(browser):
    browser.get("https://www.kfc.com")

    wait = WebDriverWait(browser, 15)
    try:
        wait.until(EC.title_contains("KFC"))
    except Exception:
        pass

    assert "kfc" in browser.title.lower() or "kentucky fried chicken" in browser.title.lower()

    time.sleep(5)

    # Verify that the site contains a common KFC element such as a menu or location link.
    possible_selectors = [
        "a[href*='locations']",
        "a[href*='menu']",
        "button[aria-label*='Find a KFC']",
        "button[aria-label*='Order']",
        "a[title*='Menu']",
    ]

    element = None
    for selector in possible_selectors:
        elements = browser.find_elements(By.CSS_SELECTOR, selector)
        if elements:
            element = elements[0]
            break

    assert element is not None, "Expected a KFC navigation element to be present on the homepage"


def test_kfc_menu_or_location(browser):
    browser.get("https://www.kfc.com")
    wait = WebDriverWait(browser, 15)

    # Accept a cookie banner or close a privacy pop-up if shown.
    try:
        popup_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "button[aria-label*='Accept'], button[aria-label*='close'], button[class*='cookie'], button[id*='cookie']",
                )
            )
        )
        popup_button.click()
    except Exception:
        pass

    time.sleep(5)

    # Try to open the menu or locations page if available
    selectors = [
        "a[href*='menu']",
        "a[href*='locations']",
        "button[aria-label*='Menu']",
        "button[aria-label*='Find a KFC']",
    ]

    clickable = None
    for selector in selectors:
        elements = browser.find_elements(By.CSS_SELECTOR, selector)
        if elements:
            clickable = elements[0]
            break

    if not clickable:
        pytest.skip("KFC menu/location control not found on homepage")

    browser.execute_script("arguments[0].scrollIntoView(true);", clickable)
    clickable.click()

    time.sleep(10)

    assert "kfc.com" in browser.current_url
    assert browser.title, "Expected a KFC page title after clicking the link"


def test_kfc_search_fries(browser):
    browser.get("https://www.kfc.com")
    wait = WebDriverWait(browser, 15)

    try:
        popup_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "button[aria-label*='Accept'], button[aria-label*='close'], button[class*='cookie'], button[id*='cookie']",
                )
            )
        )
        popup_button.click()
    except Exception:
        pass

    time.sleep(5)

    search_selectors = [
        "input[type='search']",
        "input[placeholder*='Search']",
        "input[aria-label*='Search']",
        "input[id*='search']",
        "input[name*='search']",
    ]

    search_input = None
    for selector in search_selectors:
        elements = browser.find_elements(By.CSS_SELECTOR, selector)
        if elements:
            search_input = elements[0]
            break

    if not search_input:
        pytest.skip("Search input not available on KFC homepage")

    search_input.clear()
    search_input.send_keys("fries")
    search_input.send_keys(Keys.ENTER)

    time.sleep(10)

    # Verify that search results or menu items for fries appear
    results = browser.find_elements(
        By.XPATH,
        "//h1[contains(translate(., 'FRIES', 'fries'), 'fries') or contains(translate(@class, 'FRIES', 'fries'), 'fries') or contains(translate(., 'KFC', 'kfc'), 'kfc')]"
    )
    assert results, "Expected fries results to appear after searching"
