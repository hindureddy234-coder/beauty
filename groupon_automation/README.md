# Groupon Automation Learning

This folder contains a sample Selenium automation test for learning how to test Groupon-like public web pages.

## Setup

1. Install dependencies:
   ```powershell
   pip install selenium pytest
   ```
2. Download a browser driver for your browser:
   - Chrome: https://sites.google.com/a/chromium.org/chromedriver/
   - Edge: https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/

3. Save the driver executable to a known folder and update the test path in `conftest.py`.

## Run

```powershell
cd groupon_automation
pytest -q
```
