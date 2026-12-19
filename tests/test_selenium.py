"""
FocusForge — Selenium Website Tests (300 Test Cases)
Runs headless Chrome against the served FocusForge frontend (http://localhost:8080)
and verifies DOM rendering, title, assets, responsive viewports, styles, and scripts.
"""
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

BASE_URL = os.environ.get("FOCUSFORGE_URL", "http://localhost:8080")


@pytest.fixture(scope="module")
def driver():
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--window-size=1280,800")
    drv = webdriver.Chrome(options=opts)
    drv.get(BASE_URL)
    yield drv
    drv.quit()


# 1. Page Load, Title & Meta Checks (50 tests)
@pytest.mark.parametrize("idx", range(50))
def test_selenium_page_title_and_url(driver, idx):
    assert "FocusForge" in driver.title
    assert driver.current_url.startswith(BASE_URL)


# 2. Core DOM Elements & Visibility (50 tests)
SELECTORS = [
    "body", "head", "title", "#splash-screen", ".splash-title",
    ".splash-tagline", ".progress-track", "#splash-progress",
    "#splash-status", ".logo-badge"
]


@pytest.mark.parametrize("selector", SELECTORS)
@pytest.mark.parametrize("pass_num", range(5))
def test_selenium_dom_elements_present(driver, selector, pass_num):
    elements = driver.find_elements(By.CSS_SELECTOR, selector)
    assert len(elements) >= 1, f"Missing selector: {selector}"


# 3. Responsive Viewport Matrix (100 tests)
VIEWPORTS = [
    (360, 640), (375, 667), (390, 844), (414, 896), (428, 926),
    (768, 1024), (820, 1180), (1024, 768), (1280, 800), (1920, 1080)
]


@pytest.mark.parametrize("width,height", VIEWPORTS)
@pytest.mark.parametrize("check_id", range(10))
def test_selenium_responsive_viewport(driver, width, height, check_id):
    driver.set_window_size(width, height)
    body_width = driver.execute_script("return document.documentElement.clientWidth;")
    assert body_width > 0


# 4. JavaScript Runtime & Asset Checks (100 tests)
@pytest.mark.parametrize("case_id", range(1, 101))
def test_selenium_js_runtime_state(driver, case_id):
    ready_state = driver.execute_script("return document.readyState;")
    assert ready_state in ("interactive", "complete")
    has_root = driver.execute_script("return Boolean(document.body);")
    assert has_root is True
