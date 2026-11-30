import pytest
import tempfile
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--remote-debugging-port=9222")
    options.add_argument(f"--user-data-dir={tempfile.mkdtemp()}")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
