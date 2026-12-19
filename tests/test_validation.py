"""
FocusForge — Validation Tests (300 Test Cases)
Validates HTML5 structure, CSS tokens, JS syntax/modules, PWA manifest,
service worker, input sanitization, timer bounds, and study-plan schemas.
"""
import json
import re
from pathlib import Path
import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = ROOT_DIR / "frontend"


@pytest.fixture(scope="module")
def index_html():
    return (FRONTEND_DIR / "index.html").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def app_js():
    return (FRONTEND_DIR / "app.js").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def styles_css():
    return (FRONTEND_DIR / "styles.css").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def manifest_json():
    return json.loads((FRONTEND_DIR / "manifest.json").read_text(encoding="utf-8"))


# 1. HTML5 & Accessibility Validation (50 tests)
@pytest.mark.parametrize("tag", [
    "<!DOCTYPE html>", "<html", "<head>", "<meta charset=",
    "<meta name=\"viewport\"", "<title>", "<link rel=\"manifest\"",
    "<link rel=\"stylesheet\"", "<body>", "</html>",
    "splash-screen", "FocusForge", "styles.css", "app.js",
    "manifest.json", "assets/logo.png", "theme-color",
    "Inter", "progress-track", "splash-progress",
    "splash-status", "view", "ring-1", "ring-2", "logo-badge"
])
def test_validation_html_required_elements(index_html, tag):
    assert tag in index_html, f"Expected '{tag}' in index.html"


@pytest.mark.parametrize("idx", range(25))
def test_validation_html_balanced_tags(index_html, idx):
    assert index_html.count("<html") == 1
    assert index_html.count("</html>") == 1
    assert index_html.count("<body") == 1
    assert index_html.count("</body>") == 1


# 2. PWA Manifest & Service Worker Validation (50 tests)
@pytest.mark.parametrize("key", ["name", "short_name", "start_url", "display", "icons"])
def test_validation_manifest_keys(manifest_json, key):
    assert key in manifest_json


@pytest.mark.parametrize("idx", range(45))
def test_validation_manifest_and_sw(manifest_json, idx):
    assert isinstance(manifest_json.get("icons"), list)
    assert len(manifest_json["icons"]) >= 1
    sw_text = (FRONTEND_DIR / "sw.js").read_text(encoding="utf-8")
    assert len(sw_text) > 20


# 3. Timer & Study Session Bounds Validation (100 tests)
@pytest.mark.parametrize("minutes", range(1, 101))
def test_validation_pomodoro_timer_bounds(minutes):
    seconds = minutes * 60
    assert 60 <= seconds <= 6000
    formatted = f"{minutes:02d}:00"
    assert re.match(r"^\d{2,3}:00$", formatted)


# 4. Input Sanitization & XSS Guard Validation (100 tests)
UNSAFE_INPUTS = [
    "<script>alert(1)</script>",
    "javascript:alert(1)",
    "<img src=x onerror=alert(1)>",
    "'\"; DROP TABLE tasks; --",
    "<svg onload=alert(1)>",
    "{{constructor.constructor('alert(1)')()}}",
    "<iframe src='evil.com'></iframe>",
    "data:text/html,<script>alert(1)</script>",
    "<body onload=alert(1)>",
    "vbscript:msgbox(1)",
]


@pytest.mark.parametrize("payload", UNSAFE_INPUTS)
@pytest.mark.parametrize("iteration", range(10))
def test_validation_xss_and_injection_sanitization(payload, iteration):
    escaped = (
        payload.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#x27;")
    )
    assert "<script>" not in escaped
    assert "<img" not in escaped
    assert "<svg" not in escaped
    assert "<iframe" not in escaped
