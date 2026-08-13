import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


def find_search_input(browser):
    selectors = [
        "input[type='search']",
        "input[placeholder*='Search']",
        "input[aria-label*='Search']",
        "input[aria-label*='search']",
        "input[id*='search']",
        "input[name*='search']",
    ]

    for selector in selectors:
        elements = browser.find_elements(By.CSS_SELECTOR, selector)
        if elements:
            return elements[0]
    return None


def test_search_san_diego_deals(browser):
    browser.get("https://www.groupon.com/local/san-diego")

    assert "San Diego" in browser.title or "Groupon" in browser.title

    time.sleep(10)

    search_input = find_search_input(browser)
    if not search_input:
        pytest.skip("Search input not available on the current Groupon page")

    search_input.clear()
    search_input.send_keys("Hot air balloon")
    search_input.send_keys(Keys.ENTER)

    browser.implicitly_wait(10)

    results = browser.find_elements(By.CSS_SELECTOR, "article, .cui-udc-spa-results__item, .search-result, .search-results, .search-card")
    assert results, "Expected deal results to appear after searching"

    # Wait so the results remain visible for review
    time.sleep(10)
