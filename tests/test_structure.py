"""Tests validating the initial SemioApp project scaffold."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1] / "semioapp"


def test_expected_directories_exist() -> None:
    """Ensure the core directories required by the specification are present."""
    expected_directories = [
        BASE_DIR / "assets",
        BASE_DIR / "assets" / "icons",
        BASE_DIR / "assets" / "logos",
        BASE_DIR / "data",
        BASE_DIR / "data" / "uploads",
        BASE_DIR / "exports",
        BASE_DIR / "exports" / "reports",
        BASE_DIR / "modules",
    ]

    for directory in expected_directories:
        assert directory.exists() and directory.is_dir(), f"Missing directory: {directory}"


def test_core_files_exist() -> None:
    """Verify that the main application files exist with content."""
    expected_files = [
        BASE_DIR / "app.py",
        BASE_DIR / "assets" / "styles.css",
        BASE_DIR / "modules" / "preprocessing.py",
        BASE_DIR / "modules" / "analysis_rs.py",
        BASE_DIR / "modules" / "analysis_semio.py",
        BASE_DIR / "modules" / "visualizations.py",
        BASE_DIR / "modules" / "export.py",
        BASE_DIR / "modules" / "utils.py",
    ]

    for file_path in expected_files:
        assert file_path.exists() and file_path.is_file(), f"Missing file: {file_path}"
        assert file_path.stat().st_size > 0, f"File is empty: {file_path}"


def test_stylesheet_has_theme_tokens() -> None:
    """The stylesheet should contain key tokens that define the custom theme."""
    stylesheet = (BASE_DIR / "assets" / "styles.css").read_text(encoding="utf-8")
    for token in ["--primary-color", "--radius", "font-family", ".metric-card"]:
        assert token in stylesheet
