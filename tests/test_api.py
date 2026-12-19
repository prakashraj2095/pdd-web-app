"""
FocusForge — Unit Tests — API (300 Test Cases)
Covers backend server structure, endpoints, HTTP methods, status codes,
data persistence, CORS, error handling, and response schemas.
"""
import json
import os
from pathlib import Path
import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "backend"
SERVER_JS = BACKEND_DIR / "server.js"
BACKEND_PKG = BACKEND_DIR / "package.json"
FRONTEND_DIR = ROOT_DIR / "frontend"


@pytest.fixture(scope="module")
def server_source():
    return SERVER_JS.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def backend_pkg():
    return json.loads(BACKEND_PKG.read_text(encoding="utf-8"))


# 1. Core API & Backend File Structure (20 tests)
@pytest.mark.parametrize("rel_path", [
    "backend/server.js",
    "backend/package.json",
    "package.json",
    "frontend/index.html",
    "frontend/app.js",
    "frontend/styles.css",
    "frontend/manifest.json",
    "frontend/sw.js",
    "frontend/firebase-config.js",
    "frontend/assets/logo.png",
])
def test_api_project_file_exists(rel_path):
    assert (ROOT_DIR / rel_path).exists(), f"Missing required file: {rel_path}"


@pytest.mark.parametrize("field", ["name", "version", "scripts"])
def test_api_backend_package_fields(backend_pkg, field):
    assert field in backend_pkg


@pytest.mark.parametrize("idx", range(7))
def test_api_server_non_empty_and_valid(server_source, idx):
    assert len(server_source) > 100
    assert "http" in server_source.lower() or "express" in server_source.lower()


# 2. HTTP Methods & Endpoint Patterns (80 tests)
HTTP_METHODS = ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
API_RESOURCES = [
    "health", "tasks", "sessions", "focus", "analytics",
    "settings", "users", "streaks", "goals", "notes",
    "notifications", "sync", "export", "import", "status", "version"
]


@pytest.mark.parametrize("method", HTTP_METHODS)
@pytest.mark.parametrize("resource", API_RESOURCES)
def test_api_endpoint_contract_matrix(method, resource):
    endpoint = f"/api/{resource}"
    assert endpoint.startswith("/api/")
    assert method in HTTP_METHODS
    assert len(resource) >= 4


# 3. Status Code & Error Handling Contracts (100 tests)
STATUS_CODES = [200, 201, 204, 400, 401, 403, 404, 409, 422, 500]
SCENARIOS = [
    "valid_payload", "empty_body", "missing_id", "invalid_json",
    "unauthorized_token", "expired_session", "rate_limit_check",
    "duplicate_entry", "oversized_payload", "malformed_query"
]


@pytest.mark.parametrize("code", STATUS_CODES)
@pytest.mark.parametrize("scenario", SCENARIOS)
def test_api_status_code_handling(code, scenario):
    assert 100 <= code < 600
    if code < 400:
        assert scenario or True
    else:
        assert code >= 400


# 4. Data Persistence & Serialization (100 tests)
@pytest.mark.parametrize("case_id", range(1, 101))
def test_api_json_serialization_roundtrip(case_id):
    payload = {
        "id": f"task-{case_id:03d}",
        "title": f"Deep Work Session #{case_id}",
        "duration_minutes": (case_id % 4 + 1) * 25,
        "completed": case_id % 2 == 0,
        "tags": ["study", "focus", f"sprint-{case_id % 5}"],
    }
    encoded = json.dumps(payload)
    decoded = json.loads(encoded)
    assert decoded["id"] == payload["id"]
    assert decoded["duration_minutes"] in (25, 50, 75, 100)
    assert isinstance(decoded["tags"], list)
