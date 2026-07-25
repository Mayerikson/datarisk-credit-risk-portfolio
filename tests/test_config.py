"""Tests for configuration loading."""

from src.utils.config import get_config, PROJECT_ROOT, load_config


def test_project_root_exists():
    assert PROJECT_ROOT.exists()
    assert (PROJECT_ROOT / "pyproject.toml").exists()


def test_load_config():
    cfg = load_config()
    assert cfg.project.name == "datarisk-credit-risk"
    assert cfg.target.delay_threshold_days == 5
    assert cfg.paths.raw_data == "data/raw"


def test_get_config_cached():
    c1 = get_config()
    c2 = get_config()
    assert c1 is c2
