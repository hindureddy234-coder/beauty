import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests on: chrome or edge",
    )


def get_driver_path(browser: str) -> str | None:
    if browser == "edge":
        path = os.path.abspath("drivers/msedgedriver.exe")
    else:
        path = os.path.abspath("drivers/chromedriver.exe")

    return path if os.path.exists(path) else None


@pytest.fixture(scope="session")
def browser(request):
    browser_name = request.config.getoption("--browser")
    driver_path = get_driver_path(browser_name)

    if browser_name == "edge":
        if driver_path:
            service = EdgeService(driver_path)
            driver = webdriver.Edge(service=service)
        else:
            driver = webdriver.Edge()
    else:
        if driver_path:
            service = ChromeService(driver_path)
            driver = webdriver.Chrome(service=service)
        else:
            driver = webdriver.Chrome()

    driver.maximize_window()
    yield driver
    driver.quit()
