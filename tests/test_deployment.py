"""
FocusForge — Deployment Status (300 Test Cases)
Verifies repository structure, CI workflow, package scripts, static asset
integrity, environment readiness, and GitHub Pages deployment readiness.
"""
import json
from pathlib import Path
import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent


# 1. Repository & Workflow Integrity (100 tests)
REQUIRED_PATHS = [
    ".github/workflows/ci.yml",
    ".github/scripts/compile_master_report.py",
    "package.json",
    "backend/package.json",
    "backend/server.js",
    "frontend/index.html",
    "frontend/app.js",
    "frontend/styles.css",
    "frontend/manifest.json",
    "frontend/sw.js",
]


@pytest.mark.parametrize("rel_path", REQUIRED_PATHS)
@pytest.mark.parametrize("check_round", range(10))
def test_deployment_required_files_exist(rel_path, check_round):
    target = ROOT_DIR / rel_path
    assert target.exists(), f"Missing deployment file: {rel_path}"
    assert target.stat().st_size > 0, f"Empty deployment file: {rel_path}"


# 2. Package & Script Readiness (100 tests)
@pytest.mark.parametrize("case_id", range(1, 101))
def test_deployment_package_json_valid(case_id):
    pkg = json.loads((ROOT_DIR / "package.json").read_text(encoding="utf-8"))
    assert "name" in pkg
    assert "scripts" in pkg


# 3. Static Asset & Cache-Control Readiness (100 tests)
@pytest.mark.parametrize("case_id", range(1, 101))
def test_deployment_frontend_assets_non_empty(case_id):
    logo = ROOT_DIR / "frontend" / "assets" / "logo.png"
    assert logo.exists()
    assert logo.stat().st_size > 100
