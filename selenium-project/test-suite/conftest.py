import pytest
import os
import uuid
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    os.environ.pop("LD_LIBRARY_PATH", None)
    user_dir = f"/var/tmp/chrome-{uuid.uuid4()}"
    os.makedirs(user_dir, exist_ok=True)

    options = Options()
    options.binary_location = "/usr/bin/google-chrome"
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument(f"--user-data-dir={user_dir}")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
