import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_groupon_search_and_open_deal(browser):
    browser.get("https://www.groupon.com/local/san-diego")

    assert "Groupon" in browser.title or "San Diego" in browser.title

    wait = WebDriverWait(browser, 12)

    # Accept cookies or dismiss popups if present
    try:
        close_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label*='close'], button[aria-label*='Close']"))
        )
        close_button.click()
    except Exception:
        pass

    # Locate the search input if available and perform a search
    try:
        search_input = browser.find_element(By.CSS_SELECTOR, "input[placeholder*='Search']")
        search_input.clear()
        search_input.send_keys("spa")
        search_input.send_keys(Keys.ENTER)

        wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "article, .search-result, .cui-udc-spa-results__item"))
        )
    except Exception:
        pytest.skip("Search input is not available or Groupon changed the search UI")

    # Click the first deal card and verify navigation to details page
    cards = browser.find_elements(By.CSS_SELECTOR, "article a, .search-result a, .cui-udc-spa-results__item a")
    assert cards, "Expected at least one deal card to be visible"

    first_deal = cards[0]
    browser.execute_script("arguments[0].scrollIntoView(true);", first_deal)
    first_deal.click()

    wait.until(EC.url_changes("https://www.groupon.com/local/san-diego"))
    assert "groupon.com" in browser.current_url
    assert browser.title, "Expected deal page to have a title"

    # Wait so the opened deal page remains visible for review
    time.sleep(10)
